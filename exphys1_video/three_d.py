"""Bausteine für 3D-Szenen: Vektoren, Körper, Wiedergabe von Simulationen.

Raumkoordinaten: z zeigt nach oben (Vertikale, Schwerkraft entlang -z).
"""

import numpy as np
from manim import *

from exphys1_video.theme import *


def arrow3(start, end, color, width=6, tip=0.22):
    start = np.asarray(start, dtype=float)
    end = np.asarray(end, dtype=float)
    length = np.linalg.norm(end - start)
    if length < 1e-6:
        return Dot3D(start, radius=0.02, color=color)
    arrow = Arrow(
        start,
        end,
        buff=0,
        color=color,
        stroke_width=width,
        max_tip_length_to_length_ratio=min(0.45, tip / length),
        max_stroke_width_to_length_ratio=100,
    )
    arrow.set_shade_in_3d(True)
    return arrow


def vector_at(origin_fn, vec_fn, color, scale=1.0, width=6):
    """Pfeil, der bei jedem Bild aus origin_fn() und vec_fn() neu gebildet wird."""

    def build():
        origin = np.asarray(origin_fn(), dtype=float)
        return arrow3(origin, origin + scale * np.asarray(vec_fn(), dtype=float), color, width)

    return always_redraw(build)


def ring3(center, normal, radius, color=TEXT, width=3, opacity=1.0):
    ring = Circle(radius=radius, color=color, stroke_width=width, stroke_opacity=opacity)
    ring.rotate(
        angle_between_vectors(OUT, np.asarray(normal, dtype=float)), axis=rotation_axis(normal)
    )
    ring.shift(np.asarray(center, dtype=float))
    ring.set_shade_in_3d(True)
    return ring


def rotation_axis(normal):
    axis = np.cross(OUT, np.asarray(normal, dtype=float))
    return axis if np.linalg.norm(axis) > 1e-9 else RIGHT


def rotation_to(vec):
    """Drehmatrix, die +z auf den Einheitsvektor von vec abbildet."""
    target = np.asarray(vec, dtype=float)
    target = target / np.linalg.norm(target)
    return rotation_matrix(angle_between_vectors(OUT, target), rotation_axis(target))


def line3(a, b, color=TEXT, width=3, opacity=1.0):
    line = Line(np.asarray(a, dtype=float), np.asarray(b, dtype=float), color=color)
    line.set_stroke(width=width, opacity=opacity)
    line.set_shade_in_3d(True)
    return line


def disc3(radius, spokes=10, color=C_AXIS, marker=C_NOTE, width=3):
    """Scheibe mit Speichen und einem farbigen Randstück, Achse entlang z, Körpersystem."""
    rim = Circle(radius=radius, color=color, stroke_width=width)
    parts = [rim]
    for k in range(spokes):
        angle = TAU * k / spokes
        parts.append(line3(ORIGIN, radius * np.array([np.cos(angle), np.sin(angle), 0]), color, 2))
    rim_marker = Arc(
        radius=radius, start_angle=0, angle=TAU / 8, color=marker, stroke_width=width + 4
    )
    parts.append(rim_marker)
    group = VGroup(*parts)
    group.set_shade_in_3d(True)
    return group


def box_faces(sx, sy, sz, color=C_FIG, opacity=0.28, edge=TEXT):
    """Quader um den Ursprung mit den Kantenlängen sx, sy, sz als Flächen und Kanten."""
    x, y, z = sx / 2, sy / 2, sz / 2
    corners = {
        (i, j, k): np.array([i * x, j * y, k * z])
        for i in (-1, 1)
        for j in (-1, 1)
        for k in (-1, 1)
    }
    faces = []
    for axis in range(3):
        for sign in (-1, 1):
            pts = [p for key, p in corners.items() if key[axis] == sign]
            center = np.mean(pts, axis=0)
            pts.sort(key=lambda p: np.arctan2(*(np.delete(p - center, axis)[::-1])))
            tint = [C_FIG, C_L, C_W][axis]
            faces.append(
                Polygon(*pts, color=edge, stroke_width=2, fill_color=tint, fill_opacity=opacity)
            )
    group = VGroup(*faces)
    group.set_shade_in_3d(True)
    return group


class Rig(VGroup):
    """Körper, dessen Lage aus einer Drehmatrix R und einem Ort p folgt."""

    def __init__(self, base):
        super().__init__()
        self.base = base
        self.add(base.copy())

    def pose(self, rotation, position=ORIGIN):
        fresh = self.base.copy().apply_matrix(np.asarray(rotation)).shift(np.asarray(position))
        self.become(fresh)
        return self


class Playback:
    """Spielt eine vorab berechnete Simulation über einen ValueTracker ab."""

    def __init__(self, duration):
        self.duration = duration
        self.clock = ValueTracker(0.0)

    def now(self):
        return self.clock.get_value()

    def bind(self, mobject, update):
        mobject.add_updater(lambda m: update(m, self.now()))
        update(mobject, self.now())
        return mobject

    def run(self, scene, until=None, speed=1.0):
        until = self.duration if until is None else until
        span = until - self.now()
        scene.play(self.clock.animate.set_value(until), run_time=span / speed, rate_func=linear)

    def rewind(self):
        self.clock.set_value(0.0)


def path_so_far(samples, playback, step, color, width=3, tail=None):
    """Spur der Punkte samples[i] bis zur aktuellen Zeit (alle step Sekunden je Eintrag)."""

    def build():
        stop = max(2, int(playback.now() / step) + 1)
        start = 0 if tail is None else max(0, stop - int(tail / step))
        trace = VMobject(color=color, stroke_width=width)
        trace.set_points_as_corners([np.asarray(p, dtype=float) for p in samples[start:stop]])
        trace.set_shade_in_3d(True)
        return trace

    return always_redraw(build)


def hud(scene, *mobjects):
    scene.add_fixed_in_frame_mobjects(*mobjects)
    return mobjects


def hud_in(scene, mobject, animation=FadeIn, **kwargs):
    scene.add_fixed_in_frame_mobjects(mobject)
    scene.play(animation(mobject, **kwargs))
    return mobject


def hud_out(scene, *mobjects):
    scene.play(*[FadeOut(m) for m in mobjects])
    scene.remove_fixed_in_frame_mobjects(*mobjects)


def label_at(scene, text_mob, position_fn, offset=0.3 * UP):
    """Beschriftung, die dem Punkt position_fn() folgt und zur Kamera zeigt."""
    scene.add_fixed_orientation_mobjects(text_mob)
    text_mob.add_updater(lambda m: m.move_to(np.asarray(position_fn(), dtype=float) + offset))
    text_mob.set_shade_in_3d(True)
    return text_mob


def floor_grid(size=4.0, step=1.0, color=EDGE, z=-1.6):
    lines = VGroup()
    n = int(size / step)
    for k in range(-n, n + 1):
        lines.add(
            Line([k * step, -size, z], [k * step, size, z], color=color, stroke_width=1),
            Line([-size, k * step, z], [size, k * step, z], color=color, stroke_width=1),
        )
    lines.set_stroke(opacity=0.5)
    return lines


def setup(scene, phi=68, theta=-55, zoom=1.0, frame_center=ORIGIN):
    scene.set_camera_orientation(
        phi=phi * DEGREES, theta=theta * DEGREES, zoom=zoom, frame_center=frame_center
    )


def top_body(height=1.8, radius=1.0, disc_at=0.9, color=C_AXIS):
    """Kreisel im Körpersystem: Spitze im Ursprung (Massenmittelpunkt), Figurenachse +z."""
    rim = Circle(radius=radius, color=color, stroke_width=4).shift(OUT * disc_at)
    parts = [rim]
    for k in range(8):
        angle = TAU * k / 8
        rim_point = radius * np.array([np.cos(angle), np.sin(angle), 0]) + OUT * disc_at
        parts.append(line3(ORIGIN, rim_point, color, 2, 0.8))
    parts.append(line3(ORIGIN, OUT * height, C_FIG, 6))
    mark = Arc(radius=radius, start_angle=0, angle=TAU / 6, color=C_NOTE, stroke_width=9)
    mark.shift(OUT * disc_at)
    parts.append(mark)
    group = VGroup(*parts)
    group.set_shade_in_3d(True)
    return group


def body_axes(length, colors=("a", "b", "c")):
    """Hauptachsen a, b, c als farbige Linien durch den Ursprung (a = x, b = y, c = z)."""
    dirs = {"a": RIGHT, "b": UP, "c": OUT}
    group = VGroup(*[line3(-length * dirs[k], length * dirs[k], AXIS_COLOR[k], 4) for k in colors])
    return group


def rotation_about(axis, angle):
    return rotation_matrix(angle, np.asarray(axis, dtype=float))


def align_to_z(vec):
    """Drehmatrix, die den Vektor auf +z dreht."""
    vec = np.asarray(vec, dtype=float)
    vec = vec / np.linalg.norm(vec)
    axis = np.cross(vec, OUT)
    if np.linalg.norm(axis) < 1e-9:
        return np.eye(3)
    return rotation_matrix(angle_between_vectors(vec, OUT), axis)


class RigidRun:
    """Eine Simulation des drehmomentfreien Körpers, so gedreht, dass L senkrecht steht."""

    def __init__(self, inertia, w0, duration, dt=1 / 120, damping=0.0):
        from exphys1_video.physics import rigid_body

        self.rb = rigid_body
        self.inertia = np.asarray(inertia, dtype=float)
        self.traj = rigid_body.integrate(inertia, w0, duration, dt, damping=damping)
        self.align = align_to_z(self.traj.angular_momentum_space[0])
        self.playback = Playback(duration)

    def rotation(self, time):
        return self.align @ self.rb.quat_to_matrix(self.traj.at(time)[1])

    def omega(self, time):
        return self.rotation(time) @ self.traj.at(time)[0]

    def angular_momentum(self, time):
        return self.rotation(time) @ (self.inertia * self.traj.at(time)[0])

    def axis(self, time, index):
        return self.rotation(time)[:, index]

    def samples(self, fn, step=1 / 30):
        return [fn(t) for t in np.arange(0.0, self.playback.duration, step)]

    def drive(self, rig):
        rig.clear_updaters()
        self.playback.bind(rig, lambda mob, time: mob.pose(self.rotation(time)))
        return rig

    def now(self):
        return self.playback.now()
