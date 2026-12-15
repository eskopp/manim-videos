from manim import *

from javacrypt_video.theme import EDGE, GOLD, GREEN, MUTED, PANEL, RED, at, mono


class Terminal:
    PITCH = 0.36

    def __init__(self, title="bash", width=12.6, height=5.0, size=19, center=DOWN * 0.25):
        self.size = size
        self.char = size * 0.0078
        self.row = 0
        self.lines = []
        self.window = RoundedRectangle(
            width=width,
            height=height,
            corner_radius=0.15,
            fill_color=PANEL,
            fill_opacity=1,
            stroke_color=EDGE,
            stroke_width=2,
        ).move_to(center)
        dots = VGroup(*[Dot(radius=0.06, color=c) for c in (RED, GOLD, GREEN)])
        dots.arrange(RIGHT, buff=0.12).move_to(
            self.window.get_corner(UL) + RIGHT * 0.5 + DOWN * 0.3
        )
        label = mono(title, 15, MUTED).move_to(self.window.get_top() + DOWN * 0.3)
        self.chrome = VGroup(self.window, dots, label)
        self.left = self.window.get_left()[0] + 0.4
        self.top = self.window.get_top()[1] - 0.8
        self.capacity = int((height - 1.1) / self.PITCH) + 1

    def _line(self, text, indent=0, **kwargs):
        if self.row >= self.capacity:
            raise ValueError("terminal is full")
        line = mono(text, self.size, **kwargs)
        x = self.left + indent * self.char
        line.move_to(at(x, self.top - self.row * self.PITCH), aligned_edge=LEFT)
        self.row += 1
        self.lines.append(line)
        return line

    def cmd(self, command):
        return self._line("$ " + command, t2c={"$": GREEN})

    def out(self, text, colors=None):
        indent = len(text) - len(text.lstrip(" "))
        return self._line(text.lstrip(" "), indent=indent, t2c=colors or {})

    def note(self, line, text, color=GOLD):
        note = mono(text, 16, color)
        note.move_to(
            at(self.window.get_right()[0] - 0.35, line.get_center()[1]), aligned_edge=RIGHT
        )
        self.lines.append(note)
        return note

    def clear(self):
        fades = [FadeOut(line) for line in self.lines]
        self.lines = []
        self.row = 0
        return fades
