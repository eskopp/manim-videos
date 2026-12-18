"""Abschnitt 6: Zusammenfassung. Die Gleichungen werden addiert, das Schwefeldioxid kürzt sich heraus."""

from fractions import Fraction as F

from manim import *

from claus_video.chem import STAGE1, STAGE2, TOTAL, Equation, equation_of, term
from claus_video.common import clear_all
from claus_video.theme import *
from claus_video.timeline import Timeline
from claus_video.timing import beat, section_end

NAME = "fazit"

SUM_ITEMS = [
    ("H2S", 3),
    ("+", 1),
    ("O2", F(3, 2)),
    ("+", 1),
    ("SO2", 1),
    ("->", 1),
    ("SO2", 1),
    ("+", 1),
    ("S8", F(3, 8)),
    ("+", 1),
    ("H2O", 3),
]
KEEP = [0, 1, 2, 5, 8, 9, 10]
CANCEL = [3, 4, 6, 7]


def bullets():
    rows = [
        [("t", "Oxidation:"), ("m", "H2S"), ("t", "verbrennt teilweise zu"), ("m", "SO2")],
        [
            ("t", "Komproportionierung:"),
            ("m", "H2S"),
            ("t", "und"),
            ("m", "SO2"),
            ("t", "ergeben Schwefel"),
        ],
        [("t", "Gleichgewicht: Schwefel entfernen, die Reaktion läuft weiter")],
    ]
    items = []
    for row in rows:
        parts = [Dot(radius=0.1, color=C_S)]
        for kind, value in row:
            parts.append(sans(value, 32) if kind == "t" else term(value, 1, 1.0))
        items.append(VGroup(*parts).arrange(RIGHT, buff=0.22))
    block = VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
    if block.width > 12.0:
        block.scale_to_fit_width(12.0)
    return block


def play(scene):
    tl = Timeline(scene, scene.time)
    clear_all(tl, run_time=0.6)
    label = section_label("7 · Zusammenfassung")
    tl.play(FadeIn(label), run_time=0.4)

    first = equation_of(STAGE1, 0.95).move_to(at(0, 2.6))
    second = equation_of(STAGE2, 0.95).move_to(at(0, 1.45))
    stage_a = sans("Stufe 1", 24, MUTED).next_to(first, LEFT, buff=0.5).align_to(at(-6.4, 0), LEFT)
    stage_b = sans("Stufe 2", 24, MUTED).align_to(stage_a, LEFT).set_y(second.get_y())
    tl.play(Write(first), FadeIn(stage_a), run_time=2.0)
    tl.play(Write(second), FadeIn(stage_b), run_time=2.0)

    tl.at(beat("fazit.summe") - 3.5, "Summe vorbereiten")
    added = Equation(SUM_ITEMS, 0.95).move_to(at(0, 0.0))
    plus_sign = tex("+", TEXT, 1.0).move_to(at(0, 2.02))
    tl.play(FadeIn(plus_sign), FadeIn(added), run_time=2.0)
    tl.at(beat("fazit.summe"), "fazit.summe")
    cancelled = VGroup(*[added.items[i] for i in CANCEL])
    boxes = VGroup(
        *[
            SurroundingRectangle(added.items[i], color=C_SO2, buff=0.1, corner_radius=0.08)
            for i in (4, 6)
        ]
    )
    tl.play(Create(boxes), run_time=1.0)
    tl.play(FadeOut(cancelled), FadeOut(boxes), run_time=1.2)
    final = equation_of(TOTAL, 1.25).move_to(at(0, -1.5))
    keep = VGroup(*[added.items[i] for i in KEEP])
    tl.remove(added)
    tl.add(keep)
    tl.play(ReplacementTransform(keep, final), FadeOut(plus_sign), run_time=2.0)
    frame = SurroundingRectangle(final, color=C_S, buff=0.25, corner_radius=0.12)
    tl.play(Create(frame), run_time=0.8)

    tl.at(beat("fazit.schluss"), "fazit.schluss")
    top_final = VGroup(final, frame)
    tl.play(
        FadeOut(first),
        FadeOut(second),
        FadeOut(stage_a),
        FadeOut(stage_b),
        top_final.animate.move_to(at(0, 2.5)),
        run_time=1.2,
    )
    points = bullets().move_to(at(0, -0.6))
    for row in points:
        tl.play(FadeIn(row, shift=RIGHT * 0.3), run_time=1.0)
        tl.wait(1.6)
    tl.at(section_end(NAME), "Ende fazit")
