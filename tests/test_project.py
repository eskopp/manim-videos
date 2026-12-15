import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class RegistryTest(unittest.TestCase):
    def test_scene_names_are_unique_and_ordered(self):
        import exphys1_151226 as video

        names = video.SCENE_NAMES
        self.assertEqual(len(names), len(set(names)))
        numbers = [re.match(r"S(\d\d)", n).group(1) for n in names]
        self.assertEqual(numbers, sorted(numbers))

    def test_every_scene_module_is_registered(self):
        import exphys1_151226 as video

        modules = sorted(p.stem for p in (ROOT / "exphys1_video" / "scenes").glob("s*.py"))
        registered = sorted(scene.section.__name__.rsplit(".", 1)[1] for scene in video.SCENES)
        self.assertEqual(modules, registered)

    def test_every_scene_has_play(self):
        import exphys1_151226 as video

        for scene in video.SCENES:
            self.assertTrue(callable(scene.section.play), scene.__name__)


class RenderScriptTest(unittest.TestCase):
    def setUp(self):
        self.script = (ROOT / "render_exphys1.sh").read_text()

    def test_fails_on_error_and_reports_time(self):
        self.assertIn("set -euo pipefail", self.script)
        self.assertIn("trap report_time EXIT", self.script)

    def test_uses_full_hd_60_fps_without_audio(self):
        self.assertIn("-r 1920,1080 --fps 60", self.script)
        self.assertIn("-c copy -an", self.script)

    def test_script_is_executable(self):
        self.assertTrue((ROOT / "render_exphys1.sh").stat().st_mode & 0o111)


class SourceRulesTest(unittest.TestCase):
    def test_no_external_media_files(self):
        pattern = re.compile(r"ImageMobject|SVGMobject|\.png|\.jpg|\.svg|\.mp3|\.wav|add_sound")
        for path in (ROOT / "exphys1_video").rglob("*.py"):
            self.assertIsNone(pattern.search(path.read_text()), path.name)


if __name__ == "__main__":
    unittest.main()
