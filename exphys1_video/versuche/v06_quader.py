from manim import *

from exphys1_video.scenes.s08a_quader import (
    COLORS,
    INERTIA,
    KICK,
    SPIN,
    cuboid_rig,
    graph_group,
)
from exphys1_video.theme import *
from exphys1_video.three_d import *
from exphys1_video.versuche.frame import Steps, beat

DURATIONS = {"a": 7.0, "c": 7.0, "b": 14.0}
INITIAL = {"a": [SPIN, KICK, 0.0], "b": [KICK, SPIN, 0.0], "c": [KICK, 0.0, SPIN]}
INTRO = {
    "a": "Erster Lauf: Der Quader dreht fast um die a-Achse, die Achse mit dem kleinsten Trägheitsmoment.",
    "c": "Zweiter Lauf: Jetzt dreht er fast um die c-Achse, die Achse mit dem größten Trägheitsmoment.",
    "b": "Dritter Lauf: Jetzt dreht er fast um die b-Achse, die Achse mit dem mittleren Trägheitsmoment.",
}
VERDICT = {
    "a": "Beobachtung: Die Drehung bleibt ruhig. Die kleine Störung bleibt klein.",
    "c": "Beobachtung: Auch hier bleibt die Drehung ruhig. Die Störung bleibt klein.",
    "b": "Beobachtung: Die Drehung hält nicht. Der Quader schlägt immer wieder um.",
}


def play(scene):
    setup(scene, 66, -40, zoom=0.82)
    say = Say(scene, fixed=True)
    head = heading("Der Quader mit drei Hauptachsen", "Video aus der Vorlesung, hier nachgerechnet")
    hud_in(scene, head)
    steps = Steps(scene, head, fixed=True)
    note = tag("Rekonstruktion aus den Eulerschen Gleichungen, kein Originalbild", C_NOTE, 20)
    note.scale_to_fit_width(4.0).to_corner(UR, buff=0.4).shift(DOWN * 1.0)
    hud_in(scene, note)

    steps.go(0)
    rig = cuboid_rig()
    rig.pose(np.eye(3))
    scene.play(FadeIn(rig))
    key = legend(
        [
            (C_A, "a: längste Kante, kleinstes I_a"),
            (C_B, "b: mittlere Kante, mittleres I_b"),
            (C_C, "c: kürzeste Kante, größtes I_c"),
        ],
        22,
    ).to_corner(DL, buff=0.5).shift(UP * 1.7)
    hud_in(scene, key)
    beat(
        scene,
        say,
        "Der Dozent zeigt das Video einer Hochgeschwindigkeitsaufnahme: Ein Quader wird um jede seiner "
        "drei Hauptachsen angedreht und fliegt dann frei. Es gilt I_a < I_b < I_c.",
    )

    for name in "acb":
        steps.go(1)
        run = RigidRun(INERTIA, INITIAL[name], DURATIONS[name], 1 / 120)
        rig.clear_updaters()
        run.drive(rig)
        l0 = run.angular_momentum(0.0)
        l_arrow = arrow3(ORIGIN, l0 / np.linalg.norm(l0) * 2.6, C_L, 10)
        w_arrow = vector_at(
            lambda r=run: ORIGIN, lambda r=run: r.omega(r.now()) / SPIN * 1.8, C_W, 1.0, 6
        )
        scene.add(l_arrow, w_arrow)
        axes, curves, labels = graph_group(run)
        axes.to_corner(DR, buff=0.5).shift(UP * 1.5)
        labels.next_to(axes, UP, buff=0.1)
        scene.add_fixed_in_frame_mobjects(axes, labels, *curves)
        scene.add(axes, labels, *curves)
        scene.begin_ambient_camera_rotation(rate=0.02)
        beat(scene, say, INTRO[name] + " Anfangs gibt es eine kleine Störung.", run.playback)
        steps.go(2)
        beat(scene, say, VERDICT[name], run.playback, minimum=max(0.0, run.playback.duration - run.now()))
        scene.stop_ambient_camera_rotation()
        scene.remove(l_arrow, w_arrow, axes, labels, *curves)
        scene.remove_fixed_in_frame_mobjects(axes, labels, *curves)

    steps.go(3)
    beat(
        scene,
        say,
        "Warum? Aus den Eulerschen Gleichungen folgt: Bei der Achse mit dem kleinsten und mit dem größten "
        "Trägheitsmoment schwingt eine kleine Störung nur hin und her. Bei der mittleren Achse wächst sie "
        "zunächst exponentiell, und der Körper kippt weg.",
        minimum=12.0,
    )
    beat(
        scene,
        say,
        "Merke: Stabil ist die Drehung um die Achse mit dem größten und dem kleinsten Trägheitsmoment, "
        "instabil um die mittlere.",
        minimum=7.0,
    )
    scene.play(FadeOut(*scene.mobjects))
