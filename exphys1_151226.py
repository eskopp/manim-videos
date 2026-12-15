"""Lernvideo Experimentalphysik 1, Vorlesung vom 15.12.2026: Kreisel, freie Achsen, Elastizität.

Jeder Abschnitt ist eine eigene Szene und lässt sich einzeln rendern:
    manim -r 1920,1080 --fps 60 exphys1_151226.py S02FreierKreisel
Alle Abschnitte in Reihenfolge, zusammengefügt: ./render_exphys1.sh
"""

from manim import Scene, ThreeDScene

from exphys1_video.scenes import (
    s00_titel,
    s01_grundlagen,
    s02_freier_kreisel,
    s03_farbscheibe,
    s04_schwebender_kreisel,
    s05_kardanisch,
    s06_fahrrad,
    s07_kinderkreisel,
    s08a_quader,
    s08b_analyse,
    s08c_polhodien,
    s09_zwang,
    s10_kompass,
    s11_erde,
    s12_elastizitaet,
    s13_wackelholz,
    s14_zusammenfassung,
)
from exphys1_video.theme import BG


class Flat(Scene):
    section = None

    def construct(self):
        self.camera.background_color = BG
        self.section.play(self)


class Spatial(ThreeDScene):
    section = None

    def construct(self):
        self.camera.background_color = BG
        self.section.play(self)


class S00Titel(Flat):
    section = s00_titel


class S01Grundlagen(Flat):
    section = s01_grundlagen


class S02FreierKreisel(Spatial):
    section = s02_freier_kreisel


class S03Farbscheibe(Flat):
    section = s03_farbscheibe


class S04SchwebenderKreisel(Flat):
    section = s04_schwebender_kreisel


class S05Kardanisch(Spatial):
    section = s05_kardanisch


class S06Fahrrad(Spatial):
    section = s06_fahrrad


class S07Kinderkreisel(Spatial):
    section = s07_kinderkreisel


class S08aQuader(Spatial):
    section = s08a_quader


class S08bAnalyse(Flat):
    section = s08b_analyse


class S08cPolhodien(Spatial):
    section = s08c_polhodien


class S09Zwang(Spatial):
    section = s09_zwang


class S10Kompass(Spatial):
    section = s10_kompass


class S11Erde(Spatial):
    section = s11_erde


class S12Elastizitaet(Flat):
    section = s12_elastizitaet


class S13Wackelholz(Flat):
    section = s13_wackelholz


class S14Zusammenfassung(Flat):
    section = s14_zusammenfassung


SCENES = [
    S00Titel,
    S01Grundlagen,
    S02FreierKreisel,
    S03Farbscheibe,
    S04SchwebenderKreisel,
    S05Kardanisch,
    S06Fahrrad,
    S07Kinderkreisel,
    S08aQuader,
    S08bAnalyse,
    S08cPolhodien,
    S09Zwang,
    S10Kompass,
    S11Erde,
    S12Elastizitaet,
    S13Wackelholz,
    S14Zusammenfassung,
]

SCENE_NAMES = [scene.__name__ for scene in SCENES]
