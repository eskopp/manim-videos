from manim import *

from exphys1_video.physics import rigid_body
from exphys1_video.theme import *
from exphys1_video.three_d import *
from exphys1_video.versuche.frame import Steps, beat

INERTIA = [1.0, 1.0, 1.5]
SPIN = 4.0
KICK = 0.8
L_SCALE = 0.4
W_SCALE = 0.5


def play(scene):
    setup(scene, 68, -55)
    scene.add(floor_grid(3.0, 1.0, EDGE, -0.05))
    say = Say(scene, fixed=True)
    head = heading("Der Kreisel auf der Spitze", "Versuch: Nutation des drehmomentfreien Kreisels")
    hud_in(scene, head)
    steps = Steps(scene, head, fixed=True)

    steps.go(0)
    rig = Rig(top_body())
    tip = Dot3D(ORIGIN, radius=0.07, color=C_NOTE)
    scene.play(FadeIn(rig), FadeIn(tip))
    key = legend(
        [(C_NOTE, "Massenmittelpunkt, in der Spitze"), (C_FIG, "Figurenachse")], 22
    ).to_corner(UR, buff=0.5)
    hud_in(scene, key)
    beat(
        scene,
        say,
        "Ein symmetrischer Kreisel steht mit der Spitze in einer Mulde. Sein Massenmittelpunkt liegt "
        "ungefähr in der Spitze, die Schwerkraft hat also keinen Hebelarm: Er ist näherungsweise drehmomentfrei.",
    )

    beat(scene, say, "Im Hörsaal war die Spitze nicht perfekt austariert. Hier zeigen wir das ideale Modell.")
    steps.go(1)
    still = RigidRun(INERTIA, [0.0, 0.0, SPIN], 6.0)
    still.drive(rig)
    l_arrow = arrow3(ORIGIN, OUT * L_SCALE * INERTIA[2] * SPIN, C_L, 11)
    figure = vector_at(lambda: ORIGIN, lambda: still.axis(still.now(), 2) * 2.4, C_FIG, 1.0, 4)
    w_arrow = vector_at(lambda: ORIGIN, lambda: still.omega(still.now()) * W_SCALE, C_W, 1.0, 7)
    scene.add(l_arrow, figure, w_arrow)
    new_key = legend([(C_L, "L  Drehimpuls"), (C_W, "ω  Winkelgeschwindigkeit")], 22)
    new_key.next_to(key, DOWN, buff=0.25).align_to(key, RIGHT)
    hud_in(scene, new_key)
    beat(
        scene,
        say,
        "Der Kreisel dreht genau um seine Figurenachse. Dann zeigen L, ω und die Figurenachse in "
        "dieselbe Richtung, und es passiert nichts weiter.",
        still.playback,
    )
    beat(scene, say, "Jetzt stößt der Dozent den Kreisel seitlich an. Wir sehen es in Zeitlupe.", minimum=3.0)

    scene.remove(figure, w_arrow, l_arrow)
    run = RigidRun(INERTIA, [KICK, 0.0, SPIN], 14.0)
    run.drive(rig)
    figure = vector_at(lambda: ORIGIN, lambda: run.axis(run.now(), 2) * 2.4, C_FIG, 1.0, 5)
    w_arrow = vector_at(lambda: ORIGIN, lambda: run.omega(run.now()) * W_SCALE, C_W, 1.0, 7)
    l_run = arrow3(ORIGIN, run.angular_momentum(0.0) * L_SCALE, C_L, 11)
    trace_fig = path_so_far(
        run.samples(lambda t: run.axis(t, 2) * 2.4), run.playback, 1 / 30, C_FIG, 3, 4.0
    )
    scene.add(l_run, figure, w_arrow, trace_fig)
    scene.begin_ambient_camera_rotation(rate=0.05)

    steps.go(2)
    beat(
        scene,
        say,
        "Beobachtung: Die Figurenachse kippt dauernd und läuft auf einem Kegel. Der Drehimpuls L bleibt "
        "dabei nach Betrag und Richtung fest. Das ist die Nutation.",
        run.playback,
        0.4,
    )

    steps.go(3)
    omega, alpha, beta = rigid_body.symmetric_top_cones(INERTIA[0], INERTIA[2], KICK, SPIN)
    ring_fig = ring3(OUT * 2.4 * np.cos(alpha), OUT, 2.4 * np.sin(alpha), C_FIG, 3, 0.9)
    law = formula(
        "\\boldsymbol{M}=\\boldsymbol{0} \\Rightarrow \\boldsymbol{L}=\\mathrm{konst.}",
        TEXT,
        0.9,
        {"\\boldsymbol{M}": C_M, "\\boldsymbol{L}": C_L},
    ).to_corner(DL, buff=0.5).shift(UP * 1.6)
    hud_in(scene, law)
    scene.play(Create(ring_fig))
    beat(
        scene,
        say,
        "Ohne Drehmoment bleibt L konstant. Weil ω nach dem Anstoß nicht entlang der Figurenachse zeigt, "
        "kippt die Figurenachse auf dem Nutationskegel um L.",
        run.playback,
        0.4,
    )
    beat(
        scene,
        say,
        "Merke: Nutation braucht kein Drehmoment. Es genügt, dass die Drehung nicht genau um die "
        "Figurenachse erfolgt.",
        run.playback,
        0.4,
        minimum=6.0,
    )
    scene.stop_ambient_camera_rotation()
    scene.play(FadeOut(*scene.mobjects))
