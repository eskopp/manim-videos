"""Erklärvideo: Der Claus-Prozess, Schwefel aus Schwefelwasserstoff.

Rendern (Zeitmessung und Hinweise im Skript): ./render_claus.sh
Direkt:
    manim -r 1920,1080 --fps 60 --disable_caching claus_prozess.py ClausProzess
"""

from manim import Scene

from claus_video import (
    s1_frage,
    s2_stufe1,
    s3_stufe2,
    s4_versuch,
    s5_redox,
    s6_gleichgewicht,
    s7_fazit,
)
from claus_video.theme import BG

SECTIONS = [
    (module.NAME, module)
    for module in (
        s1_frage,
        s2_stufe1,
        s3_stufe2,
        s4_versuch,
        s5_redox,
        s6_gleichgewicht,
        s7_fazit,
    )
]


class ClausProzess(Scene):
    def construct(self):
        self.camera.background_color = BG
        for name, module in SECTIONS:
            self.next_section(name)
            module.play(self)
