from manim import *

from exphys1_video.theme import *
from exphys1_video.three_d import Playback
from exphys1_video.versuche.frame import Clip

RADIUS = 1.15
STEM = 1.6
OFFSET = 0.45
GROUND = -2.0
CENTER_X = -3.6
START_TILT = 8.0
RAMP_START, RAMP_LENGTH, END = 12.0, 34.0, 110.0
SOURCES = [
    "R. J. Cohen: The tippe top revisited, Am. J. Phys. 45, 12 (1977), https://doi.org/10.1119/1.10926",
    "Ebenfeld, Scheck: A new analysis of the tippe top: Asymptotic states and Liapunov stability, https://arxiv.org/abs/chao-dyn/9501008",
]


def smooth(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def tilt_deg(t):
    """Schema: Neigung des Stiels gegen die Senkrechte, 0 Grad = Stiel oben, 180 Grad = Stiel unten."""
    wobble = 1.2 * np.sin(2.4 * t) * (1 - smooth((t - RAMP_START) / RAMP_LENGTH))
    return START_TILT + wobble + (180.0 - START_TILT) * smooth((t - RAMP_START) / RAMP_LENGTH)


def geometry(tilt):
    """Mittelpunkt O, Schwerpunkt G und Auflagepunkt P in der Seitenansicht (Kugel plus Stiel)."""
    theta = np.radians(tilt)
    e3 = np.array([np.sin(theta), np.cos(theta)])
    stem_down = -STEM * e3[1]
    height = max(RADIUS, stem_down)
    center = np.array([CENTER_X, GROUND + height])
    contact = np.array([CENTER_X, GROUND]) if stem_down > RADIUS else center - np.array([0, RADIUS])
    if stem_down <= RADIUS:
        contact = np.array([CENTER_X, GROUND])
    return theta, e3, center, center - OFFSET * e3, contact


def cm_height(tilt):
    _, _, center, cm, _ = geometry(tilt)
    return cm[1] - GROUND


def play(scene):
    clip = Clip(scene, "Der Stehaufkreisel", "Aus der Kugelseite wird die Stielseite")
    clock = Playback(END)

    def now_tilt():
        return tilt_deg(clock.now())

    def body():
        theta, e3, center, cm, contact = geometry(now_tilt())
        sphere = Circle(radius=RADIUS, color=C_AXIS, fill_color=PANEL, fill_opacity=0.9)
        sphere.move_to([*center, 0])
        stem = Line([*center, 0], [*(center + STEM * e3), 0], color=C_FIG, stroke_width=7)
        return VGroup(sphere, stem)

    def markers():
        _, e3, center, cm, contact = geometry(now_tilt())
        return VGroup(
            Dot([*cm, 0], radius=0.11, color=C_G),
            Dot([*center, 0], radius=0.07, color=C_NOTE),
            Dot([*contact, 0], radius=0.09, color=C_M),
        )

    ground = Line([-6.4, GROUND, 0], [-0.6, GROUND, 0], color=EDGE, stroke_width=4)
    spin = CurvedArrow(
        [CENTER_X - 0.9, 1.5, 0], [CENTER_X + 0.9, 1.5, 0], angle=-1.0, color=C_W, stroke_width=5
    )
    body_mob = always_redraw(body)
    marker_mob = always_redraw(markers)

    clip.step(0)
    scene.play(FadeIn(ground), FadeIn(body_mob), FadeIn(marker_mob))
    clip.side(
        legend(
            [
                (C_G, "Schwerpunkt G"),
                (C_NOTE, "Kugelmittelpunkt O"),
                (C_M, "Auflagepunkt P"),
                (C_FIG, "Stiel"),
            ],
            20,
        )
    )
    clip.side(tag("Schema, nicht berechnet", C_NOTE, 18))
    clip.say(
        "Eine Kugel mit Stiel. Der Schwerpunkt liegt unter dem Mittelpunkt.",
        "Der Stehaufkreisel besteht aus einer Kugel mit einem Stiel. Der Schwerpunkt G, der "
        "violette Punkt, liegt nicht im Kugelmittelpunkt O, sondern ein Stück darunter. Die Seitenansicht "
        "zeigt die Kugel auf dem Tisch.",
        bild="Kugel mit Stiel nach oben, drei farbige Punkte, Tisch.",
    )
    clip.say(
        "Der Stiel ist länger als der Kugelradius.",
        "Der Stiel ist länger als der Radius der Kugel. Deshalb kann der Kreisel auch auf dem Ende des "
        "Stiels stehen. Das ist die Besonderheit dieses Kreisels: Er hat zwei Standlagen.",
        bild="Unverändert.",
    )

    clip.step(1)
    scene.play(FadeIn(spin))
    clip.say(
        "Man dreht ihn schnell auf der Kugel, den Stiel nach oben.",
        "Man dreht den Kreisel schnell an, mit dem Stiel nach oben, auf der runden Kugelseite. Der "
        "gelbe Pfeil zeigt den Drehsinn, von oben gesehen. Zuerst dreht er ruhig.",
        clock,
        1.0,
        bild="Gelber Drehpfeil über dem Kreisel, der Stiel steht fast senkrecht.",
    )
    clip.say(
        "Nach kurzer Zeit neigt sich die Achse.",
        "Nach kurzer Zeit beginnt sich die Achse zu neigen. Der Auflagepunkt P gleitet dabei über den "
        "Tisch, der Kreisel rollt nicht einfach ab.",
        clock,
        1.0,
        bild="Der Stiel neigt sich, der rote Punkt gleitet.",
    )

    clip.step(2)
    axes = Axes(
        x_range=[0, END, 40],
        y_range=[0, 3.2, 1],
        x_length=3.0,
        y_length=1.5,
        tips=False,
        axis_config={"stroke_width": 2, "color": MUTED},
    )
    label = sans("Höhe von G über dem Tisch", 18, C_G)
    graph = VGroup(label, axes).arrange(DOWN, buff=0.1)
    clip.side(graph)

    def height_curve():
        times = np.arange(0.0, max(clock.now(), 0.2), 0.5)
        points = [axes.c2p(t, cm_height(tilt_deg(t))) for t in times]
        return VMobject(color=C_G, stroke_width=3).set_points_as_corners(points)

    curve = always_redraw(height_curve)
    clip.hud(curve, layer=True)
    scene.add(curve)
    clip.say(
        "Die Achse kippt immer weiter, bis der Stiel waagerecht liegt.",
        "Die Achse kippt immer weiter. Der Stiel wird waagerecht, dann zeigt er schräg nach unten. Die "
        "Kugel dreht sich dabei weiter. Der Kreisel steht nicht still und fällt nicht um.",
        clock,
        1.0,
        bild="Der Stiel schwenkt nach unten, die Kurve der Schwerpunkthöhe beginnt.",
    )
    clip.say(
        "Am Ende steht er auf dem Stiel. Die Kugel ist oben.",
        "Am Ende steht der Kreisel auf dem Stiel, und die Kugel ist oben. Von oben gesehen dreht er "
        "sich in dieselbe Richtung wie vorher. Das Auge sieht nur, dass er sich auf den Kopf gestellt "
        "hat.",
        clock,
        1.0,
        bild="Stiel unten, Kugel oben, gleicher gelber Drehpfeil.",
    )
    clip.say(
        "Der Schwerpunkt ist gestiegen: Er liegt jetzt über dem Mittelpunkt.",
        "Der Schwerpunkt ist dabei gestiegen. Er liegt jetzt über dem Kugelmittelpunkt, und der "
        "Mittelpunkt selbst sitzt höher, weil der Stiel länger ist als der Kugelradius. Die Kurve "
        "zeigt die Höhe von G, sie wächst insgesamt.",
        clock,
        1.0,
        bild="Die Kurve der Höhe von G steigt.",
    )

    clip.step(3)
    clip.side_pop()
    clip.side(tag("Erklärung aus der Literatur", C_NOTE, 16))
    clip.say(
        "Die Gleitreibung am Auflagepunkt richtet die Achse auf.",
        "Wie kommt das? Der Auflagepunkt P gleitet über den Tisch. Dort wirkt die Gleitreibung. Weil P "
        "nicht unter dem Schwerpunkt liegt, hat die Reibungskraft einen Hebelarm um G und erzeugt ein "
        "Drehmoment. Es lässt die Drehachse immer weiter aus der Senkrechten kippen, bis der Kreisel "
        "auf dem Stiel steht.",
        clock,
        1.0,
        bild="Der Auflagepunkt gleitet, der Stiel kippt nach unten.",
    )
    clip.say(
        "Die Energie kommt aus der Drehung. Ohne Reibung klappt es nicht.",
        "Die Energie für das Anheben des Schwerpunkts kommt aus der Drehbewegung. Die Reibung liefert "
        "diese Energie nicht, sie wandelt sogar einen Teil in Wärme um. Die gesamte mechanische "
        "Energie sinkt, nur die Lageenergie des Schwerpunkts steigt. Ohne Reibung, etwa auf sehr "
        "glatter Fläche, richtet sich der Kreisel nicht auf.",
        clock,
        1.0,
        minimum=8.0,
        bild="Der Kreisel dreht auf dem Stiel weiter.",
    )
    clip.end()
