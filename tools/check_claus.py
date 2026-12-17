"""Prüft das Claus-Video ohne Rendern.

Die Szenen laufen gegen eine Attrappe der Szene, es entsteht kein Bild und keine Videodatei.
Geprüft werden: jede Animation läuft durch, jeder Abschnitt endet zur geplanten Zeit, keine
Animation ist später dran als ihr Absatz im Sprechtext, nichts verlässt das Bild, Texte überlappen
einander nicht. Aufruf mit dem Python der Manim-Installation:
    ~/.local/share/pipx/venvs/manim/bin/python tools/check_claus.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import numpy as np  # noqa: E402
from manim import *  # noqa: E402
from manim.utils.family_ops import (  # noqa: E402
    extract_mobject_family_members,
    restructure_list_to_exclude_certain_family_members,
)

from claus_prozess import SECTIONS  # noqa: E402
from claus_video import timing  # noqa: E402

config.verbosity = "WARNING"
LIMIT_X = config.frame_width / 2
LIMIT_Y = config.frame_height / 2
SAFE_X = LIMIT_X - 0.15
SAFE_Y = LIMIT_Y - 0.1
SAMPLES = (0.5, 1.0)
END_TOLERANCE = 0.3


def describe(mob):
    for part in mob.get_family():
        if isinstance(part, Text):
            return f"{type(mob).__name__} '{part.text.strip()[:30]}'"
    return type(mob).__name__


def flatten(animations):
    for animation in animations:
        inner = getattr(animation, "animations", None)
        if inner:
            yield from flatten(inner)
        else:
            yield animation


class FakeCamera:
    background_color = None


class FakeScene:
    """Stellt die Teile von Scene nach, die das Video benutzt."""

    def __init__(self):
        self.mobjects = []
        self.time = 0.0
        self.camera = FakeCamera()
        self.problems = []
        self.overlaps = {}
        self.claus_late = []
        self.section = ""

    def next_section(self, *args, **kwargs):
        pass

    def get_mobject_family_members(self):
        return extract_mobject_family_members(self.mobjects)

    def add(self, *mobjects):
        self.mobjects = restructure_list_to_exclude_certain_family_members(
            self.mobjects, list(mobjects)
        )
        self.mobjects += list(mobjects)
        return self

    def remove(self, *mobjects):
        self.mobjects = restructure_list_to_exclude_certain_family_members(
            self.mobjects, list(mobjects)
        )
        return self

    def replace(self, old, new):
        if any(old is m for m in self.mobjects):
            self.mobjects = [new if m is old else m for m in self.mobjects]
        else:
            self.add(new)

    def refresh(self):
        for mob in self.mobjects:
            mob.update(0)

    def wait(self, duration=1.0, *args, **kwargs):
        if duration <= 0:
            self.problems.append(f"{self.time:6.1f} s  Wartezeit {duration}")
        self.refresh()
        self.time += duration
        self.check()

    def play(self, *animations, run_time=None, **kwargs):
        built = [a.build() if hasattr(a, "build") else a for a in animations]
        if run_time is not None:
            for animation in built:
                animation.run_time = run_time
        duration = max(a.run_time for a in built)
        members = self.get_mobject_family_members()
        for animation in flatten(built):
            if animation.mobject is not None and animation.mobject not in members:
                if not animation.is_introducer():
                    self.add(animation.mobject)
        for animation in built:
            animation._setup_scene(self)
            animation.begin()
        for alpha in SAMPLES:
            for animation in built:
                animation.interpolate(alpha)
            self.refresh()
            if alpha < 1.0:
                self.check()
        for animation in built:
            animation.finish()
            animation.clean_up_from_scene(self)
        self.refresh()
        self.time += duration
        self.check()

    def check(self):
        for mob in self.mobjects:
            for part in mob.get_family():
                if len(part.points) == 0 or visible_opacity(part) < 0.05:
                    continue
                left, right = part.get_left()[0], part.get_right()[0]
                bottom, top = part.get_bottom()[1], part.get_top()[1]
                if left < -SAFE_X or right > SAFE_X or bottom < -SAFE_Y or top > SAFE_Y:
                    self.problems.append(
                        f"{self.time:6.1f} s  {describe(part)} liegt am Rand "
                        f"x {left:.1f}..{right:.1f} y {bottom:.1f}..{top:.1f}"
                    )
        self.check_overlaps()

    def check_overlaps(self):
        texts = []
        for mob in self.mobjects:
            for part in mob.get_family():
                if isinstance(part, (Text, MathTex)) and len(part.get_family()) > 1:
                    if min(visible_opacity(p) for p in part.get_family() if len(p.points)) > 0.5:
                        texts.append(part)
        pipes = [
            part
            for mob in self.mobjects
            for part in mob.get_family()
            if getattr(part, "is_pipe", False) and visible_opacity(part) > 0.5
        ]
        for text in texts:
            for line in pipes:
                if touches(text, line):
                    key = f"{self.section}: {describe(text)} liegt auf einer Rohrleitung"
                    self.overlaps.setdefault(key, self.time)
        for i, a in enumerate(texts):
            for b in texts[i + 1 :]:
                wide = min(a.get_right()[0], b.get_right()[0]) - max(
                    a.get_left()[0], b.get_left()[0]
                )
                high = min(a.get_top()[1], b.get_top()[1]) - max(
                    a.get_bottom()[1], b.get_bottom()[1]
                )
                if wide > 0.05 and high > 0.05:
                    key = f"{self.section}: {describe(a)} überlappt {describe(b)}"
                    self.overlaps.setdefault(key, self.time)


def touches(text, line, margin=0.12):
    anchors = line.get_start_anchors()
    ends = line.get_end_anchors()
    left, right = text.get_left()[0] - margin, text.get_right()[0] + margin
    bottom, top = text.get_bottom()[1] - margin, text.get_top()[1] + margin
    for a, b in zip(anchors, ends):
        for t in np.linspace(0, 1, 40):
            x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
            if left <= x <= right and bottom <= y <= top:
                return True
    return False


def visible_opacity(mob):
    return max(mob.get_fill_opacity(), mob.get_stroke_opacity()) if len(mob.points) else 0.0


def main():
    scene = FakeScene()
    failed = False
    for name, module in SECTIONS:
        scene.section = name
        try:
            module.play(scene)
        except Exception:
            import traceback

            print(f"{name:10} FEHLER")
            traceback.print_exc()
            return 1
        planned = timing.section_end(name)
        drift = scene.time - planned
        status = "ok" if abs(drift) <= END_TOLERANCE else f"Ende {drift:+.1f} s neben dem Plan"
        failed |= abs(drift) > END_TOLERANCE
        print(f"{name:10} Ende {scene.time:6.1f} s (Plan {planned:6.1f} s)  {status}")
    late = [(n, s) for n, s in scene.claus_late]
    for what, seconds in late:
        print(f"  zu spät: {what} um {seconds:.1f} s")
    seen = {}
    for problem in scene.problems:
        seen.setdefault(problem[10:], problem)
    for problem in seen.values():
        print("  ", problem)
    for text, at in scene.overlaps.items():
        print(f"   Überlappung bei {at:.1f} s: {text}")
    print(f"Laufzeit {scene.time:.1f} s = {int(scene.time // 60)}:{int(scene.time % 60):02d} min")
    return int(bool(failed or late or scene.problems or scene.overlaps))


if __name__ == "__main__":
    sys.exit(main())
