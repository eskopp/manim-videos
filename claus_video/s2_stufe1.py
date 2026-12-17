"""Abschnitt 2: Erste Stufe, Schwefelwasserstoff verbrennt teilweise zu Schwefeldioxid."""

from manim import *

from claus_video.chem import STAGE1, Equation, Molecule, assign_atoms, atom, equation_of
from claus_video.common import clear_all
from claus_video.theme import *
from claus_video.timeline import Timeline
from claus_video.timing import beat, section_end

NAME = "stufe1"
K = 0.7
ROW_A_X = [-4.5 + 1.2 * i for i in range(6)]
ROW_A_Y = 1.1
ROW_B_Y = -1.0


def board(tl):
    eq = equation_of(STAGE1, 1.0).move_to(at(0, 2.85))
    note = sans("Mit 2 multipliziert, damit keine halben Moleküle nötig sind.", 22, MUTED)
    note.move_to(at(0, 2.2))
    row_a = [Molecule("H2S", K).move_to(at(x, ROW_A_Y)) for x in ROW_A_X]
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
    counters = VGroup(
        *[
            tex(rf"\mathrm{{{symbol}}}:\ {a}=\!{b}", ATOM_COLOR[symbol], 0.9)
            for symbol, (a, b) in atoms.items()
        ]
    ).arrange(RIGHT, buff=1.6)
    counters.move_to(at(0, -2.55))
    kept = sans("Jedes Atom bleibt erhalten.", 26).move_to(at(0, -3.3))
    tl.play(FadeIn(counters, shift=UP * 0.2), FadeIn(kept), run_time=1.2)


def oxidation(tl):
    """Oxidationszahlen der ersten Stufe: Schwefel gibt sechs Elektronen ab, Sauerstoff nimmt sie auf."""
    sulfur_before = atom("S", 1.2).move_to(at(-3.6, 1.5))
    sulfur_after = atom("S", 1.2).move_to(at(3.6, 1.5))
    s_from = tex(r"-\mathrm{II}", TEXT, 1.0).next_to(sulfur_before, UP, buff=0.3)
    s_to = tex(r"+\mathrm{IV}", TEXT, 1.0).next_to(sulfur_after, UP, buff=0.3)
    s_arrow = Arrow(at(-2.3, 1.5), at(2.3, 1.5), buff=0, color=C_S, stroke_width=4)
    s_note = sans("Schwefel gibt 6 Elektronen ab: Oxidation", 24, C_S).move_to(at(0, 0.6))

    oxygens_before = VGroup(*[atom("O", 1.0).move_to(at(-4.5 + 0.9 * i, -1.4)) for i in range(3)])
    oxygens_after = VGroup(*[atom("O", 1.0).move_to(at(2.7 + 0.9 * i, -1.4)) for i in range(3)])
    o_from = tex("0", TEXT, 1.0).next_to(oxygens_before, UP, buff=0.35)
    o_to = tex(r"-\mathrm{II}", TEXT, 1.0).next_to(oxygens_after, UP, buff=0.35)
    o_arrow = Arrow(at(-2.3, -1.4), at(2.3, -1.4), buff=0, color=C_O, stroke_width=4)
    o_note = sans("3 Sauerstoffatome nehmen je 2 Elektronen auf: Reduktion", 24, C_O).move_to(
        at(0, -2.0)
    )

    electrons = [
        Dot(radius=0.09, color=C_ELEC).move_to(sulfur_before.get_center() + at(0.6, 0.35 - 0.2 * k))
        for k in range(6)
    ]
    tl.play(
        FadeIn(sulfur_before), FadeIn(s_from), FadeIn(oxygens_before), FadeIn(o_from), run_time=1.5
    )
    tl.play(FadeIn(s_note), run_time=0.8)
    tl.play(FadeIn(*electrons), run_time=0.6)
    tl.play(Create(s_arrow), Create(o_arrow), run_time=0.8)
    moves = []
    for k, dot in enumerate(electrons):
        target = oxygens_after[k // 2].get_center() + at(0.38 * (-1) ** k, 0.1)
        moves.append(MoveAlongPath(dot, ArcBetweenPoints(dot.get_center(), target, angle=-0.7)))
    tl.play(
        *moves,
        FadeIn(sulfur_after),
        FadeIn(oxygens_after),
        run_time=2.6,
    )
    tl.play(FadeIn(s_to), FadeIn(o_to), FadeIn(o_note), run_time=1.0)
    balance = tex(r"6\,e^-\ \text{abgegeben}\;=\;3\times 2\,e^-\ \text{aufgenommen}", TEXT, 0.9)
    balance.move_to(at(0, -3.1))
    tl.play(FadeIn(balance), run_time=1.0)


def ratio(tl):
    slots = [-3.6, -2.5, -1.3, 1.2, 2.3, 3.5]
    kinds = ["H2S", "H2S", "SO2", "H2S", "H2S", "SO2"]
    row = [Molecule(kind, K).move_to(at(x, 0.9)) for x, kind in zip(slots, kinds)]
    groups = [
        SurroundingRectangle(VGroup(*row[i : i + 3]), color=NOTE, buff=0.22, corner_radius=0.15)
        for i in (0, 3)
    ]
    captions = [
        Equation([("H2S", 2), ("+", 1), ("SO2", 1)], 0.85).next_to(g, DOWN, buff=0.25)
        for g in groups
    ]
    after = sans("Nach der Verbrennung bleiben übrig:", 26, MUTED).move_to(at(0, 2.7))
    claim = tex(r"\mathrm{H_2S}:\mathrm{SO_2}=2:1", TEXT, 1.3).move_to(at(0, -1.7))
    need = sans("Genau dieses Verhältnis braucht der zweite Schritt.", 28).move_to(at(0, -2.6))
    tl.play(
        FadeIn(after),
        LaggedStart(*[FadeIn(m, shift=DOWN * 0.2) for m in row], lag_ratio=0.15),
        run_time=2.0,
    )
    tl.play(*[Create(g) for g in groups], *[FadeIn(c) for c in captions], run_time=1.5)
    tl.play(FadeIn(claim, shift=UP * 0.2), run_time=1.0)
    tl.play(FadeIn(need), run_time=0.8)


def play(scene):
    tl = Timeline(scene, scene.time)
    clear_all(tl, run_time=0.6)
    label = section_label("2 · Schritt 1")
    tl.play(FadeIn(label), run_time=0.4)
    board(tl)
    tl.at(beat("stufe1.redox1"), "stufe1.redox1")
    clear_all(tl, keep=(label,), run_time=0.8)
    oxidation(tl)
    tl.at(beat("stufe1.verhaeltnis"), "stufe1.verhaeltnis")
    clear_all(tl, keep=(label,), run_time=0.8)
    ratio(tl)
    tl.at(section_end(NAME), "Ende stufe1")
