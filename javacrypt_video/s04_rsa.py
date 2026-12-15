from manim import *

from javacrypt_video.narration import Narration
from javacrypt_video.theme import (
    ACCENT,
    EDGE,
    GOLD,
    GREEN,
    MUTED,
    RED,
    TEXT,
    at,
    clear,
    lock_icon,
    mono,
    sans,
)

CENTER = at(-3.9, 0.0)
RADIUS = 2.3
PANEL_X = 0.6


def angle(n):
    return PI / 2 - n * TAU / 55


def on_clock(n, scale=1.0):
    return CENTER + RADIUS * scale * at(np.cos(angle(n)), np.sin(angle(n)))


def build_clock():
    face = Circle(radius=RADIUS, color=EDGE, stroke_width=3).move_to(CENTER)
    ticks = VGroup(
        *[
            Line(on_clock(i, 0.94), on_clock(i), color=MUTED, stroke_width=3 if i % 5 == 0 else 1.5)
            for i in range(55)
        ]
    )
    labels = VGroup(*[sans(str(i), 18, MUTED).move_to(on_clock(i, 1.15)) for i in range(0, 55, 5)])
    hand = Line(CENTER, on_clock(0, 0.88), color=GOLD, stroke_width=6)
    return face, ticks, labels, hand


def row(text, y, size=26, color=TEXT, font=mono):
    return font(text, size, color).move_to(at(PANEL_X, y), aligned_edge=LEFT)


def swap(scene, old, *new):
    scene.play(*[FadeOut(o) for o in old], *[FadeIn(n) for n in new])
    return list(new)


def digit_wall():
    digits = str(2**3072)
    lines = [digits[i : i + 58] for i in range(0, len(digits), 58)]
    wall = VGroup(*[mono(line, 10, MUTED) for line in lines])
    return wall.arrange(DOWN, aligned_edge=LEFT, buff=0.06).move_to(at(3.7, 0.2))


def play(scene):
    narration = Narration(scene, 4)
    face, ticks, labels, hand = build_clock()

    narration.beat(0)
    title = sans("modulo 55", 40, GOLD).move_to(at(3.7, 2.4))
    scene.play(Create(face), FadeIn(ticks), FadeIn(labels), FadeIn(hand), Write(title))
    scene.play(Rotate(hand, angle=-TAU, about_point=CENTER), run_time=3.0)
    zero = row("nach 55 wieder 0", 1.3, 28, ACCENT)
    scene.play(FadeIn(zero))
    primes = (
        VGroup(mono("55 = ", 34), mono("5", 34, GOLD), mono(" · ", 34), mono("11", 34, GOLD))
        .arrange(RIGHT, buff=0.05)
        .move_to(at(PANEL_X, 1.3), aligned_edge=LEFT)
    )
    secret = lock_icon(GOLD, 0.8).move_to(at(PANEL_X + 0.4, 0.2))
    secret_text = sans("5 und 11 sind das Geheimnis", 26, GOLD).next_to(secret, RIGHT, buff=0.3)
    panel = swap(scene, [zero], primes, secret, secret_text)

    narration.beat(1)
    lines = [
        row("öffentlich: 3", 1.8, 28, ACCENT),
        row("privat:     27", 1.0, 28, GOLD),
        row("3 · 27 = 81 = 2 · 40 + 1", -0.2, 28),
    ]
    panel = swap(scene, panel, lines[0], lines[1])
    scene.play(FadeIn(lines[2]))
    panel += lines[2:]

    narration.beat(2)
    seal = [
        row("Verschließen", 2.0, 34, ACCENT, sans),
        row("7³ = 343 = 6 · 55 + 13", 1.0, 28),
    ]
    panel = swap(scene, panel, *seal)
    scene.play(Rotate(hand, angle=-TAU * 343 / 55, about_point=CENTER), run_time=3.0)
    scene.play(Flash(on_clock(13), color=GOLD))
    unseal = [
        row("Aufschließen", -0.2, 34, GREEN, sans),
        row("13²⁷ mod 55 = 7", -1.1, 28),
        row("denn x⁴⁰ = 1 auf dieser Uhr", -1.8, 24, MUTED),
    ]
    scene.play(FadeIn(unseal[0]), FadeIn(unseal[1]))
    scene.play(Rotate(hand, angle=6 * TAU / 55, about_point=CENTER), run_time=1.5)
    scene.play(FadeIn(unseal[2]))
    panel += seal + unseal

    narration.beat(3)
    wall = digit_wall()
    headline = sans("2³⁰⁷² ≈ 10⁹²⁵", 40, GOLD).move_to(at(3.7, 2.5))
    caption = sans("so groß ist die Uhr: 925 Stellen", 24).move_to(at(3.7, -2.2))
    scene.play(*[FadeOut(o) for o in panel], FadeOut(title))
    scene.play(FadeIn(headline), LaggedStart(*[FadeIn(line) for line in wall], lag_ratio=0.05))
    scene.play(FadeIn(caption))
    narration.finish()
    clear(scene, 0.5)
