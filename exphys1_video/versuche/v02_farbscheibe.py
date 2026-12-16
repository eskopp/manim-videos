from manim import *

from exphys1_video.physics import rigid_body
from exphys1_video.theme import *
from exphys1_video.three_d import Playback
from exphys1_video.versuche.frame import STAGE_CENTER, Clip

INERTIA = [1.0, 1.0, 1.5]
SPIN = 4.0
KICK = 1.8
RADIUS = 1.9
DISTANCE = 1.27
SHARP = 0.43
RINGS = 9
WEDGES = 54
SLOW = 0.5
SECTOR_COLORS = [ManimColor("#e5483f"), ManimColor("#f2f2f2"), ManimColor("#3a3f4b")]


def mix(colors, weights):
    rgb = sum(w * np.array(c.to_rgb()) for c, w in zip(colors, weights))
    return rgb_to_color(np.clip(rgb, 0, 1))


def disc_cells(center, omega, sharp_radius):
    """Scheibe im Körpersystem. Nahe dem Durchstoßpunkt von ω bleiben die Sektoren erkennbar,
    weiter außen verwischen sie, weil die Bahngeschwindigkeit mit dem Abstand von der Achse wächst.
    """
    axis = np.asarray(omega, dtype=float)
    axis = axis / np.linalg.norm(axis)
    average = mix(SECTOR_COLORS, [1 / 3] * 3)
    cells = VGroup()
    for i in range(RINGS):
        r0, r1 = RADIUS * i / RINGS, RADIUS * (i + 1) / RINGS
        for j in range(WEDGES):
            a0, a1 = TAU * j / WEDGES, TAU * (j + 1) / WEDGES
            mid, radius = 0.5 * (a0 + a1), 0.5 * (r0 + r1)
            point = np.array([radius * np.cos(mid), radius * np.sin(mid), DISTANCE])
            distance = np.linalg.norm(np.cross(point, axis))
            sharp = np.exp(-((distance / sharp_radius) ** 2))
            color = interpolate_color(average, SECTOR_COLORS[int(3 * mid / TAU) % 3], float(sharp))
            corners = [
                center + np.array([r * np.cos(a), r * np.sin(a), 0.0])
                for r, a in ((r0, a0), (r1, a0), (r1, a1), (r0, a1))
            ]
            cells.add(Polygon(*corners, stroke_width=0, fill_color=color, fill_opacity=1))
    return cells


def play(scene):
    clip = Clip(scene, "Die Farbscheibe", "Die momentane Drehachse sichtbar machen")
    center = STAGE_CENTER
    run = rigid_body.integrate(INERTIA, [KICK, 0.0, SPIN], 80.0, 1 / 60)
    clock = Playback(80.0)

    def omega_now():
        return run.at(clock.now())[0]

    def piercing_point():
        w = omega_now()
        return center + np.array([DISTANCE * w[0] / w[2], DISTANCE * w[1] / w[2], 0.0])

    clip.step(0)
    at_rest = disc_cells(center, [0.0, 0.0, 1.0], 50.0)
    outline = Circle(radius=RADIUS, color=EDGE, stroke_width=3).move_to(center)
    hub = Dot(center, radius=0.07, color=C_FIG)
    scene.play(FadeIn(at_rest), Create(outline), FadeIn(hub))
    clip.side(legend([(C_FIG, "Figurenachse, Scheibenmitte"), (C_W, "Durchstoßpunkt von ω")], 20))
    clip.say(
        "Auf der Figurenachse sitzt eine Scheibe mit drei Farbsektoren.",
        "Auf der Figurenachse eines symmetrischen Kreisels sitzt eine Scheibe, die in drei Sektoren "
        "geteilt ist: rot, weiß und schwarz. Wir schauen hier genau in Richtung der Figurenachse auf "
        "sie, so wie sie sich mit dem Kreisel mitdreht.",
        bild="Ruhende Scheibe mit drei Farbsektoren, grüner Punkt in der Mitte.",
    )
    clip.say(
        "Eine Kamera projiziert die Scheibe an die Wand.",
        "Im Hörsaal wurde die Scheibe mit einer Kamera an die Wand projiziert. Eine Folie zeigt "
        "dasselbe Bild. Hier ist es nachgezeichnet, ohne das Originalbild.",
        bild="Unverändert. Das Bild ist nachgezeichnet, kein Originalfoto.",
    )

    clip.say(
        "Warum drei Farben? Sie machen die Bewegung sichtbar.",
        "Die drei Farben haben einen Zweck. Solange sich die Scheibe kaum bewegt, sieht man die "
        "einzelnen Sektoren. Bewegt sich ein Punkt der Scheibe schnell, mischen sich die Farben im "
        "Auge. So verrät die Schärfe des Bildes, wie schnell sich eine Stelle bewegt.",
        bild="Unverändert, die Sektoren sind einzeln zu sehen.",
    )

    clip.step(1)
    spinning = disc_cells(center, [0.0, 0.0, 1.0], SHARP)
    scene.play(FadeOut(at_rest), FadeIn(spinning), run_time=1.0)
    clip.say(
        "Der Kreisel dreht um die Figurenachse: nur die Mitte bleibt scharf.",
        "Dreht der Kreisel genau um seine Figurenachse, ist nur die Mitte der Scheibe scharf zu "
        "erkennen. Dort ruht die Scheibe fast. Weiter außen bewegt sie sich schnell, und die Farben "
        "verschmieren zu einem grauen Mittelton.",
        bild="Nur die Scheibenmitte zeigt noch die drei Sektoren, außen grau.",
    )
    cells = always_redraw(lambda: disc_cells(center, omega_now(), SHARP))
    point = always_redraw(lambda: Dot(piercing_point(), radius=0.09, color=C_W))
    path = Circle(
        radius=DISTANCE * KICK / SPIN, color=C_W, stroke_width=2, stroke_opacity=0.7
    ).move_to(center)
    scene.remove(spinning)
    scene.add(cells, outline, hub)
    scene.play(FadeIn(path), FadeIn(point))
    clip.say(
        "Der Dozent stößt den Kreisel an, er nutiert.",
        "Jetzt stößt der Dozent den Kreisel an. Er nutiert, und die momentane Drehachse wandert. Der "
        "gelbe Punkt zeigt, wo die Achse ω die Scheibe durchstößt. Er läuft auf einem Kreis um die "
        "Mitte.",
        clock,
        SLOW,
        bild="Gelber Punkt auf einem Kreis um die Mitte, die scharfe Stelle wandert mit.",
    )

    clip.step(2)
    clip.say(
        "Die scharfe Stelle folgt dem Durchstoßpunkt von ω.",
        "Die Beobachtung: Die scharfe Stelle folgt dem gelben Punkt. Genau dort, wo die momentane "
        "Drehachse die Scheibe durchstößt, sind die Farbsektoren zu erkennen. Überall sonst sind die "
        "Farben verwischt.",
        clock,
        SLOW,
        bild="Scharfe Zone wandert mit dem gelben Punkt.",
    )
    clip.say(
        "Der Durchstoßpunkt fällt nicht mit der Figurenachse zusammen.",
        "Der Punkt liegt nicht in der Mitte. Die momentane Drehachse fällt also nicht mit der "
        "Figurenachse zusammen, sondern wandert um sie herum. Genau das macht der Versuch sichtbar.",
        clock,
        SLOW,
        bild="Der gelbe Punkt bleibt abseits der Mitte und kreist.",
    )

    clip.step(3)
    clip.side(formula("v=\\omega\\,r_\\perp", TEXT, 1.3, {"v": C_L, "\\omega": C_W}))
    clip.side(sans("r_⊥: Abstand von der", 20, MUTED))
    clip.side(sans("momentanen Drehachse", 20, MUTED), 0.4)
    clip.say(
        "Die Bahngeschwindigkeit wächst mit dem Abstand von der Achse.",
        "Warum? Ein Punkt im Abstand r senkrecht zur momentanen Drehachse bewegt sich mit der "
        "Bahngeschwindigkeit v gleich ω mal r. Nahe der Achse ist r klein, also bewegt sich die "
        "Scheibe dort kaum.",
        clock,
        SLOW,
        bild="Formel v = ω r senkrecht in der Seitenleiste.",
    )
    clip.say(
        "Dort sieht das Auge die einzelnen Farben, außen nicht.",
        "Weil sich die Scheibe dort kaum bewegt, sieht das Auge die einzelnen Farben. Weiter außen "
        "ist v groß, und die drei Farben verschmieren zu einem Mittelton.",
        clock,
        SLOW,
        bild="Scharfe Mitte um den Punkt, graue Außenzone.",
    )
    clip.say(
        "Der gelbe Kreis ist die Bahn des Durchstoßpunktes auf der Scheibe.",
        "Der gelbe Kreis zeigt die Bahn des Durchstoßpunktes. Ihr Radius hängt davon ab, wie weit ω "
        "von der Figurenachse entfernt liegt. Ein stärkerer Stoß ergibt einen größeren Kreis, ohne "
        "Stoß schrumpft er zu einem Punkt in der Mitte.",
        clock,
        SLOW,
        bild="Gelber Kreis, Punkt läuft darauf.",
    )
    clip.say(
        "Die Farbscheibe macht die momentane Drehachse sichtbar.",
        "Zusammengefasst: Die Farbscheibe macht die momentane Drehachse sichtbar. Sie liegt beim "
        "nutierenden Kreisel nicht in der Figurenachse, sondern läuft um sie herum.",
        clock,
        SLOW,
        minimum=8.0,
        bild="Der gelbe Punkt läuft weiter auf dem Kreis.",
    )
    clip.end()
