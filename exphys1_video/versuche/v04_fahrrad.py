"""Das Rad in der Schlinge: ruhend und schnell rotierend."""
from manim import *
from exphys1_video.physics import heavy_top
from exphys1_video.scenes.s06_fahrrad import WHEEL, LEVER, OMEGA3, wheel_body
from exphys1_video.theme import *
from exphys1_video.three_d import *
from exphys1_video.versuche.frame import Steps, beat


def play(scene):
    setup(scene, 66, -42, zoom=0.84)
    say = Say(scene, fixed=True)
    head = heading("Das Fahrrad-Vorderrad", "Rekonstruktion: Präzession in der Schlinge")
    hud_in(scene, head)
    steps = Steps(scene, head, fixed=True)
    steps.go(0)
    wheel = Rig(wheel_body())
    pivot = Dot3D(ORIGIN, radius=0.08, color=C_NOTE)
    rope = line3(ORIGIN, OUT * 3, C_NOTE, 3)
    bar = line3([-2, 0, 3], [2, 0, 3], C_AXIS, 7)
    wheel.pose(heavy_top.euler_matrix(np.pi / 2, 0, 0))
    scene.play(FadeIn(wheel), FadeIn(pivot))
    beat(scene, say, "Das Rad wird einseitig an seiner Achse gehalten und anschließend in eine Schlinge gehängt.")
    steps.go(1)
    tilt = ValueTracker(np.pi / 2)
    wheel.add_updater(lambda m: m.pose(heavy_top.euler_matrix(tilt.get_value(), 0, 0)))
    beat(scene, say, "Vergleich: Ohne schnelle Eigenrotation kippt das losgelassene Rad nach unten.")
    scene.play(tilt.animate.set_value(np.pi * 0.95), run_time=2.2)
    wheel.clear_updaters()
    rate = heavy_top.simple_precession_rate(WHEEL, OMEGA3)
    run = heavy_top.simulate(WHEEL, OMEGA3, np.pi / 2, rate, 15.0)
    clock = Playback(15.0)

    def rotation():
        return heavy_top.euler_matrix(*run.at(clock.now()))

    def axis():
        return rotation()[:, 2]

    clock.bind(wheel, lambda m, t: m.pose(heavy_top.euler_matrix(*run.at(t))))
    def com():
        return axis() * LEVER
    r = vector_at(lambda: ORIGIN, com, C_R)
    g = vector_at(com, lambda: -OUT * 1.1, C_G)
    m = vector_at(lambda: ORIGIN, lambda: np.cross(com(), -OUT) * 2, C_M)
    l = vector_at(lambda: ORIGIN, lambda: axis() * 2.4, C_L, width=9)
    dl = vector_at(lambda: axis() * 2.4, lambda: np.cross(com(), -OUT), C_DL)
    scene.add(r, g, m, l, dl)
    key = legend([(C_R, "r"), (C_G, "m g"), (C_M, "M"), (C_L, "L"), (C_DL, "dL")], 22)
    hud_in(scene, key.to_corner(UR, buff=0.5).shift(DOWN * 0.8))
    scene.play(Create(rope), Create(bar))
    steps.go(2)
    beat(scene, say, "Jetzt dreht das Rad schnell. Statt unmittelbar zu fallen, wandert seine Achse seitlich im Kreis.", clock, minimum=9)
    steps.go(3)
    law = VGroup(formula(r"\boldsymbol M=\boldsymbol r\times m\boldsymbol g", C_M, 0.75),
                 formula(r"\mathrm d\boldsymbol L=\boldsymbol M\,\mathrm dt", C_DL, 0.75),
                 formula(r"\omega_P\simeq\frac{M}{I\omega}", C_WP, 0.85)).arrange(DOWN, buff=0.2)
    hud_in(scene, law.to_corner(DL, buff=0.45).shift(UP * 1.6))
    beat(scene, say, "Bei schneller Rotation gilt näherungsweise M ⟂ L. Daher ändert sich vor allem dessen Richtung. Das Rad präzediert.", clock)
    beat(scene, say, "Für eine waagerechte Achse und schnelle Eigenrotation gilt die eingeblendete Näherung. Je schneller das Rad dreht, desto langsamer präzediert es.", minimum=8)
    scene.play(FadeOut(*scene.mobjects))
