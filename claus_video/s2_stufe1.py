"""Abschnitt 2: Erste Stufe, Verbrennung im Reaktionsofen."""

from manim import *

from claus_video.chem import (
    STAGE1,
    Equation,
    Molecule,
    Stream,
    assign_atoms,
    equation_of,
    flame,
    make_flicker,
    pipe,
    term,
)
from claus_video.common import clear_all, legend
from claus_video.theme import *
from claus_video.timeline import Timeline
from claus_video.timing import beat, section_end

NAME = "stufe1"
K = 0.7
ROW_A_X = [-4.5 + 1.2 * i for i in range(6)]
ROW_A_Y = 1.1
ROW_B_Y = -1.0


def furnace(tl, label):
    body = RoundedRectangle(
        corner_radius=0.25, width=3.2, height=2.6, color=C_HOT, fill_color="#2b2233", fill_opacity=1
    ).move_to(at(-0.6, 0.0))
    body.set_stroke(width=4)
    fire = flame(1.5, 1.3).move_to(at(-0.6, -0.35))
    make_flicker(fire)
    name = sans("Reaktionsofen", 28).move_to(at(-0.6, 2.0))
    heat = sans("über 850 °C", 24, C_HOT).move_to(at(-0.6, 1.62))
    feed = [at(-6.4, 0.5), at(-2.2, 0.5)]
    air = [at(-1.4, -3.1), at(-1.4, -1.3)]
    out = [at(1.0, 0.0), at(6.4, 0.0)]
    streams = [
        Stream(feed, [C_H2S], speed=1.0),
        Stream(air, [C_AIR], speed=1.0),
        Stream(out, [C_H2S, C_H2S, C_SO2, C_H2O], speed=1.0),
    ]
    pipes = [pipe(feed, 10), pipe(air, 10), pipe(out, 10)]
    texts = [
        sans("Schwefelwasserstoff", 24, C_H2S).move_to(at(-4.3, 1.05)),
        sans("Luft (Sauerstoff)", 24, C_AIR).move_to(at(-1.4, -3.45)),
        sans("Gasgemisch", 24).move_to(at(3.7, 0.5)),
    ]
    key = legend(
        [(C_H2S, "Schwefelwasserstoff"), (C_SO2, "Schwefeldioxid"), (C_H2O, "Wasserdampf")], 22
    )
    key.move_to(at(4.7, -2.2))
    third = sans("Ein Drittel des Schwefelwasserstoffs\nverbrennt, der Rest bleibt.", 24, NOTE)
    third.move_to(at(3.7, -0.9))
    tl.play(FadeIn(body), FadeIn(fire), FadeIn(name), FadeIn(heat), run_time=1.5)
    tl.play(*[FadeIn(p) for p in pipes], *[FadeIn(s) for s in streams], run_time=1.5)
    tl.play(*[FadeIn(t) for t in texts], FadeIn(key), run_time=1.0)
    tl.at(beat("stufe1.ofen") + 4.0, "Ofen Text")
    tl.play(FadeIn(third), run_time=0.8)


def board(tl):
    eq = equation_of(STAGE1, 1.0).move_to(at(0, 2.85))
    note = sans("Mit 2 multipliziert, damit keine halben Moleküle nötig sind.", 22, MUTED)
    note.move_to(at(0, 2.2))
    row_a = []
    for i, x in enumerate(ROW_A_X):
        mol = Molecule("H2S", K).move_to(at(x, ROW_A_Y))
        row_a.append(mol)
    count = tex(r"6\,\mathrm{H_2S}", C_H2S, 0.9).move_to(at(4.6, ROW_A_Y))
    third = sans("2 von 6 = ein Drittel", 22, NOTE).move_to(at(4.6, 0.5))
    box = SurroundingRectangle(VGroup(row_a[0], row_a[1]), color=NOTE, buff=0.14, corner_radius=0.1)

    tl.play(Write(eq), run_time=1.8)
    tl.play(
        FadeIn(note),
        LaggedStart(*[FadeIn(m, shift=DOWN * 0.2) for m in row_a], lag_ratio=0.15),
        run_time=2.0,
    )
    tl.play(FadeIn(count), Create(box), FadeIn(third), run_time=1.2)

    reactants = [Molecule("H2S", K).move_to(at(-5.9 + 1.1 * i, ROW_B_Y)) for i in range(2)]
    oxygens = [Molecule("O2", K).move_to(at(-3.5 + 1.0 * i, ROW_B_Y)) for i in range(3)]
    plus_left = tex("+", TEXT, 0.9).move_to(at(-4.15, ROW_B_Y))
    arrow = Arrow(at(-0.5, ROW_B_Y), at(0.5, ROW_B_Y), buff=0, color=TEXT, stroke_width=4)
    products = [Molecule("SO2", K).move_to(at(1.6 + 1.5 * i, ROW_B_Y)) for i in range(2)]
    waters = [Molecule("H2O", K).move_to(at(4.8 + 1.1 * i, ROW_B_Y)) for i in range(2)]
    plus_right = tex("+", TEXT, 0.9).move_to(at(3.95, ROW_B_Y))

    tl.play(
        FadeTransform(row_a[0], reactants[0]),
        FadeTransform(row_a[1], reactants[1]),
        FadeOut(box),
        *[FadeIn(o, shift=UP * 0.3) for o in oxygens],
        FadeIn(plus_left),
        run_time=2.0,
    )
    pairs = assign_atoms(reactants + oxygens, products + waters)
    old_bonds = [m.bonds for m in reactants + oxygens]
    tl.play(
        FadeIn(arrow),
        *[FadeOut(b) for b in old_bonds],
        *[src.animate.move_to(dst.get_center()) for src, dst in pairs],
        run_time=3.0,
    )
    tl.remove(*(reactants + oxygens))
    for molecule in products + waters:
        molecule.bonds.set_opacity(0)
    tl.add(*(products + waters))
    tl.play(
        *[m.bonds.animate.set_opacity(1) for m in products + waters],
        FadeIn(plus_right),
        run_time=0.5,
    )

    atoms = {"S": ("2", "2"), "H": ("4", "4"), "O": ("6", "6")}
    counters = (
        VGroup(
            *[
                tex(rf"\mathrm{{{symbol}}}:\ {a}=\!{b}", ATOM_COLOR[symbol], 0.9)
                for symbol, (a, b) in atoms.items()
            ]
        )
        .arrange(RIGHT, buff=1.6)
        .move_to(at(0, -2.55))
    )
    kept = sans("Jedes Atom bleibt erhalten.", 26).move_to(at(0, -3.3))
    tl.play(FadeIn(counters, shift=UP * 0.2), FadeIn(kept), run_time=1.2)
    return {
        "eq": eq,
        "note": note,
        "count": count,
        "third": third,
        "row_a": row_a[2:],
        "products": products,
        "waters": waters,
        "arrow": arrow,
        "plus_right": plus_right,
        "counters": counters,
        "kept": kept,
    }


def ratio(tl, state):
    sulfur_dioxide = state["products"]
    hydrogen_sulfide = state["row_a"]
    leaving = [
        state["eq"],
        state["note"],
        state["count"],
        state["third"],
        state["arrow"],
        state["plus_right"],
        state["counters"],
        state["kept"],
        *state["waters"],
    ]
    slots = [(-3.6, 0), (-2.5, 1), (-1.3, "so2", 0), (1.2, 2), (2.3, 3), (3.5, "so2", 1)]
    moves = []
    for slot in slots:
        x = slot[0]
        mob = sulfur_dioxide[slot[2]] if slot[1] == "so2" else hydrogen_sulfide[slot[1]]
        moves.append(mob.animate.move_to(at(x, 0.7)))
    tl.play(*[FadeOut(m) for m in leaving], *moves, run_time=2.0)
    groups = []
    for first in (0, 3):
        members = VGroup(
            *[
                (sulfur_dioxide[first // 3] if i == 2 else hydrogen_sulfide[first // 3 * 2 + i])
                for i in range(3)
            ]
        )
        groups.append(SurroundingRectangle(members, color=NOTE, buff=0.2, corner_radius=0.15))
    captions = [
        Equation([("H2S", 2), ("+", 1), ("SO2", 1)], 0.85).next_to(g, DOWN, buff=0.25)
        for g in groups
    ]
    tl.play(*[Create(g) for g in groups], *[FadeIn(c) for c in captions], run_time=1.5)
    claim = tex(r"\mathrm{H_2S}:\mathrm{SO_2}=2:1", TEXT, 1.3).move_to(at(0, -1.7))
    need = sans("Genau dieses Verhältnis braucht die nächste Stufe.", 28).move_to(at(0, -2.6))
    control = tag("Die Luftmenge im Ofen stellt das Verhältnis ein.", NOTE, 24).move_to(
        at(0, -3.35)
    )
    tl.play(FadeIn(claim, shift=UP * 0.2), run_time=1.0)
    tl.play(FadeIn(need), run_time=0.8)
    tl.play(FadeIn(control), run_time=0.8)


def play(scene):
    tl = Timeline(scene, scene.time)
    clear_all(tl, run_time=0.6)
    label = section_label("2 · Stufe 1: Verbrennung")
    tl.play(FadeIn(label), run_time=0.4)
    furnace(tl, label)
    tl.at(beat("stufe1.bilanz1"), "stufe1.bilanz1")
    clear_all(tl, keep=(label,), run_time=0.8)
    state = board(tl)
    tl.at(beat("stufe1.verhaeltnis"), "stufe1.verhaeltnis")
    ratio(tl, state)
    tl.at(section_end(NAME), "Ende stufe1")
