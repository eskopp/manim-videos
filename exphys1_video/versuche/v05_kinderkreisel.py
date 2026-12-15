"""Kinderkreisel: geneigte Achse, Präzession und zusätzliche Nutation."""
from manim import *
from exphys1_video.physics import heavy_top
from exphys1_video.scenes.s07_kinderkreisel import TOP, OMEGA3, LEVER_VIS
from exphys1_video.theme import *
from exphys1_video.three_d import *
from exphys1_video.versuche.frame import Steps, beat


def play(scene):
    setup(scene, 66, -38, zoom=0.85)
    say = Say(scene, fixed=True)
    head = heading("Der Kinderkreisel", "Rekonstruktion: Präzession und Nutation")
    hud_in(scene, head)
    steps = Steps(scene, head, fixed=True)
    scene.add(floor_grid(3.0, 1.0, EDGE, -0.02))
    steps.go(0)
    body = Rig(top_body(2.4, 0.9, LEVER_VIS))
    theta = np.pi / 4
    rate = heavy_top.slow_precession_rate(TOP, OMEGA3, theta)
    state = {"run": heavy_top.simulate(TOP, OMEGA3, theta, rate, 16.0)}
    clock = Playback(16.0)
    clock.bind(body, lambda m, t: m.pose(heavy_top.euler_matrix(*state["run"].at(t))))
    scene.play(FadeIn(body), Create(DashedLine(ORIGIN, OUT * 3, color=MUTED)))
    beat(scene, say, "Der Auflagepunkt liegt unter dem Massenmittelpunkt. Die Figurenachse ist um α gegen die Vertikale geneigt.")
    steps.go(1)
    def axis():
        return heavy_top.euler_matrix(*state["run"].at(clock.now()))[:, 2]
    def com():
        return axis() * LEVER_VIS
    scene.add(vector_at(lambda: ORIGIN, com, C_R),
              vector_at(com, lambda: -OUT, C_G),
              vector_at(lambda: ORIGIN, lambda: np.cross(com(), -OUT), C_M),
              vector_at(lambda: ORIGIN, lambda: axis() * 2.6, C_L, width=9))
    hud_in(scene, legend([(C_R, "r"), (C_G, "m g"), (C_M, "M"), (C_L, "L")], 22)
           .to_corner(UR, buff=0.5).shift(DOWN * 0.8))
    beat(scene, say, "Der schnell drehende Kreisel präzediert um die Vertikale.", clock, minimum=8)
    steps.go(2)
    ring = ring3(OUT * 2.6 * np.cos(theta), OUT, 2.6 * np.sin(theta), C_L, 3)
    scene.play(Create(ring))
    beat(scene, say, "Die Spitze des Drehimpulsvektors beschreibt näherungsweise einen Kreis mit Radius L sin α.", clock)
    steps.go(3)
    law = VGroup(formula(r"M=mgr\sin\alpha", C_M, 0.8),
                 formula(r"\omega_P\simeq\frac{M}{I\omega\sin\alpha}=\frac{mgr}{I\omega}", C_WP, 0.75)).arrange(DOWN, buff=0.2)
    hud_in(scene, law.to_corner(DL, buff=0.45).shift(UP * 1.6))
    beat(scene, say, "Bei langsamer Präzession und geneigter Achse kürzt sich der Winkelfaktor. Die Näherung setzt ω_P ≪ ω und sin α ≠ 0 voraus.")
    scene.play(FadeOut(ring))
    state["run"] = heavy_top.simulate(TOP, OMEGA3, theta, 0.0, 16.0)
    clock.rewind()
    beat(scene, say, "Zusätzliche Nutation: Ohne passend eingestellte Anfangsbewegung nickt die Achse zusätzlich. Beide Bewegungen überlagern sich.", clock, minimum=12)
    scene.play(FadeOut(*scene.mobjects))
