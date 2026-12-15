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
    card,
    clear,
    mono,
    sans,
)

SIZE = 15


def open_tip(end, direction, size=0.2):
    d = direction / np.linalg.norm(direction)
    left = rotate_vector(-d, 28 * DEGREES) * size
    right = rotate_vector(-d, -28 * DEGREES) * size
    return VGroup(
        Line(end, end + left, color=MUTED, stroke_width=2),
        Line(end, end + right, color=MUTED, stroke_width=2),
    )


def uses(start, end):
    line = DashedLine(start, end, dash_length=0.1, color=MUTED, stroke_width=2)
    return VGroup(line, open_tip(end, end - start))


def tag(text, point, color=TEXT, size=14):
    label = mono(text, size, color).move_to(point)
    return VGroup(BackgroundRectangle(label, color=BG, fill_opacity=1, buff=0.05), label)


def class_box(name, members=(), size=SIZE):
    header = mono(name, size + 3, TEXT, weight=BOLD)
    top = Rectangle(width=header.width + 0.5, height=header.height + 0.3)
    parts = [top, header]
    if members:
        body = VGroup(*[mono(m, size, MUTED) for m in members]).arrange(
            DOWN, aligned_edge=LEFT, buff=0.08
        )
        width = max(header.width, body.width) + 0.5
        top = Rectangle(width=width, height=header.height + 0.3)
        bottom = Rectangle(width=width, height=body.height + 0.3)
        bottom.set_fill(PANEL, 1).set_stroke(EDGE, 2).next_to(top, DOWN, buff=0)
        body.move_to(bottom.get_left() + RIGHT * 0.25, aligned_edge=LEFT)
        parts = [top, header, bottom, body]
    top.set_fill(PANEL, 1).set_stroke(EDGE, 2)
    header.move_to(top)
    return VGroup(*parts)


def building_blocks(scene):
    commands = class_box(
        "Commands",
        [
            "~genKeys(args, force)",
            "~encrypt(args, force)",
            "~decrypt(args, force)",
            "~copy(args, force)",
        ],
    ).move_to(at(0, 1.9))
    cipher = class_box(
        "HybridCipher", ["+encrypt(in, out, key)", "+decrypt(in, out, key)"]
    ).move_to(at(-4.4, -1.2))
    keys = class_box(
        "PemKeys", ["+generate(): KeyPair", "+readPublic(file)", "+readPrivate(file)"]
    ).move_to(at(0, -1.2))
    files = class_box("FileProcessor", ["+process(src, dst, op)"]).move_to(at(4.4, -1.2))
    blocks = [cipher, keys, files]
    roles = [
        sans("verschlüsselt einen\nDatenstrom", 20, MUTED),
        sans("liest und schreibt\nSchlüsseldateien", 20, MUTED),
        sans("aus einer Datei wird\neine andere, nie halbfertig", 20, MUTED),
    ]
    for role, block in zip(roles, blocks):
        role.next_to(block, DOWN, buff=0.25)
    arrows = [
        uses(commands.get_bottom() + RIGHT * 0.4 * i, block.get_top())
        for i, block in zip((-1, 0, 1), blocks)
    ]
    stranger = sans("Die drei Bausteine kennen sich nicht", 26, GOLD).move_to(at(0, -3.5))

    scene.play(FadeIn(commands))
    scene.play(LaggedStart(*[FadeIn(b) for b in blocks], lag_ratio=0.3))
    scene.play(LaggedStart(*[FadeIn(r) for r in roles], lag_ratio=0.3))
    scene.play(*[Create(a) for a in arrows])
    return stranger


PARTICIPANTS = ["Commands", "PemKeys", "FileProcessor", "HybridCipher"]
XS = [-4.8, -1.6, 1.6, 4.8]
MESSAGES = [
    (0, 1, "readPublic(pub.key)", False),
    (1, 0, "PublicKey", True),
    (0, 2, "process(in, out, force, op)", False),
    (2, 2, "legt temp-Datei an", False),
    (2, 3, "encrypt(in, tmp, key)", False),
    (3, 2, "Stück für Stück geschrieben", True),
    (2, 2, "temp-Datei wird zur Ausgabe", False),
]


def message(x1, x2, y, text, dashed):
    if x1 == x2:
        out = at(x1 + 0.6, y)
        loop = VGroup(
            Line(at(x1, y), out, color=MUTED, stroke_width=2),
            Line(out, out + DOWN * 0.3, color=MUTED, stroke_width=2),
            Arrow(
                out + DOWN * 0.3,
                at(x1, y - 0.3),
                buff=0,
                color=MUTED,
                stroke_width=2,
                tip_length=0.15,
            ),
        )
        label = mono(text, 14, TEXT).move_to(at(x1 + 0.8, y - 0.15), aligned_edge=LEFT)
        return VGroup(loop, label)
    start, end = at(x1, y), at(x2, y)
    arrow = (
        uses(start, end)
        if dashed
        else Arrow(start, end, buff=0, color=ACCENT, stroke_width=2.5, tip_length=0.18)
    )
    return VGroup(arrow, tag(text, at((x1 + x2) / 2, y + 0.2)))


def run_sequence(scene):
    title = sans("Ein Lauf von -encrypt", 28, MUTED).move_to(at(-4.2, 3.4))
    boxes = [class_box(name, [], 14).move_to(at(x, 2.55)) for name, x in zip(PARTICIPANTS, XS)]
    lines = [
        DashedLine(at(x, 2.25), at(x, -2.6), dash_length=0.12, color=EDGE, stroke_width=1.5)
        for x in XS
    ]
    scene.play(FadeIn(title), LaggedStart(*[FadeIn(b) for b in boxes], lag_ratio=0.1))
    scene.play(*[Create(line) for line in lines])
    shown = []
    for i, (a, b, text, dashed) in enumerate(MESSAGES):
        item = message(XS[a], XS[b], 1.7 - i * 0.55, text, dashed)
        scene.play(FadeIn(item), run_time=0.5)
        shown.append(item)
        scene.wait(0.3)
    return shown


def failure_path(scene):
    fault = card(
        VGroup(
            sans("Fehler irgendwo auf dem Weg?", 24, RED),
            sans("temp-Datei löschen, Ausgabe bleibt, wie sie war", 24, GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15),
        color=RED,
    ).move_to(at(0, -3.3))
    scene.play(FadeIn(fault, shift=UP * 0.2))


def play(scene):
    narration = Narration(scene, 9)
    narration.beat(0)
    stranger = building_blocks(scene)
    scene.play(FadeIn(stranger))
    narration.beat(1)
    clear(scene)
    run_sequence(scene)
    failure_path(scene)
    narration.finish()
    clear(scene, 0.5)
