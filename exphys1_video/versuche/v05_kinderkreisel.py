from manim import *

from exphys1_video.physics import heavy_top
from exphys1_video.bausteine.kinderkreisel import LEVER_VIS, OMEGA3, TOP
from exphys1_video.theme import *
from exphys1_video.three_d import *
from exphys1_video.versuche.frame import Clip, stage_view

DOWN_G = np.array([0.0, 0.0, -1.0])
THETA0 = np.radians(45)


def play(scene):
    stage_view(scene, 66, -38, 0.95)
    clip = Clip(scene, "Der Kinderkreisel", "Präzession und Nutation zusammen", True)
    scene.add(floor_grid(1.6, 0.8, EDGE, -0.02))
    body = Rig(top_body(2.4, 0.9, LEVER_VIS))
    tip = Dot3D(ORIGIN, radius=0.08, color=C_NOTE)
    steady_rate = heavy_top.slow_precession_rate(TOP, OMEGA3, THETA0)
    runs = {
        "steady": heavy_top.simulate(TOP, OMEGA3, THETA0, steady_rate, 50.0),
        "nutating": heavy_top.simulate(
            TOP, OMEGA3, THETA0, steady_rate, 120.0, dt=1 / 240, thetadot0=0.9
        ),
    }
    state = {"run": runs["steady"]}
    clock = Playback(50.0)

    def axis_now():
        return heavy_top.euler_matrix(*state["run"].at(clock.now()))[:, 2]

    def com():
        return axis_now() * LEVER_VIS

    clock.bind(body, lambda m, t: m.pose(heavy_top.euler_matrix(*state["run"].at(t))))

    clip.step(0)
    scene.play(FadeIn(body), FadeIn(tip))
    vertical = DashedLine(ORIGIN, OUT * 2.6, color=MUTED)
    scene.play(Create(vertical))
    clip.side(legend([(C_NOTE, "Spitze, Auflagepunkt"), (MUTED, "Senkrechte")], 20))
    clip.say(
        "Ein Kinderkreisel steht mit der Spitze auf dem Tisch.",
        "Ein Kinderkreisel steht mit der Spitze auf dem Tisch. Seine Figurenachse ist gegen die "
        "Senkrechte, die gestrichelte Linie, um den Winkel α geneigt.",
        bild="Kreisel schräg auf der Spitze, gestrichelte Senkrechte.",
    )
    clip.say(
        "Der Massenmittelpunkt liegt über der Spitze: ein schwerer Kreisel.",
        "Anders als beim ersten Versuch liegt der Massenmittelpunkt nicht in der Spitze, sondern "
        "darüber, im Abstand r. Die Gewichtskraft m g erzeugt deshalb ein Drehmoment um den "
        "Auflagepunkt.",
        bild="Unverändert.",
    )

    r_arrow = vector_at(lambda: ORIGIN, com, C_R, 1.0, 6)
    g_arrow = vector_at(com, lambda: DOWN_G * 1.0, C_G, 1.0, 6)
    m_arrow = vector_at(lambda: ORIGIN, lambda: np.cross(com(), DOWN_G) * 1.0, C_M, 1.0, 7)
    l_arrow = vector_at(lambda: ORIGIN, lambda: axis_now() * 2.4, C_L, 1.0, 9)
    dl_arrow = vector_at(
        lambda: axis_now() * 2.4, lambda: np.cross(com(), DOWN_G) * 0.8, C_DL, 1.0, 7
    )
    scene.add(r_arrow, g_arrow, m_arrow, l_arrow, dl_arrow)
    clip.side(
        legend([(C_R, "r"), (C_G, "m g"), (C_M, "M = r × m g"), (C_L, "L"), (C_DL, "dL")], 20)
    )

    clip.step(1)
    clip.say(
        "Der Kreisel dreht schnell und wird losgelassen.",
        "Der Kreisel wird schnell angedreht und losgelassen. Er dreht um seine Figurenachse, und der "
        "Drehimpuls L zeigt entlang dieser Achse. Die Gewichtskraft zieht am Massenmittelpunkt, M zeigt "
        "waagerecht.",
        clock,
        1.0,
        bild="Pfeile r, m g, M waagerecht, L entlang der Achse.",
    )

    clip.step(2)
    clip.say(
        "Der Kreisel fällt nicht. Die Achse wandert auf einem Kegel: Präzession.",
        "Der Kreisel fällt nicht um. Seine Achse wandert auf einem Kegel um die Senkrechte. Das ist "
        "die Präzession. Der Winkel α zur Senkrechten bleibt dabei gleich.",
        clock,
        1.0,
        bild="Die Achse läuft auf einem Kegel um die gestrichelte Senkrechte.",
    )

    clip.step(1)
    state["run"] = runs["nutating"]
    clock.duration = 120.0
    clock.rewind()
    samples = [
        heavy_top.euler_matrix(*runs["nutating"].at(t))[:, 2] * 2.4
        for t in np.arange(0.0, 120.0, 1 / 30)
    ]
    trace = path_so_far(samples, clock, 1 / 30, C_FIG, 3, 10.0)
    scene.add(trace)
    clip.say(
        "Die Achse wird angestoßen.",
        "Jetzt wird die Achse angestoßen. Dadurch kommt zur gleichmäßigen Präzession eine Nickbewegung "
        "dazu.",
        clock,
        1.0,
        bild="Die grüne Spur zeigt, wie die Achsenspitze läuft.",
    )

    clip.step(2)
    clip.say(
        "Präzession und Nutation zusammen: die allgemeine Bewegung.",
        "Die Achse nickt auf und ab, während sie gleichzeitig um die Senkrechte wandert. Präzession "
        "und Nutation zusammen sind die allgemeine Bewegung eines schweren Kreisels. Je nachdem, wo das "
        "Gewicht liegt, überwiegt die Präzession.",
        clock,
        1.0,
        bild="Die Spur zeigt Schleifen oder Wellen um die Kegelbahn.",
    )

    clip.say(
        "Der Anstoß passt nicht zur gleichmäßigen Präzession: Die Achse schwingt.",
        "Warum nickt die Achse? Der Anstoß gibt ihr eine Anfangsbewegung, die nicht zur gleichmäßigen "
        "Präzession passt. Deshalb schwingt sie um ihre mittlere Bahn. Das ist die Nutation.",
        clock,
        1.0,
        bild="Die Spur schwingt um die Kegelbahn.",
    )

    clip.step(3)
    clip.side(formula("\\omega_P=\\frac{m\\,g\\,r}{I\\,\\omega}", TEXT, 0.9, {"\\omega_P": C_WP}))
    clip.side(sans("Näherung für schnelle Drehung", 20, MUTED))
    clip.say(
        "M ist senkrecht zu L, dL zeigt seitlich: L dreht um die Senkrechte.",
        "Warum? Bei schneller Drehung liegt L fast entlang der Figurenachse. Dann steht das Drehmoment M "
        "senkrecht auf L, die Änderung dL zeigt seitlich, und L wandert um die Senkrechte, ohne seinen "
        "Betrag zu ändern. Das ist die gleichmäßige Präzession.",
        clock,
        1.0,
        bild="Pfeil dL steht waagerecht an der Spitze von L.",
    )
    clip.say(
        "Der Winkel α kürzt sich: ω_P hängt nicht von α ab.",
        "Bei geneigter Achse ist das Drehmoment M gleich m g r mal sinus α. Die Änderung von L ist "
        "L mal sinus α mal dφ. Der Faktor sinus α kürzt sich. In dieser Näherung hängt die "
        "Präzessionsfrequenz nicht vom Neigungswinkel ab.",
        clock,
        1.0,
        bild="Formel für ω_P in der Seitenleiste.",
    )
    clip.say(
        "Gleiche Physik wie beim Fahrradrad.",
        "Das ist dieselbe Physik wie beim Fahrrad-Vorderrad. Dort hält die Hand oder die Schlinge die "
        "Achse, hier steht die Spitze auf dem Tisch. In beiden Fällen erzeugt die Gewichtskraft ein "
        "Drehmoment senkrecht zu L.",
        clock,
        1.0,
        bild="Der Kreisel präzediert weiter.",
    )
    clip.say(
        "Gilt nur bei schneller Eigenrotation.",
        "Die Formel gilt nur für die langsame, gleichmäßige Präzession eines Kreisels, der viel schneller "
        "dreht, als er präzediert. Dabei ist I das Trägheitsmoment um die Figurenachse und ω die "
        "Eigenrotation. Bei langsamer Drehung gilt die Näherung nicht mehr, und der Kreisel kippt "
        "schließlich um.",
        clock,
        1.0,
        minimum=16.0,
        bild="Der Kreisel bewegt sich weiter.",
    )
    clip.end()
