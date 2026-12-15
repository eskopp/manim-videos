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


def play(scene):
    setup(scene, 66, -40)
    say = Say(scene, fixed=True)
    title = heading(
        "Versuch 7: Der Quader mit drei Hauptachsen", "Video aus der Vorlesung, hier nachgerechnet"
    )
    hud_in(scene, title)
    note = tag(
        "Rekonstruktion: Bewegung aus den Eulerschen Gleichungen, kein Originalbild", C_NOTE, 20
    )
    note.to_corner(UR, buff=0.4)
    hud_in(scene, note)
    rig = cuboid_rig()
    rig.pose(np.eye(3))
    scene.play(FadeIn(rig))
    say(
        "Aufbau: Der Dozent zeigt ein Video einer Hochgeschwindigkeitsaufnahme. Ein Quader wird um jede "
        "seiner drei Hauptachsen in Drehung versetzt und fliegt dann frei. Hier rechnen wir dieselbe "
        "drehmomentfreie Bewegung aus den Eulerschen Gleichungen nach."
    )
    key = (
        legend(
            [
                (C_A, "a: längste Kante, kleinstes I_a"),
                (C_B, "b: mittlere Kante, mittleres I_b"),
                (C_C, "c: kürzeste Kante, größtes I_c"),
            ],
            22,
        )
        .to_corner(UL, buff=0.5)
        .shift(DOWN * 1.2)
    )
    hud_in(scene, key)
    say(
        f"Der Quader hat drei verschiedene Hauptträgheitsmomente: I_a = {INERTIA[0] * 1000:.2f}, "
        f"I_b = {INERTIA[1] * 1000:.2f}, I_c = {INERTIA[2] * 1000:.2f} (in 10⁻³ kg m²). Es gilt I_a < I_b < I_c."
    )

    initial = {"a": [SPIN, KICK, 0.0], "b": [KICK, SPIN, 0.0], "c": [KICK, 0.0, SPIN]}
    verdicts = {
        "a": "Beobachtung: Der Quader dreht ruhig um die a-Achse. Die kleine Störung bleibt klein.",
        "b": "Beobachtung: Um die b-Achse hält die Drehung nicht. Der Quader schlägt immer wieder um.",
        "c": "Beobachtung: Auch um die c-Achse bleibt die Drehung stabil. Nur die mittlere Achse ist anders.",
    }
    intro = {
        "a": "Erster Lauf: Drehung nahezu um die a-Achse, die Achse mit dem kleinsten Trägheitsmoment.",
        "b": "Zweiter Lauf: Drehung nahezu um die b-Achse, die Achse mit dem mittleren Trägheitsmoment.",
        "c": "Dritter Lauf: Drehung nahezu um die c-Achse, die Achse mit dem größten Trägheitsmoment.",
    }
    for name in "acb":
        run = RigidRun(INERTIA, initial[name], DURATIONS[name], 1 / 120)
        say(intro[name] + " Wir stören sie anfangs ein klein wenig.")
        rig.clear_updaters()
        run.drive(rig)
        l_arrow = arrow3(
            ORIGIN,
            run.angular_momentum(0.0) / np.linalg.norm(run.angular_momentum(0.0)) * 2.6,
            C_L,
            10,
        )
        w_arrow = vector_at(
            lambda r=run: ORIGIN, lambda r=run: r.omega(r.now()) / SPIN * 1.8, C_W, 1.0, 6
        )
        scene.add(l_arrow, w_arrow)
        axes, curves, labels = graph_group(run)
        axes.to_corner(DR, buff=0.5)
        labels.next_to(axes, UP, buff=0.1)
        scene.add_fixed_in_frame_mobjects(axes, labels, *curves)
        scene.add(axes, labels, *curves)
        scene.begin_ambient_camera_rotation(rate=0.02)
        run.playback.run(scene, DURATIONS[name], 1.0)
        scene.stop_ambient_camera_rotation()
        say(verdicts[name])
        scene.remove(l_arrow, w_arrow, axes, labels, *curves)
        scene.remove_fixed_in_frame_mobjects(axes, labels, *curves)

    say(
        "Zusammenfassung des Versuchs: Stabil ist die Drehung um die Achse mit dem kleinsten und mit dem "
        "größten Trägheitsmoment. Um die Achse dazwischen kippt der Körper weg. Warum, zeigt die nächste Szene."
    )
    scene.play(FadeOut(*scene.mobjects))
