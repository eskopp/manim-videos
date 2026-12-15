from manim import *

from exphys1_video.physics import rigid_body
from exphys1_video.theme import *

MASS = 1.0
INERTIA, _ = rigid_body.cuboid_inertia(MASS, 0.1, 0.2, 0.3)
A, B, C = rigid_body.abc_factors(INERTIA)


def curve_graph(axes, xs, ys, color, width=3):
    return VMobject(color=color, stroke_width=width).set_points_as_corners(
        [axes.c2p(x, y) for x, y in zip(xs, ys)]
    )


def play(scene):
    say = Say(scene)
    head = heading("Stabilität der drei Hauptachsen", "Die Eulerschen Gleichungen für M = 0")
    scene.play(FadeIn(head))
    euler = VGroup(
        formula("I_a\\,\\dot\\omega_a=(I_b-I_c)\\,\\omega_b\\,\\omega_c", TEXT, 0.8),
        formula("I_b\\,\\dot\\omega_b=(I_c-I_a)\\,\\omega_c\\,\\omega_a", TEXT, 0.8),
        formula("I_c\\,\\dot\\omega_c=(I_a-I_b)\\,\\omega_a\\,\\omega_b", TEXT, 0.8),
    ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
    euler.next_to(head, DOWN, buff=0.5).align_to(head, LEFT)
    scene.play(FadeIn(euler))
    say(
        "Im körperfesten Hauptachsensystem lauten die Eulerschen Gleichungen für M = 0 so. Sie sind "
        "gekoppelt und nichtlinear. Man kann sie nicht einfach lösen. Der Trick: kleine Störungen."
    )

    abc = VGroup(
        formula(
            "A:=\\frac{I_b-I_c}{I_a}\\le0,\\quad B:=\\frac{I_a-I_c}{I_b}\\le0,\\quad C:=\\frac{I_a-I_b}{I_c}\\le0",
            TEXT,
            0.8,
            {"A": C_A, "B": C_B, "C": C_C},
        ),
        formula(
            "\\dot\\omega_a=A\\,\\omega_b\\omega_c,\\quad\\dot\\omega_b=-B\\,\\omega_a\\omega_c,\\quad\\dot\\omega_c=C\\,\\omega_a\\omega_b",
            TEXT,
            0.8,
        ),
    ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
    abc.next_to(euler, DOWN, buff=0.5).align_to(euler, LEFT)
    scene.play(FadeIn(abc[0]))
    say(
        "Der Dozent führt drei Abkürzungen ein. A, B und C sind keine Achsen, sondern Zahlen. Wegen "
        "I_a < I_b < I_c sind alle drei negativ oder null. Daraus folgt: AB, BC und AC sind nicht negativ."
    )
    scene.play(FadeIn(abc[1]))
    say(
        f"Für den Quader aus dem Versuch ist A = {A:.2f}, B = {B:.2f} und C = {C:.3f}. Damit kann man die "
        f"drei Fälle durchrechnen."
    )
    scene.play(FadeOut(euler), FadeOut(abc[0]))
    scene.play(abc[1].animate.next_to(head, DOWN, buff=0.4).align_to(head, LEFT))

    fall1 = VGroup(
        sans("Fall 1: Drehung nahe der a-Achse (kleinstes I)", 28, C_A, weight=BOLD),
        formula(
            "\\omega_b,\\omega_c\\approx0\\;\\Rightarrow\\;\\dot\\omega_a\\approx0,\\;\\omega_a\\approx\\mathrm{konst.}",
            TEXT,
            0.75,
        ),
        formula(
            "\\ddot\\omega_b=-B\\,\\omega_a\\,\\dot\\omega_c=-B\\,C\\,\\omega_a^{2}\\,\\omega_b",
            TEXT,
            0.75,
        ),
        formula("\\ddot\\omega_b+B\\,C\\,\\omega_a^{2}\\,\\omega_b=0\\quad(BC\\ge0)", TEXT, 0.75),
        formula(
            "\\omega_b(t)=\\alpha\\,\\sin\\!\\left(\\sqrt{BC}\\,|\\omega_a|\\,t\\right)", C_A, 0.85
        ),
    ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
    fall1.next_to(abc[1], DOWN, buff=0.4).align_to(abc[1], LEFT)
    for k, item in enumerate(fall1):
        scene.play(FadeIn(item, shift=RIGHT * 0.2), run_time=0.6)
        scene.wait(2.0)
    wa = 6.0
    run = rigid_body.integrate(INERTIA, [wa, 0.25, 0.0], 8.0, 1 / 240)
    axes = (
        Axes(
            x_range=[0, 8, 2],
            y_range=[-0.6, 0.6, 0.3],
            x_length=4.6,
            y_length=2.4,
            tips=False,
            axis_config={"stroke_width": 2, "color": MUTED},
        )
        .to_edge(RIGHT, buff=0.6)
        .shift(UP * 0.4)
    )
    xs = run.t[::6]
    sim = curve_graph(axes, xs, run.w[::6, 1], C_A)
    freq = rigid_body.small_oscillation_rate(INERTIA, "a", wa)
    theory = curve_graph(axes, xs, 0.25 * np.cos(freq * xs), WHITE, 2).set_stroke(opacity=0.55)
    labels = VGroup(sans("ω_b(t)", 22, C_A), sans("lineare Theorie (weiß)", 20, MUTED)).arrange(
        DOWN, buff=0.08
    )
    labels.next_to(axes, UP, buff=0.15)
    scene.play(Create(axes), FadeIn(labels))
    scene.play(Create(sim), run_time=4)
    scene.play(Create(theory), run_time=2)
    say(
        f"Ergebnis Fall 1: ω_b schwingt mit der Kreisfrequenz √(BC)·|ω_a| = {freq:.2f} s⁻¹ und bleibt "
        f"klein. Die Simulation mit den vollen Gleichungen (farbig) und die lineare Theorie (weiß) stimmen "
        f"überein. Stabil."
    )
    scene.play(FadeOut(fall1), FadeOut(axes), FadeOut(sim), FadeOut(theory), FadeOut(labels))

    fall2 = VGroup(
        sans("Fall 2: Drehung nahe der b-Achse (mittleres I)", 28, C_B, weight=BOLD),
        formula("\\omega_a,\\omega_c\\approx0,\\quad\\omega_b\\approx\\mathrm{konst.}", TEXT, 0.75),
        formula(
            "\\ddot\\omega_a=A\\,\\omega_b\\,\\dot\\omega_c=A\\,C\\,\\omega_b^{2}\\,\\omega_a",
            TEXT,
            0.75,
        ),
        formula("\\ddot\\omega_a-A\\,C\\,\\omega_b^{2}\\,\\omega_a=0\\quad(AC\\ge0)", TEXT, 0.75),
        formula("\\omega_a\\propto\\exp\\!\\left(\\sqrt{AC}\\,|\\omega_b|\\,t\\right)", C_B, 0.85),
    ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
    fall2.next_to(abc[1], DOWN, buff=0.4).align_to(abc[1], LEFT)
    for item in fall2:
        scene.play(FadeIn(item, shift=RIGHT * 0.2), run_time=0.6)
        scene.wait(2.0)
    say(
        "Der entscheidende Unterschied: Hier steht ein Minus. Der Dozent sagte: Hier kommt ein Minus, "
        "vorhin stand ein Plus. Die Gleichung hat keine Schwingung als Lösung, sondern eine Exponentialfunktion."
    )
    wb = 6.0
    seed = 1e-4
    run2 = rigid_body.integrate(INERTIA, [seed, wb, 0.0], 1.2, 1 / 480)
    rate = rigid_body.small_oscillation_rate(INERTIA, "b", wb)
    axes2 = (
        Axes(
            x_range=[0, 1.2, 0.4],
            y_range=[0, 4, 1],
            x_length=4.6,
            y_length=2.4,
            tips=False,
            axis_config={"stroke_width": 2, "color": MUTED},
        )
        .to_edge(RIGHT, buff=0.6)
        .shift(UP * 0.4)
    )
    xs2 = run2.t[::6]
    sim2 = curve_graph(axes2, xs2, np.abs(run2.w[::6, 0]) / seed / 100.0, C_B)
    theory2 = curve_graph(axes2, xs2, np.cosh(rate * xs2) / 100.0, WHITE, 2).set_stroke(
        opacity=0.55
    )
    labels2 = VGroup(
        sans("ω_a(t) / (100 ω_a(0))", 22, C_B), sans("cosh(λt) (weiß)", 20, MUTED)
    ).arrange(DOWN, buff=0.08)
    labels2.next_to(axes2, UP, buff=0.15)
    scene.play(Create(axes2), FadeIn(labels2))
    scene.play(Create(sim2), run_time=3)
    scene.play(Create(theory2), run_time=2)
    say(
        f"Ergebnis Fall 2: Die Störung wächst exponentiell mit λ = √(AC)·|ω_b| = {rate:.2f} s⁻¹. Beginnt man mit "
        f"ω_c(0) = 0, ist ω_a(t) = ω_a(0) cosh(λt). Nach 1,2 s ist sie um den Faktor "
        f"{abs(run2.w[-1, 0]) / seed:.0f} gewachsen. Instabil, aber nur, solange die Linearisierung gilt."
    )
    scene.play(FadeOut(fall2), FadeOut(axes2), FadeOut(sim2), FadeOut(theory2), FadeOut(labels2))

    fall3 = VGroup(
        sans("Fall 3: Drehung nahe der c-Achse (größtes I)", 28, C_C, weight=BOLD),
        formula(
            "\\ddot\\omega_a=A\\,\\omega_c\\,\\dot\\omega_b=-A\\,B\\,\\omega_c^{2}\\,\\omega_a",
            TEXT,
            0.75,
        ),
        formula("\\ddot\\omega_a+A\\,B\\,\\omega_c^{2}\\,\\omega_a=0\\quad(AB\\ge0)", TEXT, 0.75),
        formula("\\Rightarrow\\text{ Schwingung mit }\\sqrt{AB}\\,|\\omega_c|", C_C, 0.85),
    ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
    fall3.next_to(abc[1], DOWN, buff=0.4).align_to(abc[1], LEFT)
    for item in fall3:
        scene.play(FadeIn(item, shift=RIGHT * 0.2), run_time=0.6)
        scene.wait(2.0)
    say(
        "Fall 3 rechnet der Dozent nicht an der Tafel vor, er sagt nur: ganz entsprechend wie Fall 1. Mit "
        "ω_c als Hauptkomponente steht wieder ein Plus in der Gleichung. Die Drehung ist stabil."
    )
    scene.play(FadeOut(fall3), FadeOut(abc[1]))

    table = VGroup(
        sans("Merkregel", 32, TEXT, weight=BOLD),
        VGroup(sans("kleinstes I_a", 26, C_A), sans("Schwingung: stabil", 26, TEXT)).arrange(
            RIGHT, buff=0.6
        ),
        VGroup(
            sans("mittleres I_b", 26, C_B), sans("exponentielles Wachstum: instabil", 26, C_WARN)
        ).arrange(RIGHT, buff=0.6),
        VGroup(sans("größtes I_c", 26, C_C), sans("Schwingung: stabil", 26, TEXT)).arrange(
            RIGHT, buff=0.6
        ),
    ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
    table.next_to(head, DOWN, buff=0.6).align_to(head, LEFT)
    scene.play(FadeIn(table))
    say(
        "Merkregel: Stabil ist die Drehung um die Achse mit dem kleinsten oder dem größten Trägheitsmoment. "
        "Instabil ist sie um die Achse dazwischen. Gemeint ist die mittlere Achse im Sinn des mittleren "
        "Trägheitsmoments."
    )
    scene.play(FadeOut(table))
    near = (
        paragraph(
            [
                "Was heißt eigentlich nahezu gleich?",
                "ω zeigt fast entlang der betrachteten Achse. Die beiden anderen Komponenten sind klein gegen die",
                "Hauptkomponente. Produkte zweier kleiner Größen sind noch viel kleiner und fallen weg.",
                "Dadurch werden die Gleichungen linear und lösbar.",
            ],
            26,
            TEXT,
        )
        .next_to(head, DOWN, buff=0.6)
        .align_to(head, LEFT)
    )
    scene.play(FadeIn(near))
    scene.wait(reading_time("x " * 48))
    clear(scene)
