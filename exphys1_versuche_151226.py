"""Einzelvideos zu Versuchen aus der Mechanik starrer Körper."""

from manim import Scene, ThreeDScene
from exphys1_video.theme import BG
from exphys1_video.versuche import (
    v01_kreisel_spitze,
    v02_farbscheibe,
    v03_kardanisch,
    v04_fahrrad,
    v05_kinderkreisel,
    v06_quader,
    v07_zwang,
    v08_wackelholz,
    v09_stehaufkreisel,
)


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


class V01KreiselSpitze(Spatial):
    section = v01_kreisel_spitze


class V02Farbscheibe(Flat):
    section = v02_farbscheibe


class V03Kardanisch(Spatial):
    section = v03_kardanisch


class V04Fahrrad(Spatial):
    section = v04_fahrrad


class V05Kinderkreisel(Spatial):
    section = v05_kinderkreisel


class V06Quader(Spatial):
    section = v06_quader


class V07Zwang(Spatial):
    section = v07_zwang


class V08Wackelholz(Flat):
    section = v08_wackelholz


class V09Stehaufkreisel(Flat):
    section = v09_stehaufkreisel


SCENES = [
    V01KreiselSpitze,
    V02Farbscheibe,
    V03Kardanisch,
    V04Fahrrad,
    V05Kinderkreisel,
    V06Quader,
    V07Zwang,
    V08Wackelholz,
    V09Stehaufkreisel,
]
SCENE_NAMES = [scene.__name__ for scene in SCENES]
