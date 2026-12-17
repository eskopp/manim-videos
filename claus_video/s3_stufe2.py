"""Abschnitt 3: Zweite Stufe, katalytischer Reaktor."""

from manim import *

from claus_video.chem import (
    STAGE2,
    Molecule,
    s8_positions,
    assign_atoms,
    atom,
    equation_of,
    term,
)
from claus_video.common import clear_all
from claus_video.theme import *
from claus_video.timeline import Timeline
from claus_video.timing import beat, section_end

NAME = "stufe2"


def balance(tl, label):
    eq = equation_of(STAGE2, 1.0).move_to(at(0, 2.85))
    y = -0.2
    reactants = [Molecule("H2S", 0.8).move_to(at(-5.5 + 1.2 * i, y)) for i in range(2)]
    dioxide = Molecule("SO2", 0.8).move_to(at(-2.9, y))
    arrow = Arrow(at(-1.5, y), at(-0.6, y), buff=0, color=TEXT, stroke_width=4)
    centers = [c + at(1.6, y) for c in s8_positions(1.5)]
    ghosts = VGroup(*[Circle(radius=0.24, color=MUTED, stroke_width=2).move_to(c) for c in centers])
    ghost_links = VGroup(
        *[
            DashedLine(centers[i], centers[(i + 1) % 8], color=MUTED, stroke_width=2)
            for i in range(2, 8)
        ]
    )
    plus = tex("+", TEXT, 0.9).move_to(at(3.95, y))
    waters = [Molecule("H2O", 0.8).move_to(at(4.85 + 1.1 * i, y)) for i in range(2)]
    ring_name = sans("Ring aus acht Schwefelatomen (gewellte Krone)", 24, MUTED).move_to(
        at(2.2, 1.5)
    )
    three = VGroup(sans("3 von 8 Atomen", 26, C_S), tex(r"=\tfrac{3}{8}\,\mathrm{S_8}", C_S, 0.9))
    three.arrange(RIGHT, buff=0.25).move_to(at(1.7, -1.9))

    tl.play(Write(eq), run_time=1.6)
    tl.play(
        *[FadeIn(m, shift=UP * 0.2) for m in reactants + [dioxide]],
        FadeIn(arrow),
        run_time=1.5,
    )
    tl.play(FadeIn(ghosts), FadeIn(ghost_links), FadeIn(ring_name), run_time=1.5)
    targets = [Molecule("H2O", 0.8).move_to(m.get_center()) for m in waters]
    slots = [atom("S", 0.8).move_to(c) for c in centers[:3]]
    sources = [r.atoms[0] for r in reactants] + [dioxide.atoms[0]]
    pairs = list(zip(sources, slots))
    others = {"H": [a for r in reactants for a in r.atoms[1:]], "O": list(dioxide.atoms[1:])}
    for water in targets:
        for target in water.atoms:
            pairs.append((others[target.symbol].pop(0), target))
    old_bonds = [m.bonds for m in reactants + [dioxide]]
    tl.play(
        *[FadeOut(b) for b in old_bonds],
        *[src.animate.move_to(dst.get_center()) for src, dst in pairs],
        run_time=3.0,
    )
    tl.remove(*(reactants + [dioxide]))
    for water in targets:
        water.bonds.set_opacity(0)
    real_links = VGroup(
        *[Line(centers[i], centers[i + 1], color=TEXT, stroke_width=4) for i in range(2)]
    )
    real_links.set_opacity(0)
    tl.add(real_links, *slots, *targets)
    tl.play(
        *[w.bonds.animate.set_opacity(1) for w in targets],
        real_links.animate.set_opacity(1),
        FadeIn(plus),
        run_time=0.6,
    )
    tl.play(FadeIn(three), run_time=1.0)


def energy(tl):
    axes = Axes(
        x_range=[0, 1, 1],
        y_range=[0, 1, 1],
        x_length=8.4,
        y_length=4.0,
        axis_config={"include_ticks": False, "include_numbers": False, "color": MUTED},
        tips=False,
    ).move_to(at(0.4, -0.3))

    def base(x):
        s = x * x * (3 - 2 * x)
        return 0.38 + (0.2 - 0.38) * s

    def curve(height):
        return lambda x: base(x) + height * np.exp(-(((x - 0.5) / 0.12) ** 2))

    without = axes.plot(curve(0.52), x_range=[0, 1], color=WARN, stroke_width=5)
    with_cat = axes.plot(curve(0.2), x_range=[0, 1], color=GOOD, stroke_width=5)
    y_label = sans("Energie", 24, MUTED).rotate(PI / 2).next_to(axes, LEFT, buff=0.25)
    x_label = sans("Reaktionsverlauf", 24, MUTED).next_to(axes, DOWN, buff=0.2)
    start = tex(r"2\,\mathrm{H_2S}+\mathrm{SO_2}", TEXT, 0.8).move_to(axes.c2p(0.12, 0.55))
    end = tex(r"\tfrac{3}{8}\,\mathrm{S_8}+2\,\mathrm{H_2O}", TEXT, 0.8).move_to(
        axes.c2p(0.86, 0.42)
    )
    no_label = sans("ohne Katalysator: hohe Hürde", 24, WARN).move_to(axes.c2p(0.5, 0.95))
    yes_label = sans("mit Katalysator: niedrigere Hürde", 24, GOOD).move_to(axes.c2p(0.5, 0.66))
    tl.play(Create(axes), FadeIn(y_label), FadeIn(x_label), run_time=1.5)
    tl.play(FadeIn(start), FadeIn(end), run_time=0.8)
    tl.play(Create(without), FadeIn(no_label), run_time=2.0)
    tl.play(Create(with_cat), FadeIn(yes_label), run_time=2.0)
    same = sans("Gleicher Start, gleiches Ziel: Der Katalysator ändert nur den Weg.", 26)
    same.move_to(at(0.4, -3.45))
    cool = tag("Schritt 2: ca. 200 bis 330 °C, Katalysator Aluminiumoxid", NOTE, 22)
    cool.move_to(at(1.8, 3.3))
    tl.play(FadeIn(cool), run_time=0.8)
    tl.play(FadeIn(same), run_time=1.0)


def black_box(tl):
    left = tex(r"2\,\mathrm{H_2S}+\mathrm{SO_2}", TEXT, 1.0).move_to(at(-4.5, 0.6))
    right = tex(r"\tfrac{3}{8}\,\mathrm{S_8}+2\,\mathrm{H_2O}", TEXT, 1.0).move_to(at(4.5, 0.6))
    box = RoundedRectangle(corner_radius=0.2, width=2.4, height=1.8, color=MUTED).move_to(
        at(0, 0.6)
    )
    question = sans("?", 72, MUTED).move_to(box)
    a1 = Arrow(at(-2.4, 0.6), at(-1.3, 0.6), buff=0, color=TEXT, stroke_width=4)
    a2 = Arrow(at(1.3, 0.6), at(2.4, 0.6), buff=0, color=TEXT, stroke_width=4)
    note = tag("Stöchiometrische Bilanz, kein Reaktionsmechanismus", NOTE, 28).move_to(at(0, -1.4))
    why = sans("Wie die Moleküle am Katalysator reagieren, zeigt die Gleichung nicht.", 28)
    why.move_to(at(0, -2.4))
    tl.play(
        FadeIn(left),
        FadeIn(right),
        Create(box),
        FadeIn(question),
        FadeIn(a1),
        FadeIn(a2),
        run_time=1.8,
    )
    tl.play(FadeIn(note), run_time=1.0)
    tl.play(FadeIn(why), run_time=1.0)


def play(scene):
    tl = Timeline(scene, scene.time)
    clear_all(tl, run_time=0.6)
    label = section_label("3 · Schritt 2")
    tl.play(FadeIn(label), run_time=0.4)
    balance(tl, label)
    tl.at(beat("stufe2.katalysator"), "stufe2.katalysator")
    clear_all(tl, keep=(label,), run_time=0.8)
    energy(tl)
    tl.at(beat("stufe2.mechanismus"), "stufe2.mechanismus")
    clear_all(tl, keep=(label,), run_time=0.8)
    black_box(tl)
    tl.at(section_end(NAME), "Ende stufe2")
