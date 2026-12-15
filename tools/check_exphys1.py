"""Baut alle Szenen des Lernvideos ohne Rendern und meldet Fehler.

Prüft, ob jede Szene durchläuft, welche 2D-Objekte über den Bildrand ragen und wie lang jede Szene wird.
Aufruf mit dem Python der Manim-Installation:
    ~/.local/share/pipx/venvs/manim/bin/python tools/check_exphys1.py
"""

import sys
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from manim import *  # noqa: E402

import exphys1_151226 as video  # noqa: E402

LIMIT_X = config.frame_width / 2
LIMIT_Y = config.frame_height / 2


class FakeCamera:
    background_color = None

    def __init__(self):
        self.theta = 0.0
        self.phi = 0.0

    def get_phi(self):
        return self.phi

    def get_theta(self):
        return self.theta


class FakeScene:
    """Ersetzt Scene und ThreeDScene, ohne ein Bild zu erzeugen."""

    def __init__(self, spatial=False):
        self.spatial = spatial
        self.mobjects = []
        self.fixed = []
        self.problems = []
        self.time = 0.0
        self.camera = FakeCamera()
        self.renderer = None

    def next_section(self, *args, **kwargs):
        pass

    def set_camera_orientation(self, *args, **kwargs):
        pass

    def move_camera(self, *args, run_time=1.0, **kwargs):
        self.time += run_time

    def begin_ambient_camera_rotation(self, *args, **kwargs):
        pass

    def stop_ambient_camera_rotation(self, *args, **kwargs):
        pass

    def add_fixed_in_frame_mobjects(self, *mobs):
        self.fixed += list(mobs)
        self.add(*mobs)

    def remove_fixed_in_frame_mobjects(self, *mobs):
        self.remove(*mobs)

    def add_fixed_orientation_mobjects(self, *mobs):
        self.add(*mobs)

    def add(self, *mobs):
        for mob in mobs:
            if mob not in self.mobjects:
                self.mobjects.append(mob)
        return self

    def remove(self, *mobs):
        gone = {id(m) for mob in mobs for m in mob.get_family()}
        self.mobjects = [m for m in self.mobjects if id(m) not in gone]
        return self

    def wait(self, duration=1.0, *args, **kwargs):
        if duration < 0:
            self.problems.append(f"negative Wartezeit {duration}")
        self.time += duration

    def play(self, *animations, run_time=None, **kwargs):
        built = []
        for animation in animations:
            if hasattr(animation, "build"):
                animation = animation.build()
            built.append(animation)
        for animation in built:
            self.visit(animation)
            self.finish(animation)
        self.time += run_time if run_time is not None else max(a.run_time for a in built)

    def finish(self, animation):
        """Setzt den Endzustand, damit spätere Positionen (next_to) stimmen."""
        parts = getattr(animation, "animations", None) or [animation]
        for part in parts:
            if isinstance(part, FadeOut) or not hasattr(part, "interpolate"):
                continue
            try:
                part.begin()
                part.interpolate(1.0)
                part.finish()
            except Exception as error:
                self.problems.append(f"Animation {type(part).__name__} nicht auswertbar: {error}")

    def visit(self, animation):
        if hasattr(animation, "animations"):
            for inner in animation.animations:
                self.visit(inner)
            return
        mob = animation.mobject
        if isinstance(animation, FadeOut):
            self.remove(mob)
            return
        if mob not in self.mobjects:
            self.mobjects.append(mob)
        if isinstance(mob, ValueTracker):
            return
        if mob in self.fixed or (not self.spatial and not self.is_3d(mob)):
            self.check_frame(mob)

    @staticmethod
    def is_3d(mob):
        return any(abs(p[2]) > 1e-6 for part in mob.get_family() for p in part.points[:1])

    def check_frame(self, mob):
        if not mob.points.size and not mob.submobjects:
            return
        left, right = mob.get_left()[0], mob.get_right()[0]
        bottom, top = mob.get_bottom()[1], mob.get_top()[1]
        if left < -LIMIT_X or right > LIMIT_X or bottom < -LIMIT_Y or top > LIMIT_Y:
            self.problems.append(
                f"{describe(mob)} x {left:.1f}..{right:.1f} y {bottom:.1f}..{top:.1f}"
            )


def describe(mob):
    for part in mob.get_family():
        if isinstance(part, Text):
            return f"{type(mob).__name__} '{part.text[:40]}'"
    return type(mob).__name__


def main():
    failed = 0
    total = 0.0
    for scene_class in video.SCENES:
        fake = FakeScene(issubclass(scene_class, ThreeDScene))
        try:
            scene_class.section.play(fake)
        except Exception:
            failed += 1
            print(f"{scene_class.__name__:24} FEHLER")
            traceback.print_exc()
            continue
        total += fake.time
        problems = list(dict.fromkeys(fake.problems))
        status = "ok" if not problems else f"{len(problems)} Probleme"
        print(f"{scene_class.__name__:24} {fake.time:6.0f} s  {status}")
        for problem in problems:
            print("   ", problem)
        failed += len(problems)
    print(f"Summe {total / 60:.1f} min")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
