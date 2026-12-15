from manim import *

from exphys1_video.physics import heavy_top
from exphys1_video.theme import *
from exphys1_video.three_d import *

TOP = heavy_top.Top(i1=1.2, i3=0.5, mass=1.2, lever=1.0)
OMEGA3 = 30.0
LEVER_VIS = 1.5


def play(scene):
    setup(scene, 66, -38)
    say = Say(scene, fixed=True)
    scene.add(floor_grid(3.0, 1.0, EDGE, -0.02))
    title = heading("Versuch 6: Der Kinderkreisel", "Neigungswinkel und Präzession")
    hud_in(scene, title)
    body = Rig(top_body(2.4, 0.9, LEVER_VIS))
    tip = Dot3D(ORIGIN, radius=0.07, color=C_NOTE)
    state = {
        "run": heavy_top.simulate(
            TOP,
            OMEGA3,
            np.radians(45),
            heavy_top.slow_precession_rate(TOP, OMEGA3, np.radians(45)),
            16.0,
        )
    }
    clock = Playback(16.0)

    def axis_now():
        return heavy_top.euler_matrix(*state["run"].at(clock.now()))[:, 2]

    def com():
        return axis_now() * LEVER_VIS

    clock.bind(body, lambda mob, time: mob.pose(heavy_top.euler_matrix(*state["run"].at(time))))
    scene.play(FadeIn(body), FadeIn(tip))
    say(
        "Aufbau: Ein Kinderkreisel steht mit der Spitze auf dem Tisch. Sein Massenmittelpunkt liegt "
        "oberhalb der Spitze. Die Figurenachse schließt mit der Senkrechten den Winkel α ein."
    )
    vertical = DashedLine(ORIGIN, OUT * 3.0, color=MUTED)
    scene.play(Create(vertical))
    r_arrow = vector_at(lambda: ORIGIN, com, C_R, 1.0, 6)
    g_arrow = vector_at(com, lambda: np.array([0, 0, -1.3]), C_G, 1.0, 6)
    m_arrow = vector_at(
        lambda: ORIGIN, lambda: np.cross(com(), np.array([0, 0, -1.0])) * 1.1, C_M, 1.0, 7
    )
    l_arrow = vector_at(lambda: ORIGIN, lambda: axis_now() * 2.6, C_L, 1.0, 9)
    dl_arrow = vector_at(
        lambda: axis_now() * 2.6,
        lambda: np.cross(com(), np.array([0, 0, -1.0])) * 0.8,
        C_DL,
        1.0,
        7,
    )
    scene.add(r_arrow, g_arrow, m_arrow, l_arrow, dl_arrow)
    key = legend(
        [(C_R, "r"), (C_G, "m g"), (C_M, "M = r × m g"), (C_L, "L"), (C_DL, "dL")], 24
    ).to_corner(UR, buff=0.5)
    hud_in(scene, key)
    say(
        "Ausgangssituation: Der Kreisel dreht schnell. Die Gewichtskraft m g greift im Massenmittelpunkt "
        "an und erzeugt über den Hebelarm r das Drehmoment M. Es zeigt waagerecht."
    )
    scene.begin_ambient_camera_rotation(rate=0.03)
    clock.run(scene, 5.0, 1.0)
    say(
        "Beobachtung: Der Kreisel fällt nicht um. Seine Achse wandert auf einem Kegel um die Senkrechte. "
        "Das ist die Präzession."
    )
    clock.run(scene, 12.0, 1.0)
    scene.stop_ambient_camera_rotation()

    alpha = np.radians(45)
    ring_radius = 2.6 * np.sin(alpha)
    ring = ring3(OUT * 2.6 * np.cos(alpha), OUT, ring_radius, C_L, 3, 0.8)
    scene.play(Create(ring))
    say(
        "Neigung: Jetzt ist die Achse geneigt. L läuft deshalb nicht auf einem Kreis mit dem Radius L, "
        "sondern mit dem Radius L sin α. Man muss projizieren. Auch das Drehmoment hängt von α ab."
    )
    steps = VGroup(
        formula("M=m\\,g\\,r\\,\\sin\\alpha", TEXT, 0.85, {"M": C_M}),
        formula("|\\mathrm{d}\\boldsymbol{L}|=L\\,\\sin\\alpha\\;\\mathrm{d}\\varphi", TEXT, 0.85),
        formula("L\\,\\sin\\alpha\\,\\dot\\varphi=m\\,g\\,r\\,\\sin\\alpha", TEXT, 0.85),
        formula(
            "\\omega_P=\\frac{m\\,g\\,r}{I\\,\\omega}",
            C_WP,
            1.0,
        ),
    ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
    steps.to_corner(UL, buff=0.5).shift(DOWN * 1.3)
    for item in steps:
        scene.add_fixed_in_frame_mobjects(item)
        item.set_opacity(0)
    scene.add(steps)
    for item in steps:
        scene.play(item.animate.set_opacity(1), run_time=0.7)
        scene.wait(2.5)
    say(
        "Ergebnis der Rechnung: Der Faktor sin α kürzt sich. In dieser Näherung (schnelle Eigenrotation, "
        "sin α ≠ 0) hängt die Präzessionsfrequenz nicht vom Neigungswinkel ab. Für waagerechte Achse gilt "
        "ω_P = M/(I ω)."
    )

    scene.play(FadeOut(ring))
    simple = heavy_top.simple_precession_rate(TOP, OMEGA3)
    say(
        f"Probe in der Simulation: Wir lassen denselben Kreisel unter drei Winkeln präzedieren. Die einfache "
        f"Formel gibt für alle ω_P = {simple:.2f} s⁻¹."
    )
    for degrees in (30, 60, 80):
        theta = np.radians(degrees)
        rate = heavy_top.slow_precession_rate(TOP, OMEGA3, theta)
        state["run"] = heavy_top.simulate(TOP, OMEGA3, theta, rate, 16.0)
        clock.rewind()
        label = sans(f"α = {degrees}°", 30, TEXT).to_corner(DL, buff=0.7)
        value = sans(
            f"ω_P gemessen = {heavy_top.mean_precession_rate(state['run']):.2f} s⁻¹", 28, C_WP
        ).next_to(label, UP, aligned_edge=LEFT)
        hud_in(scene, VGroup(label, value))
        clock.run(scene, 5.0, 1.0)
        scene.wait(1.0)
        hud_out(scene, VGroup(label, value))
    say(
        "Der Wert ändert sich kaum, obwohl der Winkel stark ändert. Die kleine Abweichung kommt aus "
        "der exakten Bewegungsgleichung, die die einfache Formel nur näherungsweise wiedergibt."
    )

    release = heavy_top.simulate(TOP, OMEGA3, np.radians(50), 0.0, 16.0)
    state["run"] = release
    clock.rewind()
    trace = path_so_far(
        [heavy_top.euler_matrix(*release.at(t))[:, 2] * 2.6 for t in np.arange(0, 16, 1 / 30)],
        clock,
        1 / 30,
        C_FIG,
        3,
    )
    scene.add(trace)
    say(
        "Wird der Kreisel einfach losgelassen oder angestoßen, kommt eine zweite Bewegung dazu: Die Achse "
        "nickt zusätzlich. Nutation und Präzession zusammen sind die allgemeine Bewegung des Kreisels."
    )
    scene.begin_ambient_camera_rotation(rate=0.03)
    clock.run(scene, 14.0, 1.0)
    scene.stop_ambient_camera_rotation()

    kid = heavy_top.Top(i1=3.0e-5, i3=2.0e-5, mass=0.05, lever=0.03)
    kid_omega = 2 * np.pi * 20.0
    kid_simple = heavy_top.simple_precession_rate(kid, kid_omega)
    kid_exact = heavy_top.slow_precession_rate(kid, kid_omega, np.radians(30))
    box = card(
        paragraph(
            [
                "Wie gut ist die einfache Formel? (Rechenbeispiel aus dem Skript)",
                f"Spielkreisel mit 20 Hz: ω = {kid_omega:.1f} s⁻¹, einfache Formel ω_P = {kid_simple:.2f} s⁻¹",
                f"Verhältnis ω_P/ω = {kid_simple / kid_omega * 100:.1f} %",
                f"Exakte Gleichung (I₁ am Aufhängepunkt, 30°): ω_P = {kid_exact:.2f} s⁻¹",
                f"Abweichung der einfachen Formel: {abs(kid_exact / kid_simple - 1) * 100:.0f} %",
                "Die Formel ist nur für ω_P ≪ ω genau.",
            ],
            24,
            TEXT,
        ),
        color=C_NOTE,
    ).to_edge(RIGHT, buff=0.4)
    hud_in(scene, box)
    say(
        "Gültigkeit: Der Dozent sagte, die Rechnung gelte nur für Präzessionskreisfrequenzen, die sehr viel "
        "kleiner sind als die Kreisfrequenz der Drehung. Sonst muss man die Winkelgeschwindigkeiten als "
        "Vektoren addieren."
    )
    scene.play(FadeOut(*scene.mobjects))
