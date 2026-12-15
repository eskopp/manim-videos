"""Builds every section without rendering and reports problems.

It reports objects that leave the picture and animations that run longer than the spoken text.
Run with the Python of the Manim installation:
    ~/.local/share/pipx/venvs/manim/bin/python tools/check_layout.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from manim import *  # noqa: E402

from javacrypt_guide import SECTIONS  # noqa: E402
from javacrypt_video import narration as narration_module  # noqa: E402

LIMIT_X = config.frame_width / 2
LIMIT_Y = config.frame_height / 2


def describe(mob):
    for part in mob.get_family():
        if isinstance(part, Text):
            return f"{type(mob).__name__} '{part.text}'"
    return type(mob).__name__


class FakeScene:
    def __init__(self, section):
        self.section = section
        self.mobjects = []
        self.problems = []
        self.time = 0.0
        self.lag = 0.0
        self.overlaps = set()

    def next_section(self, *args, **kwargs):
        pass

    def wait(self, duration=1.0, *args, **kwargs):
        self.time += duration

    def add(self, *mobs):
        self.mobjects += list(mobs)

    def play(self, *animations, run_time=None, **kwargs):
        animations = [a.build() if hasattr(a, "build") else a for a in animations]
        for animation in animations:
            self.visit(animation)
        self.time += run_time if run_time is not None else max(a.run_time for a in animations)
        self.check_overlaps()

    def check_overlaps(self):
        texts = [t for m in self.mobjects for t in m.get_family() if isinstance(t, Text)]
        for i, a in enumerate(texts):
            for b in texts[i + 1 :]:
                wide = min(a.get_right()[0], b.get_right()[0]) - max(
                    a.get_left()[0], b.get_left()[0]
                )
                high = min(a.get_top()[1], b.get_top()[1]) - max(
                    a.get_bottom()[1], b.get_bottom()[1]
                )
                if wide > 0.08 and high > 0.08:
                    self.overlaps.add(f"'{a.text.strip()[:28]}' over '{b.text.strip()[:28]}'")

    def visit(self, animation):
        if hasattr(animation, "animations"):
            for inner in animation.animations:
                self.visit(inner)
            return
        mob = animation.mobject
        if isinstance(animation, FadeOut):
            gone = {id(m) for m in mob.get_family()}
            self.mobjects = [m for m in self.mobjects if id(m) not in gone]
            return
        if mob not in self.mobjects:
            self.mobjects.append(mob)
        self.check(mob)

    def check(self, mob):
        left, right = mob.get_left()[0], mob.get_right()[0]
        bottom, top = mob.get_bottom()[1], mob.get_top()[1]
        if left < -LIMIT_X or right > LIMIT_X or bottom < -LIMIT_Y or top > LIMIT_Y:
            self.problems.append(
                f"{describe(mob)} x {left:.1f}..{right:.1f} y {bottom:.1f}..{top:.1f}"
            )


def track_lag():
    original_beat = narration_module.Narration.beat

    def beat(self, index):
        self.scene.lag = max(self.scene.lag, self.scene.time - (self.begin + self.starts[index]))
        original_beat(self, index)

    narration_module.Narration.beat = beat


def main():
    track_lag()
    failed = 0
    total = 0.0
    for name, section in SECTIONS:
        scene = FakeScene(name)
        section.play(scene)
        total += scene.time
        status = "ok" if not scene.problems else f"{len(scene.problems)} outside the frame"
        late = f"  late by up to {scene.lag:.0f} s" if scene.lag > 3 else ""
        print(f"{name:12} {scene.time:6.0f} s  {status}{late}")
        for problem in dict.fromkeys(scene.problems):
            print("   ", problem)
        for overlap in sorted(scene.overlaps):
            print("    overlap:", overlap)
        failed += len(scene.problems)
    print(f"total {total / 60:.1f} min")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
