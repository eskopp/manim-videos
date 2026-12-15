from manim import *

from exphys1_video.physics import rigid_body
from exphys1_video.theme import *
from exphys1_video.three_d import *

INERTIA = [1.0, 1.0, 1.5]
SPIN = 4.0
KICK = 0.8
L_SCALE = 0.4
W_SCALE = 0.5


def play(scene):
    setup(scene, 68, -55)
    scene.add(floor_grid(3.0, 1.0, EDGE, -0.05))
    say = Say(scene, fixed=True)
    rig = Rig(top_body())
    tip = Dot3D(ORIGIN, radius=0.07, color=C_NOTE)
    title = heading("Versuch 1: Der Kreisel auf der Spitze", "drehmomentfrei gelagert")
    hud_in(scene, title)
    scene.play(FadeIn(rig), FadeIn(tip))
    say(
        "Aufbau: Ein symmetrischer Kreisel steht mit der Spitze in einer kleinen Mulde. Der "
        "Massenmittelpunkt liegt ungefähr in der Spitze, die Schwerkraft hat also keinen Hebelarm."
    )

    still = RigidRun(INERTIA, [0.0, 0.0, SPIN], 6.0)
    still.drive(rig)
    l_arrow = arrow3(ORIGIN, OUT * L_SCALE * INERTIA[2] * SPIN * 1.0, C_L, 11)
    figure = vector_at(lambda: ORIGIN, lambda: still.axis(still.now(), 2) * 2.4, C_FIG, 1.0, 4)
    w_arrow = vector_at(lambda: ORIGIN, lambda: still.omega(still.now()) * W_SCALE, C_W, 1.0, 7)
    scene.add(l_arrow, figure, w_arrow)
    key = legend(
        [(C_L, "L  Drehimpuls"), (C_W, "ω  Winkelgeschwindigkeit"), (C_FIG, "Figurenachse")], 24
    )
    key.to_corner(UR, buff=0.5)
    hud_in(scene, key)
    say(
        "Ausgangssituation: Der Kreisel dreht genau um seine Figurenachse. Dann zeigen L, ω und die "
        "Figurenachse in dieselbe Richtung. Es passiert nichts weiter."
    )
    still.playback.run(scene, 3.0, 1.0)

    say(
        "Der Dozent stößt den Kreisel an. Jetzt zeigt ω nicht mehr genau entlang der Figurenachse. "
        "Wir sehen die Bewegung in Zeitlupe."
    )
    scene.remove(figure, w_arrow)
    run = RigidRun(INERTIA, [KICK, 0.0, SPIN], 12.0)
    run.drive(rig)
    figure = vector_at(lambda: ORIGIN, lambda: run.axis(run.now(), 2) * 2.4, C_FIG, 1.0, 5)
    w_arrow = vector_at(lambda: ORIGIN, lambda: run.omega(run.now()) * W_SCALE, C_W, 1.0, 7)
    l_run = arrow3(ORIGIN, run.angular_momentum(0.0) * L_SCALE, C_L, 11)
    scene.remove(l_arrow)
    scene.add(l_run, figure, w_arrow)
    trace_fig = path_so_far(
        run.samples(lambda t: run.axis(t, 2) * 2.4), run.playback, 1 / 30, C_FIG, 3, 4.0
    )
    trace_w = path_so_far(
        run.samples(lambda t: run.omega(t) * W_SCALE), run.playback, 1 / 30, C_W, 3, 4.0
    )
    scene.add(trace_fig, trace_w)
    scene.begin_ambient_camera_rotation(rate=0.05)
    run.playback.run(scene, 6.0, 0.4)
    scene.stop_ambient_camera_rotation()
    say(
        "Beobachtung: Die Figurenachse kippt dauernd, sie nickt. L bleibt dabei nach Betrag und "
        "Richtung fest. Das ist die Nutation."
    )

    scene.play(FadeOut(title))
    why = heading("Warum nutiert er?", "Ursache und Gleichungen")
    hud_in(scene, why)
    omega, alpha, beta = rigid_body.symmetric_top_cones(INERTIA[0], INERTIA[2], KICK, SPIN)
    lines = VGroup(
        formula(
            "\\boldsymbol{M}=\\boldsymbol{0}\\;\\Rightarrow\\;\\boldsymbol{L}=\\mathrm{konst.}",
            TEXT,
            0.8,
            {"\\boldsymbol{M}": C_M, "\\boldsymbol{L}": C_L},
        ),
        formula("I_a=I_b\\neq I_c,\\quad\\omega_c=\\mathrm{konst.}", TEXT, 0.8),
        formula("\\omega_a=A\\cos(\\Omega t),\\quad\\omega_b=A\\sin(\\Omega t)", TEXT, 0.8),
        formula("\\Omega=\\frac{I_c-I_a}{I_a}\\,\\omega_c", C_WP, 0.8),
    ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
    lines.to_corner(UL, buff=0.5).shift(DOWN * 1.3)
    scene.add_fixed_in_frame_mobjects(lines)
    scene.add(lines)
    for item in lines:
        item.set_opacity(0)
    reveal = [
        (
            [0],
            "Ohne Drehmoment bleibt L konstant. Weil I ein Tensor ist, zeigt L nicht in Richtung von ω.",
        ),
        (
            [1, 2],
            "Die Eulerschen Gleichungen für M = 0 geben: ω_c bleibt konstant, ω_a und ω_b drehen sich "
            "im Körpersystem im Kreis.",
        ),
        (
            [3],
            f"Der Vektor ω läuft im Körpersystem mit der Kreisfrequenz Ω um die Figurenachse. Hier ist "
            f"Ω = {omega:.1f} s⁻¹.",
        ),
    ]
    for indices, text in reveal:
        scene.play(
            *[item.animate.set_opacity(1) for item in [lines[i] for i in indices]], run_time=0.6
        )
        say(text)

    ring_fig = ring3(OUT * 2.4 * np.cos(alpha), OUT, 2.4 * np.sin(alpha), C_FIG, 3, 0.9)
    reach = W_SCALE * np.hypot(KICK, SPIN)
    ring_w = ring3(
        OUT * reach * np.cos(beta - alpha), OUT, reach * np.sin(beta - alpha), C_W, 3, 0.9
    )
    scene.play(Create(ring_fig), Create(ring_w))
    scene.begin_ambient_camera_rotation(rate=0.05)
    run.playback.run(scene, 12.0, 0.5)
    say(
        f"Die Figurenachse läuft auf dem Nutationskegel um L (Öffnungswinkel 2α, hier α = "
        f"{np.degrees(alpha):.1f}°). ω läuft auf dem Raumkegel um L. Der Körperkegel rollt auf dem "
        f"Raumkegel ab. Es gilt tan α = (I_a/I_c) tan β.",
        extra=2.0,
    )
    scene.stop_ambient_camera_rotation()
    say(
        "Ergebnis: Ein drehmomentfreier symmetrischer Kreisel nutiert, sobald er nicht genau um die "
        "Figurenachse dreht. L bleibt im Raum fest, die Figurenachse läuft auf dem Nutationskegel."
    )
    scene.play(FadeOut(*scene.mobjects))
