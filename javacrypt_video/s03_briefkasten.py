from manim import *

from javacrypt_video.narration import Narration
from javacrypt_video.theme import (
    ACCENT,
    BG,
    EDGE,
    GOLD,
    GREEN,
    MUTED,
    PANEL,
    RED,
    TEXT,
    at,
    clear,
    key_icon,
    lock_icon,
    mono,
    sans,
)


def person(letter, x, y, color):
    head = Circle(radius=0.35, color=color).set_fill(PANEL, 1)
    return VGroup(head, sans(letter, 26, color).move_to(head)).move_to(at(x, y))


def envelope():
    return Rectangle(width=0.55, height=0.38, color=GOLD).set_fill(GOLD, 0.6)


def mailbox(scene):
    box = RoundedRectangle(width=2.4, height=2.0, corner_radius=0.2, color=ACCENT)
    box.set_fill(PANEL, 1).move_to(at(0, -0.7))
    slot = Rectangle(width=1.3, height=0.12, color=TEXT).set_fill(BG, 1)
    slot.move_to(box.get_top() + DOWN * 0.45)
    door = Rectangle(width=1.5, height=0.9, color=EDGE).set_fill(EDGE, 1)
    door.move_to(box.get_bottom() + UP * 0.65)
    padlock = lock_icon(GOLD, 0.6).move_to(door)
    label = sans("Einwurf = öffentlicher Schlüssel", 26, ACCENT).move_to(at(0, 1.2))
    senders = [person(c, -5.5, y, MUTED) for c, y in zip("ABC", (1.2, -0.3, -1.8))]
    owner = person("du", 5.4, -1.2, GREEN)
    key = key_icon(GOLD, 0.9).move_to(at(3.6, -1.2))
    owner_label = sans("privater Schlüssel", 24, GOLD).next_to(key, DOWN, buff=0.3)

    scene.play(FadeIn(box), FadeIn(slot), FadeIn(door), FadeIn(padlock), FadeIn(label))
    scene.play(LaggedStart(*[FadeIn(s) for s in senders], lag_ratio=0.2))
    for sender in senders:
        mail = envelope().move_to(sender.get_right() + RIGHT * 0.5)
        scene.play(FadeIn(mail), run_time=0.2)
        scene.play(mail.animate.move_to(slot.get_center()), run_time=0.7)
        scene.play(FadeOut(mail), run_time=0.2)
    scene.play(FadeIn(owner), FadeIn(key), FadeIn(owner_label))
    scene.play(key.animate.move_to(padlock.get_center() + RIGHT * 0.2), run_time=1.0)
    scene.play(padlock.animate.set_color(GREEN), door.animate.shift(RIGHT * 1.6), run_time=0.8)
    pile = VGroup(*[envelope().shift(UP * 0.12 * i) for i in range(3)]).move_to(door.get_center())
    scene.play(FadeIn(pile))
    scene.play(pile.animate.move_to(owner.get_left() + LEFT * 0.7), run_time=1.0)


def play(scene):
    narration = Narration(scene, 3)
    narration.beat(0)
    label = sans("Der Schlüssel muss zu dir", 40, GOLD).move_to(at(0, 3.0))
    scene.play(Write(label))
    narration.beat(1)
    scene.play(FadeOut(label))
    mailbox(scene)
    hint = sans("leicht hin, kaum zurück: dafür braucht man ein Geheimnis", 26, GOLD).move_to(
        at(0, -3.4)
    )
    scene.play(FadeIn(hint))
    narration.finish()
    clear(scene, 0.5)
