"""Abschnitt 1: Die Frage. Aus Schwefelwasserstoff soll elementarer Schwefel werden."""

from manim import *

from claus_video.chem import Molecule, S8Ring, term
from claus_video.common import clear_all
from claus_video.theme import *
from claus_video.timeline import Timeline
from claus_video.timing import beat, section_end

NAME = "frage"


def title_card(tl):
    title = sans("Der Claus-Prozess", 68, weight=BOLD).move_to(at(0, 0.5))
    sub = sans("Schwefel aus Schwefelwasserstoff", 36, C_S).next_to(title, DOWN, buff=0.35)
    tl.play(FadeIn(title, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=1.2)
    tl.at(4.6, "Titel")
    tl.play(FadeOut(title), FadeOut(sub), run_time=0.8)


def hydrogen_sulfide(tl):
    mol = Molecule("H2S", 2.4).move_to(at(-3.8, 0.6))
    center = mol.atoms[0].get_center()
    half = 46.05
    arc = Arc(
        radius=0.95,
        start_angle=np.radians(270 - half),
        angle=np.radians(2 * half),
        arc_center=center,
        color=NOTE,
        stroke_width=4,
    )
    angle_label = tex(r"92^\circ", NOTE, 0.9).move_to(center + at(0, -1.3))
    formula = term("H2S", 1, 1.5).move_to(at(-3.8, -1.9))
    name = sans("Schwefelwasserstoff", 32).move_to(at(-3.8, -2.7))
    warn = tag("giftig, Geruch nach faulen Eiern", WARN, 24).move_to(at(-3.8, -3.4))
    question = sans("Wie wird daraus elementarer Schwefel?", 34, C_S).move_to(at(0, 3.0))
    shape = sans("gewinkelt", 28, MUTED).move_to(at(-3.8, 2.25))
    tl.play(FadeIn(mol, shift=UP * 0.3), run_time=1.4)
    tl.play(Write(formula), FadeIn(name), run_time=1.4)
    tl.at(9.0, "giftig")
    tl.play(FadeIn(warn), run_time=0.8)
    tl.at(11.5, "Frage")
    tl.play(FadeIn(question, shift=UP * 0.2), run_time=1.0)
    tl.at(beat("frage.molekuel"), "frage.molekuel")
    tl.play(Create(arc), FadeIn(angle_label), FadeIn(shape), run_time=1.4)
    return VGroup(mol, arc, angle_label, formula, name, warn, shape), question


def target(tl):
    ring = S8Ring(1.6, 0.9).move_to(at(3.6, 0.6))
    ring_formula = term("S8", 1, 1.5).move_to(at(3.6, -1.9))
    ring_name = sans("elementarer Schwefel", 32).move_to(at(3.6, -2.7))
    ring_shape = sans("gewellte Krone aus acht Atomen", 26, MUTED).move_to(at(3.6, 2.25))
    arrow = Arrow(at(-1.2, 0.6), at(1.2, 0.6), buff=0, color=TEXT, stroke_width=5)
    mark = sans("?", 56, C_S, weight=BOLD).move_to(at(0, 1.3))
    tl.play(FadeIn(ring, shift=UP * 0.3), run_time=1.4)
    tl.play(Write(ring_formula), FadeIn(ring_name), FadeIn(ring_shape), run_time=1.4)
    tl.play(Create(arrow), FadeIn(mark), run_time=1.0)
    return VGroup(arrow, mark)


def idea(tl, link):
    oxygen = Molecule("O2", 1.1).move_to(at(-1.2, -1.6))
    water = Molecule("H2O", 1.1).move_to(at(1.2, -1.6))
    o_name = sans("Sauerstoff", 24, C_AIR).next_to(oxygen, DOWN, buff=0.25)
    w_name = sans("Wasser", 24, C_H2O).next_to(water, DOWN, buff=0.25)
    arrow = Arrow(at(-0.45, -1.6), at(0.45, -1.6), buff=0, color=TEXT, stroke_width=4)
    note = tag("Claus-Prozess: zwei Schritte", NOTE, 26).move_to(at(3.6, -3.45))
    tl.play(
        FadeIn(oxygen), FadeIn(o_name), Create(arrow), FadeIn(water), FadeIn(w_name), run_time=2.0
    )
    tl.wait(1.5)
    tl.play(FadeIn(note), run_time=1.0)


def play(scene):
    tl = Timeline(scene, scene.time)
    title_card(tl)
    label = section_label("1 · Die Frage")
    tl.play(FadeIn(label), run_time=0.4)
    hydrogen_sulfide(tl)
    tl.at(beat("frage.ziel"), "frage.ziel")
    link = target(tl)
    tl.at(beat("frage.idee"), "frage.idee")
    idea(tl, link)
    tl.at(section_end(NAME), "Ende frage")
