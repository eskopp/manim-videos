from manim import *

from exphys1_video.physics import heavy_top
from exphys1_video.theme import *
from exphys1_video.three_d import *

SCALE = 4.0
WHEEL = heavy_top.Top(i1=0.18, i3=0.12, mass=3.0, lever=0.20)
LEVER = WHEEL.lever * SCALE
RADIUS = 1.35
OMEGA3 = 2 * np.pi * 5.0


def wheel_body():
    """Fahrradrad im Körpersystem: Ursprung ist die Aufhängung, Achse +z, Rad bei z = LEVER."""
    rim = Circle(radius=RADIUS, color=C_AXIS, stroke_width=4).shift(OUT * LEVER)
    weight = Circle(radius=RADIUS, color=C_G, stroke_width=9, stroke_opacity=0.7).shift(OUT * LEVER)
    spokes = [
        line3(
            OUT * LEVER, OUT * LEVER + RADIUS * np.array([np.cos(a), np.sin(a), 0]), C_AXIS, 2, 0.8
        )
        for a in TAU * np.arange(12) / 12
    ]
    marker = Arc(radius=RADIUS, start_angle=0, angle=TAU / 10, color=C_NOTE, stroke_width=10)
    marker.shift(OUT * LEVER)
    axle = line3(ORIGIN, OUT * (LEVER + 0.45), C_FIG, 6)
    group = VGroup(rim, weight, *spokes, marker, axle)
    group.set_shade_in_3d(True)
    return group
