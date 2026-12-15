from manim import *

from exphys1_video.theme import *


def play(scene):
    title = sans("Kreisel, freie Achsen und Elastizität", 54, weight=BOLD)
    sub = sans("Lernvideo zur Experimentalphysik-1-Vorlesung vom 15. Dezember 2026", 30, MUTED)
    who = sans("Prof. Dr. Jörg Kröger, TU Ilmenau, Wintersemester 2026/27", 26, MUTED)
    block = VGroup(title, sub, who).arrange(DOWN, buff=0.35)
    scene.play(FadeIn(title, shift=UP * 0.3), run_time=1.2)
    scene.play(FadeIn(sub), FadeIn(who), run_time=1.0)
    scene.wait(3)
    note = paragraph(
        [
            "Alle Bilder sind in diesem Video gerechnet und gezeichnet.",
            "Es gibt keine Originalfotos, keine Originalvideos und keinen Ton.",
            "Alle Erklärungen stehen als Text im Bild.",
        ],
        26,
        MUTED,
    ).next_to(block, DOWN, buff=0.8)
    scene.play(FadeIn(note))
    scene.wait(reading_time(" ".join(["x"] * 36)))
    clear(scene)

    head = heading("Was dich erwartet", "Die Versuche der Vorlesung und was dahinter steckt")
    steps = [
        ("1", "Drehimpuls und Drehmoment", "Warum ein Kreisel seitlich ausweicht"),
        ("2", "Der freie Kreisel", "Kreisel auf der Spitze, Nutation, Farbscheibe"),
        ("3", "Der kardanische und der schwere Kreisel", "Fahrradrad, Kinderkreisel, Präzession"),
        (
            "4",
            "Stabilität freier Drehachsen",
            "Der Quader, die drei Hauptachsen, die mittlere Achse",
        ),
        ("5", "Kreisel unter Zwang", "Drehbare Plattform und Kreiselkompass"),
        ("6", "Die Erde als Kreisel", "Äquatorwulst, Präzession, Nutation"),
        ("7", "Elastizität", "Hookesches Gesetz, Querkontraktion, Kompression, Scherung"),
    ]
    rows = VGroup()
    for number, name, detail in steps:
        badge = sans(number, 30, C_L, weight=BOLD)
        text = VGroup(sans(name, 30, TEXT), sans(detail, 22, MUTED)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.06
        )
        rows.add(VGroup(badge, text).arrange(RIGHT, buff=0.35, aligned_edge=UP))
    rows.arrange(DOWN, aligned_edge=LEFT, buff=0.16).next_to(head, DOWN, buff=0.35).align_to(
        head, LEFT
    )
    scene.play(FadeIn(head))
    scene.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows], lag_ratio=0.35))
    scene.wait(8)
    clear(scene)

    head = heading("Zeichensprache", "Dieselbe Farbe bedeutet im ganzen Video dieselbe Größe")
    entries = [
        (C_L, "L  Drehimpuls"),
        (C_W, "ω  Winkelgeschwindigkeit"),
        (C_M, "M  Drehmoment"),
        (C_DL, "dL  Änderung des Drehimpulses"),
        (C_G, "m g  Gewichtskraft"),
        (C_R, "r  Hebelarm"),
        (C_FIG, "Figurenachse"),
        (C_WP, "ω_P  Präzessionskreisfrequenz"),
    ]
    legend_block = legend(entries, 28).next_to(head, DOWN, buff=0.5).align_to(head, LEFT)
    axes_note = VGroup(
        sans("Hauptachsen", 28, TEXT),
        sans("a: kleinstes Trägheitsmoment I_a", 24, C_A),
        sans("b: mittleres Trägheitsmoment I_b", 24, C_B),
        sans("c: größtes Trägheitsmoment I_c", 24, C_C),
    ).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    tags = VGroup(
        VGroup(
            tag("Modell", C_NOTE),
            sans("zusätzliches didaktisches Modell, nicht aus der Vorlesung", 22, MUTED),
        ),
        VGroup(
            tag("Literatur", C_NOTE),
            sans("Zahlenwert oder Aussage aus der Fachliteratur", 22, MUTED),
        ),
        VGroup(
            tag("nicht gezeigt", C_NOTE),
            sans("angekündigt, aber im Hörsaal nicht gelungen", 22, MUTED),
        ),
    )
    for item in tags:
        item.arrange(RIGHT, buff=0.3)
    tags.arrange(DOWN, aligned_edge=LEFT, buff=0.25)
    right = (
        VGroup(axes_note, tags).arrange(DOWN, aligned_edge=LEFT, buff=0.6).to_edge(RIGHT, buff=0.7)
    )
    right.shift(UP * 0.3)
    scene.play(FadeIn(head), FadeIn(legend_block))
    scene.wait(4)
    scene.play(FadeIn(right))
    scene.wait(10)
    scene.play(FadeOut(legend_block), FadeOut(right))
    rule = (
        paragraph(
            [
                "Vektoren sind fett gedruckt oder mit Pfeil gezeichnet.",
                "Der Trägheitstensor heißt I, die Hauptträgheitsmomente heißen I_a, I_b, I_c.",
                "In der Stabilitätsanalyse stehen A, B, C für Verhältnisse von Trägheitsmomenten.",
                "Beim Kreisel unter Zwang heißen die Achsen A (Figur), B (drehbar) und C (Plattform).",
            ],
            26,
            TEXT,
        )
        .next_to(head, DOWN, buff=0.8)
        .align_to(head, LEFT)
    )
    scene.play(FadeIn(rule))
    scene.wait(11)
    clear(scene)
