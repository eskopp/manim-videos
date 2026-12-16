from manim import *

from exphys1_video.physics import rigid_body
from exphys1_video.theme import *
from exphys1_video.three_d import *

MASS = 1.0
EDGES = (0.1, 0.2, 0.3)
INERTIA, LENGTHS = rigid_body.cuboid_inertia(MASS, *EDGES)
VISUAL = LENGTHS / LENGTHS.max() * 2.6
SPIN = 6.0
KICK = 0.25
COLORS = {"a": C_A, "b": C_B, "c": C_C}
DURATIONS = {"a": 9.0, "b": 18.0, "c": 9.0}


def cuboid_rig():
    """Kanten parallel zu a (längste), b (mittlere), c (kürzeste)."""
    body = VGroup(box_faces(*VISUAL, opacity=0.22), body_axes(1.9))
    return Rig(body)


def graph_group(run):
    """Zeitverlauf der drei Komponenten w_a, w_b, w_c bis zur aktuellen Zeit (fest im Bild)."""
    axes = Axes(
        x_range=[0, run.playback.duration, run.playback.duration / 3],
        y_range=[-SPIN * 1.2, SPIN * 1.2, SPIN],
        x_length=4.2,
        y_length=2.2,
        tips=False,
        axis_config={"stroke_width": 2, "color": MUTED},
    )
    last = len(run.traj.t) - 1

    def curve(index, name):
        def build():
            times = np.arange(0.0, max(run.now(), 0.1), 0.05)
            points = [axes.c2p(t, run.traj.w[min(int(t * 120), last), index]) for t in times]
            return VMobject(color=COLORS[name], stroke_width=3).set_points_as_corners(points)

        return always_redraw(build)

    curves = [curve(i, n) for i, n in enumerate("abc")]
    labels = VGroup(*[sans(f"ω_{n}", 20, COLORS[n]) for n in "abc"]).arrange(RIGHT, buff=0.3)
    return axes, curves, labels
