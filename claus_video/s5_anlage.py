"""Abschnitt 5: Die industrielle Anlage als vereinfachtes Fließschema."""

from fractions import Fraction as F

from manim import *

from claus_video.chem import Equation, Stream, equipment, pipe
from claus_video.common import clear_all
from claus_video.theme import *
from claus_video.timeline import Timeline
from claus_video.timing import beat, section_end

NAME = "anlage"
Y1, Y2 = 1.4, -1.4
X1 = [-4.6, -1.5, 1.6, 4.7]
W, H = 2.2, 1.3
MIX = [C_H2S, C_H2S, C_SO2, C_H2O]
MIX_S = [C_H2S, C_H2S, C_SO2, C_H2O, C_SULFUR]


def node(x, y, name, color):
    return equipment(W, H, name, color, 20).move_to(at(x, y))


def build():
    boxes = {
        "ofen": node(X1[0], Y1, "Reaktionsofen", C_HOT),
        "kessel": node(X1[1], Y1, "Abhitzekessel", C_H2O),
        "k1": node(X1[2], Y1, "Kondensator 1", C_SULFUR),
        "r1": node(X1[3], Y1, "Aufheizen +\nReaktor 1", C_COOL),
        "k2": node(X1[3], Y2, "Kondensator 2", C_SULFUR),
        "r2": node(X1[2], Y2, "Aufheizen +\nReaktor 2", C_COOL),
        "k3": node(X1[1], Y2, "Kondensator 3", C_SULFUR),
        "rest": node(X1[0], Y2, "Restgas-\nbehandlung", C_GAS),
    }
    half = W / 2
    paths = {
        "feed": ([at(-6.9, Y1), at(X1[0] - half, Y1)], [C_H2S]),
        "air": ([at(X1[0], 3.0), at(X1[0], Y1 + H / 2)], [C_AIR]),
        "s1": ([at(X1[0] + half, Y1), at(X1[1] - half, Y1)], MIX_S),
        "s2": ([at(X1[1] + half, Y1), at(X1[2] - half, Y1)], MIX_S),
        "s3": ([at(X1[2] + half, Y1), at(X1[3] - half, Y1)], MIX),
        "s4": ([at(X1[3], Y1 - H / 2), at(X1[3], Y2 + H / 2)], [C_SULFUR, C_H2O, C_H2O, C_H2S]),
        "s5": ([at(X1[3] - half, Y2), at(X1[2] + half, Y2)], [C_H2O, C_H2O, C_H2S, C_SO2]),
        "s6": ([at(X1[2] - half, Y2), at(X1[1] + half, Y2)], [C_SULFUR, C_H2O, C_H2O]),
        "s7": ([at(X1[1] - half, Y2), at(X1[0] + half, Y2)], [C_H2O, C_H2O, C_H2S]),
        "out": ([at(X1[0] - half, Y2), at(-6.9, Y2)], [C_GAS]),
        "steam": ([at(X1[1], Y1 + H / 2), at(X1[1], 2.9)], [C_H2O]),
        "sulfur1": ([at(X1[2], Y1 + H / 2), at(X1[2], 2.9)], [C_SULFUR]),
        "sulfur2": ([at(X1[3], Y2 - H / 2), at(X1[3], -2.9)], [C_SULFUR]),
        "sulfur3": ([at(X1[1], Y2 - H / 2), at(X1[1], -2.9)], [C_SULFUR]),
    }
    pipes = {k: pipe(points, 9) for k, (points, _) in paths.items()}
    streams = {k: Stream(points, colors, speed=0.9) for k, (points, colors) in paths.items()}
    return boxes, pipes, streams


def labels():
    return {
        "air": sans("Luft", 22, C_AIR).move_to(at(X1[0] + 0.75, 2.6)),
        "steam": sans("Dampf", 22, C_H2O).move_to(at(X1[1], 3.2)),
        "sulfur1": sans("flüssiger Schwefel", 22, C_SULFUR).move_to(at(X1[2], 3.2)),
        "sulfur2": sans("flüssiger Schwefel", 22, C_SULFUR).move_to(at(X1[3], -3.2)),
        "sulfur3": sans("flüssiger Schwefel", 22, C_SULFUR).move_to(at(X1[1], -3.2)),
        "out": sans("Abgas", 22, C_GAS).move_to(at(-6.3, -1.0)),
    }


def key_row():
    entries = [
        (C_H2S, "Schwefelwasserstoff"),
        (C_SO2, "Schwefeldioxid"),
        (C_SULFUR, "Schwefel"),
        (C_H2O, "Wasser(dampf)"),
    ]
    items = [
        VGroup(Dot(radius=0.09, color=color), sans(text, 20)).arrange(RIGHT, buff=0.15)
        for color, text in entries
    ]
    row = VGroup(*items).arrange(RIGHT, buff=0.5)
    row.scale_to_fit_width(min(row.width, 9.0))
    return row.move_to(at(-1.7, 0.0))


def yield_bars(tl):
    rows = [
        ("nach dem Ofen", 65.0, "ca. 60 bis 70 %", 1.5),
        ("nach 2 bis 3 Reaktoren", 94.0, "90 bis 98 %", 0.3),
        ("mit Restgasbehandlung", 99.8, "über 99,8 %", -0.9),
    ]
    items = []
    for name, value, text, y in rows:
        left = sans(name, 22).move_to(at(0, y))
        left.move_to(at(-3.15 - left.width / 2, y))
        bar = Rectangle(width=6.0 * value / 100, height=0.55, stroke_width=0)
        bar.set_fill(color=C_SULFUR, opacity=1).move_to(at(-3.0 + 3.0 * value / 100, y))
        number = sans(text, 24, C_S).next_to(bar, RIGHT, buff=0.2)
        items.append(VGroup(left, bar, number))
    axis_title = sans("Anteil des Schwefelwasserstoffs, der zu Schwefel wird", 26, MUTED).move_to(
        at(0, 2.7)
    )
    note = tag("Richtwerte aus der Literatur", NOTE, 22).move_to(at(0, -2.1))
    tl.play(FadeIn(axis_title), run_time=0.6)
    for item in items:
        tl.play(FadeIn(item, shift=RIGHT * 0.3), run_time=1.2)
        tl.wait(1.8)
    tl.play(FadeIn(note), run_time=0.8)


def equilibrium(tl):
    eq = Equation(
        [("H2S", 2), ("+", 1), ("SO2", 1), ("<->", 1), ("S8", F(3, 8)), ("+", 1), ("H2O", 2)], 1.1
    ).move_to(at(0, 2.0))
    text = sans("Entfernt man den Schwefel, kann die Reaktion weiterlaufen.", 28).move_to(
        at(0, 0.7)
    )
    drop = Dot(radius=0.12, color=C_SULFUR).move_to(eq.items[4].get_center())
    leaves = sans("Schwefel kondensiert aus", 24, C_SULFUR).move_to(at(2.0, -0.6))
    stop = sans(
        "Ohne Abscheidung bleibt ein Rest übrig: Das Gleichgewicht ist erreicht.", 26, MUTED
    )
    stop.move_to(at(0, -1.8))
    tl.play(FadeIn(eq), run_time=1.2)
    tl.play(FadeIn(text), run_time=0.8)
    tl.play(FadeIn(drop), run_time=0.3)
    tl.play(drop.animate.shift(DOWN * 1.9 + RIGHT * 0.9), FadeIn(leaves), run_time=1.6)
    tl.play(FadeOut(drop), run_time=0.4)
    tl.play(FadeIn(stop), run_time=0.8)
    return VGroup(eq, text, leaves, stop)


def play(scene):
    tl = Timeline(scene, scene.time)
    clear_all(tl, run_time=0.6)
    label = section_label("5 · Die Anlage")
    simple = tag("Vereinfachtes Fließschema", NOTE, 22).move_to(at(-4.4, -3.45))
    tl.play(FadeIn(label), FadeIn(simple), run_time=0.4)

    boxes, pipes, streams = build()
    texts = labels()
    # Der Ofen mit Zuleitungen zuerst, alles andere zunächst blass
    for name, box in boxes.items():
        if name != "ofen":
            box.set_opacity(0.25)
    tl.play(*[FadeIn(b) for b in boxes.values()], run_time=1.2)
    first = ["feed", "air"]
    tl.play(
        *[FadeIn(pipes[k]) for k in first],
        *[FadeIn(streams[k]) for k in first],
        FadeIn(texts["air"]),
        run_time=1.4,
    )
    tl.at(beat("anlage.kessel"), "anlage.kessel")
    second = ["s1", "s2", "steam", "sulfur1"]
    tl.play(
        boxes["kessel"].animate.set_opacity(1),
        boxes["k1"].animate.set_opacity(1),
        *[FadeIn(pipes[k]) for k in second],
        *[FadeIn(streams[k]) for k in second],
        FadeIn(texts["steam"]),
        FadeIn(texts["sulfur1"]),
        run_time=2.0,
    )
    early = sans("Ein Teil des Schwefels\nentsteht schon im Ofen.", 20, C_SULFUR).move_to(
        at(5.1, 2.85)
    )
    tl.play(FadeIn(early), run_time=0.8)
    tl.at(beat("anlage.stufen"), "anlage.stufen")
    third = ["s3", "s4", "s5", "s6", "s7", "out", "sulfur2", "sulfur3"]
    tl.play(
        *[boxes[k].animate.set_opacity(1) for k in ("r1", "k2", "r2", "k3", "rest")],
        *[FadeIn(pipes[k]) for k in third],
        *[FadeIn(streams[k]) for k in third],
        *[FadeIn(texts[k]) for k in ("sulfur2", "sulfur3", "out")],
        run_time=2.5,
    )
    key = key_row()
    tl.play(FadeIn(key), run_time=0.8)
    tl.at(beat("anlage.gleichgewicht"), "anlage.gleichgewicht")
    clear_all(tl, keep=(label, simple), run_time=0.8)
    panel = equilibrium(tl)
    tl.at(beat("anlage.ausbeute"), "anlage.ausbeute")
    tl.play(FadeOut(panel), run_time=0.8)
    yield_bars(tl)
    tl.at(section_end(NAME), "Ende anlage")
