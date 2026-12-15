from manim import *

from exphys1_video.theme import *


def play(scene):
    head = heading("Versuch 3: Der schwebende Kreisel", "angekündigt, im Hörsaal nicht gelungen")
    scene.play(FadeIn(head))
    note = tag("nicht gezeigt", C_NOTE)
    note.to_edge(UP, buff=0.4).to_edge(RIGHT, buff=0.5)
    scene.play(FadeIn(note))

    lines = (
        paragraph(
            [
                "Der Dozent erwähnte einen Kreisel, den man in einem Magnetfeld schweben lassen kann.",
                "Er sagte: Die Anordnung muss sehr sauber stehen, mit der Fläche parallel zum Boden.",
                "Dann kann man einen symmetrischen, drehmomentfreien Kreisel schön schweben sehen.",
            ],
            30,
            TEXT,
        )
        .next_to(head, DOWN, buff=0.7)
        .align_to(head, LEFT)
    )
    scene.play(LaggedStart(*[FadeIn(line, shift=RIGHT * 0.2) for line in lines], lag_ratio=0.6))
    scene.wait(10)

    result = (
        paragraph(
            [
                "Im Hörsaal klappte der Versuch nicht: Das Magnetfeld war nicht gleichmäßig genug.",
                "Der Dozent nannte das ein Spiel für Weihnachten, nicht teuer, aber man kann den",
                "ganzen Tag damit verbringen, es zu justieren.",
                "Eine physikalische Erklärung gab es in der Vorlesung nicht.",
            ],
            30,
            TEXT,
        )
        .next_to(lines, DOWN, buff=0.6)
        .align_to(lines, LEFT)
    )
    scene.play(LaggedStart(*[FadeIn(line, shift=RIGHT * 0.2) for line in result], lag_ratio=0.6))
    scene.wait(12)

    link = box = card(
        paragraph(
            [
                "Was zum Thema gehört: Ein schwebender symmetrischer Kreisel ist, wie der Kreisel auf der",
                "Spitze, näherungsweise drehmomentfrei gelagert. Er würde nutieren, wenn man ihn anstößt.",
                "Dieses Video zeigt den Versuch deshalb nicht und erfindet keine Erklärung dazu.",
            ],
            26,
            MUTED,
        ),
        color=C_NOTE,
    ).to_edge(DOWN, buff=0.5)
    scene.play(FadeIn(link))
    scene.wait(12)
    clear(scene)
