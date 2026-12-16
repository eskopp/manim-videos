from manim import *

from exphys1_video.physics import constrained_gyro
from exphys1_video.scenes.s09_zwang import (
    C_AXIS_B,
    GYRO,
    PHI0,
    SPIN_VISUAL,
    figure,
    platform_body,
    rotor_body,
    swivel_axis,
)
from exphys1_video.theme import *
from exphys1_video.three_d import *
from exphys1_video.versuche.frame import Clip, stage_view

DURATION = 80.0


def play(scene):
    stage_view(scene, 64, -52, 0.72)
    clip = Clip(
        scene, "Der Kreisel unter Zwang", "Gefesselter Kreisel auf der drehenden Plattform", True
    )
    platform = Rig(platform_body())
    b_axis = Rig(swivel_axis())
    rotor = Rig(rotor_body())
    c_line = DashedLine(OUT * -1.6, OUT * 2.6, color=C_AXIS)
    pivot = Dot3D(ORIGIN, radius=0.08, color=C_NOTE)
    for rig in (platform, b_axis):
        rig.pose(np.eye(3))
    rotor.pose(rotation_to(figure(PHI0)))

    clip.step(0)
    scene.play(FadeIn(platform), FadeIn(b_axis), FadeIn(rotor), Create(c_line), FadeIn(pivot))
    clip.side(
        legend(
            [
                (C_FIG, "A  Figurenachse"),
                (C_AXIS_B, "B  drehbare Achse"),
                (C_AXIS, "C  Plattformachse"),
            ],
            20,
        )
    )
    clip.side(tag("Rekonstruktion nach Folie 86 und Tafel", C_NOTE, 16))
    clip.say(
        "Eine Plattform dreht um C. Darauf sitzt ein Kreisel mit Gelenk B.",
        "Eine Plattform dreht um die Achse C. Darauf sitzt ein Kreisel, dessen Gelenk nur eine Drehung "
        "um die Achse B erlaubt. B ist an die Plattform gebunden und schließt mit C einen festen "
        "Winkel ein.",
        bild="Scheibe mit Rotor, Gelenkachse B und gestrichelte Achse C.",
    )
    clip.say(
        "Der Rotor dreht schnell um A, und A steht senkrecht auf B.",
        "Der Rotor dreht schnell um seine Figurenachse A, und A steht senkrecht auf B. Das ist der "
        "Zwang: Der Dozent sagte, was der Kreisel nicht kann, ist die Achse B zu verlassen.",
        bild="Unverändert.",
    )
    clip.side(tag("Antrieb nicht gesichert", C_NOTE, 16))
    clip.say(
        "Wie der Rotor angeworfen wurde, ist nicht belegt.",
        "Wie der Rotor angeworfen wurde, ist in den Unterlagen nicht belegt. Auf einem Foto hält der "
        "Dozent eine Bohrmaschine an einen Kreisel. Einen Druckluftantrieb belegen die Unterlagen "
        "nicht. Das Ergebnis des Plattformversuchs ist in der Aufnahme nicht zu verstehen.",
        bild="Unverändert, Hinweis in der Seitenleiste.",
    )

    clip.step(1)
    clock = Playback(DURATION)
    run = constrained_gyro.simulate(GYRO, PHI0, DURATION, 1 / 120)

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
    b_hat = GYRO.swivel_axis_in_platform()

    def l_now():
        return plat(clock.now()) @ figure(run.at(clock.now())) * 2.0

    l_arrow = vector_at(lambda: ORIGIN, l_now, C_L, 1.0, 9)
    scene.add(l_arrow)
    value = DecimalNumber(0, num_decimal_places=0, unit="^{\\circ}", color=C_FIG)
    value.add_updater(
        lambda m: m.set_value(np.degrees(np.arccos(np.clip(figure(run.at(clock.now()))[2], -1, 1))))
    )
    readout = VGroup(sans("Winkel A–C:", 20, TEXT), value).arrange(RIGHT, buff=0.15)
    clip.side(legend([(C_L, "L  Drehimpuls des Rotors")], 20))
    clip.side(readout)
    clip.say(
        "Die Plattform steht, der Rotor dreht, A zeigt in eine Richtung.",
        "Zuerst steht die Plattform. Der Rotor dreht, sein Drehimpuls L, der blaue Pfeil, zeigt "
        "entlang A. Dann beginnt die Plattform zu drehen. Zur Vereinfachung ist im Modell die "
        "Bewegung um B leicht gedämpft.",
        clock,
        1.0,
        bild="Plattform beginnt zu drehen, A schwenkt um B.",
    )

    clip.step(2)
    clip.say(
        "A schwenkt um B und nähert sich der Plattformachse C.",
        "Beobachtung: Die Achse A des Rotors schwenkt um B und stellt sich so ein, dass sie auf die "
        "Drehachse C der Plattform zukommt. Erst dann hört die Drehung um B auf.",
        clock,
        1.0,
        bild="Der Winkel A–C sinkt und bleibt dann konstant.",
    )
    final_angle = np.degrees(np.arccos(figure(np.pi)[2]))
    clip.say(
        f"Endlage: A liegt mit B und C in einer Ebene, Winkel zu C etwa {final_angle:.0f} Grad.",
        f"In der Endlage liegen A, B und C in einer Ebene. Der Winkel zu C ist nicht null, sondern "
        f"{final_angle:.0f} Grad, denn A muss auf B senkrecht stehen. Näher kann A der Achse C nicht kommen.",
        clock,
        1.0,
        bild="Winkelanzeige bleibt bei etwa 40 Grad.",
    )
    clip.say(
        "Der Drehimpuls stellt sich gleichsinnig zur Plattformdrehung ein.",
        "Der Rotor stellt sich so ein, dass sein Drehimpuls möglichst gleichsinnig zur Drehung der "
        "Plattform zeigt. Das ist die stabile Lage. Die entgegengesetzte Lage ist nur ein "
        "labiles Gleichgewicht.",
        clock,
        1.0,
        bild="L zeigt in Drehrichtung der Plattform.",
    )
    clip.say(
        "Ein roter Punkt auf A zeigt zur Plattformachse: ein Kompass.",
        "Hätte A oben einen roten Punkt, würde er immer zur Plattformachse zeigen. Auf der Erde zeigt "
        "er zum geographischen Nordpol, und man hat einen Kompass gebaut: den Kreiselkompass.",
        clock,
        1.0,
        bild="Unverändert.",
    )

    clip.step(3)
    clip.side_pop()
    clip.side_pop()
    omega_vec = vector_at(lambda: ORIGIN, lambda: OUT * 1.3, C_W, 1.0, 8)
    needed = lambda: np.cross(OUT * GYRO.platform, l_now()) * 2.2  # noqa: E731
    m_vec = vector_at(l_now, needed, C_M, 1.0, 8)
    b_world = lambda: plat(clock.now()) @ b_hat  # noqa: E731
    m_par = vector_at(l_now, lambda: np.dot(needed(), b_world()) * b_world(), C_AXIS_B, 1.0, 6)
    scene.add(omega_vec, m_vec, m_par)
    clip.side(
        legend(
            [
                (C_W, "ω  der Plattform"),
                (C_M, "M = ω × L"),
                (C_AXIS_B, "M∥  Anteil längs B"),
            ],
            20,
        )
    )
    clip.say(
        "Damit L mit der Plattform mitdreht, wäre ein Drehmoment M = ω × L nötig.",
        "Warum? Damit L mit der Plattform mitdreht, wäre das Drehmoment M gleich ω kreuz L nötig, mit "
        "ω der Plattform. Die Lager liefern aber nur den Anteil senkrecht zu B.",
        clock,
        1.0,
        bild="Pfeile ω, M und der Anteil M∥ längs B.",
    )
    clip.say(
        "Der Anteil längs B fehlt: L schwenkt um B, bis er null ist.",
        "Der Anteil M parallel zu B kann kein Lager liefern. Er fehlt, und L bleibt gegenüber der "
        "Plattform zurück und schwenkt um B. In der Endlage liegen ω, L und B in einer Ebene, M "
        "parallel ist null, und die Drehung um B ist zu Ende.",
        clock,
        1.0,
        minimum=8.0,
        bild="Der grüne Anteil M∥ schrumpft auf null.",
    )
    clip.end()
