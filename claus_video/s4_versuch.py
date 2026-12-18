"""Abschnitt 4: Der Versuch. Foto des Aufbaus aus der Vorlesung und ein Schema, wie er funktioniert."""

from pathlib import Path

from manim import *

from claus_video.chem import STAGE2, equation_of
from claus_video.common import clear_all
from claus_video.theme import *
from claus_video.timeline import Timeline
from claus_video.timing import beat, section_end

NAME = "versuch"
PHOTO = Path(__file__).resolve().parent / "assets" / "versuch_claus.jpg"
PHOTO_HEIGHT = 6.3
PHOTO_CENTER = at(-3.85, -0.2)
PHOTO_SIZE = (1500, 1640)

# Bereiche im Foto als Anteile von Breite und Höhe (links, oben, rechts, unten)
PARTS = {
    "1": (0.17, 0.31, 0.31, 0.58, C_SO2),
    "2": (0.64, 0.30, 0.78, 0.55, C_H2S),
    "3": (0.42, 0.45, 0.55, 0.62, C_S),
}

SPHERE = at(3.6, 0.3)
LEFT_FLASK = at(1.0, -0.2)
RIGHT_FLASK = at(6.2, -0.2)
PATH_LEFT = [at(1.5, -0.1), at(2.1, -0.1), at(2.1, 0.3), at(2.75, 0.3)]
PATH_RIGHT = [at(5.7, -0.1), at(5.1, -0.1), at(5.1, 0.3), at(4.45, 0.3)]


def photo_point(fx, fy, photo):
    return at(
        photo.get_left()[0] + fx * photo.width,
        photo.get_top()[1] - fy * photo.height,
    )


def marked_photo(tl):
    photo = ImageMobject(str(PHOTO)).scale_to_fit_height(PHOTO_HEIGHT).move_to(PHOTO_CENTER)
    tl.play(FadeIn(photo), run_time=1.5)
    marks = VGroup()
    for number, (left, top, right, bottom, color) in PARTS.items():
        a, b = photo_point(left, top, photo), photo_point(right, bottom, photo)
        frame = Rectangle(
            width=b[0] - a[0], height=a[1] - b[1], color=color, stroke_width=4
        ).move_to((a + b) / 2)
        disc = Circle(radius=0.2, color=color, fill_color=BG, fill_opacity=1, stroke_width=3)
        disc.move_to(a + at(0.0, 0.0))
        digit = sans(number, 22, color, weight=BOLD).move_to(disc)
        marks.add(VGroup(frame, disc, digit))
    tl.play(LaggedStart(*[FadeIn(m) for m in marks], lag_ratio=0.3), run_time=1.5)
    return photo, marks


def number_tag(number, color, position):
    disc = Circle(radius=0.2, color=color, fill_color=BG, fill_opacity=1, stroke_width=3)
    digit = sans(number, 22, color, weight=BOLD)
    return VGroup(disc, digit).move_to(position)


def generator(flask_center, funnel_label=None, dark=False):
    """Kolben mit Tropftrichter darüber, grob wie im Foto."""
    flask = Circle(radius=0.5, color=EDGE, stroke_width=4).move_to(flask_center)
    if dark:
        flask.set_fill("#2a2d36", opacity=1)
    neck = Line(flask_center + at(0, 0.5), flask_center + at(0, 0.8), color=EDGE, stroke_width=4)
    funnel = Polygon(
        flask_center + at(-0.3, 1.7),
        flask_center + at(0.3, 1.7),
        flask_center + at(0, 1.0),
        color=EDGE,
        stroke_width=4,
    )
    stem = Line(flask_center + at(0, 1.0), flask_center + at(0, 0.8), color=EDGE, stroke_width=4)
    return VGroup(flask, neck, funnel, stem)


def drops(top, bottom, color):
    return (
        [Dot(radius=0.06, color=color).move_to(top + at(0.0, 0.0)) for _ in range(3)],
        top,
        bottom,
    )


def gas(path, color, count=5):
    line = VMobject().set_points_as_corners(path)
    dots = [Dot(radius=0.08, color=color).move_to(path[0]) for _ in range(count)]
    moves = [MoveAlongPath(dot, line, rate_func=linear) for dot in dots]
    return dots, LaggedStart(*moves, lag_ratio=0.2)


def scheme(tl):
    left = generator(LEFT_FLASK)
    right = generator(RIGHT_FLASK, dark=True)
    sphere = Circle(radius=0.85, color=EDGE, stroke_width=4).move_to(SPHERE)
    tubes = VGroup(
        VMobject().set_points_as_corners(PATH_LEFT).set_stroke(EDGE, 5),
        VMobject().set_points_as_corners(PATH_RIGHT).set_stroke(EDGE, 5),
    )
    for tube in tubes:
        tube.set_fill(opacity=0)
    marks = VGroup(
        number_tag("1", C_SO2, LEFT_FLASK + at(-0.95, 0.6)),
        number_tag("2", C_H2S, RIGHT_FLASK + at(-0.85, 1.2)),
        number_tag("3", C_S, SPHERE + at(0, 1.3)),
    )
    hcl = tex(r"\mathrm{HCl}", "#9ad1ff", 0.9).move_to(RIGHT_FLASK + at(0, 2.05))
    fes = tex(r"\mathrm{FeS}", TEXT, 0.9).move_to(RIGHT_FLASK + at(0, -0.95))
    right_name = sans("Gasentwickler", 20, C_H2S).move_to(RIGHT_FLASK + at(-0.4, -1.5))
    sphere_name = sans("Glaskugel", 22, C_S).move_to(SPHERE + at(0, -1.25))
    tl.play(FadeIn(left), FadeIn(right), FadeIn(sphere), Create(tubes), FadeIn(marks), run_time=2.5)
    tl.play(FadeIn(hcl), FadeIn(fes), FadeIn(right_name), FadeIn(sphere_name), run_time=1.0)
    return left, right, sphere, tubes, marks


def hydrogen_sulfide_source(tl):
    top = RIGHT_FLASK + at(0, 0.95)
    bottom = RIGHT_FLASK + at(0, 0.3)
    drip = [Dot(radius=0.06, color="#9ad1ff").move_to(top) for _ in range(3)]
    for k, dot in enumerate(drip):
        tl.play(
            FadeIn(dot, run_time=0.2),
            dot.animate(run_time=0.8).move_to(bottom),
            run_time=0.9,
        )
        tl.play(FadeOut(dot), run_time=0.3)
    reaction = (
        tex(r"\mathrm{FeS}+2\,\mathrm{HCl}\rightarrow\mathrm{H_2S}+\mathrm{FeCl_2}", TEXT, 0.7)
        .scale_to_fit_width(6.0)
        .move_to(at(3.6, -2.1))
    )
    tl.play(FadeIn(reaction), run_time=1.2)
    return reaction


def reaction(tl, sphere):
    left_dots, left_run = gas(PATH_LEFT, C_SO2)
    right_dots, right_run = gas(PATH_RIGHT, C_H2S)
    left_name = (
        VGroup(sans("liefert", 22, C_SO2), tex(r"\mathrm{SO_2}", C_SO2, 0.9))
        .arrange(RIGHT, buff=0.15)
        .move_to(LEFT_FLASK + at(0, -0.95))
    )
    tl.play(FadeIn(left_name), *[FadeIn(d) for d in left_dots + right_dots], run_time=0.8)
    tl.play(left_run, right_run, run_time=4.0)
    wall = ArcBetweenPoints(SPHERE + at(-0.62, 0.55), SPHERE + at(-0.5, -0.6), angle=0.6)
    water = [Dot(radius=0.07, color=C_H2O).move_to(wall.get_start()) for _ in range(4)]
    water_label = sans("Wasser als Katalysator", 22, C_H2O).move_to(SPHERE + at(0, 2.0))
    tl.play(
        FadeIn(water_label),
        *[FadeIn(d) for d in water],
        LaggedStart(*[MoveAlongPath(d, wall, rate_func=linear) for d in water], lag_ratio=0.3),
        run_time=3.0,
    )
    sulfur = [
        Dot(radius=0.07, color=C_SULFUR).move_to(SPHERE + at(0.5 * np.cos(a), 0.5 * np.sin(a) * r))
        for a, r in [(k * 2.4, 0.3 + 0.1 * (k % 4)) for k in range(14)]
    ]
    tl.play(
        *[FadeOut(d) for d in left_dots + right_dots],
        sphere.animate.set_fill(C_SULFUR, opacity=0.3),
        LaggedStart(*[FadeIn(d, scale=0.3) for d in sulfur], lag_ratio=0.08),
        run_time=2.5,
    )
    eq = equation_of(STAGE2, 0.75).move_to(at(3.6, -3.0))
    tl.play(FadeIn(eq), run_time=1.2)
    return left_name, eq


def play(scene):
    tl = Timeline(scene, scene.time)
    clear_all(tl, run_time=0.6)
    label = section_label("4 · Der Versuch")
    tl.play(FadeIn(label), run_time=0.4)
    photo, marks = marked_photo(tl)
    left, right, sphere, tubes, number_marks = scheme(tl)
    hydrogen_sulfide_source(tl)
    tl.at(beat("versuch.reaktion"), "versuch.reaktion")
    reaction(tl, sphere)
    tl.at(beat("versuch.abzug"), "versuch.abzug")
    hood = tag("im Abzug: Schwefelwasserstoff ist giftig", WARN, 20).move_to(at(3.6, 3.3))
    tl.play(FadeIn(hood), run_time=0.8)
    tl.at(section_end(NAME), "Ende versuch")
