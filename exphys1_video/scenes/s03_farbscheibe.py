from manim import *

from exphys1_video.physics import rigid_body
from exphys1_video.theme import *
from exphys1_video.three_d import Playback

INERTIA = [1.0, 1.0, 1.5]
SPIN = 4.0
KICK = 1.8
DISC_RADIUS = 2.4
DISC_DISTANCE = 1.6
SECTOR_COLORS = [ManimColor("#e5483f"), ManimColor("#f2f2f2"), ManimColor("#3a3f4b")]
RINGS = 9
WEDGES = 54


def mix(colors, weights):
    rgb = sum(w * np.array(c.to_rgb()) for c, w in zip(colors, weights))
    return rgb_to_color(np.clip(rgb, 0, 1))


def disc_cells(center, w_body, sharp_radius):
    """Farbscheibe im Körpersystem. Nahe dem Durchstoßpunkt der Drehachse bleiben die Sektorfarben
    erhalten, weiter außen verwischen sie zum Mittelwert (Bahngeschwindigkeit ~ Abstand zur Achse).
    """
    axis = w_body / np.linalg.norm(w_body)
    average = mix(SECTOR_COLORS, [1 / 3] * 3)
    cells = VGroup()
    for i in range(RINGS):
        r0, r1 = DISC_RADIUS * i / RINGS, DISC_RADIUS * (i + 1) / RINGS
        for j in range(WEDGES):
            a0, a1 = TAU * j / WEDGES, TAU * (j + 1) / WEDGES
            mid = 0.5 * (a0 + a1)
            rm = 0.5 * (r0 + r1)
            point = np.array([rm * np.cos(mid), rm * np.sin(mid), DISC_DISTANCE])
            distance = np.linalg.norm(np.cross(point, axis))
            sharp = np.exp(-((distance / sharp_radius) ** 2))
            sector = int(3 * mid / TAU) % 3
            color = interpolate_color(average, SECTOR_COLORS[sector], float(sharp))
            quad = Polygon(
                *[
                    center + np.array([r * np.cos(a), r * np.sin(a), 0.0])
                    for r, a in ((r0, a0), (r1, a0), (r1, a1), (r0, a1))
                ],
                stroke_width=0,
                fill_color=color,
                fill_opacity=1,
            )
            cells.add(quad)
    return cells


def play(scene):
    say = Say(scene)
    head = heading(
        "Versuch 2: Die momentane Drehachse sichtbar machen", "Farbscheibe auf dem Kreisel"
    )
    scene.play(FadeIn(head))
    run = rigid_body.integrate(INERTIA, [KICK, 0.0, SPIN], 14.0, 1 / 120)
    play_clock = Playback(14.0)
    center = at(-2.8, -0.5)

    static = disc_cells(center, np.array([0.0, 0.0, 1.0]), 10.0)
    outline = Circle(radius=DISC_RADIUS, color=EDGE, stroke_width=3).move_to(center)
    rod = Dot(center, radius=0.07, color=C_FIG)
    scene.play(FadeIn(static), Create(outline), FadeIn(rod))
    say(
        "Aufbau: Auf der Figurenachse eines symmetrischen Kreisels sitzt eine Scheibe mit drei Farbsektoren "
        "(Folie: rot, weiß, schwarz). Eine Kamera projiziert sie an die Wand. Hier siehst du die Scheibe "
        "von der Figurenachse aus, so wie sie sich mit dem Körper dreht."
    )
    note = tag("Rekonstruktion nach Folie 75 und dem Video, ohne Originalbild", C_NOTE, 20)
    note.to_edge(UP, buff=0.35).to_edge(RIGHT, buff=0.5)
    scene.play(FadeIn(note))

    def omega_now():
        return run.at(play_clock.now())[0]

    def piercing_point():
        w = omega_now()
        return center + np.array([DISC_DISTANCE * w[0] / w[2], DISC_DISTANCE * w[1] / w[2], 0.0])

    cells = always_redraw(lambda: disc_cells(center, omega_now(), 0.55))
    point = always_redraw(lambda: Dot(piercing_point(), radius=0.09, color=C_W))
    radius_p = DISC_DISTANCE * KICK / SPIN
    path_ring = Circle(radius=radius_p, color=C_W, stroke_width=2, stroke_opacity=0.7).move_to(
        center
    )
    scene.remove(static)
    scene.add(cells, outline, rod)
    say(
        "Ausgangssituation: Wir stoßen den Kreisel an. Die momentane Drehachse (ω) durchstößt die Scheibe in "
        "einem Punkt. Dieser Punkt ist der einzige, der sich gerade nicht bewegt."
    )
    scene.add(path_ring, point)
    play_clock.run(scene, 10.0, 0.5)
    say(
        "Beobachtung: Nahe dem Durchstoßpunkt der momentanen Drehachse sind die Farbsektoren gut zu erkennen. "
        "Überall sonst verwischen die Farben. Der Punkt wandert auf der Scheibe."
    )
    play_clock.run(scene, 14.0, 0.5)

    right = VGroup(
        sans("Warum?", 30, TEXT, weight=BOLD),
        formula(
            "v=\\left|\\boldsymbol{\\omega}\\times\\boldsymbol{r}\\right|=\\omega\\,r_\\perp",
            TEXT,
            0.9,
        ),
        sans("r_⊥: Abstand von der momentanen Drehachse", 24, MUTED),
        sans("Nahe der Achse ist v klein.", 24, C_W),
        sans("Dort sieht das Auge die einzelnen Farben.", 24, C_W),
        sans("Weiter außen ist v groß.", 24, MUTED),
        sans("Dort verschmieren die Farben zu einem Mittelton.", 24, MUTED),
    ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
    right.to_edge(RIGHT, buff=0.7).shift(UP * 0.2)
    scene.play(FadeIn(right))
    say(
        "Ursache: Die Bahngeschwindigkeit eines Punktes ist v = ω r_⊥, wobei r_⊥ der Abstand zur "
        "momentanen Drehachse ist. Nur dort, wo r_⊥ klein ist, steht die Scheibe fast still."
    )
    play_clock.rewind()
    play_clock.run(scene, 6.0, 0.4)
    say(
        "Die Bahn des Durchstoßpunktes auf der Scheibe ist der Schnitt des Körperkegels mit der Scheibenebene. "
        "Sie ist ein Kreis um die Figurenachse, den ω mit der Kreisfrequenz Ω durchläuft."
    )
    omega_cap = formula("\\Omega=\\frac{I_c-I_a}{I_a}\\,\\omega_c", C_WP, 0.9)
    omega_cap.next_to(right, DOWN, buff=0.4)
    scene.play(FadeIn(omega_cap))
    play_clock.run(scene, 10.0, 0.5)
    say(
        "Ergebnis: Die Farbscheibe macht sichtbar, dass die momentane Drehachse nicht mit der Figurenachse "
        "zusammenfällt, sondern um sie wandert."
    )
    clear(scene)
