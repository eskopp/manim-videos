"""Kleine Helfer für alle Abschnitte."""

from manim import *

from claus_video.theme import *


def clear_all(tl, keep=(), run_time=0.8):
    gone = [m for m in tl.scene.mobjects if not any(m is k for k in keep)]
    if gone:
        tl.play(*[FadeOut(m) for m in gone], run_time=run_time)


def legend(entries, size=24, gap=0.18):
    """Farbpunkt plus Text je Zeile, linksbündig untereinander."""
    rows = []
    for color, text in entries:
        rows.append(
            VGroup(Dot(radius=0.1, color=color), sans(text, size)).arrange(RIGHT, buff=0.18)
        )
    return VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=gap)
