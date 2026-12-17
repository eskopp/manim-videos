"""Farben und Textbausteine des Claus-Videos.

Atome haben im ganzen Video dieselbe Farbe: Schwefel gelb, Wasserstoff weiß, Sauerstoff rot.
Stoffe (Gasströme) haben eigene Farben, die in der Legende und in den Formeln wiederkehren.
Text steht als `Text` nur ohne Indizes und Sonderzeichen, Formeln als `MathTex`.
"""

import numpy as np
from manim import *

BG = "#14161c"
PANEL = "#1d212b"
EDGE = "#3a4050"
TEXT = "#e6e9ef"
MUTED = "#8a8f98"
WARN = "#ff6b6b"
NOTE = "#ffb454"
GOOD = "#7ee787"

C_S = "#ffd23f"
C_H = "#eef2f8"
C_O = "#ff5a5f"
ATOM_COLOR = {"S": C_S, "H": C_H, "O": C_O}

C_H2S = "#b6e354"
C_SO2 = "#ff9f43"
C_AIR = "#6fa8ff"
C_H2O = "#4dd0e1"
C_SULFUR = "#ffd23f"
C_GAS = "#8a8f98"
C_ELEC = "#58c4dd"
C_HOT = "#ff7043"
C_COOL = "#5aa9e6"

SPECIES_COLOR = {"H2S": C_H2S, "SO2": C_SO2, "O2": C_AIR, "H2O": C_H2O, "S8": C_SULFUR}
SPECIES_TEX = {
    "H2S": r"\mathrm{H_2S}",
    "SO2": r"\mathrm{SO_2}",
    "O2": r"\mathrm{O_2}",
    "H2O": r"\mathrm{H_2O}",
    "S8": r"\mathrm{S_8}",
}

FRAME_X = 7.11
FRAME_Y = 4.0


def sans(text, size=30, color=TEXT, **kwargs):
    return Text(text, font_size=size, color=color, **kwargs)


def tex(code, color=TEXT, scale=1.0):
    return MathTex(code, color=color).scale(scale)


def tag(text, color=NOTE, size=24):
    label = sans(text, size, color)
    box = SurroundingRectangle(label, buff=0.14, corner_radius=0.08, color=color, stroke_width=2)
    return VGroup(box, label)


def section_label(text):
    return sans(text, 26, MUTED).to_corner(UL, buff=0.4)


def card(content, color=EDGE, buff=0.2):
    box = SurroundingRectangle(
        content, buff=buff, corner_radius=0.12, color=color, fill_color=PANEL, fill_opacity=0.92
    )
    return VGroup(box, content)


def at(x, y):
    return np.array([x, y, 0.0])
