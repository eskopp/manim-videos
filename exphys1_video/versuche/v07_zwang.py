"""Gefesselter Kreisel: schematische Modellrekonstruktion des Plattformversuchs."""
from manim import *
from exphys1_video.physics import constrained_gyro
from exphys1_video.scenes.s09_zwang import (
    GYRO, PHI0, SPIN_VISUAL, C_AXIS_B, platform_body, swivel_axis, rotor_body, figure,
)
from exphys1_video.theme import *
from exphys1_video.three_d import *
from exphys1_video.versuche.frame import Steps, beat


def play(scene):
    setup(scene, 64, -52, zoom=0.82)
    say = Say(scene, fixed=True)
    head = heading("Der Kreisel unter Zwang", "Modell: gefesselter Kreisel auf einer Drehscheibe")
    hud_in(scene, head)
    steps = Steps(scene, head, fixed=True)
    steps.go(0)
    platform, b_axis, rotor = Rig(platform_body()), Rig(swivel_axis()), Rig(rotor_body())
    rotor.pose(rotation_to(figure(PHI0)))
    c_axis = DashedLine(-OUT * 1.5, OUT * 2.8, color=C_AXIS)
    scene.play(FadeIn(platform), FadeIn(b_axis), FadeIn(rotor), Create(c_axis))
    key = legend([(C_FIG, "A: Figurenachse"), (C_AXIS_B, "B: Gelenkachse"), (C_AXIS, "C: Plattformachse")], 22)
    hud_in(scene, key.to_corner(UR, buff=0.4).shift(DOWN * 0.9))
    beat(scene, say, "A steht senkrecht auf B. B ist an die Plattform gebunden; diese dreht um C. Der genaue Antrieb ist nicht gesichert.")
    steps.go(1)
    clock = Playback(20.0)
    run = constrained_gyro.simulate(GYRO, PHI0, 20.0, 1 / 240)
    def plat(t):
        return rotation_about(OUT, GYRO.platform * t)
    def axis(t):
        return plat(t) @ figure(run.at(t))
    clock.bind(platform, lambda m, t: m.pose(plat(t)))
    clock.bind(b_axis, lambda m, t: m.pose(plat(t)))
    clock.bind(rotor, lambda m, t: m.pose(plat(t) @ rotation_to(figure(run.at(t))) @ rotation_about(OUT, SPIN_VISUAL * t)))
    l = vector_at(lambda: ORIGIN, lambda: axis(clock.now()) * 2.4, C_L, width=9)
    scene.add(l)
    beat(scene, say, "Die Plattform beginnt zu drehen. Das Modell zeigt einen schnell rotierenden Kreisel mit leichter Dämpfung.", clock, minimum=9)
    steps.go(2)
    beat(scene, say, "Die Figurenachse schwenkt um B und nähert sich der Richtung C so weit wie möglich.", clock, minimum=11)
    steps.go(3)
    law = VGroup(formula(r"\boldsymbol M=\boldsymbol\omega\times\boldsymbol L", C_M, 0.8),
                 formula(r"M_\parallel=0", C_AXIS_B, 0.9)).arrange(DOWN, buff=0.2)
    hud_in(scene, law.to_corner(DL, buff=0.5).shift(UP * 1.5))
    beat(scene, say, "Um L mit der Plattform zu drehen, ist ein Drehmoment nötig. In der Endlage verschwindet dessen Komponente längs B. Die Lager tragen die übrige Komponente.")
    beat(scene, say, "Das ist das Modellprinzip des Kreiselkompasses. Das genaue Ergebnis des Hörsaalversuchs ist im Mitschnitt nicht gesichert.", minimum=6)
    scene.play(FadeOut(*scene.mobjects))
