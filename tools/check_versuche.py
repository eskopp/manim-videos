"""Prüft die Versuchsvideos ohne Rendern und schreibt die Sprechtexte als Markdown.

Prüft: Szene läuft durch, Dauer höchstens 3 Minuten, nichts verlässt seinen Bildbereich, nichts
überlappt (auch nicht im Verlauf der Animationen). Aufruf:
    python tools/check_versuche.py [--sprechtexte ORDNER]
"""

import argparse
import sys
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import numpy as np  # noqa: E402
from manim import *  # noqa: E402
from manim.camera.three_d_camera import ThreeDCamera  # noqa: E402

from exphys1_versuche_151226 import SCENES  # noqa: E402
from exphys1_video.versuche.frame import (  # noqa: E402
    MAX_SECONDS,
    ZONES,
    box_of,
    inside,
    intersects,
)

HUD_ZONES = ("head", "steps", "side", "note")
SAMPLES = (0.2, 0.4, 0.6, 0.8, 1.0)


def describe(mob):
    for part in mob.get_family():
        if isinstance(part, Text):
            return f"{type(mob).__name__} '{part.text[:30]}'"
    return type(mob).__name__


def flatten(animations):
    for animation in animations:
        inner = getattr(animation, "animations", None)
        if inner:
            yield from flatten(inner)
        else:
            yield animation


class FakeScene:
    """Stellt die Teile von Scene und ThreeDScene nach, die die Szenen benutzen."""

    def __init__(self, spatial):
        self.spatial = spatial
        self.camera = ThreeDCamera()
        self.mobjects = []
        self.time = 0.0
        self.problems = []
        self.hud_items = []
        self.hud_layers = []
        self.clip_log = []
        self.fixed = []

    def next_section(self, *args, **kwargs):
        pass

    def set_camera_orientation(
        self, phi=None, theta=None, gamma=None, zoom=None, focal_distance=None, frame_center=None
    ):
        camera = self.camera
        if phi is not None:
            camera.set_phi(phi)
        if theta is not None:
            camera.set_theta(theta)
        if zoom is not None:
            camera.set_zoom(zoom)
        if frame_center is not None:
            camera._frame_center.move_to(frame_center)

    def begin_ambient_camera_rotation(self, *args, **kwargs):
        self.problems.append("Kamerafahrt benutzt: Bühne würde sich verschieben")

    def stop_ambient_camera_rotation(self, *args, **kwargs):
        pass

    def add_fixed_in_frame_mobjects(self, *mobs):
        self.fixed += list(mobs)

    def remove_fixed_in_frame_mobjects(self, *mobs):
        gone = {id(m) for m in mobs}
        self.fixed = [m for m in self.fixed if id(m) not in gone]

    def present(self, mob):
        return any(mob is member for top in self.mobjects for member in top.get_family())

    def add(self, *mobs):
        for mob in mobs:
            if not self.present(mob):
                self.mobjects.append(mob)
        return self

    def remove(self, *mobs):
        gone = {id(m) for mob in mobs for m in mob.get_family()}
        self.mobjects = [m for m in self.mobjects if id(m) not in gone]
        return self

    def wait(self, duration=1.0, *args, **kwargs):
        if duration <= 0:
            self.problems.append(f"Wartezeit {duration} s")
        self.time += duration
        self.check()

    def refresh(self):
        for mob in list(self.mobjects):
            mob.update(0)

    def play(self, *animations, run_time=None, **kwargs):
        built = [a.build() if hasattr(a, "build") else a for a in animations]
        flat = list(flatten(built))
        duration = run_time if run_time is not None else max(a.run_time for a in built)
        for animation in flat:
            animation.begin()
            if not isinstance(animation, FadeOut):
                self.add(animation.mobject)
        moving = any(isinstance(a.mobject, ValueTracker) for a in flat)
        for alpha in SAMPLES if moving else (1.0,):
            for animation in flat:
                animation.interpolate(alpha)
            self.refresh()
            if alpha < 1.0:
                self.check()
        for animation in flat:
            animation.finish()
            if isinstance(animation, FadeOut):
                self.remove(animation.mobject)
        self.refresh()
        self.time += duration
        self.check()

    def extent(self, mob):
        points = [m.points for m in mob.get_family() if len(m.points)]
        if not points:
            return None
        points = np.concatenate(points)
        if self.spatial:
            points = self.camera.project_points(points)
        return (points[:, 0].min(), points[:, 0].max(), points[:, 1].min(), points[:, 1].max())

    def report(self, text):
        self.problems.append(f"{self.time:6.1f} s  {text}")

    def check(self):
        huds = []
        for mob in self.mobjects:
            if any(mob is h for h in self.hud_items):
                if not any(len(m.points) for m in mob.get_family()):
                    continue
                box = box_of(mob)
                if not any(inside(box, zone) for zone in HUD_ZONES):
                    self.report(f"{describe(mob)} liegt in keinem Bildbereich {box_round(box)}")
                if not any(mob is layer for layer in self.hud_layers):
                    huds.append((mob, box))
                continue
            if isinstance(mob, ValueTracker):
                continue
            box = self.extent(mob)
            if box is not None and not inside(box, "stage", 0.08):
                self.report(f"{describe(mob)} verlässt die Bühne {box_round(box)}")
        for i, (a, box_a) in enumerate(huds):
            for b, box_b in huds[i + 1 :]:
                if intersects(box_a, box_b, 0.03):
                    self.report(f"{describe(a)} überlappt {describe(b)}")


def box_round(box):
    return "(" + ", ".join(f"{v:.1f}" for v in box) + ")"


def clock(seconds):
    return f"{int(seconds // 60)}:{int(seconds % 60):02d}"


def write_markdown(path, name, scene, sources=()):
    title, subtitle = scene.clip_title
    words = sum(len(item["speak"].split()) for item in scene.clip_log)
    lines = [
        f"# {title}",
        "",
        f"*{subtitle}*",
        "",
        f"Videolänge: {clock(scene.time)} min. Sprechtext: {words} Wörter, bei ruhigem Tempo "
        f"(etwa 130 Wörter pro Minute) rund {clock(words / 2.2)} min.",
        "",
        "Die Zeitmarke steht am Anfang jedes Abschnitts im Video. Der Sprechtext ist so lang, "
        "dass er in den Abschnitt passt. Sprich ihn ruhig und mach vor jedem neuen Abschnitt eine "
        "kleine Pause.",
    ]
    current = None
    for item in scene.clip_log:
        if item["step"] != current:
            current = item["step"]
            lines += ["", f"## {current}"]
        lines += ["", f"**{clock(item['t'])}**  Im Bild: {item['bild'] or item['caption']}", ""]
        lines += [f"> {item['speak']}"]
    if sources:
        lines += ["", "## Quellen", ""] + [f"- {item}" for item in sources]
    lines += ["", f"<!-- {name} -->", ""]
    path.write_text("\n".join(lines), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sprechtexte", type=Path)
    parser.add_argument("only", nargs="*")
    args = parser.parse_args()
    failed = False
    total = 0.0
    for cls in SCENES:
        if args.only and not any(o in cls.__name__ for o in args.only):
            continue
        scene = FakeScene(issubclass(cls, ThreeDScene))
        try:
            cls.section.play(scene)
        except Exception:
            failed = True
            print(f"{cls.__name__:24} FEHLER")
            traceback.print_exc()
            continue
        problems = list(dict.fromkeys(scene.problems))
        if scene.time > MAX_SECONDS:
            problems.append(f"länger als {MAX_SECONDS:.0f} s")
        failed |= bool(problems)
        total += scene.time
        words = sum(len(item["speak"].split()) for item in scene.clip_log)
        status = "ok" if not problems else f"{len(problems)} Probleme"
        print(f"{cls.__name__:24} {scene.time:6.1f} s  {words:4d} Wörter  {status}")
        for problem in problems[:12]:
            print("    ", problem)
        if args.sprechtexte:
            args.sprechtexte.mkdir(parents=True, exist_ok=True)
            write_markdown(
                args.sprechtexte / f"{cls.__name__}.md",
                cls.__name__,
                scene,
                getattr(cls.section, "SOURCES", ()),
            )
    print(f"Summe: {total / 60:.1f} min")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
