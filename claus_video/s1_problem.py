"""Abschnitt 1: Das Problem. Erdgas, Schwefelwasserstoff, Gift, Abtrennung."""

from manim import *

from claus_video.chem import Molecule, Stream, pipe, term
from claus_video.common import clear_all, legend
from claus_video.theme import *
from claus_video.timeline import Timeline
from claus_video.timing import beat, section_end

NAME = "problem"


def title_card(tl):
    title = sans("Der Claus-Prozess", 68, weight=BOLD).move_to(at(0, 0.5))
    sub = sans("Schwefel aus Schwefelwasserstoff", 36, C_S).next_to(title, DOWN, buff=0.35)
    tl.play(FadeIn(title, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=1.2)
    tl.at(4.6, "Titel")
    tl.play(FadeOut(title), FadeOut(sub), run_time=0.8)


def gas_well(tl):
    ground = Rectangle(width=13.0, height=1.5, stroke_width=0, fill_color="#242a35", fill_opacity=1)
    ground.move_to(at(0, -3.05))
    surface = Line(at(-6.5, -2.3), at(6.5, -2.3), color=EDGE, stroke_width=3)
    derrick = VGroup(
        Polygon(at(-5.7, -2.3), at(-4.7, -2.3), at(-5.2, -0.3), color=MUTED, stroke_width=3),
        Line(at(-5.55, -1.6), at(-4.85, -1.6), color=MUTED, stroke_width=2),
        Line(at(-5.4, -0.95), at(-5.0, -0.95), color=MUTED, stroke_width=2),
    )
    path = [at(-5.2, -3.7), at(-5.2, -1.9), at(5.8, -1.9)]
    colors = [C_GAS] * 5 + [C_H2S] + [C_GAS] * 4 + [C_H2S] + [C_GAS] * 5
    flow = Stream(path, colors, count=16, speed=1.3)
    title = sans("Erdgas aus der Lagerstätte", 30).move_to(at(0.5, -1.15))
    key = legend([(C_GAS, "Methan und andere Gase"), (C_H2S, "Schwefelwasserstoff")])
    key.move_to(at(3.4, 2.4))
    tl.play(FadeIn(ground), Create(surface), FadeIn(derrick), run_time=1.5)
    tl.play(FadeIn(pipe(path, 10)), FadeIn(flow), FadeIn(title), run_time=1.5)
    tl.play(FadeIn(key), run_time=0.8)


def molecule(tl):
    mol = Molecule("H2S", 2.6).move_to(at(-2.6, 0.5))
    center = mol.atoms[0].get_center()
    half = 46.05
    arc = Arc(
        radius=1.0,
        start_angle=np.radians(270 - half),
        angle=np.radians(2 * half),
        arc_center=center,
        color=NOTE,
        stroke_width=4,
    )
    angle_label = tex(r"92^\circ", NOTE, 0.9).move_to(center + at(0, -1.38))
    formula = term("H2S", 1, 1.6).move_to(at(-2.6, -2.0))
    name = sans("Schwefelwasserstoff", 34).move_to(at(-2.6, -2.95))
    shape = sans("gewinkelt", 30, MUTED).move_to(at(-2.6, 2.45))
    group = VGroup(mol, arc, angle_label, formula, name, shape)
    tl.play(FadeIn(mol, shift=UP * 0.3), run_time=1.4)
    tl.play(Write(formula), FadeIn(name), FadeIn(shape), run_time=1.6)
    tl.play(Create(arc), FadeIn(angle_label), run_time=1.2)
    return group


def toxic(tl, group):
    tl.play(group.animate.scale(0.7).move_to(at(-4.6, 0.0)), run_time=1.2)
    triangle = Triangle(color=WARN, fill_color=WARN, fill_opacity=0.18, stroke_width=6)
    triangle.scale(0.7).move_to(at(0.9, 1.95))
    mark = sans("!", 50, WARN, weight=BOLD).move_to(triangle).shift(DOWN * 0.08)
    word = sans("giftig", 54, WARN, weight=BOLD).move_to(at(3.3, 1.95))
    bar = Rectangle(width=6.4, height=0.45, stroke_width=0).move_to(at(2.7, 0.1))
    bar.set_fill(color=[C_H2S, WARN], opacity=1)
    smell = sans("riecht nach\nfaulen Eiern", 24, C_H2S).move_to(at(0.9, 0.95))
    numb = sans("Geruch nicht mehr\nwahrnehmbar", 24, WARN).move_to(at(4.6, 0.95))
    axis_label = sans("Konzentration im Gas", 24, MUTED).move_to(at(2.7, -0.7))
    axis_arrow = Arrow(at(-0.4, -1.05), at(5.8, -1.05), buff=0, color=MUTED, stroke_width=3)
    irritate = sans("reizt schon in kleinen Mengen\nAugen und Atemwege", 24).move_to(at(2.7, -2.15))
    tl.play(Create(triangle), FadeIn(mark), FadeIn(word), run_time=1.5)
    tl.play(FadeIn(bar), FadeIn(smell), FadeIn(numb), run_time=1.5)
    tl.play(Create(axis_arrow), FadeIn(axis_label), run_time=1.0)
    tl.play(FadeIn(irritate), run_time=1.0)


def washing(tl):
    column = RoundedRectangle(
        corner_radius=0.2, width=1.8, height=4.0, color=EDGE, fill_color=PANEL, fill_opacity=1
    ).move_to(at(0, 0.0))
    column.set_stroke(width=4)
    name = sans("Aminwäsche", 30).move_to(at(0, -2.5))
    inlet = [at(-6.2, -1.2), at(-0.9, -1.2)]
    top_out = [at(0, 2.0), at(0, 2.7), at(5.8, 2.7)]
    side_out = [at(0.9, -1.2), at(5.8, -1.2)]
    mixed = [C_GAS] * 4 + [C_H2S]
    stream_in = Stream(inlet, mixed, speed=1.0)
    stream_top = Stream(top_out, [C_GAS], speed=1.0)
    stream_side = Stream(side_out, [C_H2S], speed=1.0)
    in_label = sans("Erdgas mit\nSchwefelwasserstoff", 26).move_to(at(-4.6, -0.3))
    top_label = sans("Erdgas ohne Schwefelwasserstoff", 26).move_to(at(2.9, 3.2))
    side_label = sans("Säuregas, reich an Schwefelwasserstoff", 26, C_H2S).move_to(at(3.2, -0.55))
    onward = (
        VGroup(sans("weiter zum", 28), sans("Claus-Prozess", 34, C_S, weight=BOLD))
        .arrange(DOWN, buff=0.08)
        .move_to(at(3.2, -2.3))
    )
    tl.play(FadeIn(column), FadeIn(name), run_time=1.2)
    tl.play(FadeIn(pipe(inlet, 10)), FadeIn(stream_in), FadeIn(in_label), run_time=1.5)
    tl.play(
        FadeIn(pipe(top_out, 10)),
        FadeIn(stream_top),
        FadeIn(top_label),
        FadeIn(pipe(side_out, 10)),
        FadeIn(stream_side),
        FadeIn(side_label),
        run_time=2.0,
    )
    tl.play(FadeIn(onward, shift=LEFT * 0.3), run_time=1.0)


def play(scene):
    tl = Timeline(scene, scene.time)
    title_card(tl)
    label = section_label("1 · Das Problem")
    tl.play(FadeIn(label), run_time=0.4)
    gas_well(tl)
    tl.at(beat("problem.molekuel"), "problem.molekuel")
    clear_all(tl, keep=(label,), run_time=0.8)
    group = molecule(tl)
    tl.at(beat("problem.giftig"), "problem.giftig")
    toxic(tl, group)
    tl.at(beat("problem.waesche"), "problem.waesche")
    clear_all(tl, keep=(label,), run_time=0.8)
    washing(tl)
    tl.at(section_end(NAME), "Ende problem")
