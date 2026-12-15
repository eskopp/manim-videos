from manim import *

from exphys1_video.theme import *


def play(scene):
    head = heading("Drehimpuls und Drehmoment", "Das Handwerkszeug für alles Folgende")
    scene.play(FadeIn(head))

    origin = at(-3.6, -0.3)
    length = 2.4
    spin = Arrow(origin, origin + RIGHT * length, buff=0, color=C_L, stroke_width=8)
    spin_label = formula("\\boldsymbol{L}", C_L).next_to(spin.get_end(), DOWN, buff=0.15)
    wheel = Ellipse(width=0.5, height=1.6, color=TEXT, stroke_width=3).move_to(origin + RIGHT * 0.3)
    scene.play(Create(wheel), GrowArrow(spin), FadeIn(spin_label))
    c1 = show_caption(
        scene,
        "Ein schnell drehendes Rad hat einen Drehimpuls L. Er zeigt entlang der Drehachse.",
    )

    torque = Arrow(
        origin + RIGHT * length,
        origin + RIGHT * length + UP * 1.5,
        buff=0,
        color=C_M,
        stroke_width=8,
    )
    torque_label = formula("\\boldsymbol{M}", C_M).next_to(torque.get_end(), UP, buff=0.12)
    scene.play(GrowArrow(torque), FadeIn(torque_label))
    c1 = swap_caption(
        scene,
        c1,
        "Ein Drehmoment M ändert den Drehimpuls: dL/dt = M. Die Änderung zeigt in Richtung von M, "
        "nicht in Richtung der Kraft.",
    )

    law = formula(
        "\\frac{\\mathrm{d}\\boldsymbol{L}}{\\mathrm{d}t}=\\boldsymbol{M}",
        TEXT,
        1.2,
        {"\\boldsymbol{L}": C_L, "\\boldsymbol{M}": C_M},
    )
    law.to_edge(RIGHT, buff=1.4).shift(UP * 1.2)
    scene.play(Write(law))
    scene.wait(3)

    dl = Arrow(
        origin + RIGHT * length,
        origin + RIGHT * length + UP * 0.7,
        buff=0,
        color=C_DL,
        stroke_width=8,
    )
    new_l = Arrow(origin, origin + RIGHT * length + UP * 0.7, buff=0, color=C_L, stroke_width=4)
    dl_label = formula(
        "\\mathrm{d}\\boldsymbol{L}=\\boldsymbol{M}\\,\\mathrm{d}t", C_DL, 0.8
    ).next_to(dl, RIGHT, buff=0.15)
    scene.play(GrowArrow(dl), FadeIn(dl_label))
    scene.play(Create(new_l))
    c1 = swap_caption(
        scene,
        c1,
        "dL steht senkrecht auf L. Dann ändert sich nur die Richtung von L, der Betrag bleibt gleich. "
        "Deshalb weicht ein Kreisel seitlich aus.",
    )
    perp = Text("dL ⊥ L", font_size=28, color=C_DL).next_to(law, DOWN, buff=0.5)
    scene.play(FadeIn(perp))
    scene.wait(4)
    scene.play(FadeOut(c1))
    clear(scene)

    head = heading("Drei Bewegungen, die man nicht verwechseln darf")
    scene.play(FadeIn(head))
    panels = VGroup()
    names = [
        ("Eigenrotation", "Drehung um die Figurenachse", "schnell, liefert L"),
        ("Präzession", "Figurenachse wandert um die Vertikale", "braucht ein Drehmoment M"),
        ("Nutation", "Figurenachse nickt um die Richtung von L", "braucht kein Drehmoment"),
    ]
    centers = [at(-4.6, -0.2), at(0, -0.2), at(4.6, -0.2)]
    shapes = []
    anims = []
    for k, (name, what, cause) in enumerate(names):
        center = centers[k]
        title = sans(name, 32, TEXT, weight=BOLD).move_to(center + UP * 2.2)
        info = VGroup(sans(what, 21, MUTED), sans(cause, 21, C_M if k == 1 else MUTED)).arrange(
            DOWN, buff=0.08
        )
        if info.width > 4.4:
            info.scale_to_fit_width(4.4)
        info.move_to(center + DOWN * 2.1)
        panels.add(VGroup(title, info))
        base = center + DOWN * 1.2
        if k == 0:
            disc = Ellipse(width=2.2, height=0.7, color=C_AXIS, stroke_width=4).move_to(
                base + UP * 1.1
            )
            axis = Line(base, base + UP * 2.2, color=C_FIG, stroke_width=5)
            arc = Arc(
                radius=1.05, start_angle=PI * 1.15, angle=-PI * 1.2, color=C_W, stroke_width=5
            )
            arc.stretch_to_fit_height(0.4).move_to(base + UP * 1.1).add_tip(tip_length=0.18)
            shapes.append(VGroup(disc, axis, arc))
        elif k == 1:
            vertical = DashedLine(base, base + UP * 2.4, color=MUTED)
            cone_ring = Ellipse(width=2.0, height=0.6, color=C_WP, stroke_width=3).move_to(
                base + UP * 2.0
            )
            tip = Dot(cone_ring.point_at_angle(0), color=C_FIG, radius=0.09)
            axis = always_redraw(
                lambda t=tip, b=base: Line(b, t.get_center(), color=C_FIG, stroke_width=5)
            )
            shapes.append(VGroup(vertical, cone_ring, axis, tip))
            anims.append(MoveAlongPath(tip, cone_ring, run_time=6, rate_func=linear))
        else:
            fixed = Arrow(base, base + UP * 2.4, buff=0, color=C_L, stroke_width=6)
            cone_ring = Ellipse(width=0.9, height=0.28, color=C_FIG, stroke_width=3).move_to(
                base + UP * 2.2
            )
            tip = Dot(cone_ring.point_at_angle(0), color=C_FIG, radius=0.08)
            axis = always_redraw(
                lambda t=tip, b=base: Line(b, t.get_center(), color=C_FIG, stroke_width=5)
            )
            shapes.append(VGroup(fixed, cone_ring, axis, tip))
            anims.append(MoveAlongPath(tip, cone_ring, run_time=2.4, rate_func=linear))
    scene.play(FadeIn(panels), FadeIn(VGroup(*shapes)))
    scene.play(*anims)
    note = show_caption(
        scene,
        "Nutation gibt es auch ohne Drehmoment. Präzession entsteht nur durch ein äußeres Drehmoment. "
        "Beim schweren Kreisel treten beide zugleich auf.",
    )
    scene.wait(3)
    scene.play(FadeOut(note))
    clear(scene)
