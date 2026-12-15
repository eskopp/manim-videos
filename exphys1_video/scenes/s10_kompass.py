from manim import *

from exphys1_video.physics import constrained_gyro
from exphys1_video.theme import *
from exphys1_video.three_d import *

LATITUDE = np.radians(50)
GAMMA = np.pi / 2 - LATITUDE
GYRO = constrained_gyro.Gyro(i_s=1.0, i_t=0.5, spin=12.0, platform=0.8, gamma=GAMMA, damping=1.0)
RADIUS = 2.2
PHI0 = 1.2
DURATION = 20.0


def earth_wire():
    lines = VGroup()
    for lat in np.radians([-60, -30, 0, 30, 60]):
        lines.add(ring3(OUT * RADIUS * np.sin(lat), OUT, RADIUS * np.cos(lat), EDGE, 1, 0.9))
    for k in range(6):
        angle = PI * k / 6
        lines.add(
            ring3(ORIGIN, np.array([-np.sin(angle), np.cos(angle), 0.0]), RADIUS, EDGE, 1, 0.9)
        )
    return lines


def play(scene):
    setup(scene, 66, -62)
    say = Say(scene, fixed=True)
    title = heading("Der Kreiselkompass", "Folie 87: Stellungen I, II, III")
    hud_in(scene, title)
    earth = earth_wire()
    axis_c = DashedLine(OUT * -(RADIUS + 0.9), OUT * (RADIUS + 0.9), color=C_AXIS)
    pole = Dot3D(OUT * (RADIUS + 0.9), radius=0.07, color=C_AXIS)
    scene.play(Create(earth), Create(axis_c), FadeIn(pole))
    omega_ring = Arc(radius=0.7, start_angle=0, angle=PI * 1.4, color=C_W, stroke_width=6).shift(
        OUT * (RADIUS + 0.55)
    )
    omega_ring.add_tip(tip_length=0.18)
    omega_ring.set_shade_in_3d(True)
    scene.play(Create(omega_ring))
    say(
        "Aufbau: Die Erde dreht sich um ihre Achse C. Auf ihr steht ein Kreiselkompass bei 50° Breite: ein "
        "Kreisel mit waagerechter Achse A, der sich nur um die senkrechte Achse B drehen kann. Wir blicken auf die "
        "mitdrehende Erde, in einer Zeitraffer-Darstellung."
    )
    place = RADIUS * np.array([np.cos(LATITUDE), 0.0, np.sin(LATITUDE)])
    up = np.array([np.cos(LATITUDE), 0.0, np.sin(LATITUDE)])
    north = np.array([-np.sin(LATITUDE), 0.0, np.cos(LATITUDE)])
    east = np.array([0.0, 1.0, 0.0])
    here = Dot3D(place, radius=0.09, color=C_NOTE)
    frame = VGroup(
        arrow3(place, place + 1.2 * up, C_C, 5),
        arrow3(place, place + 1.2 * north, C_FIG, 5),
        arrow3(place, place + 1.2 * east, C_AXIS, 4),
    )
    scene.play(FadeIn(here), FadeIn(frame))
    key = (
        legend(
            [
                (C_C, "B  Senkrechte (drehbare Achse)"),
                (C_FIG, "horizontal Nord"),
                (C_AXIS, "Ost, gestrichelt: Erdachse C"),
            ],
            22,
        )
        .to_corner(UL, buff=0.5)
        .shift(DOWN * 1.2)
    )
    hud_in(scene, key)
    say(
        "Die Achse B des Kreisels steht senkrecht auf der Erdoberfläche. Sie schließt mit der Erdachse C den "
        "Winkel γ = 90° − Breite = 40° ein. Das ist dieselbe Anordnung wie beim gefesselten Kreisel."
    )
    note = tag("Idealisiertes Modell, wie in der Vorlesung", C_NOTE, 20).to_corner(UR, buff=0.4)
    hud_in(scene, note)

    run = constrained_gyro.simulate(GYRO, PHI0, DURATION, 1 / 240)
    clock = Playback(DURATION)

    def direction(phi):
        a = GYRO.figure_axis_in_platform(phi)
        return a

    needle = vector_at(lambda: place, lambda: direction(run.at(clock.now())) * 1.5, C_L, 1.0, 9)
    tail = vector_at(lambda: place, lambda: -direction(run.at(clock.now())) * 0.9, MUTED, 1.0, 5)
    scene.add(needle, tail)
    say(
        "Ausgangssituation: Der Kreisel läuft, seine Achse A zeigt in eine beliebige Richtung in der "
        "Waagerechten, hier nicht nach Norden."
    )
    scene.begin_ambient_camera_rotation(rate=0.02)
    clock.run(scene, 6.0, 1.0)
    say(
        "Beobachtung: Während die Erde sich dreht, schwenkt die Achse hin und her und beruhigt sich. Der rote "
        "Pfeil, die Kreiselachse, zeigt am Ende nach Norden."
    )
    clock.run(scene, DURATION, 1.0)
    scene.stop_ambient_camera_rotation()
    plane = Polygon(
        place + 2.2 * north + 1.6 * up,
        place - 1.6 * north + 1.6 * up,
        place - 1.6 * north - 1.6 * up,
        place + 2.2 * north - 1.6 * up,
        color=C_NOTE,
        fill_color=C_NOTE,
        fill_opacity=0.12,
        stroke_width=1,
    )
    plane.set_shade_in_3d(True)
    scene.play(FadeIn(plane))
    say(
        "Der Endzustand liegt in der Meridianebene, der Ebene von B und C. Dort ist, wie beim gefesselten Kreisel, "
        "M∥ = 0. Wie die Folie sagt, zeigt der Kompass damit zum Nordpol, genauer: nach geographisch Nord."
    )
    scene.play(FadeOut(plane))

    axis_dir = np.array([0.0, 0.0, 1.0])
    axis_arrow = arrow3(place, place + 1.5 * axis_dir, C_AXIS, 6)
    scene.play(FadeIn(axis_arrow))
    angle = np.degrees(LATITUDE)
    say(
        f"Genauer hingesehen: Geographisch Nord ist die horizontale Nordrichtung, die Meridianrichtung. Die Erdachse ist "
        f"bei 50° Breite um {angle:.0f}° gegen die Horizontale geneigt. Der Kompass zeigt Nord und nicht die "
        f"räumliche Richtung der Erdachse. Das ist eine Präzisierung zur Vorlesung."
    )
    scene.play(FadeOut(axis_arrow))
    sin_values = [
        (
            lat,
            constrained_gyro.Gyro(
                1.0, 0.5, 12.0, 0.8, np.pi / 2 - np.radians(lat)
            ).small_oscillation_frequency(),
        )
        for lat in (10, 50, 80)
    ]
    table = card(
        paragraph(
            [
                "Modell: Schwingungs-Kreisfrequenz um Nord",
                *[f"Breite {lat:>2}°:  {value:.1f} s⁻¹" for lat, value in sin_values],
                "Am Pol (γ = 0) fehlt die Richtkraft.",
            ],
            22,
            TEXT,
        ),
        color=C_NOTE,
    ).to_corner(DR, buff=0.5)
    hud_in(scene, table)
    say(
        "Je näher am Pol, desto schwächer die Richtkraft, sie wächst mit sin γ. Am Äquator ist sie am größten."
    )
    hud_out(scene, table)
    tech = tag(
        "Literatur, nicht aus der Vorlesung und nicht gegen ein Lehrbuch geprüft", C_NOTE, 20
    )
    tech.to_edge(DOWN, buff=1.9)
    hud_in(scene, tech)
    say(
        "Ein technischer Kreiselkompass ist komplizierter als dieses Modell. Er braucht zusätzlich eine Kopplung an die "
        "Schwerkraft und eine Dämpfung, damit die Achse nicht um Nord schwingt und sich beruhigt."
    )
    say(
        "Ergebnis: Der Kreiselkompass ist ein gefesselter Kreisel auf der drehenden Erde. Seine Achse stellt sich in "
        "die Meridianebene und zeigt nach geographisch Nord."
    )
    scene.play(FadeOut(*scene.mobjects))
