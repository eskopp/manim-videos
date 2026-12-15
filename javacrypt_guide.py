from manim import *

from javacrypt_video import (
    s01_frage,
    s02_symmetrisch,
    s03_briefkasten,
    s04_rsa,
    s05_hybrid,
    s06_siegel,
    s07_datei,
    s08_bedienung,
    s09_aufbau,
    s10_versprechen,
    s11_ende,
)
from javacrypt_video.theme import BG

SECTIONS = [
    ("frage", s01_frage),
    ("symmetrisch", s02_symmetrisch),
    ("briefkasten", s03_briefkasten),
    ("rsa", s04_rsa),
    ("hybrid", s05_hybrid),
    ("siegel", s06_siegel),
    ("datei", s07_datei),
    ("bedienung", s08_bedienung),
    ("aufbau", s09_aufbau),
    ("versprechen", s10_versprechen),
    ("ende", s11_ende),
]


class JavaCryptGuide(Scene):
    def construct(self):
        self.camera.background_color = BG
        for name, section in SECTIONS:
            self.next_section(name)
            section.play(self)
