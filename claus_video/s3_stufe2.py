"""Abschnitt 3: Zweite Stufe, katalytischer Reaktor."""

from manim import *

from claus_video.chem import (
    STAGE2,
    Molecule,
    s8_positions,
    Stream,
    assign_atoms,
    atom,
    equation_of,
    pipe,
    term,
)
from claus_video.common import clear_all
from claus_video.theme import *
from claus_video.timeline import Timeline
from claus_video.timing import beat, section_end

NAME = "stufe2"


def reactor(tl):
    vessel = RoundedRectangle(
        corner_radius=0.25, width=2.6, height=4.2, color=C_COOL, fill_color=PANEL, fill_opacity=1
    ).move_to(at(-2.6, 0.0))
    vessel.set_stroke(width=4)
    grains = VGroup(
        *[
            Dot(radius=0.09, color="#9aa3b2").move_to(at(-3.4 + 0.4 * i, -1.55 + 0.4 * j))
            for i in range(5)
            for j in range(4)
        ]
    )
    bed = SurroundingRectangle(grains, buff=0.12, color=MUTED, stroke_width=2, corner_radius=0.05)
    inlet = [at(-6.2, 1.5), at(-3.9, 1.5)]
    outlet = [at(-1.3, -1.3), at(2.2, -1.3)]
    flow_in = Stream(inlet, [C_H2S, C_H2S, C_SO2], speed=1.0)
    flow_out = Stream(outlet, [C_SULFUR, C_H2O, C_H2O], speed=1.0)
    name = sans("Reaktor", 28).move_to(at(-2.6, -2.55))
    in_label = sans("Schwefelwasserstoff\nund Schwefeldioxid", 22).move_to(at(-5.0, 2.15))
    out_label = sans("Schwefeldampf und Wasserdampf", 22).move_to(at(0.9, -0.85))
    catalyst = VGroup(
        sans("Katalysator:", 24, MUTED),
        sans("Aluminiumoxid", 24),
        tex(r"\mathrm{Al_2O_3}", TEXT, 0.8),
    )
    catalyst.arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to(at(-5.2, -0.5))
    pointer = Arrow(at(-4.2, -0.9), at(-3.6, -1.1), buff=0, color=MUTED, stroke_width=3)
    # Thermometer: Höhen im Verhältnis 850 zu 350
    hot = Rectangle(width=0.7, height=3.0, stroke_width=0, fill_color=C_HOT, fill_opacity=1)
    cool = Rectangle(
        width=0.7, height=3.0 * 330 / 850, stroke_width=0, fill_color=C_COOL, fill_opacity=1
    )
    hot.move_to(at(3.5, -0.4))
    cool.move_to(at(5.6, -0.4)).align_to(hot, DOWN)
    hot_label = VGroup(sans("Ofen", 24), sans("über 850 °C", 22, C_HOT)).arrange(DOWN, buff=0.06)
    cool_label = VGroup(sans("Reaktor", 24), sans("ca. 200 bis\n330 °C", 22, C_COOL)).arrange(
        DOWN, buff=0.06
    )
    hot_label.next_to(hot, DOWN, buff=0.2)
    cool_label.next_to(cool, DOWN, buff=0.2).align_to(hot_label, UP)
    cooler = sans("deutlich kühler", 26, C_COOL).move_to(at(4.6, 2.0))

    tl.play(FadeIn(vessel), FadeIn(grains), Create(bed), FadeIn(name), run_time=1.6)
    tl.play(FadeIn(pipe(inlet, 10)), FadeIn(flow_in), FadeIn(in_label), run_time=1.2)
    tl.play(FadeIn(pipe(outlet, 10)), FadeIn(flow_out), FadeIn(out_label), run_time=1.2)
    tl.play(FadeIn(catalyst), Create(pointer), run_time=1.2)
    tl.play(FadeIn(hot), FadeIn(cool), FadeIn(hot_label), FadeIn(cool_label), run_time=1.5)
    tl.play(FadeIn(cooler), run_time=0.8)


def balance(tl, label):
    eq = equation_of(STAGE2, 1.0).move_to(at(0, 2.85))
    y = -0.2
    reactants = [Molecule("H2S", 0.8).move_to(at(-5.5 + 1.2 * i, y)) for i in range(2)]
    dioxide = Molecule("SO2", 0.8).move_to(at(-2.9, y))
    arrow = Arrow(at(-1.5, y), at(-0.6, y), buff=0, color=TEXT, stroke_width=4)
    centers = [c + at(1.9, y) for c in s8_positions(1.1)]
    ghosts = VGroup(*[Circle(radius=0.24, color=MUTED, stroke_width=2).move_to(c) for c in centers])
    ghost_links = VGroup(
        *[
            DashedLine(centers[i], centers[(i + 1) % 8], color=MUTED, stroke_width=2)
            for i in range(2, 8)
        ]
    )
    plus = tex("+", TEXT, 0.9).move_to(at(3.75, y))
    waters = [Molecule("H2O", 0.8).move_to(at(4.7 + 1.1 * i, y)) for i in range(2)]
    ring_name = sans("Ring aus acht Schwefelatomen (gewellte Krone)", 24, MUTED).move_to(
        at(2.2, 1.5)
    )
    three = VGroup(sans("3 von 8 Atomen", 26, C_S), tex(r"=\tfrac{3}{8}\,\mathrm{S_8}", C_S, 0.9))
    three.arrange(RIGHT, buff=0.25).move_to(at(2.2, -1.9))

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
    label = section_label("3 · Stufe 2: Katalysator")
    tl.play(FadeIn(label), run_time=0.4)
    reactor(tl)
    tl.at(beat("stufe2.bilanz2"), "stufe2.bilanz2")
    clear_all(tl, keep=(label,), run_time=0.8)
    balance(tl, label)
    tl.at(beat("stufe2.katalysator"), "stufe2.katalysator")
    clear_all(tl, keep=(label,), run_time=0.8)
    energy(tl)
    tl.at(beat("stufe2.mechanismus"), "stufe2.mechanismus")
    clear_all(tl, keep=(label,), run_time=0.8)
    black_box(tl)
    tl.at(section_end(NAME), "Ende stufe2")
