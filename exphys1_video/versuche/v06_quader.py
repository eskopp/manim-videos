from manim import *

from exphys1_video.scenes.s08a_quader import COLORS, INERTIA, KICK, SPIN, cuboid_rig
from exphys1_video.theme import *
from exphys1_video.three_d import *
from exphys1_video.versuche.frame import Clip, stage_view

DURATION = 40.0
INITIAL = {"a": [SPIN, KICK, 0.0], "b": [KICK, SPIN, 0.0], "c": [KICK, 0.0, SPIN]}
INTRO = {
    "a": (
        "Erster Lauf: Drehung fast um die a-Achse, kleinstes Trägheitsmoment.",
        "Im ersten Lauf dreht der Quader fast genau um die a-Achse, die lange Kante. Das ist die Achse "
        "mit dem kleinsten Trägheitsmoment. Die Drehung ist nicht perfekt, es gibt eine kleine "
        "Störung.",
    ),
    "c": (
        "Zweiter Lauf: Drehung fast um die c-Achse, größtes Trägheitsmoment.",
        "Im zweiten Lauf dreht der Quader fast genau um die c-Achse, die kürzeste Kante. Hier ist das "
        "Trägheitsmoment am größten. Wieder gibt es nur eine kleine Störung.",
    ),
    "b": (
        "Dritter Lauf: Drehung fast um die b-Achse, mittleres Trägheitsmoment.",
        "Im dritten Lauf dreht der Quader fast genau um die b-Achse, die mittlere Kante. Das "
        "Trägheitsmoment liegt zwischen den beiden anderen. Auch hier gibt es nur eine kleine "
        "Störung.",
    ),
}
VERDICT = {
    "a": (
        "Die Drehung bleibt ruhig, die Störung klein.",
        "Beobachtung: Die Drehung bleibt ruhig. ω_b und ω_c bleiben klein und schwingen nur leicht hin "
        "und her. Die Achse mit dem kleinsten Trägheitsmoment ist stabil.",
    ),
    "c": (
        "Auch hier bleibt die Drehung ruhig.",
        "Beobachtung: Auch hier bleibt die Drehung ruhig. Die kleinen Komponenten schwingen, aber sie "
        "wachsen nicht. Die Achse mit dem größten Trägheitsmoment ist ebenfalls stabil.",
    ),
    "b": (
        "Die Drehung hält nicht: Der Quader schlägt um.",
        "Beobachtung: Die Drehung hält nicht. Aus der kleinen Störung wird schnell eine große, und der "
        "Quader schlägt um. Die Achse mit dem mittleren Trägheitsmoment ist instabil.",
    ),
}


def graph(run):
    axes = Axes(
        x_range=[0, DURATION, 10],
        y_range=[-SPIN * 1.2, SPIN * 1.2, SPIN],
        x_length=3.0,
        y_length=1.6,
        tips=False,
        axis_config={"stroke_width": 2, "color": MUTED},
    )
    labels = VGroup(*[sans(f"ω_{n}", 18, COLORS[n]) for n in "abc"]).arrange(RIGHT, buff=0.3)
    return VGroup(labels, axes).arrange(DOWN, buff=0.1), axes


def curves(run, axes):
    last = len(run.traj.t) - 1

    def curve(index, name):
        def build():
            times = np.arange(0.0, max(run.now(), 0.1), 0.1)
            points = [axes.c2p(t, run.traj.w[min(int(t * 120), last), index]) for t in times]
            return VMobject(color=COLORS[name], stroke_width=3).set_points_as_corners(points)

        return always_redraw(build)

    return [curve(i, n) for i, n in enumerate("abc")]


def play(scene):
    stage_view(scene, 66, -40, 1.0)
    clip = Clip(
        scene,
        "Der Quader mit drei Hauptachsen",
        "Video aus der Vorlesung, hier nachgerechnet",
        True,
    )
    rig = cuboid_rig()
    rig.pose(np.eye(3))

    clip.step(0)
    scene.play(FadeIn(rig))
    note = tag("Nachgerechnet, kein Originalbild", C_NOTE, 18)
    clip.side(note)
    clip.side(
        legend(
            [
                (C_A, "a: lange Kante, I_a klein"),
                (C_B, "b: mittlere Kante, I_b mittel"),
                (C_C, "c: kurze Kante, I_c groß"),
            ],
            18,
        )
    )
    clip.say(
        "Ein Quader hat drei Hauptachsen a, b und c.",
        "Der Dozent zeigte ein Video einer Hochgeschwindigkeitsaufnahme. Ein Quader hat drei "
        "Hauptachsen, senkrecht aufeinander, parallel zu den Kanten. Sie heißen a, b und c, und es gilt "
        "I_a kleiner I_b kleiner I_c.",
        bild="Quader mit rosa a-Achse, grüner b-Achse, blauer c-Achse.",
    )
    clip.say(
        "Der Quader wird um jede Achse angedreht und fliegt frei.",
        "Im Video wird der Quader nacheinander um jede der drei Achsen in Drehung versetzt und fliegt "
        "dann frei, ohne Drehmoment. Wir rechnen dieselbe Bewegung aus den Eulerschen Gleichungen nach.",
        bild="Unverändert.",
    )

    for name in "acb":
        clip.step(1)
        run = RigidRun(INERTIA, INITIAL[name], DURATION, 1 / 120)
        rig.clear_updaters()
        run.drive(rig)
        l0 = run.angular_momentum(0.0)
        l_arrow = arrow3(ORIGIN, l0 / np.linalg.norm(l0) * 2.4, C_L, 10)
        w_arrow = vector_at(
            lambda r=run: ORIGIN, lambda r=run: r.omega(r.now()) / SPIN * 1.7, C_W, 1.0, 6
        )
        scene.add(l_arrow, w_arrow)
        group, axes = graph(run)
        clip.side(group)
        lines = curves(run, axes)
        clip.hud(*lines, layer=True)
        scene.add(*lines)
        verdict = None
        clip.say(
            *INTRO[name],
            run.playback,
            1.0,
            bild=f"Quader dreht um die {name}-Achse, Graph der ω-Komponenten.",
        )
        clip.step(2)
        clip.say(*VERDICT[name], run.playback, 1.0, bild="Gelber Pfeil ω, blauer Pfeil L, Kurven.")
        tag_text = "stabil" if name != "b" else "instabil"
        verdict = tag(tag_text, C_FIG if name != "b" else C_WARN, 22)
        clip.side(verdict)
        scene.wait(1.5)
        scene.remove(l_arrow, w_arrow, *lines)
        scene.remove_fixed_in_frame_mobjects(*lines)
        clip.side_pop()
        clip.side_pop()

    clip.step(3)
    clip.side(
        VGroup(
            formula("A=\\frac{I_b-I_c}{I_a}\\le 0", TEXT, 0.7, {"A": C_A}),
            formula("B=\\frac{I_a-I_c}{I_b}\\le 0", TEXT, 0.7, {"B": C_B}),
            formula("C=\\frac{I_a-I_b}{I_c}\\le 0", TEXT, 0.7, {"C": C_C}),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
    )
    clip.say(
        "Die Eulerschen Gleichungen mit A, B, C erklären den Unterschied.",
        "Warum? Aus den Eulerschen Gleichungen mit den Abkürzungen A, B und C, alle kleiner oder gleich "
        "null, folgt für kleine Störungen: Bei a und c schwingen sie nur hin und her.",
        bild="Seitenleiste mit A, B, C.",
    )
    clip.say(
        "Um die mittlere Achse wächst die Störung exponentiell.",
        "Bei der mittleren Achse b steht in der Gleichung ein Minuszeichen. Dort wächst die Störung "
        "zunächst exponentiell. Das gilt aber nur am Anfang: Der ideale Quader schlägt immer wieder "
        "um, er bleibt nicht dauerhaft auf der a-Achse.",
        bild="Unverändert.",
    )
    clip.say(
        "Reale Körper verlieren Energie und enden bei der Achse mit größtem I.",
        "Ein realer Körper verliert durch Reibung Energie, während der Drehimpuls erhalten bleibt. Er "
        "endet dann bei der Drehung um die Achse mit dem größten Trägheitsmoment. Merke: Stabil sind "
        "die Achsen mit dem kleinsten und dem größten Trägheitsmoment, instabil ist die mittlere.",
        bild="Unverändert.",
    )
    clip.end()
