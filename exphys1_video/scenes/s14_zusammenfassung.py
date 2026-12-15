from manim import *

from exphys1_video.theme import *


def table(rows, widths, size=24):
    lines = VGroup()
    for k, row in enumerate(rows):
        color = C_L if k == 0 else TEXT
        cells = VGroup()
        for text, width in zip(row, widths):
            cell = sans(text, size, color, weight=BOLD if k == 0 else NORMAL)
            cell.set_width(min(cell.width, width))
            cells.add(cell)
        lines.add(cells)
    for cells in lines:
        x = 0.0
        for cell, width in zip(cells, widths):
            cell.move_to(at(x, 0)).align_to(at(x, 0), LEFT)
            x += width + 0.3
    lines.arrange(DOWN, aligned_edge=LEFT, buff=0.32)
    for cells in lines:
        x = 0.0
        for cell, width in zip(cells, widths):
            cell.align_to(lines[0][0], LEFT).shift(RIGHT * x)
            x += width + 0.3
    return lines


def play(scene):
    head = heading("Zusammenfassung: Kreisel", "Was du mitnehmen sollst")
    scene.play(FadeIn(head))
    rows = [
        ("Bewegung", "Ursache", "Merkmal"),
        ("Eigenrotation", "Anwerfen", "liefert den Drehimpuls L"),
        ("Präzession", "Drehmoment M ⊥ L", "Figurenachse wandert um die Vertikale"),
        ("Nutation", "Anstoß, kein Drehmoment", "Figurenachse nickt um L"),
    ]
    first = table(rows, [3.2, 4.0, 5.4]).next_to(head, DOWN, buff=0.6).align_to(head, LEFT)
    scene.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in first], lag_ratio=0.4))
    scene.wait(6)
    law = formula("\\omega_P=\\frac{M}{I\\,\\omega}", C_NOTE, 1.3).next_to(first, DOWN, buff=0.7)
    valid = sans("gilt für schnelle Eigenrotation, ω_P ≪ ω, M senkrecht zu L", 24, MUTED)
    valid.next_to(law, DOWN, buff=0.3).align_to(first, LEFT)
    law.align_to(first, LEFT)
    scene.play(FadeIn(law), FadeIn(valid))
    scene.wait(8)
    clear(scene)

    head = heading("Zusammenfassung: Freie Achsen", "Hauptachsen a, b, c mit I_a < I_b < I_c")
    scene.play(FadeIn(head))
    rows = [
        ("Drehachse", "Ergebnis", "Warum"),
        ("a (kleinstes I)", "stabil", "kleine Störungen schwingen"),
        ("c (größtes I)", "stabil", "kleine Störungen schwingen"),
        ("b (mittleres I)", "instabil", "Störungen wachsen zunächst exponentiell"),
    ]
    second = table(rows, [3.2, 2.4, 7.0]).next_to(head, DOWN, buff=0.6).align_to(head, LEFT)
    scene.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in second], lag_ratio=0.4))
    scene.wait(6)
    corrections = (
        card(
            paragraph(
                [
                    "Korrekturen gegenüber der Tafel:",
                    "M ist senkrecht zu L, nicht parallel. Der kardanische Kreisel ist nicht kräftefrei.",
                    "Die mittlere Achse stellt sich nicht dauerhaft auf die a-Achse ein.",
                    "Die Nutation der Erdachse hat als Hauptanteil rund 18,6 Jahre.",
                ],
                24,
                TEXT,
            ),
            color=C_WARN,
        )
        .next_to(second, DOWN, buff=0.6)
        .align_to(second, LEFT)
    )
    scene.play(FadeIn(corrections))
    scene.wait(12)
    clear(scene)

    head = heading(
        "Zusammenfassung: Elastizität", "Zusammenhänge für isotrope Körper, kleine Verformung"
    )
    scene.play(FadeIn(head))
    rows = [
        ("Größe", "Gleichung", "Hinweis"),
        ("Zugspannung", "σ = F/A = E ε", "F senkrecht zur Fläche"),
        ("Poissonzahl", "μ = −(ΔD/D)/(ΔL/L)", "dünner beim Dehnen"),
        ("Schubspannung", "τ = F/A = G α", "F tangential zur Fläche"),
        ("Kompressibilität", "κ = 1/K = 3(1−2μ)/E", "Volumen unter Druck"),
        ("Beziehungen", "G = E/(2(1+μ))", "K = E/(3(1−2μ))"),
    ]
    third = table(rows, [3.4, 4.6, 4.6]).next_to(head, DOWN, buff=0.6).align_to(head, LEFT)
    scene.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in third], lag_ratio=0.4))
    scene.wait(10)
    clear(scene)

    end = VGroup(
        sans("Ende", 54, TEXT, weight=BOLD),
        sans("Alle Bilder wurden mit Manim gezeichnet und gerechnet.", 26, MUTED),
    ).arrange(DOWN, buff=0.4)
    scene.play(FadeIn(end))
    scene.wait(4)
    scene.play(FadeOut(end))
