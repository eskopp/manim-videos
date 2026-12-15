"""Kardanischer Kreisel: gleiche Lagerung, dann verschobener Schwerpunkt."""
from manim import *
from exphys1_video.physics import heavy_top
from exphys1_video.scenes.s05_kardanisch import (
    N0, TOP, OMEGA3, LEVER_NEAR, LEVER_FAR, SPIN_VISUAL,
    gimbal_rigs, angles_from_axis, stand_rotation,
)
from exphys1_video.theme import *
from exphys1_video.three_d import *
from exphys1_video.versuche.frame import Steps, beat


def play(scene):
    setup(scene, 70, -50, zoom=0.82)
    say = Say(scene, fixed=True)
    head = heading("Der kardanische Kreisel", "Rekonstruktion: Lagerung und Zusatzgewicht")
    hud_in(scene, head)
    steps = Steps(scene, head, fixed=True)
    steps.go(0)
    rigs = gimbal_rigs()
    clock = Playback(10.0)

    def free_pose(name, t):
        rs = stand_rotation(t)
        theta, phi = angles_from_axis(rs.T @ N0)
        if name == "stand":
            return rs
        if name == "outer":
            return rs @ heavy_top.euler_matrix(0, phi, 0)
        if name == "inner":
            return rs @ heavy_top.euler_matrix(theta, phi, 0)
        return rs @ heavy_top.euler_matrix(theta, phi, SPIN_VISUAL * t)

    for name, rig in rigs.items():
        clock.bind(rig, lambda mob, t, n=name: mob.pose(free_pose(n, t)))
    center = Dot3D(ORIGIN, radius=0.08, color=C_NOTE)
    l_fixed = arrow3(ORIGIN, N0 * 2.5, C_L, 9)
    scene.play(*[FadeIn(rig) for rig in rigs.values()], FadeIn(center))
    hud_in(scene, legend([(C_NOTE, "Massenmittelpunkt"), (C_L, "L: Drehimpuls")], 22)
           .to_corner(UR, buff=0.4).shift(DOWN * 1.1))
    beat(scene, say, "Drei Achsen schneiden sich im Massenmittelpunkt. Gewichtskraft und Lagerkräfte gleichen sich aus.")
    steps.go(1)
    scene.add(l_fixed)
    beat(scene, say, "Der Rotor dreht schnell. Wir kippen den äußeren Rahmen.", clock, minimum=10)
    steps.go(2)
    beat(scene, say, "Die Ringe bewegen sich, aber der Drehimpuls L bleibt im Raum fest.")
    for rig in rigs.values():
        rig.clear_updaters()
    scene.remove(l_fixed)
    beat(scene, say, "Jetzt kommt ein Zusatzgewicht an die Achse. Der Massenmittelpunkt liegt nicht mehr im Schnittpunkt.")
    heavy_clock = Playback(12.0)
    state = {}

    def set_run(lever):
        top = heavy_top.Top(lever=lever, **TOP)
        theta = np.pi / 3
        rate = heavy_top.slow_precession_rate(top, OMEGA3, theta)
        state.update(lever=lever, run=heavy_top.simulate(top, OMEGA3, theta, rate, 12.0))
        heavy_clock.rewind()

    set_run(LEVER_NEAR)

    def matrix(t):
        return heavy_top.euler_matrix(*state["run"].at(t))

    def pose(name, t):
        theta, phi, psi = state["run"].at(t)
        if name == "stand":
            return np.eye(3)
        if name == "outer":
            return heavy_top.euler_matrix(0, phi, 0)
        if name == "inner":
            return heavy_top.euler_matrix(theta, phi, 0)
        return matrix(t)

    for name, rig in rigs.items():
        heavy_clock.bind(rig, lambda mob, t, n=name: mob.pose(pose(n, t)))
    def com():
        return matrix(heavy_clock.now())[:, 2] * state["lever"]
    mass = Dot3D(com(), radius=0.15, color=C_G)
    mass.add_updater(lambda m: m.move_to(com()))
    torque = vector_at(lambda: ORIGIN, lambda: np.cross(com(), -OUT) * 2, C_M)
    gravity = vector_at(com, lambda: -OUT, C_G)
    scene.add(mass, torque, gravity)
    beat(scene, say, "Nahe der Mitte: kleines Drehmoment, langsame Präzession.", heavy_clock, minimum=5)
    set_run(LEVER_FAR)
    beat(scene, say, "Weiter außen: größeres Drehmoment. Die Achse präzediert schneller.", heavy_clock, minimum=10)
    steps.go(3)
    law = VGroup(formula(r"\boldsymbol M=\boldsymbol r\times m\boldsymbol g", C_M, 0.8),
                 formula(r"\dot{\boldsymbol L}=\boldsymbol M", C_L, 0.8)).arrange(DOWN, buff=0.2)
    hud_in(scene, law.to_corner(DL, buff=0.5).shift(UP * 1.5))
    beat(scene, say, "Ohne Hebelarm ist M null. Mit Zusatzgewicht ändert das Drehmoment die Richtung von L. Die Präzession folgt daraus.")
    scene.play(FadeOut(*scene.mobjects))
