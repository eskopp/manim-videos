from manim import *

from exphys1_video.physics import heavy_top
from exphys1_video.scenes.s06_fahrrad import LEVER, OMEGA3, WHEEL, wheel_body
from exphys1_video.theme import *
from exphys1_video.three_d import *
from exphys1_video.versuche.frame import Clip, stage_view

DOWN_G = np.array([0.0, 0.0, -1.0])


def play(scene):
    stage_view(scene, 66, -42, 0.8)
    clip = Clip(
        scene, "Das Fahrrad-Vorderrad", "Hand und Schlinge: Das schnelle Rad fällt nicht", True
    )
    wheel = Rig(wheel_body())
    wheel.pose(heavy_top.euler_matrix(np.pi / 2, 0, 0))
    pivot = Dot3D(ORIGIN, radius=0.1, color=C_NOTE)

    clip.step(0)
    scene.play(FadeIn(wheel), FadeIn(pivot))
    clip.side(legend([(C_NOTE, "Haltepunkt (Hand)"), (C_G, "beschwerte Felge")], 20))
    clip.say(
        "Ein altes Vorderrad mit beschwerter Felge, an der Achse gehalten.",
        "Der Dozent empfahl, vor dem Verschrotten eines alten Fahrrads das Vorderrad auszubauen. Die "
        "Felge wird mit einem Gewicht beschwert, damit das Trägheitsmoment groß ist. Eine Achse "
        "führt hindurch, man kann das Rad auf einer Seite halten.",
        bild="Rad mit schwerer Felge, Achse waagerecht, orange Haltepunkt.",
    )
    clip.say(
        "Der Massenmittelpunkt liegt im Abstand r vom Haltepunkt: ein schwerer Kreisel.",
        "Der Massenmittelpunkt liegt nicht im Haltepunkt, sondern ein Stück entfernt, im Abstand r. "
        "Deshalb ist es ein schwerer Kreisel. Die Gewichtskraft m g erzeugt dann ein Drehmoment um den "
        "Haltepunkt.",
        bild="Unverändert.",
    )

    clip.step(1)
    clock = Playback(2.4)
    state = {"run": heavy_top.simulate(WHEEL, 0.0, np.pi / 2, 0.0, 2.4, dt=1 / 240)}

    def axis_now():
        return heavy_top.euler_matrix(*state["run"].at(clock.now()))[:, 2]

    def com():
        return axis_now() * LEVER

    clock.bind(wheel, lambda m, t: m.pose(heavy_top.euler_matrix(*state["run"].at(t))))
    r_arrow = vector_at(lambda: ORIGIN, com, C_R, 1.0, 6)
    g_arrow = vector_at(com, lambda: DOWN_G * 1.1, C_G, 1.0, 6)
    m_arrow = vector_at(lambda: ORIGIN, lambda: np.cross(com(), DOWN_G) * 1.8, C_M, 1.0, 7)
    scene.add(r_arrow, g_arrow, m_arrow)
    clip.side(legend([(C_R, "r  Hebelarm"), (C_G, "m g  Gewichtskraft"), (C_M, "M = r × m g")], 20))
    clip.say(
        "Erster Versuch: Das ruhende Rad wird losgelassen und fällt.",
        "Zuerst lässt der Dozent das ruhende Rad los. Es hat keinen Drehimpuls, der sich dem Drehmoment "
        "widersetzt, und kippt nach unten, wie ein Pendel.",
        clock,
        0.5,
        bild="Das Rad kippt nach unten, Pfeile r, m g und M.",
    )

    spin_rate = heavy_top.slow_precession_rate(WHEEL, OMEGA3, np.pi / 2)
    state["run"] = heavy_top.simulate(WHEEL, OMEGA3, np.pi / 2, spin_rate, 70.0)
    clock.duration = 70.0
    clock.rewind()
    l_arrow = vector_at(lambda: ORIGIN, lambda: axis_now() * 2.2, C_L, 1.0, 9)
    dl_arrow = vector_at(
        lambda: axis_now() * 2.2, lambda: np.cross(com(), DOWN_G) * 0.9, C_DL, 1.0, 7
    )
    scene.add(l_arrow, dl_arrow)
    clip.side(legend([(C_L, "L  Drehimpuls"), (C_DL, "dL  Änderung von L")], 20))
    clip.say(
        "Zweiter Versuch: Das Rad wird schnell angeworfen.",
        "Jetzt wirft er das Rad an, es dreht schnell um seine Achse. Der Drehimpuls L zeigt entlang "
        "der Achse. Dann lässt er das Rad an der Achse los, die er bisher gehalten hat.",
        clock,
        1.0,
        bild="Rad dreht schnell, blauer Pfeil L entlang der Achse.",
    )

    clip.step(2)
    clip.say(
        "Das schnelle Rad fällt nicht. Die Achse wandert waagerecht im Kreis.",
        "Das schnell drehende Rad fällt nicht herunter. Es weicht senkrecht zum Herunterfallen aus: "
        "Die Achse wandert waagerecht im Kreis. Das ist die Präzession.",
        clock,
        1.0,
        bild="Die Achse kreist, das Rad bleibt auf Höhe.",
    )
    rope = line3(ORIGIN, OUT * 2.2, C_NOTE, 3)
    bar = line3([-1.6, 0, 2.2], [1.6, 0, 2.2], C_AXIS, 7)
    scene.play(Create(rope), Create(bar))
    clip.say(
        "Gegenprobe: In der Schlinge fällt das schnelle Rad auch nicht.",
        "Als Gegenprobe gegen den Verdacht, es klebe etwas an der Hand, hängt der Dozent die Achse in "
        "eine Schlinge. Auch dann fällt das drehende Rad nicht, sondern präzediert.",
        clock,
        1.0,
        bild="Seil und Querstange, Rad präzediert weiter.",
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
        "M steht senkrecht auf L: dL zeigt seitlich, L dreht sich weg.",
        "Warum? Das Drehmoment M ist r kreuz m g. Es steht senkrecht auf der Rotorachse und auf der "
        "Gewichtskraft. Weil dL gleich M dt ist, zeigt die Änderung von L seitlich, nicht nach unten.",
        clock,
        1.0,
        bild="Orangefarbener Pfeil dL steht waagerecht, senkrecht zu L.",
    )
    clip.say(
        "Schneller drehen heißt langsamer präzedieren.",
        "Für schnelle Drehung und waagerechte Achse ist die Präzessionsfrequenz M durch I ω. Je "
        "schneller das Rad dreht, desto größer ist L und desto langsamer präzediert es. Das gilt nur, "
        "wenn die Präzession viel langsamer ist als die Drehung.",
        clock,
        1.0,
        bild="Formel für ω_P in der Seitenleiste.",
    )
    clip.say(
        "Beispiel mit Modellzahlen: ω_P etwa 1,6 pro Sekunde.",
        "Ein Rechenbeispiel mit Modellzahlen, nicht aus der Vorlesung: Masse 3 Kilogramm, Hebelarm 0,2 "
        "Meter, Trägheitsmoment 0,12 Kilogramm mal Quadratmeter und 5 Umdrehungen pro Sekunde. Dann "
        "ist ω_P etwa 1,6 pro Sekunde, ein Umlauf dauert rund 4 Sekunden.",
        clock,
        1.0,
        bild="Das Rad kreist einmal in etwa 4 Sekunden.",
    )
    clip.say(
        "Der Dozent bat, das Rad nach der Vorlesung selbst anzuwerfen.",
        "Der Dozent bat die Studierenden, das Rad nach der Vorlesung selbst anzuwerfen und zu fühlen, "
        "was es heißt, die Richtung der Drehachse zu ändern. Man übt dann selbst ein Drehmoment aus, "
        "und das spürt man deutlich.",
        clock,
        1.0,
        minimum=8.0,
        bild="Das Rad präzediert weiter.",
    )
    clip.end()
