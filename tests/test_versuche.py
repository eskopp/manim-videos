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
        self.assertIn("0 < d <= 120", script)
        self.assertNotIn("--disable_caching", script)
        self.assertTrue((ROOT / "render_versuche_151226.sh").stat().st_mode & 0o111)
