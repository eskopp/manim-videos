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
    card,
    clear,
    lock_icon,
    mono,
    sans,
)

FILES = [
    ("empty.jcrypt", "empty.plain"),
    ("short.jcrypt", "short.plain"),
    ("exact.jcrypt", "exact.plain"),
    ("chunks.jcrypt", "chunks.plain"),
]


def folder(name, rows, color):
    title = mono(name, 20, color)
    lines = VGroup(*[mono(r, 18, TEXT) for r in rows]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
    return card(VGroup(title, lines).arrange(DOWN, aligned_edge=LEFT, buff=0.25), color=color)


def play(scene):
    narration = Narration(scene, 10)
    narration.beat(0)
    rows = [f"{a}   {b}" for a, b in FILES] + ["public.pem   private.pkcs8.b64"]
    v1 = folder("compat/v1/", rows, ACCENT).move_to(at(-2.6, 0.4))
    padlock = lock_icon(GOLD, 0.9).next_to(v1, RIGHT, buff=0.4).align_to(v1, UP)
    note = sans("der Schlüssel schützt nichts, er ist nur für Tests", 22, GOLD).move_to(
        at(-2.6, -2.4)
    )
    promise = sans("Jede Version liest alle älteren Formate", 34, GREEN).move_to(at(0, 3.1))
    scene.play(Write(promise))
    scene.play(FadeIn(v1))
    scene.play(FadeIn(padlock), FadeIn(note))

    test = card(mono("FormatCompatibilityTest", 20, GREEN), color=GREEN).move_to(at(4.2, 1.6))
    arrow = Arrow(test.get_left(), v1.get_right() + UP * 0.9, buff=0.2, color=MUTED)
    verdict = sans("entschlüsseln und mit dem\nerwarteten Text vergleichen", 22, MUTED).next_to(
        test, DOWN, buff=0.3
    )
    future = folder("compat/v2/", ["neue Dateien", "neuer Test-Schlüssel"], EDGE).move_to(
        at(4.2, -1.0)
    )
    keep = sans("v1 bleibt für immer unverändert", 22, RED).next_to(future, DOWN, buff=0.3)
    scene.play(FadeIn(test), GrowArrow(arrow), FadeIn(verdict))
    scene.play(FadeIn(future))
    scene.play(FadeIn(keep))
    narration.finish()
    clear(scene, 0.5)
