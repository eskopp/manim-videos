from manim import *

from javacrypt_video.aes_round import add_round_key, mix_columns, shift_rows, sub_bytes
from javacrypt_video.data import AVALANCHE_BITS, AVALANCHE_IN, AVALANCHE_OUT
from javacrypt_video.narration import Narration
from javacrypt_video.theme import (
    ACCENT,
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
    mono,
    sans,
)

LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
FREQUENCY = [
    6.51, 1.89, 3.06, 5.08, 17.40, 1.66, 3.01, 4.76, 7.55, 0.27, 1.21, 3.44, 2.53,
    9.78, 2.51, 0.79, 0.02, 7.00, 7.27, 6.15, 4.35, 0.67, 1.89, 0.03, 0.04, 1.13,
]  # fmt: skip
STEP = TAU / 26


def symmetric(scene):
    left = key_icon(GOLD, 1.6).move_to(at(-2.2, 0.6))
    right = key_icon(GOLD, 1.6).move_to(at(2.2, 0.6))
    equals = sans("=", 64).move_to(at(0, 0.6))
    names = VGroup(sans("du", 26, ACCENT).next_to(left, DOWN, buff=0.4), sans("ich", 26, GREEN))
    names[1].next_to(right, DOWN, buff=0.4)
    label = sans("symmetrisch: derselbe Schlüssel zum Ver- und Entschlüsseln", 30, MUTED)
    label.move_to(at(0, -1.6))
    scene.play(FadeIn(left, shift=RIGHT), FadeIn(right, shift=LEFT), FadeIn(equals))
    scene.play(FadeIn(names), FadeIn(label))


def ring(center, radius, color):
    letters = [
        sans(ch, 22, color).move_to(center + radius * at(np.sin(i * STEP), np.cos(i * STEP)))
        for i, ch in enumerate(LETTERS)
    ]
    return VGroup(*letters)


def caesar(scene):
    center = at(-3.4, 0.2)
    circles = VGroup(*[Circle(radius=r, color=EDGE).move_to(center) for r in (2.45, 1.85, 1.25)])
    outer = ring(center, 2.15, GOLD)
    inner = ring(center, 1.55, ACCENT)
    key = sans("Schlüssel: 3", 26, GOLD).move_to(center)
    scene.play(Create(circles), FadeIn(inner), FadeIn(outer), FadeIn(key))
    scene.play(Rotate(outer, angle=3 * STEP, about_point=center), run_time=1.6)
    plain = mono("HALLO", 34, ACCENT)
    arrow = Arrow(LEFT * 0.5, RIGHT * 0.5, buff=0, color=MUTED)
    coded = mono("KDOOR", 34, GOLD)
    word = VGroup(plain, arrow, coded).arrange(RIGHT, buff=0.3).move_to(at(-3.4, -3.15))
    scene.play(FadeIn(word))


def grid(values, center, cell, size):
    cells = VGroup()
    for index, value in enumerate(values):
        col, row = divmod(index, 4)
        position = center + at((col - 1.5) * cell, (1.5 - row) * cell)
        box = Square(cell, color=EDGE).set_fill(PANEL, 1).move_to(position)
        cells.add(VGroup(box, mono(f"{value:02x}", size, TEXT).move_to(position)))
    return cells


def retext(cells, values, size=20):
    moves = []
    for cell, value in zip(cells, values):
        target = mono(f"{value:02x}", size, GOLD).move_to(cell[0])
        moves.append(Transform(cell[1], target))
    return moves


def aes(scene):
    state = list(b"Hello, JavaCrypt")
    key = list(range(16))
    after_sub = sub_bytes(state)
    after_shift = shift_rows(after_sub)
    after_mix = mix_columns(after_shift)
    after_key = add_round_key(after_mix, key)
    cells = grid(state, at(-4.2, 0.6), 0.8, 20)
    key_cells = grid(key, at(5.3, -1.9), 0.45, 13)
    titles = ["Felder ersetzen", "Zeilen verschieben", "Spalten mischen", "Schlüssel einrechnen"]
    steps = VGroup(*[sans(f"{i + 1}  {t}", 28, MUTED) for i, t in enumerate(titles)])
    steps.arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(at(1.9, 0.6))
    counter = sans("Runde 1 von 14", 26, ACCENT).move_to(at(-4.2, -1.3))
    note = sans("die ersten 16 Bytes von Hello, JavaCrypt", 20, MUTED).move_to(at(-4.2, -1.9))
    scene.play(FadeIn(cells), FadeIn(steps), FadeIn(counter), FadeIn(note))
    for number, values in enumerate([after_sub, after_shift, after_mix, after_key]):
        if number == 3:
            scene.play(
                FadeIn(key_cells),
                FadeIn(sans("Schlüssel", 20, MUTED).next_to(key_cells, UP, buff=0.15)),
            )
        scene.play(steps[number].animate.set_color(GOLD), run_time=0.4)
        scene.play(*retext(cells, values), run_time=1.2)
        scene.wait(0.4)
    final = sans("Runde 14 von 14", 26, ACCENT).move_to(counter)
    scene.play(Transform(counter, final), run_time=1.2)


def avalanche(scene):
    labels = VGroup(sans("Eingabe", 24, MUTED), sans("Ausgabe", 24, MUTED))
    labels[0].move_to(at(-5.6, 1.5))
    labels[1].move_to(at(-5.6, -0.7))
    inputs = [
        mono(text, 30).move_to(at(-1.8, 1.9 - 0.8 * i)) for i, text in enumerate(AVALANCHE_IN)
    ]
    inputs[1][0].set_color(GOLD)
    outputs = [
        mono(text, 24, ACCENT).move_to(at(1.0, -0.3 - 0.7 * i))
        for i, text in enumerate(AVALANCHE_OUT)
    ]
    for index, (a, b) in enumerate(zip(*AVALANCHE_OUT)):
        if a != b:
            outputs[1][index].set_color(RED)
    arrow = Arrow(at(-1.8, 0.7), at(-1.8, 0.1), buff=0, color=MUTED)
    cipher = sans("AES-256", 24, MUTED).next_to(arrow, RIGHT, buff=0.2)
    count = sans(f"{AVALANCHE_BITS} von 128 Bit sind anders", 34, GOLD).move_to(at(0, -2.2))
    space = sans("2²⁵⁶ ≈ 1,16 · 10⁷⁷ mögliche Schlüssel, eine Zahl mit 78 Stellen", 26, MUTED)
    space.move_to(at(0, -3.1))
    scene.play(FadeIn(labels), FadeIn(inputs[0]))
    scene.play(FadeIn(inputs[1]))
    scene.play(GrowArrow(arrow), FadeIn(cipher))
    scene.play(FadeIn(outputs[0]), FadeIn(outputs[1]))
    scene.play(Write(count))
    scene.play(FadeIn(space))


def play(scene):
    narration = Narration(scene, 2)
    narration.beat(0)
    symmetric(scene)
    clear(scene)
    caesar(scene)
    narration.beat(1)
    clear(scene)
    aes(scene)
    clear(scene)
    avalanche(scene)
    narration.finish()
    clear(scene, 0.5)
