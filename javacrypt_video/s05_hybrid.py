from manim import *

from javacrypt_video.narration import Narration
from javacrypt_video.theme import (
    ACCENT,
    EDGE,
    GOLD,
    GREEN,
    MUTED,
    PANEL,
    PURPLE,
    RED,
    TEXT,
    at,
    card,
    clear,
    mono,
    sans,
)


def block(title, detail, color, size=24):
    parts = [sans(title, size, color)]
    if detail:
        parts.append(mono(detail, 18, MUTED))
    return card(VGroup(*parts).arrange(DOWN, buff=0.1), color=color, buff=0.2)


def link(a, b, color=MUTED):
    return Arrow(
        a.get_center(), b.get_center(), buff=0.9, color=color, stroke_width=3, tip_length=0.2
    )


def size_limit(scene):
    file = (
        Rectangle(width=4.5, height=0.5, color=ACCENT).set_fill(ACCENT, 0.5).move_to(at(-3.2, 0.2))
    )
    file_label = sans("Datei, vielleicht Gigabyte", 22, ACCENT).next_to(file, UP, buff=0.15)
    clock = Circle(radius=0.8, color=GOLD).set_fill(PANEL, 1).move_to(at(3.0, 0.2))
    limit = mono("384 B", 26, GOLD).move_to(clock)
    limit_label = sans("RSA: viel langsamer als AES", 22, RED).next_to(clock, UP, buff=0.4)
    arrow = Arrow(file.get_right(), clock.get_left(), buff=0.15, color=MUTED)
    scene.play(FadeIn(file), FadeIn(file_label), FadeIn(clock), FadeIn(limit), FadeIn(limit_label))
    scene.play(GrowArrow(arrow))
    scene.play(Create(Cross(clock, stroke_color=RED, stroke_width=8, scale_factor=1.0)))


def hybrid(scene):
    key = block("AES-Schlüssel", "32 Byte, zufällig", GOLD).move_to(at(-5.3, 0.5))
    file = block("Datei", None, ACCENT).move_to(at(-5.3, -2.0))
    rsa = block("RSA + Zufall (OAEP)", "öffentlicher Schlüssel", RED).move_to(at(-0.8, 1.6))
    aes = block("AES", "Schlüssel von oben", GREEN).move_to(at(-0.8, -1.2))
    wrapped = block("verpackter Schlüssel", "384 Byte", GOLD).move_to(at(4.2, 1.6))
    encrypted = block("verschlüsselte Datei", None, ACCENT).move_to(at(4.2, -1.2))
    arrows = [
        link(key, rsa),
        link(rsa, wrapped),
        link(key, aes),
        link(file, aes),
        link(aes, encrypted),
    ]
    scene.play(FadeIn(key), FadeIn(file))
    scene.play(FadeIn(aes), GrowArrow(arrows[2]), GrowArrow(arrows[3]))
    scene.play(GrowArrow(arrows[4]), FadeIn(encrypted))
    scene.play(FadeIn(rsa), GrowArrow(arrows[0]))
    scene.play(GrowArrow(arrows[1]), FadeIn(wrapped))
    package = VGroup(wrapped.copy(), encrypted.copy()).arrange(RIGHT, buff=0.0).move_to(at(0, -3.3))
    label = sans("das Paket", 22, MUTED).next_to(package, LEFT, buff=0.4)
    scene.play(FadeIn(label), TransformFromCopy(VGroup(wrapped, encrypted), package))


def play(scene):
    narration = Narration(scene, 5)
    narration.beat(0)
    size_limit(scene)
    narration.beat(1)
    clear(scene)
    hybrid(scene)
    narration.finish()
    clear(scene, 0.5)
