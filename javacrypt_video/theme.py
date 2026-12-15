from manim import *

BG = "#14161c"
PANEL = "#1d212b"
EDGE = "#3a4050"
TEXT = "#e6e9ef"
MUTED = "#8a8f98"
ACCENT = "#58c4dd"
GOLD = "#ffd166"
GREEN = "#83c167"
RED = "#fc6255"
PURPLE = "#c792ea"
MONO = "Monospace"


def mono(text, size=22, color=TEXT, **kwargs):
    return Text(text, font=MONO, font_size=size, color=color, **kwargs)


def sans(text, size=30, color=TEXT, **kwargs):
    return Text(text, font_size=size, color=color, **kwargs)


def at(x, y):
    return np.array([x, y, 0.0])


def heading(title, subtitle=None):
    parts = [sans(title, 42, weight=BOLD)]
    if subtitle:
        parts.append(sans(subtitle, 24, MUTED))
    return VGroup(*parts).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_corner(UL, buff=0.5)


def card(content, color=EDGE, buff=0.25):
    box = SurroundingRectangle(
        content,
        buff=buff,
        corner_radius=0.12,
        color=color,
        fill_color=PANEL,
        fill_opacity=1,
        stroke_width=2,
    )
    return VGroup(box, content)


def table(rows, xs, styles, top, pitch):
    lines = VGroup()
    for r, row in enumerate(rows):
        cells = VGroup()
        for text, x, (make, color, size) in zip(row, xs, styles):
            cell = make(text, size, color)
            cell.move_to(at(x, top - r * pitch), aligned_edge=LEFT)
            cells.add(cell)
        lines.add(cells)
    return lines


def notes(lines, size=24, color=MUTED):
    return VGroup(*[sans(line, size, color) for line in lines]).arrange(
        DOWN, aligned_edge=LEFT, buff=0.18
    )


def show_rows(scene, rows, run_time=0.4, lag=0.25):
    scene.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in rows], lag_ratio=lag))
    scene.wait(run_time)


def clear(scene, pause=0.3):
    if scene.mobjects:
        scene.play(FadeOut(*scene.mobjects), run_time=0.5)
    scene.wait(pause)


def laptop(label, color=ACCENT):
    screen = RoundedRectangle(width=1.6, height=1.0, corner_radius=0.08, color=color)
    screen.set_fill(color, 0.15)
    base = RoundedRectangle(width=2.0, height=0.12, corner_radius=0.05, color=color)
    base.set_fill(color, 0.5).next_to(screen, DOWN, buff=0)
    name = sans(label, 26, color).next_to(base, DOWN, buff=0.15)
    return VGroup(screen, base, name)


def computer(color=MUTED):
    screen = RoundedRectangle(width=0.8, height=0.55, corner_radius=0.06, color=color)
    screen.set_fill(color, 0.12)
    stand = Line(screen.get_bottom(), screen.get_bottom() + DOWN * 0.2, color=color)
    return VGroup(screen, stand)


def file_icon(color=TEXT, scale=1.0):
    page = Rectangle(width=0.6, height=0.8, color=color).set_fill(color, 0.1)
    lines = VGroup(*[Line(LEFT * 0.2, RIGHT * 0.2, color=color, stroke_width=2) for _ in range(3)])
    lines.arrange(DOWN, buff=0.12).move_to(page)
    return VGroup(page, lines).scale(scale)


def lock_icon(color=GOLD, scale=1.0):
    body = RoundedRectangle(width=0.5, height=0.4, corner_radius=0.05, color=color)
    body.set_fill(color, 0.8)
    shackle = Arc(radius=0.17, start_angle=0, angle=PI, color=color, stroke_width=5)
    shackle.next_to(body, UP, buff=-0.01)
    return VGroup(shackle, body).scale(scale)


def key_icon(color=GOLD, scale=1.0):
    ring = Circle(radius=0.16, color=color, stroke_width=5)
    shaft = Line(ring.get_right(), ring.get_right() + RIGHT * 0.6, color=color, stroke_width=5)
    tooth_a = Line(shaft.get_end() + LEFT * 0.08, shaft.get_end() + LEFT * 0.08 + DOWN * 0.14)
    tooth_b = Line(shaft.get_end() + LEFT * 0.25, shaft.get_end() + LEFT * 0.25 + DOWN * 0.1)
    teeth = VGroup(tooth_a, tooth_b).set_color(color).set_stroke(width=5)
    return VGroup(ring, shaft, teeth).scale(scale)


def eye(color=RED, scale=1.0):
    outline = Ellipse(width=0.55, height=0.3, color=color, stroke_width=3)
    return VGroup(outline, Dot(radius=0.07, color=color)).scale(scale)


def byte_cell(text, color, size=20, width=0.62):
    label = mono(text, size, color)
    box = Rectangle(width=max(width, label.width + 0.12), height=0.5, color=color, stroke_width=2)
    box.set_fill(PANEL, 1)
    return VGroup(box, label)


def chip(text, color=ACCENT, size=26):
    return card(sans(text, size, color), color=color, buff=0.2)
