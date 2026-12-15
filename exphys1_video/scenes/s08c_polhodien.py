from manim import *

from exphys1_video.physics import rigid_body
from exphys1_video.theme import *
from exphys1_video.three_d import *

INERTIA, _ = rigid_body.cuboid_inertia(1.0, 0.1, 0.2, 0.3)
RADIUS = 2.3


def sphere_wire():
    lines = VGroup()
    for k in range(1, 6):
        z = RADIUS * (k / 3.0 - 1.0)
        r = np.sqrt(max(RADIUS**2 - z**2, 0.0))
        lines.add(ring3(OUT * z, OUT, r, EDGE, 1, 0.8))
    for k in range(6):
        angle = PI * k / 6
        normal = np.array([-np.sin(angle), np.cos(angle), 0.0])
        lines.add(ring3(ORIGIN, normal, RADIUS, EDGE, 1, 0.8))
    return lines


def start_directions():
    out = []
    for ax in (0, 2):
        for eps in (0.12, 0.25, 0.4, 0.6):
            for phase in (0.0, PI):
                d = np.zeros(3)
                d[ax] = 1.0
                d[(ax + 1) % 3] = eps * np.cos(phase)
                d[(ax + 2) % 3] = eps * np.sin(phase)
                out.append(d / np.linalg.norm(d))
    for eps in (0.03, 0.15, 0.3):
        for sign in (1, -1):
            d = np.array([eps, 1.0, 0.0 + sign * eps * 0.7])
            out.append(d / np.linalg.norm(d))
    return out


def play(scene):
    setup(scene, 62, -35)
    say = Say(scene, fixed=True)
    title = heading("Erhaltungsgrößen und Polhodien", "Warum die mittlere Achse anders ist")
    hud_in(scene, title)
    run = rigid_body.integrate(INERTIA, [0.3, 5.0, 0.4], 40.0, 1 / 120)
    l2 = np.sum(run.angular_momentum_body**2, axis=1)
    drift_l = np.ptp(l2) / l2[0]
    drift_e = np.ptp(run.energy) / run.energy[0]
    space = run.angular_momentum_space
    drift_space = np.abs(space - space[0]).max() / np.linalg.norm(space[0])
    box = (
        card(
            paragraph(
                [
                    "Kontrolle der Rechnung (40 s, I_a < I_b < I_c)",
                    f"Betrag von L, Quadrat im Körpersystem:  Abweichung {drift_l:.0e}",
                    f"Rotationsenergie:  Abweichung {drift_e:.0e}",
                    f"L im Raum (Vektor):  größte Abweichung {drift_space:.0e}",
                ],
                24,
                TEXT,
            ),
            color=C_NOTE,
        )
        .to_corner(UL, buff=0.5)
        .shift(DOWN * 1.2)
    )
    hud_in(scene, box)
    say(
        "Energie und Drehimpuls bleiben erhalten. Das ist kein Zufall der Zeichnung: Die numerische "
        "Integration der Eulerschen Gleichungen hält beide auf viele Stellen konstant. L im Raum ändert sich nicht."
    )
    hud_out(scene, box)

    wire = sphere_wire()
    axes = body_axes(RADIUS + 0.4)
    scene.play(Create(wire), Create(axes))
    key = legend([(C_A, "a-Achse"), (C_B, "b-Achse"), (C_C, "c-Achse")], 24).to_corner(UR, buff=0.5)
    hud_in(scene, key)
    say(
        "Modell: Wir betrachten im Körpersystem die Spitze von L. Weil |L| konstant ist, liegt sie auf einer "
        "Kugel. Weil auch die Energie konstant ist, liegt sie zugleich auf dem Energieellipsoid. Die Bahn ist "
        "der Schnitt von beiden: eine Polhodie."
    )
    note = (
        tag("Modell, nicht aus der Vorlesung", C_NOTE, 20)
        .next_to(title, DOWN, buff=0.2)
        .align_to(title, LEFT)
    )
    hud_in(scene, note)

    curves = VGroup()
    for direction in start_directions():
        path = rigid_body.polhode(INERTIA, direction, 16.0, 1 / 60) * RADIUS
        energy = float(np.sum((path[0] / RADIUS) ** 2 / INERTIA))
        curve = VMobject(stroke_width=3)
        curve.set_points_as_corners([p for p in path])
        curve.set_shade_in_3d(True)
        curves.add(curve)
    shades = color_gradient([C_A, C_WP, C_B, C_WP, C_C], len(curves))
    for curve, shade in zip(curves, shades):
        curve.set_color(shade)
    scene.play(LaggedStart(*[Create(c) for c in curves], lag_ratio=0.08), run_time=6)
    scene.begin_ambient_camera_rotation(rate=0.07)
    scene.wait(6)
    scene.stop_ambient_camera_rotation()
    say(
        "Um die a-Achse und um die c-Achse laufen kleine geschlossene Kurven. Eine kleine Störung bleibt in "
        "der Nähe: Diese Drehungen sind stabil. Das gilt auch ohne Linearisierung, denn die Kurven sind die "
        "vollständige Bewegung."
    )
    say(
        "Um die b-Achse kreuzen sich die Kurven: ein Sattelpunkt. Kleine Abweichungen laufen weit weg. Der "
        "Körper schlägt typischerweise um, kommt aber auf derselben Bahn wieder zurück, wenn es keine Reibung gibt."
    )

    scene.play(FadeOut(curves))
    say(
        "Reale Körper verlieren durch innere Reibung Energie. Als Modell nehmen wir eine Reibung, die den "
        "Gesamtdrehimpuls erhält und nur die Energie senkt. Wir starten nahe der b-Achse."
    )
    damped = rigid_body.integrate(INERTIA, [0.1, 5.0, 0.3], 160.0, 1 / 30, damping=0.06)
    path = damped.angular_momentum_body
    path = path / np.linalg.norm(path, axis=1)[:, None] * RADIUS
    trace = VMobject(color=C_WARN, stroke_width=4)
    trace.set_points_as_corners([p for p in path[::2]])
    trace.set_shade_in_3d(True)
    scene.play(Create(trace), run_time=12, rate_func=linear)
    energy_ratio = damped.energy[-1] / damped.energy[0]
    final = np.abs(damped.angular_momentum_body[-1])
    say(
        f"Die Spitze von L wandert auf die c-Achse zu, die Achse mit dem größten Trägheitsmoment. Dabei sinkt "
        f"die Energie auf {energy_ratio * 100:.0f} % des Anfangswerts, |L| bleibt gleich. Bei festem |L| ist "
        f"E = L_a²/2I_a + L_b²/2I_b + L_c²/2I_c ≥ L²/(2 I_c). Das Minimum liegt auf der c-Achse."
    )
    say(
        "Ergebnis: Ein idealer Körper schlägt um die mittlere Achse periodisch um und stellt sich nicht auf die "
        "a-Achse ein. Ein realer Körper mit Reibung strebt, bei erhaltenem Drehimpuls, zur Achse mit dem "
        "größten Trägheitsmoment."
    )
    scene.play(FadeOut(*scene.mobjects))
