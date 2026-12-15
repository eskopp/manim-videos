from manim import *

from javacrypt_video.data import COMPAT_FILES, HEADER_BYTES, TAG_BYTES
from javacrypt_video.narration import Narration
from javacrypt_video.theme import (
    ACCENT,
    GOLD,
    GREEN,
    MUTED,
    PURPLE,
    RED,
    TEXT,
    at,
    byte_cell,
    clear,
    mono,
    sans,
    show_rows,
    table,
)

FIELDS = [
    (["4a", "43", "52", "59", "50", "54"], ACCENT, "JCRYPT"),
    (["01"], GOLD, "v1"),
    (["00", "01", "00", "00"], GREEN, "Stück 64 KiB"),
    (["01", "80"], RED, "Schlüssel 384 B"),
]


def first_bytes(scene):
    groups, labels = VGroup(), VGroup()
    for hexes, color, text in FIELDS:
        group = VGroup(*[byte_cell(h, color, 18, 0.55) for h in hexes]).arrange(RIGHT, buff=0.04)
        groups.add(group)
    groups.arrange(RIGHT, buff=0.25).move_to(at(0, 2.2))
    for group, (_, color, text) in zip(groups, FIELDS):
        labels.add(sans(text, 20, color).next_to(group, DOWN, buff=0.2))
    scene.play(LaggedStart(*[FadeIn(g, shift=DOWN * 0.2) for g in groups], lag_ratio=0.4))
    scene.play(FadeIn(labels))


def rest_of_header(scene):
    key = Rectangle(width=7.0, height=0.6, color=RED).set_fill(RED, 0.2)
    nonce = Rectangle(width=2.6, height=0.6, color=PURPLE).set_fill(PURPLE, 0.2)
    row = VGroup(key, nonce).arrange(RIGHT, buff=0.1).move_to(at(0, 0.6))
    left = mono("3c 91 fc dd 2e 05 10 3b ...", 15, RED).move_to(
        key.get_left() + RIGHT * 0.2, aligned_edge=LEFT
    )
    right = mono("... 4c 88 0c aa", 15, RED).move_to(
        key.get_right() + LEFT * 0.2, aligned_edge=RIGHT
    )
    seven = mono("6a 31 43 67 2f bb 41", 14, PURPLE).move_to(nonce)
    names = VGroup(
        sans("verpackter Schlüssel, 384 Byte", 20, RED).next_to(key, UP, buff=0.15),
        sans("Nonce, 7 Byte", 20, PURPLE).next_to(nonce, UP, buff=0.15),
    )
    total = sans(f"13 + 384 + 7 = {HEADER_BYTES} Byte Kopf", 30, GOLD).move_to(at(0, -0.4))
    scene.play(FadeIn(row), FadeIn(left), FadeIn(right), FadeIn(seven), FadeIn(names))
    scene.play(Write(total))
    return VGroup(row, left, right, seven, names, total)


def one_chunk(scene):
    text = Rectangle(width=2.7, height=0.6, color=ACCENT).set_fill(ACCENT, 0.3)
    tag = Rectangle(width=1.6, height=0.6, color=GOLD).set_fill(GOLD, 0.4)
    row = VGroup(text, tag).arrange(RIGHT, buff=0.1).move_to(at(0, -1.7))
    names = VGroup(
        mono("Hello, JavaCrypt format 1!", 16, ACCENT).next_to(text, UP, buff=0.15),
        sans("Siegel, 16 Byte", 20, GOLD).next_to(tag, DOWN, buff=0.15),
    )
    inside = mono("27 B", 18).move_to(text)
    inside_tag = mono("16 B", 18).move_to(tag)
    result = sans(f"{HEADER_BYTES} + 27 + {TAG_BYTES} = 447 Byte", 34, GOLD).move_to(at(0, -2.9))
    scene.play(FadeIn(row), FadeIn(names), FadeIn(inside), FadeIn(inside_tag))
    scene.play(Write(result))


def play(scene):
    narration = Narration(scene, 7)
    narration.beat(0)
    first_bytes(scene)
    narration.beat(1)
    rest_of_header(scene)
    one_chunk(scene)
    narration.finish()
    clear(scene, 0.5)
