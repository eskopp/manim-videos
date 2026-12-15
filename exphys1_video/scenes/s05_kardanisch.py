from manim import *

from exphys1_video.physics import heavy_top
from exphys1_video.theme import *
from exphys1_video.three_d import *

OUTER = 1.7
INNER = 1.3
ROTOR = 0.95
SPIN_VISUAL = 6.0
N0 = np.array([np.sin(1.05) * np.sin(0.35), -np.sin(1.05) * np.cos(0.35), np.cos(1.05)])
TOP = dict(i1=0.8, i3=0.6, mass=0.5)
OMEGA3 = 14.0
LEVER_FAR = 1.0
LEVER_NEAR = 0.1


def ring_in_xz(radius, color, width=4):
    ring = Circle(radius=radius, color=color, stroke_width=width).rotate(PI / 2, axis=RIGHT)
    ring.set_shade_in_3d(True)
    return ring


def stand_body():
    post = line3([0, 0, -OUTER - 0.9], [0, 0, OUTER + 0.2], "#4a7bd0", 8)
    base = Polygon(
        [-0.7, -0.7, -OUTER - 0.9],
        [0.7, -0.7, -OUTER - 0.9],
        [0.7, 0.7, -OUTER - 0.9],
        [-0.7, 0.7, -OUTER - 0.9],
        color="#4a7bd0",
        fill_color="#4a7bd0",
        fill_opacity=0.5,
    )
    group = VGroup(post, base)
    group.set_shade_in_3d(True)
    return group


def gimbal_rigs():
    return {
        "stand": Rig(stand_body()),
        "outer": Rig(ring_in_xz(OUTER, C_AXIS)),
        "inner": Rig(ring_in_xz(INNER, C_B)),
        "rotor": Rig(disc3(ROTOR, 10, C_AXIS, C_NOTE, 4)),
    }


def angles_from_axis(n_stand):
    theta = np.arccos(np.clip(n_stand[2], -1, 1))
    phi = np.arctan2(n_stand[0], -n_stand[1])
    return theta, phi


def stand_rotation(time):
    return rotation_about(OUT, 0.8 * np.sin(0.5 * time)) @ rotation_about(
        RIGHT, 0.5 * np.sin(0.8 * time)
    )


def play(scene):
    setup(scene, 70, -50)
    say = Say(scene, fixed=True)
    rigs = gimbal_rigs()
    title = heading("Versuch 4: Der kardanisch aufgehängte Kreisel", "drehmomentfrei, dann schwer")
    hud_in(scene, title)
    rigs["stand"].pose(np.eye(3))
    rigs["outer"].pose(heavy_top.euler_matrix(0, 0, 0))
    rigs["inner"].pose(heavy_top.euler_matrix(0.6, 0, 0))
    rigs["rotor"].pose(heavy_top.euler_matrix(0.6, 0, 0))
    scene.play(*[FadeIn(r) for r in rigs.values()])
    say(
        "Aufbau: Ein Edelstahlrotor hängt in zwei Ringen (Kardan-Aufhängung). Die Achse des Rotors, die "
        "Achse des inneren Rings und die Achse des äußeren Rings schneiden sich im Massenmittelpunkt."
    )
    center = Dot3D(ORIGIN, radius=0.08, color=C_NOTE)
    scene.play(FadeIn(center))
    say(
        "Egal, wie man den Rahmen dreht: Die Lager nehmen nur Kräfte auf, die durch den Massenmittelpunkt "
        "gehen. Das resultierende Drehmoment um den Massenmittelpunkt ist null."
    )

    clock = Playback(12.0)

    def free_pose(mob_name):
        def update(mob, time):
            rs = stand_rotation(time)
            theta, phi = angles_from_axis(rs.T @ N0)
            if mob_name == "stand":
                mob.pose(rs)
            elif mob_name == "outer":
                mob.pose(rs @ heavy_top.euler_matrix(0, phi, 0))
            elif mob_name == "inner":
                mob.pose(rs @ heavy_top.euler_matrix(theta, phi, 0))
            else:
                mob.pose(rs @ heavy_top.euler_matrix(theta, phi, SPIN_VISUAL * time))

        return update

    for name, rig in rigs.items():
        rig.clear_updaters()
        clock.bind(rig, free_pose(name))
    l_fixed = arrow3(ORIGIN, N0 * 2.6, C_L, 10)
    key = legend([(C_L, "L  Drehimpuls (im Raum fest)")], 24).to_corner(UR, buff=0.5)
    hud_in(scene, key)
    scene.add(l_fixed)
    say(
        "Ausgangssituation: Der Rotor dreht schnell. Sein Drehimpuls L zeigt entlang der Rotorachse. "
        "Jetzt dreht und kippt der Dozent den Rahmen."
    )
    scene.begin_ambient_camera_rotation(rate=0.03)
    clock.run(scene, 12.0, 1.0)
    scene.stop_ambient_camera_rotation()
    say(
        "Beobachtung: Der Rahmen bewegt sich, die Ringe folgen, aber die Drehimpulsachse bleibt im Raum "
        "fest. Weil kein Drehmoment wirkt, gilt dL/dt = 0."
    )
    say(
        "Genau genommen ist der Kreisel drehmomentfrei. Die resultierende Kraft ist ebenfalls null, der "
        "Massenmittelpunkt ruht. Einzelne Kräfte wie Schwerkraft und Lagerkräfte wirken aber weiter und "
        "heben sich auf.",
    )

    scene.remove(l_fixed)
    for rig in rigs.values():
        rig.clear_updaters()
    hud_out(scene, key)
    say(
        "Jetzt schraubt der Dozent ein Zusatzgewicht an die Achse. Der Massenmittelpunkt wandert aus dem "
        "Schnittpunkt der drei Achsen heraus. Der Kreisel ist jetzt ein schwerer Kreisel."
    )

    runs = {
        "near": heavy_top.simulate(
            heavy_top.Top(lever=LEVER_NEAR, **TOP), OMEGA3, np.radians(60), 0.0, 14.0
        ),
        "far": None,
    }
    top_far = heavy_top.Top(lever=LEVER_FAR, **TOP)
    rate_far = heavy_top.slow_precession_rate(top_far, OMEGA3, np.radians(60))
    runs["far"] = heavy_top.simulate(top_far, OMEGA3, np.radians(60), rate_far, 14.0)
    rate_near = heavy_top.simple_precession_rate(heavy_top.Top(lever=LEVER_NEAR, **TOP), OMEGA3)

    state = {"run": runs["near"], "lever": LEVER_NEAR}
    heavy_clock = Playback(14.0)

    def heavy_pose(mob_name):
        def update(mob, time):
            theta, phi, psi = state["run"].at(time)
            if mob_name == "stand":
                mob.pose(np.eye(3))
            elif mob_name == "outer":
                mob.pose(heavy_top.euler_matrix(0, phi, 0))
            elif mob_name == "inner":
                mob.pose(heavy_top.euler_matrix(theta, phi, 0))
            else:
                mob.pose(heavy_top.euler_matrix(theta, phi, psi))

        return update

    mass = Dot3D(ORIGIN, radius=0.16, color=C_G)

    def axis_now():
        return heavy_top.euler_matrix(*state["run"].at(heavy_clock.now()))[:, 2]

    for name, rig in rigs.items():
        heavy_clock.bind(rig, heavy_pose(name))
    mass.add_updater(lambda m: m.move_to(axis_now() * state["lever"]))
    scene.add(mass)
    l_arrow = vector_at(lambda: ORIGIN, lambda: axis_now() * 2.0, C_L, 1.0, 9)
    r_arrow = vector_at(lambda: ORIGIN, lambda: axis_now() * state["lever"], C_R, 1.0, 6)
    g_arrow = vector_at(
        lambda: axis_now() * state["lever"], lambda: np.array([0, 0, -1.0]), C_G, 1.0, 6
    )
    m_arrow = vector_at(
        lambda: ORIGIN,
        lambda: np.cross(axis_now() * state["lever"], np.array([0, 0, -1.0])) * 1.8,
        C_M,
        1.0,
        7,
    )
    scene.add(l_arrow, r_arrow, g_arrow, m_arrow)
    key = legend(
        [(C_L, "L"), (C_R, "r  Hebelarm"), (C_G, "m g"), (C_M, "M = r × m g")], 24
    ).to_corner(UR, buff=0.5)
    hud_in(scene, key)
    say(
        f"Beobachtung 1: Das Gewicht sitzt noch nahe der Mitte. Das Drehmoment M = r × m g ist klein, die "
        f"Präzession ist kaum zu sehen (ω_P ≈ {rate_near:.2f} s⁻¹)."
    )
    heavy_clock.run(scene, 6.0, 1.0)
    state["run"], state["lever"] = runs["far"], LEVER_FAR
    heavy_clock.rewind()
    say(
        f"Beobachtung 2: Das Gewicht sitzt weiter außen. Jetzt ist das Drehmoment groß, und die Achse "
        f"wandert waagerecht im Kreis: Präzession mit ω_P ≈ {rate_far:.2f} s⁻¹."
    )
    scene.begin_ambient_camera_rotation(rate=0.03)
    heavy_clock.run(scene, 12.0, 1.5)
    scene.stop_ambient_camera_rotation()
    formula_box = (
        formula(
            "\\omega_P=\\frac{M}{I\\,\\omega}=\\frac{m\\,g\\,r}{I\\,\\omega}",
            TEXT,
            0.9,
            {"\\omega_P": C_WP, "M": C_M},
        )
        .to_corner(UL, buff=0.5)
        .shift(DOWN * 1.3)
    )
    hud_in(scene, formula_box)
    say(
        "Ursache: Die Schwerkraft am Hebelarm r erzeugt das Drehmoment M. Es steht senkrecht auf L und "
        "dreht L seitlich weiter. Je größer r, desto größer M und desto schneller die Präzession."
    )
    say(
        "Ergebnis: Ein kardanisch aufgehängter Kreisel ist drehmomentfrei, solange der Massenmittelpunkt "
        "im Schnittpunkt der Achsen liegt. Ein Zusatzgewicht macht ihn zum schweren Kreisel, er präzediert."
    )
    scene.play(FadeOut(*scene.mobjects))
