from manim import *

from exphys1_video.physics import heavy_top
from exphys1_video.theme import *
from exphys1_video.three_d import *

OUTER = 1.7
INNER = 1.3
ROTOR = 0.95
SPIN_VISUAL = 6.0
N0 = np.array([np.sin(1.05) * np.sin(0.35), -np.sin(1.05) * np.cos(0.35), np.cos(1.05)])
TOP = dict(i1=0.8, i3=0.6, mass=0.5)
OMEGA3 = 14.0
LEVER_FAR = 1.0
LEVER_NEAR = 0.1


def ring_in_xz(radius, color, width=4):
    ring = Circle(radius=radius, color=color, stroke_width=width).rotate(PI / 2, axis=RIGHT)
    ring.set_shade_in_3d(True)
    return ring


def stand_body():
    post = line3([0, 0, -OUTER - 0.9], [0, 0, OUTER + 0.2], "#4a7bd0", 8)
    base = Polygon(
        [-0.7, -0.7, -OUTER - 0.9],
        [0.7, -0.7, -OUTER - 0.9],
        [0.7, 0.7, -OUTER - 0.9],
        [-0.7, 0.7, -OUTER - 0.9],
        color="#4a7bd0",
        fill_color="#4a7bd0",
        fill_opacity=0.5,
    )
    group = VGroup(post, base)
    group.set_shade_in_3d(True)
    return group


def gimbal_rigs():
    return {
        "stand": Rig(stand_body()),
        "outer": Rig(ring_in_xz(OUTER, C_AXIS)),
        "inner": Rig(ring_in_xz(INNER, C_B)),
        "rotor": Rig(disc3(ROTOR, 10, C_AXIS, C_NOTE, 4)),
    }


def angles_from_axis(n_stand):
    theta = np.arccos(np.clip(n_stand[2], -1, 1))
    phi = np.arctan2(n_stand[0], -n_stand[1])
    return theta, phi


def stand_rotation(time):
    return rotation_about(OUT, 0.8 * np.sin(0.5 * time)) @ rotation_about(
        RIGHT, 0.5 * np.sin(0.8 * time)
    )
