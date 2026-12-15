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


def play(scene):
    setup(scene, 64, -52)
    say = Say(scene, fixed=True)
    title = heading("Versuch 8: Der Kreisel unter Zwang", "gefesselter Kreisel auf der Drehscheibe")
    hud_in(scene, title)
    note = tag("Rekonstruktion nach Folie 86 und Foto, ohne Originalbild", C_NOTE, 20)
    note.to_corner(UR, buff=0.4)
    hud_in(scene, note)

    platform = Rig(platform_body())
    b_axis = Rig(swivel_axis())
    rotor = Rig(rotor_body())
    c_line = DashedLine(OUT * -1.6, OUT * 2.8, color=C_AXIS)
    pivot = Dot3D(ORIGIN, radius=0.08, color=C_NOTE)
    for rig in (platform, b_axis):
        rig.pose(np.eye(3))
    rotor.pose(rotation_to(figure(PHI0)))
    scene.play(FadeIn(platform), FadeIn(b_axis), FadeIn(rotor), Create(c_line), FadeIn(pivot))
    key = (
        legend(
            [
                (C_FIG, "A  Figurenachse (Rotor)"),
                (C_AXIS_B, "B  drehbare Achse"),
                (C_AXIS, "C  Plattformachse"),
            ],
            22,
        )
        .to_corner(UL, buff=0.5)
        .shift(DOWN * 1.2)
    )
    hud_in(scene, key)
    say(
        "Aufbau: Eine Drehscheibe dreht um die Achse C. Darauf sitzt ein Kreisel, dessen Gelenk nur eine "
        "Drehung um die Achse B erlaubt. B ist an die Scheibe gebunden und schließt mit C einen festen Winkel ein. "
        "Der Rotor dreht schnell um seine Figurenachse A, und A steht senkrecht auf B."
    )
    drive = (
        tag("Antrieb nicht gesichert", C_NOTE, 20).next_to(key, DOWN, buff=0.4).align_to(key, LEFT)
    )
    hud_in(scene, drive)
    say(
        "Der Rotor wird vor dem Versuch angeworfen. Einen Druckluftantrieb belegen die Unterlagen nicht: Auf einem "
        "Foto hält der Dozent eine Bohrmaschine an einen Kreisel, und in der Aufnahme sagt er, er habe die Scheibe "
        "mit dem Bohrer angeworfen."
    )
    say(
        "Zwang heißt: Der Kreisel kann sich nur um B drehen. Die Achse B verlassen kann er nicht. Das ist die "
        "Einschränkung der Freiheitsgrade, die dem Versuch den Namen gibt."
    )

    clock = Playback(DURATION)
    run = constrained_gyro.simulate(GYRO, PHI0, DURATION, 1 / 240)

    def phi_now():
        return run.at(clock.now())

    def plat(time):
        return rotation_about(OUT, GYRO.platform * time)

    scene.remove(platform, b_axis, rotor)
    clock.bind(platform, lambda m, t: m.pose(plat(t)))
    clock.bind(b_axis, lambda m, t: m.pose(plat(t)))
    clock.bind(
        rotor,
        lambda m, t: m.pose(
            plat(t) @ rotation_to(figure(run.at(t))) @ rotation_about(OUT, SPIN_VISUAL * t)
        ),
    )
    scene.add(platform, b_axis, rotor)
    l_arrow = vector_at(
        lambda: ORIGIN, lambda: plat(clock.now()) @ figure(phi_now()) * 2.4, C_L, 1.0, 9
    )
    scene.add(l_arrow)
    key2 = (
        legend([(C_L, "L  Drehimpuls des Rotors")], 22)
        .next_to(drive, DOWN, buff=0.4)
        .align_to(key, LEFT)
    )
    hud_in(scene, key2)
    say(
        "Ausgangssituation: Die Scheibe steht noch. Der Rotor dreht, seine Achse A zeigt in eine beliebige "
        "Richtung in der Ebene senkrecht zu B."
    )
    angle_label = sans("Winkel zwischen A und C:", 24, TEXT)
    angle_value = DecimalNumber(0, num_decimal_places=0, unit="^{\\circ}", color=C_FIG)
    angle_value.add_updater(
        lambda m: m.set_value(np.degrees(np.arccos(np.clip(figure(phi_now())[2], -1, 1))))
    )
    angle_group = VGroup(angle_label, angle_value).arrange(RIGHT, buff=0.2).to_corner(DL, buff=0.5)
    hud_in(scene, angle_group)
    say(
        "Durchführung: Die Scheibe wird gedreht, wir blicken von außen auf sie. Im Modell ist die Bewegung des "
        "Kreisels leicht gedämpft. Ohne Dämpfung würde er um die Endlage hin- und herschwingen."
    )
    scene.begin_ambient_camera_rotation(rate=0.025)
    clock.run(scene, 8.0, 1.0)
    say(
        "Beobachtung: Die Achse A des Rotors schwenkt um B und stellt sich so ein, dass sie auf die Drehachse C der "
        "Scheibe zukommt. Erst dann hört die Drehung des Kreisels auf."
    )
    clock.run(scene, 16.0, 1.0)
    scene.stop_ambient_camera_rotation()
    final_angle = np.degrees(np.arccos(figure(np.pi)[2]))
    say(
        f"Im Endzustand liegt A in der Ebene von B und C. Der Winkel zu C ist nicht null, sondern 90° − γ = "
        f"{final_angle:.0f}°, denn A muss auf B senkrecht stehen. Nähern kann sich A der Achse C nur bis dahin."
    )

    scene.remove(l_arrow)
    hud_out(scene, angle_group)
    scene.stop_ambient_camera_rotation()
    say(
        "Ursache, Schritt 1: Würde L mit der Scheibe mitdrehen, müsste ein Drehmoment M = ω × L wirken. Dabei ist ω die "
        "Winkelgeschwindigkeit der Scheibe, und L zeigt entlang A."
    )
    angle_tracker = ValueTracker(PHI0)
    scene.remove(platform, b_axis, rotor)
    still_pose = np.eye(3)
    b_static = Rig(swivel_axis())
    b_static.pose(still_pose)
    rotor_static = Rig(rotor_body())
    rotor_static.add_updater(lambda m: m.pose(rotation_to(figure(angle_tracker.get_value()))))
    rotor_static.pose(rotation_to(figure(PHI0)))
    scene.add(b_static, rotor_static)
    omega_vec = arrow3(ORIGIN, OUT * 1.5, C_W, 8)
    l_vec = vector_at(lambda: ORIGIN, lambda: figure(angle_tracker.get_value()) * 2.2, C_L, 1.0, 8)
    needed = (
        lambda: GYRO.platform * np.cross(OUT, figure(angle_tracker.get_value())) * 2.2 * 1.6
    )  # noqa: E731
    m_vec = vector_at(lambda: figure(angle_tracker.get_value()) * 2.2, needed, C_M, 1.0, 8)
    b_hat = GYRO.swivel_axis_in_platform()
    m_par = vector_at(
        lambda: figure(angle_tracker.get_value()) * 2.2,
        lambda: np.dot(needed(), b_hat) * b_hat,
        C_AXIS_B,
        1.0,
        6,
    )
    scene.add(omega_vec, l_vec, m_vec, m_par)
    key3 = (
        legend(
            [
                (C_W, "ω  Winkelgeschwindigkeit der Scheibe"),
                (C_L, "L"),
                (C_M, "M = ω × L"),
                (C_AXIS_B, "M∥  Komponente längs B"),
            ],
            22,
        )
        .to_corner(UR, buff=0.5)
        .shift(DOWN * 0.8)
    )
    hud_in(scene, key3)
    scene.wait(3)
    say(
        "Schritt 2: Der Kreisel kann sich nur um B drehen. Die Lager nehmen die Komponente von M senkrecht zu B "
        "auf (M⊥). Die Komponente M∥ längs B kann kein Lager liefern. Genau sie fehlt."
    )
    say(
        "Schritt 3: Weil M∥ fehlt, bleibt L gegenüber der Scheibe zurück und schwenkt um B. M∥ ist null, wenn "
        "M senkrecht auf B steht, das heißt, wenn ω, L und die Achse B in einer Ebene liegen. Das ist die "
        "Endkonfiguration der Tafel: komplanar."
    )
    scene.play(angle_tracker.animate.set_value(np.pi), run_time=6)
    plane = Polygon(
        -1.9 * b_hat + OUT * 2.6,
        1.9 * b_hat + OUT * 2.6,
        1.9 * b_hat - OUT * 1.0,
        -1.9 * b_hat - OUT * 1.0,
        color=C_NOTE,
        fill_color=C_NOTE,
        fill_opacity=0.12,
        stroke_width=1,
    )
    plane.set_shade_in_3d(True)
    scene.play(FadeIn(plane))
    say(
        "Im Endzustand liegen ω, L und B in einer Ebene. M∥ ist null, nur M⊥ bleibt, und das nehmen die Lager auf. "
        "Die Drehung um B ist zu Ende."
    )
    formula_box = (
        VGroup(
            formula("M_\\parallel\\propto\\sin\\varphi", C_AXIS_B, 0.9),
            formula(
                "I_t\\,\\ddot\\varphi=I_s\\,s\\,\\Omega\\,\\sin\\gamma\\,\\sin\\varphi+\\dots",
                TEXT,
                0.75,
            ),
            sans("φ = π ist stabil, wenn der Rotor schnell genug dreht", 22, MUTED),
        )
        .arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        .to_corner(DL, buff=0.5)
    )
    hud_in(scene, formula_box)
    mtag = (
        tag("Modellgleichung, eigene Herleitung", C_NOTE, 20)
        .next_to(formula_box, UP, buff=0.2)
        .align_to(formula_box, LEFT)
    )
    hud_in(scene, mtag)
    freq = GYRO.small_oscillation_frequency()
    say(
        f"Das Modell (Lagrange-Funktion, nicht aus der Vorlesung): Die Gleichgewichtslagen sind φ = 0 und φ = π. "
        f"Stabil ist nur φ = π. Dort zeigt der Drehimpulsanteil des Rotors gleichsinnig zur Scheibenachse. Die "
        f"kleine Schwingung hat hier die Kreisfrequenz {freq:.1f} s⁻¹."
    )
    say(
        "Ergebnis: Ein gefesselter Kreisel auf einer drehenden Plattform stellt seine Achse so ein, dass er sich "
        "der Plattformachse möglichst nähert, gleichsinnig. Das ist die Grundlage des Kreiselkompasses."
    )
    scene.play(FadeOut(*scene.mobjects))
