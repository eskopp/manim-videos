import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ExperimentTest(unittest.TestCase):
    def test_registry(self):
        from exphys1_versuche_151226 import SCENES, SCENE_NAMES

        self.assertEqual(len(SCENES), 8)
        self.assertEqual(len(set(SCENE_NAMES)), 8)
        registered = {s.section.__name__.rsplit(".", 1)[-1] for s in SCENES}
        files = {p.stem for p in (ROOT / "exphys1_video/versuche").glob("v*.py")}
        self.assertEqual(registered, files)

    def test_render_contract(self):
        script = (ROOT / "render_versuche_151226.sh").read_text()
        self.assertIn("set -euo pipefail", script)
        self.assertIn("trap report_time EXIT", script)
        self.assertIn("-r 1920,1080 --fps 60", script)
        self.assertIn("-c copy -an", script)
        self.assertIn("0 < d <= 180", script)
        self.assertIn("--sprechtexte", script)
        self.assertIn("--disable_caching", script)
        self.assertTrue((ROOT / "render_versuche_151226.sh").stat().st_mode & 0o111)


class FrameTest(unittest.TestCase):
    def test_zones_do_not_overlap(self):
        from exphys1_video.versuche.frame import ZONES, intersects

        names = list(ZONES)
        for i, a in enumerate(names):
            for b in names[i + 1 :]:
                self.assertFalse(intersects(ZONES[a], ZONES[b]), f"{a} und {b}")

    def test_note_is_limited_to_two_lines(self):
        from exphys1_video.versuche.frame import note_card

        note_card("Kurzer Satz.")
        with self.assertRaises(ValueError):
            note_card("Dieses Wort ist viel zu lang. " * 12)

    def test_stage_view_puts_origin_on_stage_center(self):
        import sys

        sys.path.insert(0, str(ROOT))
        import numpy as np
        from tools.check_versuche import FakeScene
        from exphys1_video.versuche.frame import STAGE_CENTER, stage_view

        scene = FakeScene(True)
        stage_view(scene, 68, -55, 1.35)
        origin = scene.camera.project_points(np.zeros((1, 3)))[0]
        self.assertAlmostEqual(origin[0], STAGE_CENTER[0], places=2)
        self.assertAlmostEqual(origin[1], STAGE_CENTER[1], places=2)


class NarrationTest(unittest.TestCase):
    def test_every_clip_writes_a_markdown_file_within_three_minutes(self):
        import sys
        import tempfile

        sys.path.insert(0, str(ROOT))
        from tools.check_versuche import FakeScene, write_markdown
        from exphys1_versuche_151226 import SCENES
        from manim import ThreeDScene

        cls = SCENES[0]
        scene = FakeScene(issubclass(cls, ThreeDScene))
        cls.section.play(scene)
        self.assertLessEqual(scene.time, 180.0)
        self.assertEqual(scene.problems, [])
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "clip.md"
            write_markdown(path, cls.__name__, scene)
            text = path.read_text(encoding="utf-8")
        self.assertIn("## Aufbau", text)
        self.assertIn("## Erklärung", text)
        self.assertIn("> ", text)
