"""Keltisches Wackelholz: qualitative Illustration, keine numerische Simulation."""
from manim import *
from exphys1_video.theme import *
from exphys1_video.three_d import *
from exphys1_video.versuche.frame import Steps, beat


def play(scene):
    setup(scene, 65, -55, zoom=0.9)
    say = Say(scene, fixed=True)
    head = heading("Das keltische Wackelholz", "Schematische Rekonstruktion – keine Messdaten")
    hud_in(scene, head)
    steps = Steps(scene, head, fixed=True)
    scene.add(floor_grid(3, 1, EDGE, -0.1))
    steps.go(0)
    # Drahtmodell einer gewölbten Unterseite mit schiefen Hauptachsen.
    base = VGroup()
    for angle in np.linspace(0, TAU, 13)[:-1]:
        pts = [np.array([1.5*np.sin(t)*np.cos(angle), 0.55*np.sin(t)*np.sin(angle),
                         -0.32*np.cos(t)]) for t in np.linspace(0, PI/2, 25)]
        base.add(VMobject(color=C_NOTE, stroke_width=2).set_points_as_corners(pts))
    base.add(Ellipse(width=3, height=1.1, color=C_NOTE, fill_opacity=0.3))
    base.add(line3(-RIGHT*1.35, RIGHT*1.35, C_FIG, 4))
    body = Rig(base)
    body.pose(np.eye(3), OUT*0.34)
    scene.play(FadeIn(body))
    beat(scene, say, "Ein längliches, unten gewölbtes Holzstück liegt auf einer ebenen Fläche. Die bevorzugte Drehrichtung hängt vom konkreten Körper ab.")
    steps.go(1)
    yaw = ValueTracker(0)
    pitch = ValueTracker(0)
    def pose(m):
        r = rotation_about(OUT, yaw.get_value()) @ rotation_about(UP, pitch.get_value())
        # Keep the schematic body above the floor as it rocks.
        m.pose(r, OUT*(0.34 + 1.5*abs(np.sin(pitch.get_value()))))
    body.add_updater(pose)
    beat(scene, say, "In einer Richtung dreht es sich zunächst ruhig.")
    scene.play(yaw.animate.set_value(4*PI), run_time=5, rate_func=linear)
    steps.go(2)
    beat(scene, say, "Dreht man es entgegengesetzt, beginnt es zu wackeln und kehrt seine Drehrichtung um.")
    scene.play(yaw.animate.set_value(2*PI), run_time=3, rate_func=linear)
    for k in range(6):
        scene.play(pitch.animate.set_value((-1)**k * (0.16 + 0.02*k)),
                   yaw.animate.set_value((2 - (k+1)/6)*PI), run_time=0.45)
    scene.play(pitch.animate.set_value(0), run_time=0.5)
    scene.play(yaw.animate.set_value(5*PI), run_time=4, rate_func=linear)
    body.clear_updaters()
    steps.go(3)
    beat(scene, say, "Ergänzende Erklärung: Hauptträgheitsachsen und Krümmungsachsen sind leicht gegeneinander verdreht. Dadurch koppeln Drehung und Wackeln.")
    law = formula(r"\dot{\boldsymbol L}=\boldsymbol M_{\rm Kontakt}", C_M, 0.85)
    hud_in(scene, law.to_corner(DL, buff=0.5).shift(UP*1.5))
    beat(scene, say, "Der Kontakt mit dem Tisch kann ein äußeres Drehmoment ausüben. Der Drehimpuls des Holzes allein bleibt deshalb nicht erhalten.", minimum=8)
    beat(scene, say, "Die Umkehr wurde in der Vorlesung gezeigt. Diese Animation veranschaulicht sie qualitativ, ohne den genauen Bewegungsablauf zu simulieren.")
    scene.play(FadeOut(*scene.mobjects))
