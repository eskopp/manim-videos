"""Abschnitt 4: Warum die Reaktion funktioniert. Oxidationszahlen und Komproportionierung."""

from manim import *

from claus_video.chem import Molecule, atom, term
from claus_video.common import clear_all
from claus_video.theme import *
from claus_video.timeline import Timeline
from claus_video.timing import beat, section_end

NAME = "redox"
ROMAN = {
    -2: r"-\mathrm{II}",
    -1: r"-\mathrm{I}",
    0: "0",
    1: r"+\mathrm{I}",
    2: r"+\mathrm{II}",
    3: r"+\mathrm{III}",
    4: r"+\mathrm{IV}",
}


def x_of(value):
    return -5.0 + (value + 2) * 10.0 / 6.0


def number_line(y, values=range(-2, 5), scale=0.75):
    line = Line(at(x_of(-2) - 0.4, y), at(x_of(4) + 0.4, y), color=MUTED, stroke_width=4)
    ticks = VGroup(
        *[Line(at(x_of(v), y - 0.12), at(x_of(v), y + 0.12), color=MUTED) for v in values]
    )
    labels = VGroup(*[tex(ROMAN[v], TEXT, scale).move_to(at(x_of(v), y - 0.5)) for v in values])
    return VGroup(line, ticks, labels)


def marker(value, species, y_line, y_atom=None):
    y_atom = y_atom if y_atom is not None else y_line + 1.0
    dot = atom("S", 1.0).move_to(at(x_of(value), y_atom))
    drop = DashedLine(dot.get_bottom(), at(x_of(value), y_line + 0.1), color=C_S, stroke_width=2)
    name = term(species, 1, 0.95).move_to(at(x_of(value), y_atom + 0.85))
    return VGroup(drop, dot, name)


def numbers(tl):
    line = number_line(0.4)
    caption = sans("Oxidationszahl von Schwefel", 26, MUTED).move_to(at(0, -1.2))
    tl.play(Create(line[0]), FadeIn(line[1]), FadeIn(line[2]), run_time=2.0)
    tl.play(FadeIn(caption), run_time=0.6)
    first = marker(-2, "H2S", 0.4)
    second = marker(4, "SO2", 0.4)
    third = marker(0, "S8", 0.4)
    for mark in (first, second, third):
        tl.play(FadeIn(mark, shift=DOWN * 0.3), run_time=1.2)
        tl.wait(1.3)


def rule(tl):
    left = Molecule("H2S", 1.5).move_to(at(-3.4, 0.0))
    right = Molecule("SO2", 1.5).move_to(at(3.4, 0.0))
    left_text = sans("S zieht stärker als H\n(2,58 gegen 2,20)", 24).move_to(at(-3.4, 2.4))
    right_text = sans("O zieht stärker als S\n(3,44 gegen 2,58)", 24).move_to(at(3.4, 2.4))
    result_left = tex(r"\mathrm{S}:\ -\mathrm{II}", C_S, 1.1).move_to(at(-3.4, -2.2))
    result_right = tex(r"\mathrm{S}:\ +\mathrm{IV}", C_S, 1.1).move_to(at(3.4, -2.2))
    note = sans("Das Elektronenpaar gehört dem Atom, das stärker zieht.", 28).move_to(at(0, -3.3))
    tl.play(FadeIn(left), FadeIn(right), run_time=1.5)
    tl.play(FadeIn(left_text), FadeIn(right_text), run_time=1.0)
    left_pairs = VGroup()
    right_pairs = VGroup()
    # je Bindung Elektronenpaare, mit Doppellinien bei SO2: zwei Linien je Bindung, je ein Paar
    for bond in left.bonds:
        left_pairs.add(pair_on(bond))
    for bond in right.bonds:
        right_pairs.add(pair_on(bond))
    tl.play(FadeIn(left_pairs), FadeIn(right_pairs), run_time=1.0)
    moves = []
    center_s = left.atoms[0].get_center()
    for k, pair in enumerate(left_pairs):
        angle = 0.4 + k * 2.2
        moves.append(pair.animate.move_to(center_s + 0.18 * at(np.cos(angle), np.sin(angle))))
    oxygens = right.atoms[1:]
    for k, bond in enumerate(right.bonds):
        target = oxygens[k // 2].get_center()
        offset = 0.12 * at(np.cos(k * 1.6), np.sin(k * 1.6))
        moves.append(right_pairs[k].animate.move_to(target + offset))
    tl.play(*moves, run_time=2.5)
    tl.play(FadeIn(result_left), FadeIn(result_right), FadeIn(note), run_time=1.2)


def pair_on(bond):
    start, end = bond.get_start(), bond.get_end()
    mid = (start + end) / 2
    direction = (end - start) / np.linalg.norm(end - start)
    return VGroup(
        Dot(radius=0.06, color=C_ELEC).move_to(mid + direction * 0.1),
        Dot(radius=0.06, color=C_ELEC).move_to(mid - direction * 0.1),
    )


def transfer(tl):
    donors = [atom("S", 1.0).move_to(at(x, 0.5)) for x in (-5.0, -3.2)]
    acceptor = atom("S", 1.0).move_to(at(3.6, 0.5))
    labels_before = [tex(r"-\mathrm{II}", TEXT, 1.0).next_to(d, UP, buff=0.35) for d in donors]
    label_acceptor = tex(r"+\mathrm{IV}", TEXT, 1.0).next_to(acceptor, UP, buff=0.35)
    give = sans("gibt je 2 Elektronen ab", 24).move_to(at(-4.1, -1.0))
    take = sans("nimmt 4 Elektronen auf", 24).move_to(at(3.6, -1.0))
    ox = sans("Oxidation", 30, C_H2S, weight=BOLD).move_to(at(-4.1, -1.7))
    red = sans("Reduktion", 30, C_SO2, weight=BOLD).move_to(at(3.6, -1.7))
    electrons = []
    for d_index, donor in enumerate(donors):
        for k in range(2):
            dot = Dot(radius=0.1, color=C_ELEC).move_to(
                donor.get_center() + at(-0.55 + 1.1 * k, 0.15)
            )
            electrons.append(dot)
    tl.play(
        *[FadeIn(a) for a in donors + [acceptor]],
        *[FadeIn(l) for l in labels_before + [label_acceptor]],
        run_time=1.5
    )
    tl.play(
        *[FadeIn(e) for e in electrons],
        FadeIn(give),
        FadeIn(take),
        FadeIn(ox),
        FadeIn(red),
        run_time=1.5
    )
    tl.wait(1.5)
    moves = []
    for k, dot in enumerate(electrons):
        spot = acceptor.get_center() + 0.55 * at(np.cos(k * PI / 2 + 0.6), np.sin(k * PI / 2 + 0.6))
        moves.append(MoveAlongPath(dot, ArcBetweenPoints(dot.get_center(), spot, angle=-0.9)))
    tl.play(*moves, run_time=3.0)
    zero = [tex("0", TEXT, 1.0).move_to(l) for l in labels_before + [label_acceptor]]
    tl.play(
        *[
            ReplacementTransform(old, new)
            for old, new in zip(labels_before + [label_acceptor], zero)
        ],
        run_time=1.2
    )
    balance = tex(r"2\times 2\,e^- \;=\; 1\times 4\,e^-", TEXT, 1.2).move_to(at(0, -2.6))
    same = sans("abgegeben gleich aufgenommen", 28, MUTED).move_to(at(0, -3.35))
    tl.play(FadeIn(balance), FadeIn(same), run_time=1.2)


def name(tl):
    line = number_line(0.9, values=(-2, 0, 4))
    first = marker(-2, "H2S", 0.9, 2.0)
    third = marker(0, "S8", 0.9, 2.0)
    second = marker(4, "SO2", 0.9, 2.0)
    arrows = VGroup(
        Arrow(at(x_of(-2) + 0.45, 1.5), at(x_of(0) - 0.45, 1.5), buff=0, color=C_S, stroke_width=4),
        Arrow(at(x_of(4) - 0.45, 1.5), at(x_of(0) + 0.45, 1.5), buff=0, color=C_S, stroke_width=4),
    )
    redox = sans("Redoxreaktion: Elektronen wechseln den Besitzer", 30).move_to(at(0, -0.6))
    comp = sans("Komproportionierung", 54, C_S, weight=BOLD).move_to(at(0, -1.7))
    why = sans(
        "Dasselbe Element: zwei Oxidationszahlen treffen sich in der Mitte.", 26, MUTED
    ).move_to(at(0, -2.5))
    warn = tag(
        "Oxidationszahlen sind formale Buchführung, keine echten Ladungen.", NOTE, 26
    ).move_to(at(0, -3.35))
    tl.play(FadeIn(line), FadeIn(first), FadeIn(second), FadeIn(third), run_time=1.5)
    tl.play(Create(arrows[0]), Create(arrows[1]), run_time=1.5)
    tl.play(FadeIn(redox), run_time=1.0)
    tl.at(beat("redox.name") + 5.5, "Komproportionierung")
    tl.play(FadeIn(comp, shift=UP * 0.2), FadeIn(why), run_time=1.2)
    tl.play(FadeIn(warn), run_time=1.0)


def play(scene):
    tl = Timeline(scene, scene.time)
    clear_all(tl, run_time=0.6)
    label = section_label("5 · Warum es funktioniert")
    tl.play(FadeIn(label), run_time=0.4)
    numbers(tl)
    tl.at(beat("redox.regel"), "redox.regel")
    clear_all(tl, keep=(label,), run_time=0.8)
    rule(tl)
    tl.at(beat("redox.elektronen"), "redox.elektronen")
    clear_all(tl, keep=(label,), run_time=0.8)
    transfer(tl)
    tl.at(beat("redox.name"), "redox.name")
    clear_all(tl, keep=(label,), run_time=0.8)
    name(tl)
    tl.at(section_end(NAME), "Ende redox")
