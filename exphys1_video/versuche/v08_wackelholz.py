from manim import *

from exphys1_video.theme import *
from exphys1_video.three_d import Playback
from exphys1_video.versuche.frame import Clip

TOP_CENTER = np.array([-4.6, -0.25, 0.0])
SIDE_CENTER = np.array([0.3, -0.25, 0.0])
LENGTH, WIDTH = 3.0, 1.2
SPEED = 1.5
REVERSE_AT = 46.0
END = 90.0
MISALIGNMENT = np.radians(12)
SOURCES = [
    "Kondo, Nakanishi: Rattleback dynamics and its reversal time of rotation, Phys. Rev. E 95, 062207 (2017), https://doi.org/10.1103/PhysRevE.95.062207",
]


def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-x))


def spin_rate(t):
    """Schematisch: erst gleichmäßig in der bevorzugten Richtung, dann entgegengesetzt gestartet."""
    if t < 20.0:
        return SPEED * (1.0 - 0.01 * t)
    return SPEED * (-1.0 + 2.0 * sigmoid((t - REVERSE_AT) / 5.5))


def rocking(t):
    if t < 22.0:
        return 0.0
    return 0.32 * np.exp(-(((t - REVERSE_AT) / 10.0) ** 2)) * np.sin(2 * np.pi * 0.75 * t)


TIMES = np.arange(0.0, END + 0.02, 0.02)
ANGLE = np.cumsum([spin_rate(t) * 0.02 for t in TIMES])


def angle_at(t):
    return float(np.interp(t, TIMES, ANGLE))


def side_profile(angle):
    arc = [
        [LENGTH / 2 * np.cos(a), 0.55 * np.sin(a), 0.0] for a in np.linspace(np.pi, 2 * np.pi, 40)
    ]
    shape = Polygon(*arc, color=C_AXIS, fill_color=PANEL, fill_opacity=0.9, stroke_width=3)
    shape.rotate(angle, about_point=ORIGIN)
    return shape.shift(SIDE_CENTER + UP * 0.55)


def play(scene):
    clip = Clip(scene, "Das keltische Wackelholz", "Es dreht sich nur in eine Richtung richtig")
    clock = Playback(END)
    body = Ellipse(width=LENGTH, height=WIDTH, color=C_AXIS, fill_color=PANEL, fill_opacity=0.9)

    def top_at(angle):
        group = VGroup(
            Ellipse(width=LENGTH, height=WIDTH, color=C_AXIS, fill_color=PANEL, fill_opacity=0.9),
            Line([-LENGTH / 2, 0, 0], [LENGTH / 2, 0, 0], color=C_FIG, stroke_width=4),
            Dot([LENGTH / 2 - 0.2, 0, 0], radius=0.1, color=C_NOTE),
        )
        group.rotate(angle, about_point=ORIGIN)
        return group.shift(TOP_CENTER)

    del body
    top = always_redraw(lambda: top_at(angle_at(clock.now())))
    side = always_redraw(lambda: side_profile(rocking(clock.now())))
    ground = Line(
        SIDE_CENTER + [-2.0, 0.0, 0], SIDE_CENTER + [2.0, 0.0, 0], color=EDGE, stroke_width=3
    )
    top_label = sans("Draufsicht", 22, MUTED).move_to([TOP_CENTER[0], 1.6, 0])
    side_label = sans("Seitenansicht", 22, MUTED).move_to([SIDE_CENTER[0], 1.6, 0])

    def arrow_now():
        sign = 1.0 if spin_rate(clock.now()) >= 0 else -1.0
        start = np.pi * 0.15 if sign > 0 else np.pi * 0.85
        return CurvedArrow(
            TOP_CENTER + 1.7 * np.array([np.cos(start), np.sin(start), 0.0]),
            TOP_CENTER
            + 1.7 * np.array([np.cos(start + sign * 1.2), np.sin(start + sign * 1.2), 0.0]),
            angle=sign * 0.9,
            color=C_W,
            stroke_width=5,
        )

    spin_arrow = always_redraw(arrow_now)

    clip.step(0)
    scene.play(FadeIn(top), FadeIn(side), FadeIn(ground), FadeIn(top_label), FadeIn(side_label))
    clip.side(
        legend([(C_FIG, "Längsachse"), (C_NOTE, "markierter Endpunkt"), (C_W, "Drehrichtung")], 20)
    )
    clip.side(tag("Schema, nicht berechnet", C_NOTE, 18))
    clip.say(
        "Ein länglicher Körper mit gewölbter Unterseite, wie ein kleiner Kahn.",
        "Das keltische Wackelholz ist ein "
        "länglicher Körper mit gewölbter Unterseite, ähnlich einem kleinen Kahn. Links sehen wir ihn "
        "von oben, rechts von der Seite.",
        bild="Draufsicht mit Längsachse, Seitenansicht mit gewölbter Unterseite.",
    )
    clip.say(
        "Er liegt auf der Wölbung und kann wippen.",
        "Er liegt auf seiner Wölbung und kann dabei wippen und sich um die senkrechte Achse drehen. "
        "Es ist ein altes Spielzeug, das sich scheinbar nur in eine Richtung richtig drehen lässt.",
        bild="Unverändert.",
    )

    clip.say(
        "Zwei Bewegungen: Drehen um die Hochachse und Wippen.",
        "Auf das Wackelholz wirken gleich zwei Bewegungen zusammen: das Drehen um die senkrechte "
        "Achse und das Wippen vor und zurück. Die Frage ist, warum es manchmal die Drehrichtung "
        "umkehrt.",
        bild="Unverändert.",
    )

    clip.step(1)
    scene.play(FadeIn(spin_arrow))
    clip.say(
        "Er dreht sich normal in die eine Richtung.",
        "Man dreht das Wackelholz zuerst in der einen Richtung. Es dreht sich normal und "
        "gleichmäßig weiter. Der gelbe Pfeil zeigt die Drehrichtung.",
        clock,
        1.0,
        bild="Der Körper dreht sich gleichmäßig, die Seitenansicht ruht.",
    )
    clock.clock.set_value(22.0)
    clip.say(
        "Dann dreht man es in die andere Richtung.",
        "Jetzt dreht man das Wackelholz in die andere Richtung. Der Pfeil zeigt jetzt entgegen der "
        "vorigen Drehrichtung.",
        clock,
        1.0,
        bild="Der Pfeil wechselt die Richtung, der Körper dreht andersherum.",
    )

    clip.step(2)
    clip.say(
        "Es beginnt zu wippen, die Drehung wird langsamer.",
        "Jetzt beginnt es zu wippen. Die Seitenansicht zeigt das Kippen, und die Drehung wird "
        "langsamer. Das Wippen wird immer größer.",
        clock,
        1.0,
        bild="Die Seitenansicht wippt, die Drehung bremst.",
    )
    clip.say(
        "Dann steht es kurz still und dreht sich zurück.",
        "Dann steht die Drehung kurz still, und das Wackelholz dreht sich wieder in die ursprüngliche "
        "Richtung zurück. Das Wippen klingt dabei ab.",
        clock,
        1.0,
        bild="Der Pfeil wechselt wieder, das Wippen klingt ab.",
    )
    clip.say(
        "Die Vorzugsrichtung gehört zum einzelnen Körper.",
        "Wichtig: Die bevorzugte Richtung hängt von der Bauform dieses einen Wackelholzes ab. Dreht man "
        "es in diese Richtung, bleibt es ruhig. Dreht man es andersherum, kehrt es um.",
        clock,
        1.0,
        bild="Der Körper dreht weiter in der Vorzugsrichtung.",
    )
    clip.say(
        "Zum Selbstausprobieren: in beide Richtungen drehen.",
        "Wer ein Wackelholz hat, kann es selbst in beide Richtungen drehen. Nur in einer Richtung "
        "dreht es sich ruhig weiter, in der anderen kehrt es um.",
        clock,
        1.0,
        minimum=16.0,
        bild="Der Körper dreht weiter in der ursprünglichen Richtung.",
    )

    clip.step(3)
    clip.side_clear()
    clip.side(tag("Erklärung aus der Literatur", C_NOTE, 16))
    axes_pair = VGroup(
        Line([-1.3, 0, 0], [1.3, 0, 0], color=C_FIG, stroke_width=4),
        Line([-1.3, 0, 0], [1.3, 0, 0], color=C_L, stroke_width=4).rotate(MISALIGNMENT),
    )
    axes_pair.move_to(SIDE_CENTER + UP * 1.0)
    clip.side(legend([(C_FIG, "Achsen der Wölbung"), (C_L, "Hauptträgheitsachsen")], 20))
    scene.play(FadeIn(axes_pair))
    clip.say(
        "Die Hauptträgheitsachsen sind gegen die Achsen der Wölbung verdreht.",
        "Die übliche Erklärung steht in der Literatur: Die Hauptträgheitsachsen der Massenverteilung "
        "sind ein wenig gegen die Achsen der Wölbung verdreht. Hier übertrieben dargestellt.",
        clock,
        1.0,
        bild="Zwei gegeneinander verdrehte Achsen rechts über der Seitenansicht.",
    )
    clip.say(
        "Dadurch koppeln Wippen und Drehen.",
        "Wegen dieser Verdrehung sind das Wippen und die Drehung um die senkrechte Achse gekoppelt. "
        "Den Drehimpuls um die senkrechte Achse ändern dabei die Kontaktkräfte an der Unterlage. In der "
        "bevorzugten Richtung klingt das Wippen ab. In der anderen Richtung wird es angefacht und "
        "entzieht der Drehung ihren Drehimpuls, bis sich die Richtung umkehrt. Je nach Bauform kehren "
        "manche Wackelhölzer ihre Richtung auch mehrfach um.",
        clock,
        1.0,
        minimum=8.0,
        bild="Körper dreht weiter, Achsenpaar bleibt sichtbar.",
    )
    clip.end()
