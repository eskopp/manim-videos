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


def play(scene):
    setup(scene, 66, -42)
    say = Say(scene, fixed=True)
    title = heading("Versuch 5: Das Fahrrad-Vorderrad", "Hand, dann Schlinge")
    hud_in(scene, title)
    wheel = Rig(wheel_body())
    pivot = Dot3D(ORIGIN, radius=0.1, color=C_NOTE)
    wheel.pose(heavy_top.euler_matrix(np.pi / 2, 0, 0))
    scene.play(FadeIn(wheel), FadeIn(pivot))
    say(
        "Aufbau: Ein altes Fahrrad-Vorderrad mit beschwerter Felge, also großem Trägheitsmoment, und einer "
        "Achse, an der man es auf einer Seite halten kann. Der Dozent hält das Rad an der Achse."
    )

    clock = Playback(2.0)
    fall = heavy_top.simulate(WHEEL, 0.0, np.pi / 2, 0.0, 2.0, dt=1 / 240)
    state = {"run": fall}

    def pose(mob, time):
        theta, phi, psi = state["run"].at(time)
        mob.pose(heavy_top.euler_matrix(theta, phi, psi))

    def axis_now():
        return heavy_top.euler_matrix(*state["run"].at(clock.now()))[:, 2]

    def com():
        return axis_now() * LEVER

    clock.bind(wheel, pose)
    r_arrow = vector_at(lambda: ORIGIN, com, C_R, 1.0, 6)
    g_arrow = vector_at(com, lambda: np.array([0, 0, -1.2]), C_G, 1.0, 6)
    m_arrow = vector_at(
        lambda: ORIGIN, lambda: np.cross(com(), np.array([0, 0, -1.0])) * 1.8, C_M, 1.0, 7
    )
    scene.add(r_arrow, g_arrow, m_arrow)
    key = legend([(C_R, "r  Hebelarm"), (C_G, "m g  Gewichtskraft"), (C_M, "M = r × m g")], 24)
    key.to_corner(UR, buff=0.5)
    hud_in(scene, key)
    say(
        "Ausgangssituation: Das Rad steht still, die Achse liegt waagerecht. Die Schwerkraft greift im "
        "Massenmittelpunkt an, im Abstand r von der Aufhängung. Das erzeugt das Drehmoment M = r × m g."
    )
    say(
        "Lässt man das ruhende Rad los, fällt es herunter. Es hat keinen Drehimpuls, der sich dagegen wehrt."
    )
    clock.run(scene, 0.9, 0.4)
    say(
        "Beobachtung 1: Das ruhende Rad kippt nach unten und schwingt weiter, wie ein Pendel. Der Drehimpuls "
        "wächst in Richtung von M, das Rad dreht sich um die waagerechte Achse."
    )

    spin_rate = heavy_top.slow_precession_rate(WHEEL, OMEGA3, np.pi / 2)
    run = heavy_top.simulate(WHEEL, OMEGA3, np.pi / 2, spin_rate, 16.0)
    state["run"] = run
    clock.duration = 16.0
    clock.rewind()
    l_arrow = vector_at(lambda: ORIGIN, lambda: axis_now() * 2.4, C_L, 1.0, 9)
    dl_arrow = vector_at(
        lambda: axis_now() * 2.4,
        lambda: np.cross(com(), np.array([0, 0, -1.0])) * 1.0,
        C_DL,
        1.0,
        7,
    )
    scene.add(l_arrow, dl_arrow)
    key2 = legend([(C_L, "L  Drehimpuls"), (C_DL, "dL  Änderung")], 24).next_to(key, DOWN, buff=0.3)
    hud_in(scene, key2)
    say(
        "Jetzt dreht das Rad schnell um seine Achse (5 Umdrehungen je Sekunde). Es hat einen großen "
        "Drehimpuls L entlang der Achse. Der Dozent lässt wieder los."
    )
    scene.begin_ambient_camera_rotation(rate=0.025)
    clock.run(scene, 4.0, 1.0)
    say(
        "Beobachtung 2: Das drehende Rad fällt nicht. Es weicht senkrecht zur Fallrichtung aus: Die Achse "
        "wandert waagerecht im Kreis. Das ist die Präzession."
    )
    clock.run(scene, 10.0, 1.0)
    scene.stop_ambient_camera_rotation()

    rope = line3([0, 0, 0], [0, 0, 3.2], C_NOTE, 3)
    bar = line3([-2.2, 0, 3.2], [2.2, 0, 3.2], C_AXIS, 8)
    scene.play(Create(rope), Create(bar))
    say(
        "Gegenprobe: Es klebt nichts an der Hand. Der Dozent hängt die Achse in eine Schlinge an einer "
        "Querstange. Auch dann fällt das drehende Rad nicht, sondern präzediert."
    )
    clock.rewind()
    scene.begin_ambient_camera_rotation(rate=0.025)
    clock.run(scene, 6.0, 1.0)
    scene.stop_ambient_camera_rotation()

    say(
        "Ursache: dL/dt = M. Das Drehmoment steht senkrecht auf L. Deshalb ändert sich L nur in der "
        "Richtung, nicht im Betrag: L dreht sich in der Zeit dt um den kleinen Winkel dφ."
    )
    inset = VGroup(
        Arrow(ORIGIN, RIGHT * 2.2, buff=0, color=C_L, stroke_width=6),
        Arrow(RIGHT * 2.2, RIGHT * 2.2 + UP * 0.7, buff=0, color=C_DL, stroke_width=6),
        DashedLine(ORIGIN, RIGHT * 2.2 + UP * 0.7, color=C_L),
        Arc(radius=1.2, start_angle=0, angle=0.31, color=C_WP, stroke_width=4),
        formula("\\boldsymbol{L}", C_L, 0.7).move_to(RIGHT * 1.0 + DOWN * 0.3),
        formula("\\mathrm{d}\\boldsymbol{L}", C_DL, 0.7).move_to(RIGHT * 2.75 + UP * 0.35),
        formula("\\mathrm{d}\\varphi", C_WP, 0.6).move_to(RIGHT * 1.55 + UP * 0.15),
    )
    inset.scale(0.8).to_corner(DL, buff=0.7).shift(UP * 1.5)
    hud_in(scene, inset)
    steps = VGroup(
        formula("|\\mathrm{d}\\boldsymbol{L}|=L\\,\\mathrm{d}\\varphi", TEXT, 0.8),
        formula(
            "\\left|\\frac{\\mathrm{d}\\boldsymbol{L}}{\\mathrm{d}t}\\right|=L\\,\\dot\\varphi=M",
            TEXT,
            0.8,
        ),
        formula(
            "\\omega_P=\\dot\\varphi=\\frac{M}{L}=\\frac{M}{I\\,\\omega}",
            TEXT,
            0.9,
            {"\\omega_P": C_WP, "M": C_M, "L": C_L},
        ),
    ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
    steps.to_corner(UL, buff=0.5).shift(DOWN * 1.2)
    for item in steps:
        scene.add_fixed_in_frame_mobjects(item)
        item.set_opacity(0)
    scene.add(steps)
    for item in steps:
        scene.play(item.animate.set_opacity(1), run_time=0.7)
        scene.wait(2.5)
    say(
        "Der Betrag von dL/dt ist L mal die Winkelgeschwindigkeit dφ/dt, mit der sich L dreht. Das ist "
        "die Präzessionskreisfrequenz ω_P. Diese Form gilt für die waagerechte Achse."
    )

    mgl = WHEEL.mgl
    angular = WHEEL.i3 * OMEGA3
    measured = heavy_top.mean_precession_rate(run)
    table = (
        card(
            paragraph(
                [
                    "Rechenbeispiel (Zahlen aus dem Skript, nicht im Hörsaal gemessen)",
                    f"m = 3,0 kg, I = 0,12 kg m², r = 0,20 m, 5 Hz  ⇒  ω = {OMEGA3:.1f} s⁻¹",
                    f"M = m g r = {mgl:.2f} N m,   L = I ω = {angular:.2f} kg m²/s",
                    f"ω_P = M / L = {mgl / angular:.2f} s⁻¹   (Umlaufdauer {2 * np.pi / (mgl / angular):.1f} s)",
                    f"In der Simulation gemessen: {measured:.2f} s⁻¹",
                ],
                24,
                TEXT,
            ),
            color=C_NOTE,
        )
        .to_edge(RIGHT, buff=0.4)
        .shift(UP * 0.4)
    )
    hud_in(scene, table)
    scene.wait(reading_time("x " * 60))
    hud_out(scene, table)

    say(
        "Doppelte Drehzahl: Dreht das Rad doppelt so schnell, ist L doppelt so groß und dasselbe Drehmoment "
        "dreht L nur halb so schnell weiter. Die Präzession wird langsamer."
    )
    fast = heavy_top.simulate(
        WHEEL,
        2 * OMEGA3,
        np.pi / 2,
        heavy_top.slow_precession_rate(WHEEL, 2 * OMEGA3, np.pi / 2),
        16.0,
    )
    state["run"] = fast
    clock.rewind()
    scene.begin_ambient_camera_rotation(rate=0.025)
    clock.run(scene, 6.0, 1.0)
    scene.stop_ambient_camera_rotation()
    say(
        f"Ergebnis: ω_P = M/(I ω) wird mit der Drehzahl kleiner. Hier: {heavy_top.mean_precession_rate(run):.2f} s⁻¹ "
        f"bei 5 Hz und {heavy_top.mean_precession_rate(fast):.2f} s⁻¹ bei 10 Hz. Je schneller das Rad dreht, "
        f"desto langsamer präzediert es, und desto ruhiger steht die Achse."
    )
    scene.play(FadeOut(*scene.mobjects))
