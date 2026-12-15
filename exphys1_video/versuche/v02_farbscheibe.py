from manim import *

from exphys1_video.physics import rigid_body
from exphys1_video.scenes.s03_farbscheibe import (
    DISC_DISTANCE,
    DISC_RADIUS,
    INERTIA,
    KICK,
    SPIN,
    disc_cells,
)
from exphys1_video.theme import *
from exphys1_video.three_d import Playback
from exphys1_video.versuche.frame import Steps, beat


def play(scene):
    say = Say(scene)
    head = heading("Die Farbscheibe", "Versuch: Die momentane Drehachse sichtbar machen")
    scene.play(FadeIn(head))
    steps = Steps(scene, head)
    run = rigid_body.integrate(INERTIA, [KICK, 0.0, SPIN], 14.0, 1 / 120)
    clock = Playback(14.0)
    center = at(-2.8, -0.6)

    steps.go(0)
    static = disc_cells(center, np.array([0.0, 0.0, 1.0]), 10.0)
    outline = Circle(radius=DISC_RADIUS, color=EDGE, stroke_width=3).move_to(center)
    rod = Dot(center, radius=0.07, color=C_FIG)
    rod_label = sans("Figurenachse", 22, C_FIG).next_to(outline, UP, buff=0.15)
    scene.play(FadeIn(static), Create(outline), FadeIn(rod), FadeIn(rod_label))
    beat(
        scene,
        say,
        "Auf der Figurenachse eines symmetrischen Kreisels sitzt eine Scheibe mit drei Farbsektoren: rot, "
        "weiß, schwarz. Hier schauen wir von der Figurenachse auf die Scheibe, so wie sie sich mit dem "
        "Körper dreht.",
    )
    note = tag("Rekonstruktion, ohne Originalbild", C_NOTE, 20)
    note.to_corner(UR, buff=0.4)
    scene.play(FadeIn(note))

    def omega_now():
        return run.at(clock.now())[0]

    def piercing_point():
        w = omega_now()
        return center + np.array([DISC_DISTANCE * w[0] / w[2], DISC_DISTANCE * w[1] / w[2], 0.0])

    cells = always_redraw(lambda: disc_cells(center, omega_now(), 0.55))
    point = always_redraw(lambda: Dot(piercing_point(), radius=0.09, color=C_W))
    path_ring = Circle(
        radius=DISC_DISTANCE * KICK / SPIN, color=C_W, stroke_width=2, stroke_opacity=0.7
    ).move_to(center)
    scene.remove(static)
    scene.add(cells, outline, rod)
    point_label = sans("Durchstoßpunkt von ω", 22, C_W).next_to(outline, DOWN, buff=0.15)
    steps.go(1)
    scene.play(FadeIn(path_ring), FadeIn(point), FadeIn(point_label))
    beat(
        scene,
        say,
        "Der Kreisel wird angedreht und angestoßen, er nutiert. Die momentane Drehachse ω durchstößt die "
        "Scheibe in einem Punkt. Bei ruhendem Lager ist seine momentane Bahngeschwindigkeit null.",
        clock,
        0.5,
    )

    steps.go(2)
    beat(
        scene,
        say,
        "Beobachtung: Nahe dem Durchstoßpunkt sind die Farbsektoren gut zu erkennen. Überall sonst "
        "verwischen die Farben. Der Punkt wandert dabei auf der Scheibe um die Figurenachse.",
        clock,
        0.5,
    )

    steps.go(3)
    right = VGroup(
        formula("v=\\omega\\,r_\\perp", TEXT, 1.2),
        sans("r_⊥: Abstand von der momentanen Drehachse", 24, MUTED),
        sans("Nahe der Achse ist v klein:", 26, C_W),
        sans("Die Farben sind zu erkennen.", 26, C_W),
        sans("Weiter außen ist v groß:", 26, MUTED),
        sans("Die Farben verschmieren.", 26, MUTED),
    ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
    right.to_edge(RIGHT, buff=0.7).shift(UP * 0.3)
    scene.play(FadeIn(right))
    clock.rewind()
    beat(
        scene,
        say,
        "Warum? Ein Punkt im Abstand r_⊥ von der Drehachse hat die Bahngeschwindigkeit v = ω r_⊥. Nur "
        "nahe der Achse bewegen sich die Punkte im Raum langsam, dort sieht das Auge die einzelnen Farben.",
        clock,
        0.5,
    )
    beat(
        scene,
        say,
        "Ergebnis: Die Farbscheibe zeigt, dass die momentane Drehachse nicht mit der Figurenachse "
        "zusammenfällt. Sie wandert um sie herum.",
        clock,
        0.5,
        minimum=6.0,
    )
    scene.play(FadeOut(*scene.mobjects))
