from manim import *

from javacrypt_video.narration import Narration
from javacrypt_video.theme import (
    ACCENT,
    GOLD,
    GREEN,
    MUTED,
    RED,
    at,
    card,
    clear,
    key_icon,
    lock_icon,
    mono,
    notes,
    sans,
)


def play(scene):
    narration = Narration(scene, 11)
    narration.beat(0)
    title = sans("Die Ehrlichkeit", 40, GOLD).move_to(at(0, 3.0))
    limits = card(
        notes(
            [
                "Ein Schulprojekt, nie geprüft",
                "Der private Schlüssel hat kein Passwort",
            ],
            28,
            RED,
        ),
        color=RED,
    ).move_to(at(0, 0.7))
    scene.play(Write(title))
    scene.play(FadeIn(limits, shift=UP * 0.2))

    narration.beat(1)
    scene.play(FadeOut(limits), FadeOut(title))
    parts = VGroup(
        VGroup(key_icon(GOLD, 1.6), sans("ein Schlüssel\nfür die Daten", 26, GOLD)),
        VGroup(lock_icon(ACCENT, 2.0), sans("ein Briefkasten\nfür den Schlüssel", 26, ACCENT)),
        VGroup(mono("16 B", 34, GREEN), sans("ein Siegel für\njede Veränderung", 26, GREEN)),
    )
    for part in parts:
        part.arrange(DOWN, buff=0.4)
    parts.arrange(RIGHT, buff=1.0).move_to(at(0, 0.6))
    scene.play(LaggedStart(*[FadeIn(p, shift=UP * 0.3) for p in parts], lag_ratio=0.5))
    try_it = card(
        mono("java -jar JavaCrypt.jar -encrypt pub.key secret.txt secret.enc", 20),
        color=MUTED,
    ).move_to(at(0, -2.2))
    links = (
        VGroup(
            mono("javacrypt.erikskopp.de", 22, ACCENT),
            mono("github.com/eskopp/JavaCrypt", 22, ACCENT),
        )
        .arrange(RIGHT, buff=0.8)
        .move_to(at(0, -3.4))
    )
    scene.play(FadeIn(try_it), FadeIn(links))

    thanks = sans("Danke fürs Zuschauen", 44, GOLD).move_to(at(0, 3.0))
    scene.play(Write(thanks))
    narration.finish(1.5)
    clear(scene, 0.5)
