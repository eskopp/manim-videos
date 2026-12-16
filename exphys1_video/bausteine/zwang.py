from manim import *

from exphys1_video.physics import constrained_gyro
from exphys1_video.theme import *
from exphys1_video.three_d import *

GAMMA = np.radians(50)
GYRO = constrained_gyro.Gyro(i_s=1.0, i_t=0.5, spin=12.0, platform=0.8, gamma=GAMMA, damping=1.0)
PHI0 = 0.8
DURATION = 16.0
SPIN_VISUAL = 9.0
C_AXIS_B = C_C


def platform_body():
    rim = Circle(radius=2.6, color=C_AXIS, stroke_width=4)
    spokes = [
        line3(ORIGIN, 2.6 * np.array([np.cos(a), np.sin(a), 0.0]), EDGE, 2, 0.8)
        for a in TAU * np.arange(8) / 8
    ]
    mark = Arc(radius=2.6, start_angle=0, angle=TAU / 12, color=C_NOTE, stroke_width=10)
    group = VGroup(rim, *spokes, mark)
    group.set_shade_in_3d(True)
    return group


def swivel_axis():
    b = GYRO.swivel_axis_in_platform()
    return VGroup(line3(-1.9 * b, 1.9 * b, C_AXIS_B, 5))


def rotor_body():
    return VGroup(disc3(0.95, 10, C_AXIS, C_NOTE, 4), line3(-OUT * 1.3, OUT * 1.3, C_FIG, 6))


def figure(phi):
    return GYRO.figure_axis_in_platform(phi)
