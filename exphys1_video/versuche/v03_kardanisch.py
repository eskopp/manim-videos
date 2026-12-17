from manim import *

from exphys1_video.physics import heavy_top
from exphys1_video.bausteine.kardanisch import (
    LEVER_FAR,
    LEVER_NEAR,
    N0,
    OMEGA3,
    SPIN_VISUAL,
    TOP,
    angles_from_axis,
    gimbal_rigs,
    stand_rotation,
)
from exphys1_video.theme import *
from exphys1_video.three_d import *
from exphys1_video.versuche.frame import Clip, stage_view

DOWN_G = np.array([0.0, 0.0, -1.0])


def play(scene):
    stage_view(scene, 70, -50, 1.0)
    clip = Clip(
        scene,
        "Der kardanisch aufgehängte Kreisel",
        "Erst drehmomentfrei, dann mit Zusatzgewicht",
        True,
    )
    rigs = gimbal_rigs()
    rigs["stand"].pose(np.eye(3))
    rigs["outer"].pose(heavy_top.euler_matrix(0, 0, 0))
    rigs["inner"].pose(heavy_top.euler_matrix(0.6, 0, 0))
    rigs["rotor"].pose(heavy_top.euler_matrix(0.6, 0, 0))

    clip.step(0)
    scene.play(*[FadeIn(r) for r in rigs.values()])
    center = Dot3D(ORIGIN, radius=0.09, color=C_NOTE)
    scene.play(FadeIn(center))
    clip.side(
        legend([(C_NOTE, "Massenmittelpunkt"), (C_AXIS, "äußerer Ring"), (C_B, "innerer Ring")], 20)
    )
    clip.say(
        "Ein Rotor hängt in zwei Ringen. Alle drei Achsen schneiden sich.",
        "Ein Edelstahlrotor hängt in zwei Ringen, einem äußeren und einem inneren. Die Achse des "
        "Rotors, die Achse des inneren und die Achse des äußeren Rings schneiden sich in einem "
        "Punkt, dem Massenmittelpunkt.",
        bild="Gestell, zwei Ringe und Rotor, orange Punkt im Schnittpunkt.",
    )
    clip.say(
        "Die Lager nehmen nur Kräfte durch den Massenmittelpunkt auf.",
        "Egal, wie man den Rahmen einstellt: Die Lagerkräfte greifen im Schnittpunkt an. Das "
        "resultierende Drehmoment um den Massenmittelpunkt ist null. Der Kreisel ist drehmomentfrei "
        "und in alle Richtungen frei drehbar.",
        bild="Unverändert.",
    )

    clip.step(1)
    free = Playback(60.0)

    def free_pose(name):
        def update(mob, time):
            rs = stand_rotation(time)
            theta, phi = angles_from_axis(rs.T @ N0)
            if name == "stand":
                mob.pose(rs)
            elif name == "outer":
                mob.pose(rs @ heavy_top.euler_matrix(0, phi, 0))
            elif name == "inner":
                mob.pose(rs @ heavy_top.euler_matrix(theta, phi, 0))
            else:
                mob.pose(rs @ heavy_top.euler_matrix(theta, phi, SPIN_VISUAL * time))

        return update

    for name, rig in rigs.items():
        rig.clear_updaters()
        free.bind(rig, free_pose(name))
    l_fixed = arrow3(ORIGIN, N0 * 2.4, C_L, 10)
    scene.add(l_fixed)
    clip.side(legend([(C_L, "L  Drehimpuls, im Raum fest")], 20))
    clip.say(
        "Der Rotor dreht schnell, der Rahmen wird gekippt.",
        "Der Rotor wird auf Touren gebracht. Der Drehimpuls L zeigt entlang der Rotorachse, der "
        "blaue Pfeil. Dann dreht und kippt er den ganzen Rahmen in verschiedene Richtungen.",
        free,
        1.0,
        bild="Gestell wackelt, Ringe folgen, blauer Pfeil bleibt ruhig.",
    )

    clip.step(2)
    clip.say(
        "Die Ringe folgen, L bleibt im Raum fest.",
        "Die Ringe folgen der Bewegung, der Rotor dreht weiter, aber der blaue Pfeil L bleibt im Raum "
        "stehen. Weil kein Drehmoment wirkt, gilt dL nach dt gleich null.",
        free,
        1.0,
        bild="Der blaue Pfeil bleibt fest, das Gestell bewegt sich.",
    )
    clip.say(
        "Drehmomentfrei, aber nicht kräftefrei: Die Kräfte heben sich auf.",
        "Genau genommen ist der Kreisel drehmomentfrei, aber nicht kräftefrei. "
        "Schwerkraft und Lagerkräfte wirken weiter. Solange der Massenmittelpunkt ruht, heben sie sich "
        "auf, und sie haben keinen Hebelarm um den Massenmittelpunkt.",
        free,
        1.0,
        bild="Unverändert.",
    )

    clip.say(
        "Darum behält die Rotorachse in Kreiselinstrumenten ihre Richtung.",
        "Anwendung aus der Literatur: Weil der Drehimpuls im Raum fest bleibt, behält die Rotorachse "
        "ihre Richtung, auch wenn das Gerät bewegt wird. Darauf beruhen kardanisch gelagerte "
        "Kreiselinstrumente.",
        free,
        1.0,
        bild="Gestell wackelt weiter, blauer Pfeil bleibt fest.",
    )

    scene.remove(l_fixed)
    for rig in rigs.values():
        rig.clear_updaters()
    clip.side_clear()
    near_top = heavy_top.Top(lever=LEVER_NEAR, **TOP)
    far_top = heavy_top.Top(lever=LEVER_FAR, **TOP)
    runs = {
        "near": heavy_top.simulate(near_top, OMEGA3, np.radians(60), 0.0, 24.0),
        "far": heavy_top.simulate(
            far_top,
            OMEGA3,
            np.radians(60),
            heavy_top.slow_precession_rate(far_top, OMEGA3, np.radians(60)),
            70.0,
        ),
    }
    state = {"run": runs["near"], "lever": LEVER_NEAR}
    heavy = Playback(24.0)

    def heavy_pose(name):
        def update(mob, time):
            theta, phi, psi = state["run"].at(time)
            if name == "stand":
                mob.pose(np.eye(3))
            elif name == "outer":
                mob.pose(heavy_top.euler_matrix(0, phi, 0))
            elif name == "inner":
                mob.pose(heavy_top.euler_matrix(theta, phi, 0))
            else:
                mob.pose(heavy_top.euler_matrix(theta, phi, psi))

        return update

    def axis_now():
        return heavy_top.euler_matrix(*state["run"].at(heavy.now()))[:, 2]

    for name, rig in rigs.items():
        heavy.bind(rig, heavy_pose(name))
    mass = Dot3D(ORIGIN, radius=0.17, color=C_G)
    mass.add_updater(lambda m: m.move_to(axis_now() * state["lever"]))

    clip.step(1)
    scene.play(FadeIn(mass))
    clip.say(
        "Ein Zusatzgewicht wird an die Rotorachse geschraubt.",
        "Jetzt wird ein Zusatzgewicht an die Achse geschraubt. Der Massenmittelpunkt wandert aus "
        "dem Schnittpunkt der drei Achsen heraus. Aus dem drehmomentfreien Kreisel wird ein schwerer "
        "Kreisel.",
        bild="Violetter Punkt, das Zusatzgewicht, nahe der Mitte der Rotorachse.",
    )
    r_arrow = vector_at(lambda: ORIGIN, lambda: axis_now() * state["lever"], C_R, 1.0, 6)
    g_arrow = vector_at(lambda: axis_now() * state["lever"], lambda: DOWN_G * 0.9, C_G, 1.0, 6)
    m_arrow = vector_at(
        lambda: ORIGIN,
        lambda: np.cross(axis_now() * state["lever"], DOWN_G) * 1.6,
        C_M,
        1.0,
        7,
    )
    l_arrow = vector_at(lambda: ORIGIN, lambda: axis_now() * 2.0, C_L, 1.0, 9)
    scene.add(r_arrow, g_arrow, m_arrow, l_arrow)
    clip.side(legend([(C_R, "r  Hebelarm"), (C_G, "m g"), (C_M, "M = r × m g"), (C_L, "L")], 20))
    clip.step(2)
    clip.say(
        "Das Gewicht sitzt nahe der Mitte: kaum Wirkung.",
        "Zuerst sitzt das Gewicht noch nahe am Schnittpunkt. Der Hebelarm r ist klein, also ist auch "
        "das Drehmoment M klein. Man sieht fast nichts, die Achse wandert kaum.",
        heavy,
        1.0,
        bild="Kleine Pfeile r und M, Rotorachse bleibt fast stehen.",
    )
    state["run"], state["lever"] = runs["far"], LEVER_FAR
    heavy.duration = 70.0
    heavy.rewind()
    clip.say(
        "Weiter außen: Die Achse wandert waagerecht im Kreis.",
        "Sitzt das Gewicht weiter außen, ist das Drehmoment groß. Jetzt wandert die Rotorachse "
        "waagerecht im Kreis. Der Kreisel fällt nicht um, er weicht seitlich aus: Das ist die "
        "Präzession.",
        heavy,
        1.0,
        bild="Langer Hebelarm r, großer Pfeil M, Achse kreist waagerecht.",
    )

    clip.step(3)
    clip.side(
        formula(
            "\\omega_P=\\frac{M}{I\\,\\omega}=\\frac{m\\,g\\,r}{I\\,\\omega}",
            TEXT,
            0.8,
            {"\\omega_P": C_WP},
        )
    )
    clip.say(
        "Die Schwerkraft am Hebelarm erzeugt M. M steht senkrecht auf L.",
        "Warum? Die Schwerkraft am Hebelarm r erzeugt das Drehmoment M gleich r kreuz m g. Bei schneller "
        "Drehung liegt L fast entlang der Achse, also entlang r. Dann steht M senkrecht auf L und ändert "
        "L nur in der Richtung, nicht im Betrag. Deshalb weicht die Achse seitlich aus.",
        heavy,
        1.0,
        bild="Pfeile r, m g, M und L, Formel für ω_P in der Seitenleiste.",
    )
    clip.say(
        "Größerer Hebelarm, größeres M, schnellere Präzession.",
        "Je größer der Hebelarm, desto größer das Drehmoment und desto schneller die Präzession. Ohne "
        "Gewicht im Schnittpunkt gibt es keine Präzession. Je schneller der Rotor dreht, desto "
        "langsamer präzediert er.",
        heavy,
        1.0,
        minimum=8.0,
        bild="Achse kreist weiter.",
    )
    clip.end()
