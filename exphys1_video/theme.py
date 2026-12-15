"""Gemeinsame Gestaltung: Farben je Größe, Textbausteine, Lesezeiten.

Jede physikalische Größe hat im ganzen Video dieselbe Farbe, auch in den Formeln.
"""

import numpy as np
from manim import *

BG = "#14161c"
PANEL = "#1d212b"
EDGE = "#3a4050"
TEXT = "#e6e9ef"
MUTED = "#8a8f98"

C_L = "#58c4dd"
C_W = "#ffd166"
C_M = "#fc6255"
C_DL = "#ff9f43"
C_G = "#b39ddb"
C_R = "#4dd0b1"
C_FIG = "#83c167"
C_WP = "#c792ea"
C_AXIS = "#9aa3b2"
C_WARN = "#ff6b6b"
C_NOTE = "#ffb454"

WORDS_PER_SECOND = 2.3

COLOR_OF = {"L": C_L, "w": C_W, "M": C_M, "dL": C_DL, "mg": C_G, "r": C_R, "fig": C_FIG, "wp": C_WP}


def at(x, y, z=0.0):
    return np.array([x, y, z], dtype=float)


def sans(text, size=30, color=TEXT, **kwargs):
    return Text(text, font_size=size, color=color, **kwargs)


def paragraph(lines, size=28, color=TEXT, width=12.8, buff=0.16):
    group = VGroup(*[sans(line, size, color) for line in lines]).arrange(
        DOWN, aligned_edge=LEFT, buff=buff
    )
    if width is not None and group.width > width:
        group.scale_to_fit_width(width)
    return group


def formula(tex, color=TEXT, scale=0.9, parts=None):
    """MathTex; parts ordnet Teilstrings Farben zu, z. B. {"\\boldsymbol{M}": C_M}."""
    parts = parts or {}
    mob = MathTex(tex, color=color, substrings_to_isolate=list(parts))
    for key, tint in parts.items():
        mob.set_color_by_tex(key, tint)
    return mob.scale(scale)


def reading_time(text, minimum=1.5):
    words = len(str(text).split())
    return max(minimum, words / WORDS_PER_SECOND)


def read(scene, text, extra=0.0):
    scene.wait(reading_time(text) + extra)


def card(content, color=EDGE, buff=0.25, fill=PANEL):
    box = SurroundingRectangle(
        content, buff=buff, corner_radius=0.12, color=color, fill_color=fill, fill_opacity=0.92
    )
    return VGroup(box, content)


def heading(title, subtitle=None):
    parts = [sans(title, 40, weight=BOLD)]
    if subtitle:
        parts.append(sans(subtitle, 24, MUTED))
    block = VGroup(*parts).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
    if block.width > 13.0:
        block.scale_to_fit_width(13.0)
    return block.to_corner(UL, buff=0.45)


def caption(text, size=26, color=TEXT, width=11.8):
    """Erklärtext im unteren Bildbereich, bei Bedarf umgebrochen."""
    words = text.split()
    lines, line = [], ""
    for word in words:
        trial = f"{line} {word}".strip()
        if len(trial) > 62 and line:
            lines.append(line)
            line = word
        else:
            line = trial
    lines.append(line)
    block = VGroup(*[sans(item, size, color) for item in lines]).arrange(DOWN, buff=0.1)
    if block.width > width:
        block.scale_to_fit_width(width)
    return card(block, color=EDGE, buff=0.18).to_edge(DOWN, buff=0.25)


def tag(text, color=C_NOTE, size=22):
    """Kennzeichnung: Modell, nicht gezeigt, nicht gesichert."""
    label = sans(text, size, color)
    box = SurroundingRectangle(label, buff=0.12, corner_radius=0.08, color=color, stroke_width=2)
    return VGroup(box, label)


def legend(entries, size=22):
    """Farblegende (Farbe, Text, Formel) als Block, z. B. für Vektoren."""
    rows = []
    for color, name in entries:
        swatch = Line(LEFT * 0.3, RIGHT * 0.3, color=color, stroke_width=8)
        rows.append(VGroup(swatch, sans(name, size, color)).arrange(RIGHT, buff=0.2))
    return VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=0.14)


def clear(scene, pause=0.3):
    if scene.mobjects:
        scene.play(FadeOut(*scene.mobjects), run_time=0.6)
    scene.wait(pause)


def show_caption(scene, text, hold=None):
    """Blendet einen Erklärtext ein, wartet die Lesezeit ab und gibt das Objekt zurück."""
    box = caption(text)
    scene.play(FadeIn(box, shift=UP * 0.2), run_time=0.5)
    scene.wait(reading_time(text) if hold is None else hold)
    return box


def swap_caption(scene, old, text, hold=None):
    new = caption(text)
    scene.play(FadeOut(old), FadeIn(new, shift=UP * 0.2), run_time=0.5)
    scene.wait(reading_time(text) if hold is None else hold)
    return new


C_A = "#ff7ab6"
C_B = "#6ee7b7"
C_C = "#9db4ff"
AXIS_COLOR = {"a": C_A, "b": C_B, "c": C_C}


class Say:
    """Erklärtext am unteren Bildrand: ersetzt den vorigen Text und wartet die Lesezeit ab."""

    def __init__(self, scene, fixed=False):
        self.scene = scene
        self.fixed = fixed
        self.box = None

    def show(self, text):
        """Blendet den Text ein und gibt zurück, wie lange er noch gelesen werden soll."""
        new = caption(text)
        if self.fixed:
            self.scene.add_fixed_in_frame_mobjects(new)
        moves = [FadeIn(new, shift=UP * 0.2)]
        if self.box is not None:
            moves.append(FadeOut(self.box))
        self.scene.play(*moves, run_time=0.5)
        self.box = new
        return max(0.0, reading_time(text) - 0.5)

    def __call__(self, text, hold=None, extra=0.0):
        remaining = self.show(text)
        self.scene.wait((remaining + 0.5 if hold is None else hold) + extra)
        return self.box

    def clear(self):
        if self.box is not None:
            self.scene.play(FadeOut(self.box), run_time=0.4)
            if self.fixed:
                self.scene.remove_fixed_in_frame_mobjects(self.box)
            self.box = None
