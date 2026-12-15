"""Prüft die Kurzszenen ohne Videorendering und erzwingt die Zeitgrenze."""
import sys
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from manim import ThreeDScene
from exphys1_versuche_151226 import SCENES
from exphys1_video.versuche.frame import MAX_SECONDS
from tools.check_exphys1 import FakeScene


def main():
    failed = False
    total = 0.0
    for cls in SCENES:
        scene = FakeScene(issubclass(cls, ThreeDScene))
        try:
            cls.section.play(scene)
        except Exception:
            failed = True
            traceback.print_exc()
            continue
        problems = list(dict.fromkeys(scene.problems))
        if not 0 < scene.time <= MAX_SECONDS:
            problems.append(f"Zeitlimit überschritten: {scene.time:.2f} s")
        failed |= bool(problems)
        total += scene.time
        print(f"{cls.__name__:24} {scene.time:6.1f} s  {'; '.join(problems) or 'ok'}")
    print(f"Summe: {total / 60:.1f} min")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
