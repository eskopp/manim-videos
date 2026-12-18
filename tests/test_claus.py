import re
import sys
import unittest
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np  # noqa: E402

from claus_video import chem, timing  # noqa: E402

MD = ROOT / "sprechtexte" / "claus_prozess.md"


def spoken_paragraphs():
    """Liefert (Name, Zeitmarke, Text) je Absatz des Sprechtextes."""
    entries = []
    name = stamp = None
    for line in MD.read_text(encoding="utf-8").splitlines():
        header = re.match(r"\*\*(\d+):(\d\d)\*\* · `([a-z0-9.]+)`", line)
        if header:
            stamp = int(header.group(1)) * 60 + int(header.group(2))
            name = header.group(3)
        elif line.startswith("> ") and name:
            entries.append((name, stamp, line[2:]))
            name = None
    return entries


class ReactionTests(unittest.TestCase):
    def test_all_equations_are_balanced(self):
        for reaction in (chem.STAGE1, chem.STAGE2, chem.TOTAL):
            self.assertTrue(reaction.balanced())

    def test_total_is_the_sum_of_both_stages_without_sulfur_dioxide(self):
        left, right = {}, {}
        for reaction in (chem.STAGE1, chem.STAGE2):
            for side, target in ((reaction.left, left), (reaction.right, right)):
                for species, count in side.items():
                    target[species] = target.get(species, 0) + count
        for species in set(left) & set(right):
            common = min(left[species], right[species])
            left[species] -= common
            right[species] -= common
        left = {k: v for k, v in left.items() if v}
        right = {k: v for k, v in right.items() if v}
        self.assertEqual(left, chem.TOTAL.left)
        self.assertEqual(right, chem.TOTAL.right)

    def test_molecule_picture_is_stage_one_doubled(self):
        doubled = chem.STAGE1.scaled(2)
        self.assertEqual(doubled.left, {"H2S": 2, "O2": 3})
        self.assertEqual(doubled.right, {"SO2": 2, "H2O": 2})

    def test_one_third_burned_gives_the_ratio_stage_two_needs(self):
        hydrogen_sulfide = F(3)
        burned = hydrogen_sulfide * chem.STAGE1.left["H2S"] / 3
        remaining = hydrogen_sulfide - burned
        sulfur_dioxide = burned * chem.STAGE1.right["SO2"]
        self.assertEqual(
            remaining / sulfur_dioxide, chem.STAGE2.left["H2S"] / chem.STAGE2.left["SO2"]
        )

    def test_stage_two_has_three_sulfur_atoms_as_three_eighths_of_s8(self):
        self.assertEqual(chem.STAGE2.right["S8"] * 8, 3)
        self.assertEqual(chem.STAGE2.atoms(chem.STAGE2.left)["S"], 3)


class OxidationTests(unittest.TestCase):
    def test_oxidation_numbers_follow_from_the_rules(self):
        self.assertEqual(chem.oxidation_number_of_sulfur("H2S"), -2)
        self.assertEqual(chem.oxidation_number_of_sulfur("SO2"), 4)
        self.assertEqual(chem.oxidation_number_of_sulfur("S8"), 0)
        self.assertEqual(chem.OXIDATION_NUMBER_OF_S["H2S"], -2)

    def test_electron_balance_of_stage_two(self):
        number = chem.oxidation_number_of_sulfur
        given = chem.STAGE2.left["H2S"] * (0 - number("H2S"))
        taken = chem.STAGE2.left["SO2"] * (number("SO2") - 0)
        self.assertEqual(given, 4)
        self.assertEqual(taken, 4)
        self.assertEqual(given, taken)

    def test_electron_balance_of_stage_one(self):
        number = chem.oxidation_number_of_sulfur
        given = chem.STAGE1.left["H2S"] * (number("SO2") - number("H2S"))
        taken = chem.STAGE1.left["O2"] * 2 * 2
        self.assertEqual(given, taken)


class GeometryTests(unittest.TestCase):
    def angle(self, species):
        molecule = chem.Molecule(species)
        center, first, second = [a.get_center() for a in molecule.atoms[:3]]
        u, v = first - center, second - center
        cosine = np.dot(u, v) / np.linalg.norm(u) / np.linalg.norm(v)
        return np.degrees(np.arccos(cosine))

    def test_bond_angles_are_the_known_values(self):
        self.assertAlmostEqual(self.angle("H2S"), 92.1, places=1)
        self.assertAlmostEqual(self.angle("SO2"), 119.5, places=1)
        self.assertAlmostEqual(self.angle("H2O"), 104.5, places=1)

    def test_s8_ring_has_eight_atoms_in_a_crown(self):
        points = chem.s8_positions(1.0)
        self.assertEqual(len(points), 8)
        heights = [p[1] - 0.5 * np.sin(2 * np.pi * i / 8) for i, p in enumerate(points)]
        self.assertTrue(all(h > 0.3 for h in heights[::2]))
        self.assertTrue(all(h < -0.3 for h in heights[1::2]))
        closest = min(np.linalg.norm(a - b) for i, a in enumerate(points) for b in points[i + 1 :])
        self.assertGreater(closest, 0.4)

    def test_atoms_of_products_are_taken_from_the_reactants(self):
        doubled = chem.STAGE1.scaled(2)
        reactants = [chem.Molecule("H2S") for _ in range(2)] + [
            chem.Molecule("O2") for _ in range(3)
        ]
        products = [chem.Molecule("SO2") for _ in range(2)] + [
            chem.Molecule("H2O") for _ in range(2)
        ]
        pairs = chem.assign_atoms(reactants, products)
        self.assertEqual(len(pairs), 12)
        self.assertTrue(all(a.symbol == b.symbol for a, b in pairs))
        self.assertTrue(doubled.balanced())


class TimingTests(unittest.TestCase):
    def test_sections_and_beats_are_ordered(self):
        ends = [timing.section_end(s) for s in timing.SECTIONS]
        self.assertEqual(ends, sorted(ends))
        self.assertEqual(timing.TOTAL, ends[-1])
        previous = -1.0
        for name, moment in timing.BEATS.items():
            section = name.split(".")[0]
            self.assertGreater(moment, previous, name)
            self.assertGreaterEqual(moment, timing.section_start(section), name)
            self.assertLess(moment, timing.section_end(section), name)
            previous = moment

    def test_video_length_is_four_to_five_minutes(self):
        self.assertGreaterEqual(timing.TOTAL, 240)
        self.assertLessEqual(timing.TOTAL, 300)


class NarrationTests(unittest.TestCase):
    def test_every_beat_is_spoken_once_at_its_central_time(self):
        entries = spoken_paragraphs()
        names = [n for n, _, _ in entries]
        self.assertEqual(sorted(names), sorted(timing.BEATS))
        for name, stamp, _ in entries:
            self.assertEqual(stamp, int(timing.BEATS[name]), name)

    def test_word_count_is_between_500_and_650(self):
        words = sum(len(text.split()) for _, _, text in spoken_paragraphs())
        self.assertGreaterEqual(words, 500)
        self.assertLessEqual(words, 650)

    def test_each_paragraph_fits_before_the_next_one(self):
        entries = spoken_paragraphs()
        moments = [timing.BEATS[n] for n, _, _ in entries]
        for index, (name, _, text) in enumerate(entries):
            section = name.split(".")[0]
            following = moments[index + 1] if index + 1 < len(moments) else timing.TOTAL
            window = min(following, timing.section_end(section)) - moments[index]
            self.assertLessEqual(len(text.split()) / window, 2.3, name)

    def test_formulas_are_written_out(self):
        for name, _, text in spoken_paragraphs():
            self.assertFalse(re.search(r"[0-9₀-₉→]", text), f"{name}: Ziffern oder Sonderzeichen")

    def test_directions_are_separated_from_speech(self):
        text = MD.read_text(encoding="utf-8")
        self.assertEqual(text.count("_Regie:"), len(timing.BEATS))


class PhotoTests(unittest.TestCase):
    path = ROOT / "claus_video" / "assets" / "versuch_claus.jpg"

    def test_photo_exists_and_has_no_metadata(self):
        from PIL import Image

        self.assertTrue(self.path.exists())
        with Image.open(self.path) as image:
            self.assertEqual(len(image.getexif()), 0)
            self.assertLessEqual(image.width, 1500)

    def test_marked_parts_lie_inside_the_photo(self):
        from claus_video import s4_versuch

        for number, (left, top, right, bottom, _) in s4_versuch.PARTS.items():
            self.assertTrue(0 <= left < right <= 1 and 0 <= top < bottom <= 1, number)

    def test_sections_are_the_seven_expected_ones(self):
        self.assertEqual(
            timing.SECTIONS,
            ["frage", "stufe1", "stufe2", "versuch", "redox", "gleichgewicht", "fazit"],
        )


class ScriptTests(unittest.TestCase):
    def test_render_contract(self):
        script = (ROOT / "render_claus.sh").read_text()
        for part in (
            "set -euo pipefail",
            "trap report_time EXIT",
            "-r 1920,1080 --fps 60",
            "--disable_caching",
            "tools/check_claus.py",
            "-c copy -an",
            "claus_prozess.py ClausProzess",
        ):
            self.assertIn(part, script)
        self.assertTrue((ROOT / "render_claus.sh").stat().st_mode & 0o111)

    def test_mux_script_does_not_reencode_the_picture(self):
        script = (ROOT / "mux_claus.sh").read_text()
        self.assertIn("-c:v copy", script)
        self.assertIn("-map 1:a:0", script)
        self.assertTrue((ROOT / "mux_claus.sh").stat().st_mode & 0o111)


class SceneTests(unittest.TestCase):
    def test_all_sections_run_on_time_without_problems(self):
        sys.path.insert(0, str(ROOT / "tools"))
        import check_claus

        scene = check_claus.FakeScene()
        for name, module in check_claus.SECTIONS:
            scene.section = name
            module.play(scene)
            self.assertAlmostEqual(scene.time, timing.section_end(name), delta=0.3, msg=name)
        self.assertEqual(scene.claus_late, [])
        self.assertEqual(scene.problems, [])
        self.assertEqual(scene.overlaps, {})


if __name__ == "__main__":
    unittest.main()
