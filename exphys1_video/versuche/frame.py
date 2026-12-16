"""Gemeinsamer Rahmen der Versuchsvideos mit festen Bildbereichen.

Jedes Element liegt in genau einem Bereich, die Bereiche überschneiden sich nicht. So können
Titel, Seitenleiste, Bühne und Erklärtext sich nicht überlappen. tools/check_versuche.py prüft das.
"""

import numpy as np
from manim import *

from exphys1_video.theme import *

STEPS = ["Aufbau", "Durchführung", "Beobachtung", "Erklärung"]
MAX_SECONDS = 180.0
SPEECH_WORDS_PER_SECOND = 2.2

# (links, rechts, unten, oben) im Bildkoordinatensystem von Manim (Bild: 14,22 x 8)
ZONES = {
    "head": (-6.9, 2.9, 2.55, 3.85),
    "steps": (-6.9, 2.9, 1.9, 2.5),
    "stage": (-6.9, 2.9, -2.4, 1.85),
    "side": (3.2, 6.9, -2.4, 3.85),
    "note": (-6.9, 6.9, -3.9, -2.5),
}
STAGE_CENTER = np.array([-2.0, -0.275, 0.0])
NOTE_LINES = 2


def box_of(mob):
    return (mob.get_left()[0], mob.get_right()[0], mob.get_bottom()[1], mob.get_top()[1])


def inside(box, zone, tolerance=0.02):
    left, right, bottom, top = box
    zl, zr, zb, zt = ZONES[zone] if isinstance(zone, str) else zone
    return (
        left >= zl - tolerance
        and right <= zr + tolerance
        and bottom >= zb - tolerance
        and top <= zt + tolerance
    )


def intersects(a, b, margin=0.0):
    return min(a[1], b[1]) - max(a[0], b[0]) > margin and min(a[3], b[3]) - max(a[2], b[2]) > margin


def stage_view(scene, phi, theta, zoom=1.0, target=STAGE_CENTER):
    """Stellt die Kamera ein und schiebt den Ursprung auf die Mitte der Bühne."""
    scene.set_camera_orientation(
        phi=phi * DEGREES, theta=theta * DEGREES, zoom=zoom, frame_center=ORIGIN
    )
    camera = scene.camera
    center = np.zeros(3)
    for _ in range(4):
        unit = camera.project_points(np.array([ORIGIN, RIGHT, UP, OUT], dtype=float))
        jacobian = (unit[1:, :2] - unit[0, :2]).T
        delta = np.asarray(target[:2]) - unit[0, :2]
        center = center - np.linalg.pinv(jacobian) @ delta
        scene.set_camera_orientation(frame_center=center)


def wrap(text, limit=66):
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if len(trial) > limit and line:
            lines.append(line)
            line = word
        else:
            line = trial
    lines.append(line)
    return lines


def note_card(text):
    lines = wrap(text)
    if len(lines) > NOTE_LINES:
        raise ValueError(f"Erklärtext zu lang ({len(lines)} Zeilen): {text}")
    block = VGroup(*[sans(item, 24, TEXT) for item in lines]).arrange(DOWN, buff=0.1)
    if block.width > 13.0:
        block.scale_to_fit_width(13.0)
    card_ = card(block, color=EDGE, buff=0.18)
    return card_.move_to([0.0, -3.8 + card_.height / 2, 0.0])


class Clip:
    """Rahmen eines Versuchsvideos: Titel, vier Schritte, Seitenleiste und Erklärtext."""

    def __init__(self, scene, title, subtitle, spatial=False):
        self.scene = scene
        self.spatial = spatial
        scene.clip_log = []
        scene.hud_items = []
        scene.hud_layers = []
        self.marks = []
        scene.clip_title = (title, subtitle)
        self.current = STEPS[0]
        self.note = None
        self.items = []
        self.marks = []
        self.cursor = ZONES["side"][3]
        label = VGroup(sans(title, 34, TEXT, weight=BOLD), sans(subtitle, 22, MUTED))
        label.arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        if label.width > 9.8:
            label.scale_to_fit_width(9.8)
        label.move_to([ZONES["head"][0] + label.width / 2, ZONES["head"][3] - label.height / 2, 0])
        self.head = label
        self.pills = []
        for name in STEPS:
            text = sans(name, 18, MUTED)
            frame_ = RoundedRectangle(
                corner_radius=0.1,
                width=text.width + 0.36,
                height=text.height + 0.22,
                color=EDGE,
                fill_color=PANEL,
                fill_opacity=0.4,
                stroke_width=2,
            ).move_to(text)
            self.pills.append(VGroup(frame_, text))
        self.row = VGroup(*self.pills).arrange(RIGHT, buff=0.15)
        self.row.move_to(
            [ZONES["steps"][0] + self.row.width / 2, ZONES["steps"][3] - self.row.height / 2, 0]
        )
        self.show(self.head, self.row)

    def hud(self, *mobs, layer=False):
        """Fixiert Elemente im Bild. layer=True: liegt absichtlich über einem anderen Element
        (zum Beispiel eine Kurve über ihren Achsen)."""
        self.scene.hud_items.extend(mobs)
        if layer:
            self.scene.hud_layers.extend(mobs)
        if self.spatial:
            self.scene.add_fixed_in_frame_mobjects(*mobs)

    def show(self, *mobs, run_time=0.5):
        self.hud(*mobs)
        self.scene.play(*[FadeIn(m) for m in mobs], run_time=run_time)

    def step(self, index):
        self.current = STEPS[index]
        moves = []
        for k, (frame_, text) in enumerate(self.pills):
            active = k == index
            moves.append(
                frame_.animate.set_fill(
                    C_L if active else PANEL, 0.9 if active else 0.4
                ).set_stroke(C_L if active else EDGE)
            )
            moves.append(text.animate.set_color(BG if active else MUTED))
        self.scene.play(*moves, run_time=0.4)

    def side(self, mob, gap=0.3):
        """Hängt ein Element unter das letzte der Seitenleiste."""
        left, right, bottom, _ = ZONES["side"]
        if mob.width > right - left:
            mob.scale_to_fit_width(right - left)
        mob.move_to([left + mob.width / 2, self.cursor - mob.height / 2, 0])
        if mob.get_bottom()[1] < bottom - 0.02:
            raise ValueError("Seitenleiste ist voll")
        self.marks.append(self.cursor)
        self.cursor = mob.get_bottom()[1] - gap
        self.items.append(mob)
        self.show(mob)
        return mob

    def side_pop(self):
        """Entfernt das zuletzt eingefügte Element der Seitenleiste."""
        mob = self.items.pop()
        self.scene.play(FadeOut(mob), run_time=0.3)
        if self.spatial:
            self.scene.remove_fixed_in_frame_mobjects(mob)
        self.cursor = self.marks.pop()

    def side_clear(self):
        if self.items:
            self.scene.play(*[FadeOut(m) for m in self.items], run_time=0.4)
            if self.spatial:
                self.scene.remove_fixed_in_frame_mobjects(*self.items)
        self.items = []
        self.marks = []
        self.cursor = ZONES["side"][3]

    def say(self, caption, speak, clock=None, speed=1.0, minimum=0.0, bild=""):
        """Zeigt eine kurze Bildzeile und merkt den Sprechtext für die Markdown-Datei.

        Die Szene dauert so lange wie der Sprechtext (ruhig gesprochen) oder die Animation, je
        nachdem, was länger ist. `bild` beschreibt, was dabei zu sehen ist.
        """
        self.scene.clip_log.append(
            {
                "t": self.scene.time,
                "step": self.current,
                "caption": caption,
                "speak": speak,
                "bild": bild,
            }
        )
        new = note_card(caption)
        self.hud(new)
        if self.note is not None:
            self.scene.play(FadeOut(self.note), run_time=0.3)
            if self.spatial:
                self.scene.remove_fixed_in_frame_mobjects(self.note)
        self.scene.play(FadeIn(new, shift=UP * 0.15), run_time=0.5)
        self.note = new
        spoken = len(speak.split()) / SPEECH_WORDS_PER_SECOND + 0.8
        span = max(spoken, reading_time(caption, 2.0), minimum) - 0.8
        if clock is not None and clock.now() < clock.duration - 1e-3:
            start = clock.now()
            target = min(clock.duration, start + span * speed)
            clock.run(self.scene, target, speed)
            span -= (target - start) / speed
        if span > 0.01:
            self.scene.wait(span)

    def end(self):
        self.scene.play(FadeOut(*self.scene.mobjects), run_time=0.8)
