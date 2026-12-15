from manim import *

from exphys1_video.theme import *


def play(scene):
    head = heading("Das Wackelholz", "gezeigt, nicht erklärt")
    scene.play(FadeIn(head))
    note = tag("nicht erklärt", C_NOTE)
    note.to_edge(UP, buff=0.4).to_edge(RIGHT, buff=0.5)
    scene.play(FadeIn(note))
    lines = (
        paragraph(
            [
                "Am Ende der Stunde zeigte der Dozent noch ein Wackelholz.",
                "Es gab dazu in der Vorlesung keine Erklärung und keine Rechnung.",
                "Dieses Video erfindet deshalb keine Erklärung und zeigt keine Simulation dazu.",
            ],
            30,
            TEXT,
        )
        .next_to(head, DOWN, buff=0.7)
        .align_to(head, LEFT)
    )
    scene.play(LaggedStart(*[FadeIn(line, shift=RIGHT * 0.2) for line in lines], lag_ratio=0.6))
    scene.wait(10)
    clear(scene)
