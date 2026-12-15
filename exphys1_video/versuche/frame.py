"""Gemeinsamer Rahmen der Versuchsvideos: vier Schritte und Erklärtext, der neben der Animation läuft."""

from manim import *

from exphys1_video.theme import *

STEPS = ["Aufbau", "Durchführung", "Beobachtung", "Erklärung"]
MAX_SECONDS = 120.0


class Steps:
    """Zeile mit den vier Schritten unter der Überschrift, der aktuelle Schritt ist hervorgehoben."""

    def __init__(self, scene, head, fixed=False):
        self.scene = scene
        self.fixed = fixed
        self.pills = []
        for name in STEPS:
            label = sans(name, 20, MUTED)
            box = RoundedRectangle(
                corner_radius=0.1,
                width=label.width + 0.4,
                height=label.height + 0.24,
                color=EDGE,
                fill_color=PANEL,
                fill_opacity=0.4,
                stroke_width=2,
            ).move_to(label)
            self.pills.append(VGroup(box, label))
        self.row = VGroup(*self.pills).arrange(RIGHT, buff=0.15)
        self.row.next_to(head, DOWN, buff=0.2).align_to(head, LEFT)
        if fixed:
            scene.add_fixed_in_frame_mobjects(self.row)
        scene.play(FadeIn(self.row), run_time=0.5)

    def go(self, index):
        moves = []
        for k, (box, label) in enumerate(self.pills):
            active = k == index
            moves.append(
                box.animate.set_fill(C_L if active else PANEL, 0.9 if active else 0.4).set_stroke(
                    C_L if active else EDGE
                )
            )
            moves.append(label.animate.set_color(BG if active else MUTED))
        self.scene.play(*moves, run_time=0.4)


def beat(scene, say, text, clock=None, speed=1.0, minimum=0.0):
    """Zeigt den Erklärtext und lässt dabei die Animation laufen. Dauer: das Längere von beiden."""
    span = max(say.show(text), minimum)
    if clock is not None and clock.now() < clock.duration - 1e-3:
        start = clock.now()
        target = min(clock.duration, start + span * speed)
        clock.run(scene, target, speed)
        span -= (target - start) / speed
    if span > 0.01:
        scene.wait(span)
