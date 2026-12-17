"""Abschnitt 5: Das Gleichgewicht. Warum die zweite Reaktion nicht vollständig abläuft und wie man sie verschiebt."""

from fractions import Fraction as F

from manim import *

from claus_video.chem import Equation
from claus_video.common import clear_all
from claus_video.theme import *
from claus_video.timeline import Timeline
from claus_video.timing import beat, section_end

NAME = "gleichgewicht"
BAR_BASE = -2.3
BAR_SCALE = 1.0


def equilibrium_equation(scale=1.0):
    return Equation(
        [("H2S", 2), ("+", 1), ("SO2", 1), ("<->", 1), ("S8", F(3, 8)), ("+", 1), ("H2O", 2)], scale
    )


def bar(x, height, color):
    rect = Rectangle(width=1.4, height=height, stroke_width=0, fill_color=color, fill_opacity=0.9)
    return rect.move_to(at(x, BAR_BASE + height / 2))


def reversible(tl):
    eq = equilibrium_equation(1.1).move_to(at(0, 2.6))
    forward = Arrow(at(-2.9, 1.5), at(-0.5, 1.5), buff=0, color=C_S, stroke_width=5)
    back = Arrow(at(0.5, 1.5), at(2.9, 1.5), buff=0, color=C_H2S, stroke_width=5).flip(RIGHT)
    forward_label = sans("Hinreaktion", 24, C_S).next_to(forward, DOWN, buff=0.15)
    back_label = sans("Rückreaktion", 24, C_H2S).next_to(back, DOWN, buff=0.15)
    same = sans("im Gleichgewicht gleich schnell", 26).move_to(at(0, 0.5))
    reactants = bar(-1.6, 1.4, C_H2S)
    products = bar(1.6, 2.0, C_S)
    r_label = sans("Ausgangsstoffe", 22, C_H2S).next_to(reactants, DOWN, buff=0.15)
    p_label = sans("Produkte", 22, C_S).next_to(products, DOWN, buff=0.15)
    note = tag("schematisch, nicht maßstäblich", NOTE, 20).move_to(at(0, -3.45))
    tl.play(FadeIn(eq), run_time=1.2)
    tl.play(Create(forward), Create(back), FadeIn(forward_label), FadeIn(back_label), run_time=1.6)
    tl.play(FadeIn(same), run_time=0.8)
    tl.play(
        FadeIn(reactants),
        FadeIn(products),
        FadeIn(r_label),
        FadeIn(p_label),
        FadeIn(note),
        run_time=1.6,
    )
    return (
        VGroup(eq, forward, back, forward_label, back_label, same),
        reactants,
        products,
        r_label,
        p_label,
        note,
    )


def shift(tl, reactants, products):
    remove_card = card(
        VGroup(
            sans("Schwefel entfernen", 26, C_S), sans("neuer Schwefel bildet sich", 22, MUTED)
        ).arrange(DOWN, buff=0.1),
        C_S,
    ).move_to(at(-4.6, 1.8))
    cool_card = card(
        VGroup(
            sans("Temperatur senken", 26, C_COOL), sans("die Reaktion gibt Wärme ab", 22, MUTED)
        ).arrange(DOWN, buff=0.1),
        C_COOL,
    ).move_to(at(4.6, 1.8))
    droplet = Dot(radius=0.14, color=C_SULFUR).move_to(products.get_top() + at(0, 0.2))
    tl.play(FadeIn(remove_card), run_time=1.0)
    tl.play(droplet.animate.shift(UP * 1.4).set_opacity(0.0), run_time=1.2)
    tl.play(
        Transform(products, bar(1.6, 1.6, C_S)),
        run_time=0.8,
    )
    tl.play(
        Transform(reactants, bar(-1.6, 1.0, C_H2S)),
        Transform(products, bar(1.6, 2.8, C_S)),
        run_time=1.6,
    )
    tl.wait(1.0)
    tl.play(FadeIn(cool_card), run_time=1.0)
    thermometer = Rectangle(
        width=0.35, height=1.6, stroke_width=0, fill_color=C_HOT, fill_opacity=1
    )
    thermometer.move_to(at(6.0, -0.8))
    tl.play(FadeIn(thermometer), run_time=0.6)
    tl.play(
        thermometer.animate.stretch_to_fit_height(0.7).move_to(at(6.0, -1.25)).set_fill(C_COOL),
        Transform(reactants, bar(-1.6, 0.7, C_H2S)),
        Transform(products, bar(1.6, 3.1, C_S)),
        run_time=2.0,
    )
    return VGroup(remove_card, cool_card, thermometer)


def separate(tl):
    steps = [
        ("Reaktion", C_H2S, -4.4),
        ("Abkühlen:\nSchwefel kondensiert", C_S, 0.0),
        ("Rest reagiert\nweiter", C_H2S, 4.4),
    ]
    cards = []
    for text, color, x in steps:
        cards.append(card(sans(text, 26), color, 0.3).move_to(at(x, 1.2)))
    arrows = [
        Arrow(cards[0].get_right(), cards[1].get_left(), buff=0.15, color=TEXT, stroke_width=4),
        Arrow(cards[1].get_right(), cards[2].get_left(), buff=0.15, color=TEXT, stroke_width=4),
    ]
    loop = CurvedArrow(
        cards[2].get_bottom() + DOWN * 0.1,
        cards[0].get_bottom() + DOWN * 0.1,
        angle=-PI / 3,
        color=MUTED,
    )
    loop_label = sans("mehrmals wiederholen", 24, MUTED).move_to(at(0, -1.45))
    tank_frame = Rectangle(width=2.4, height=1.4, color=EDGE, stroke_width=3).move_to(at(0, -2.9))
    tank_label = sans("flüssiger Schwefel", 22, C_SULFUR).next_to(tank_frame, RIGHT, buff=0.3)
    level = Rectangle(width=2.4, height=0.01, stroke_width=0, fill_color=C_SULFUR, fill_opacity=0.9)
    level.move_to(tank_frame.get_bottom() + UP * 0.005)
    tl.play(*[FadeIn(c) for c in cards], *[Create(a) for a in arrows], run_time=2.0)
    tl.play(Create(loop), FadeIn(loop_label), FadeIn(tank_frame), FadeIn(tank_label), run_time=1.5)
    tl.add(level)
    for height in (0.4, 0.8, 1.2):
        target = Rectangle(
            width=2.4, height=height, stroke_width=0, fill_color=C_SULFUR, fill_opacity=0.9
        )
        target.move_to(tank_frame.get_bottom() + UP * height / 2)
        tl.play(Transform(level, target), run_time=1.4)
        tl.wait(0.8)
    more = sans("mehr und mehr Schwefel,\nweniger Rest", 22).move_to(at(-4.3, -2.9))
    tl.play(FadeIn(more), run_time=0.8)


def play(scene):
    tl = Timeline(scene, scene.time)
    clear_all(tl, run_time=0.6)
    label = section_label("5 · Das Gleichgewicht")
    tl.play(FadeIn(label), run_time=0.4)
    top, reactants, products, r_label, p_label, note = reversible(tl)
    tl.at(beat("gleichgewicht.verschieben"), "gleichgewicht.verschieben")
    tl.play(FadeOut(top), run_time=0.6)
    shift(tl, reactants, products)
    tl.at(beat("gleichgewicht.abtrennen"), "gleichgewicht.abtrennen")
    clear_all(tl, keep=(label,), run_time=0.8)
    separate(tl)
    tl.at(section_end(NAME), "Ende gleichgewicht")
