from manim import *

from exphys1_video.physics import elasticity
from exphys1_video.theme import *

E_STEEL = 210e9
MU_STEEL = 0.3


def spring(a, b, coils=7, amp=0.09, color=C_AXIS, width=2):
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    d = b - a
    length = np.linalg.norm(d)
    if length < 1e-6:
        return VMobject()
    normal = np.array([-d[1], d[0], 0.0]) / length
    points = [a]
    for k in range(1, 2 * coils + 1):
        t = k / (2 * coils + 1)
        points.append(a + d * t + normal * amp * (-1) ** k)
    points.append(b)
    return VMobject(color=color, stroke_width=width).set_points_as_corners(points)


def lattice(origin, eps, mu=0.0):
    """Zwei Gitterebenen aus Atomen, verbunden durch Federn k1 (x), k2 (y) und k3 (Tiefe)."""
    cols, rows = 3, 3
    dx, dy = 1.15, 0.9
    depth = np.array([0.6, 0.5, 0.0])

    def place(layer, i, j):
        x = i * dx * (1 + eps)
        y = j * dy * (1 - mu * eps)
        return origin + np.array([x, y, 0.0]) + layer * depth

    group = VGroup()
    for layer in (0, 1):
        shade = 1.0 if layer == 0 else 0.55
        for i in range(cols):
            for j in range(rows):
                if i + 1 < cols:
                    group.add(
                        spring(
                            place(layer, i, j), place(layer, i + 1, j), color=C_M, width=2 * shade
                        )
                    )
                if j + 1 < rows:
                    group.add(
                        spring(
                            place(layer, i, j), place(layer, i, j + 1), color=C_C, width=2 * shade
                        )
                    )
                if layer == 0:
                    group.add(spring(place(0, i, j), place(1, i, j), 4, 0.05, C_FIG, 1.5))
    for layer in (0, 1):
        for i in range(cols):
            for j in range(rows):
                group.add(Dot(place(layer, i, j), radius=0.08, color=TEXT))
    return group


def hatch(rect_center, width, height):
    wall = Rectangle(width=width, height=height, color=MUTED, stroke_width=2).move_to(rect_center)
    lines = VGroup(
        *[
            Line(
                rect_center + np.array([-width / 2, y, 0]),
                rect_center + np.array([width / 2, y + 0.25, 0]),
                color=MUTED,
                stroke_width=1.5,
            )
            for y in np.arange(-height / 2, height / 2 - 0.1, 0.25)
        ]
    )
    return VGroup(wall, lines)


def play(scene):
    say = Say(scene)
    head = heading("Kapitel 6: Festkörper und Elastizität", "Das Federmodell")
    scene.play(FadeIn(head))
    eps_tracker = ValueTracker(0.0)
    origin = at(-4.5, -1.0)
    atoms = always_redraw(lambda: lattice(origin, eps_tracker.get_value()))
    legend_block = (
        legend(
            [
                (C_M, "k₁  Federkonstante in x"),
                (C_C, "k₂  Federkonstante in y"),
                (C_FIG, "k₃  Federkonstante in die Tiefe"),
            ],
            22,
        )
        .to_edge(RIGHT, buff=0.6)
        .shift(UP * 1.2)
    )
    scene.play(FadeIn(atoms), FadeIn(legend_block))
    say(
        "Die meisten Festkörper sind kristallin: Die Atome sitzen an wohlbestimmten Orten und sind untereinander "
        "gebunden. Man stellt das gern durch Federn dar. Ihre Federkonstanten k₁, k₂, k₃ können in den drei "
        "Raumrichtungen verschieden sein."
    )
    pull = Arrow(origin + at(3.1, 0.8), origin + at(4.2, 0.8), buff=0, color=C_M, stroke_width=8)
    scene.play(GrowArrow(pull))
    scene.play(eps_tracker.animate.set_value(0.25), run_time=3)
    say(
        "Zieht man am Körper, dehnen sich die Federn, wie bei einer einzelnen Feder. Deshalb findet man das "
        "Hookesche Kraftgesetz am Festkörper wieder. Das ist die Idee dieses Kapitels."
    )
    scene.play(eps_tracker.animate.set_value(0.0), run_time=2)
    scene.play(FadeOut(pull))
    clear(scene)

    head = heading("Zugspannung und Hookesches Gesetz", "6.1.1 (a)")
    scene.play(FadeIn(head))
    length, thick = 6.0, 0.55
    left = -5.6
    strain = ValueTracker(0.0)
    wall = hatch(at(left - 0.2, 0.2), 0.4, 1.6)
    rod = always_redraw(
        lambda: Rectangle(
            width=length * (1 + strain.get_value()),
            height=thick * (1 - 0.3 * strain.get_value()),
            color=C_AXIS,
            fill_color=C_AXIS,
            fill_opacity=0.35,
        ).move_to(at(left + length * (1 + strain.get_value()) / 2, 0.2))
    )
    force = always_redraw(
        lambda: Arrow(
            at(left + length * (1 + strain.get_value()), 0.2),
            at(left + length * (1 + strain.get_value()) + 1.3, 0.2),
            buff=0,
            color=C_M,
            stroke_width=9,
        )
    )
    scene.play(FadeIn(wall), FadeIn(rod), FadeIn(force))
    say(
        "Aufbau: Ein Stab ist an einem Ende fest eingespannt, am anderen Ende wirkt die Kraft F. Die Länge ist L, die "
        "Querschnittsfläche A. Die Kraft steht senkrecht auf der Querschnittsfläche."
    )
    delta = always_redraw(
        lambda: DoubleArrow(
            at(left + length, -0.8),
            at(left + length * (1 + strain.get_value()), -0.8),
            buff=0,
            color=C_W,
            stroke_width=4,
            tip_length=0.15,
        )
    )
    delta_label = sans("ΔL", 26, C_W).next_to(at(left + length * 1.05, -0.8), DOWN, buff=0.15)
    scene.play(strain.animate.set_value(0.18), run_time=3)
    scene.add(delta)
    scene.play(FadeIn(delta_label))
    say(
        "Versuch: Wir ziehen. Die Länge ändert sich um ΔL. Man trägt die Kraft pro Fläche, die Zugspannung σ, gegen die "
        "relative Dehnung ε = ΔL/L auf und findet einen Zusammenhang."
    )
    hooke = (
        VGroup(
            formula("\\sigma=\\frac{F}{A}", TEXT, 1.0),
            formula("\\varepsilon=\\frac{\\Delta L}{L}", TEXT, 1.0),
            formula("\\sigma=E\\cdot\\varepsilon", C_NOTE, 1.3),
        )
        .arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        .to_edge(RIGHT, buff=0.9)
        .shift(UP * 1.5)
    )
    scene.play(FadeIn(hooke[0]), FadeIn(hooke[1]))
    perp = sans("F senkrecht zur Fläche A", 24, C_M).next_to(hooke[0], DOWN, buff=0.15)
    scene.play(FadeIn(perp))
    say(
        "Zugspannung: σ = F/A, wobei die Kraft senkrecht auf der Fläche steht. Das ist wichtig, denn bei der Scherung "
        "wird es anders sein. Die relative Dehnung ist ε = ΔL/L und hat keine Einheit."
    )
    scene.play(FadeIn(hooke[2]), Circumscribe(hooke[2], color=C_NOTE))
    say(
        "Hookesches Gesetz: σ = E ε. Der Elastizitätsmodul E hat wie die Spannung die Einheit N/m². Daraus folgt für "
        "den Stab auch F = E A ΔL/L, also eine Feder mit der Federkonstanten k = E A/L."
    )
    area = np.pi * 1e-3**2 / 4
    delta_l = elasticity.elongation(100.0, 2.0, area, E_STEEL)
    example = card(
        paragraph(
            [
                "Rechenbeispiel (Skript): Stahldraht, E = 210 GPa",
                "L = 2,0 m, d = 1,0 mm, F = 100 N",
                f"σ = F/A = {elasticity.stress(100.0, area) / 1e6:.0f} MPa",
                f"ε = σ/E = {elasticity.stress(100.0, area) / E_STEEL:.2e}",
                f"ΔL = ε L = {delta_l * 1e3:.2f} mm",
            ],
            22,
            TEXT,
        ),
        color=C_NOTE,
    ).to_corner(DR, buff=0.4)
    scene.play(FadeIn(example))
    scene.wait(9)
    scene.play(FadeOut(example), FadeOut(delta), FadeOut(delta_label), FadeOut(perp))
    scene.play(strain.animate.set_value(0.0), run_time=2)
    clear(scene)

    head = heading("Proportionalitätsbereich und Fließgrenze", "Das Gesetz gilt nur begrenzt")
    scene.play(FadeIn(head))
    axes = Axes(
        x_range=[0, 1.5, 0.5],
        y_range=[0, 1.1, 0.5],
        x_length=7.0,
        y_length=4.2,
        tips=True,
        axis_config={"stroke_width": 2, "color": MUTED},
    ).shift(LEFT * 1.2 + DOWN * 0.4)
    x_label = formula("\\varepsilon", TEXT, 0.9).next_to(axes.x_axis.get_end(), RIGHT, buff=0.1)
    y_label = formula("\\sigma", TEXT, 0.9).next_to(axes.y_axis.get_end(), UP, buff=0.1)
    curve = axes.plot(
        lambda x: float(elasticity.schematic_curve(np.array([x]))[0]),
        x_range=[0, 1.45, 0.01],
        color=C_L,
        stroke_width=5,
    )
    line = axes.plot(lambda x: x, x_range=[0, 1.0], color=C_NOTE, stroke_width=2).set_stroke(
        opacity=0.6
    )
    scene.play(Create(axes), FadeIn(x_label), FadeIn(y_label))
    model = tag("Schematische Kurve, eigenes Modell, nicht die Folie", C_NOTE, 20).to_corner(
        UR, buff=0.4
    )
    scene.play(FadeIn(model))
    scene.play(Create(curve), run_time=3)
    say(
        "Trägt man σ gegen ε auf, ergibt sich zunächst eine Gerade. In diesem Proportionalitätsbereich gilt das "
        "Hookesche Gesetz, die Steigung ist der Elastizitätsmodul E."
    )
    scene.play(Create(line))
    prop = axes.c2p(0.4, 0.4)
    yld = axes.c2p(0.7, float(elasticity.schematic_curve(np.array([0.7]))[0]))
    mark_prop = VGroup(
        Dot(prop, color=C_NOTE),
        sans("Grenze der Proportionalität", 22, C_NOTE).next_to(prop, UP + LEFT, buff=0.15),
    )
    mark_yield = VGroup(
        Dot(yld, color=C_WARN),
        sans("Fließgrenze", 22, C_WARN).next_to(yld, DOWN + RIGHT, buff=0.15),
    )
    scene.play(FadeIn(mark_prop), FadeIn(mark_yield))
    say(
        "Verlässt man den Proportionalitätsbereich, dehnt sich der Körper weiter, aber im Festkörper selbst ändert sich "
        "etwas. Man kommt zur Fließgrenze. Dahinter ist die Verformung plastisch, davor elastisch."
    )
    start = axes.c2p(1.2, float(elasticity.schematic_curve(np.array([1.2]))[0]))
    sigma_end = float(elasticity.schematic_curve(np.array([1.2]))[0])
    back = axes.c2p(1.2 - sigma_end, 0.0)
    unload = DashedLine(start, back, color=C_WP, stroke_width=3)
    dot = Dot(axes.c2p(0, 0), color=TEXT)
    scene.play(
        MoveAlongPath(dot, curve.copy().set_points(curve.points[: int(len(curve.points) * 0.83)])),
        run_time=4,
    )
    scene.play(Create(unload), dot.animate.move_to(back), run_time=2)
    remain = axes.c2p(1.2 - sigma_end, 0.0)
    brace = BraceBetweenPoints(
        axes.c2p(0, -0.04), axes.c2p(1.2 - sigma_end, -0.04), DOWN, color=C_WP
    )
    scene.play(
        GrowFromCenter(brace),
        FadeIn(sans("bleibende Dehnung", 22, C_WP).next_to(brace, DOWN, buff=0.1)),
    )
    say(
        "Entlastet man jenseits der Fließgrenze, geht der Körper nicht in die Ausgangsform zurück: Eine Dehnung bleibt. "
        "Innerhalb des linearen Bereichs ist die Verformung elastisch und verschwindet wieder. Die genauen Grenzen "
        "Proportionalität, Elastizität und Fließen liegen bei vielen Metallen dicht beieinander."
    )
    clear(scene)

    head = heading("Querkontraktion", "Poissonzahl μ")
    scene.play(FadeIn(head))
    eps_q = ValueTracker(0.0)
    mu = 0.35
    rod2 = always_redraw(
        lambda: Rectangle(
            width=5.0 * (1 + eps_q.get_value()),
            height=1.2 * (1 - mu * eps_q.get_value()),
            color=C_FIG,
            fill_color=C_FIG,
            fill_opacity=0.3,
        ).move_to(at(-2.0 + 2.5 * eps_q.get_value(), -0.3))
    )
    ghost = Rectangle(width=5.0, height=1.2, color=MUTED, stroke_width=2).move_to(at(-2.0, -0.3))
    ghost = DashedVMobject(ghost, num_dashes=40)
    scene.play(FadeIn(ghost), FadeIn(rod2))
    say(
        "Wenn man einen Körper längs zieht, wird er nicht nur länger, sondern bei den üblichen Materialien auch dünner. "
        "Das kann man gut an einem Gummibärchen beobachten. Zur Längenänderung ΔL gehört eine Änderung ΔD der Dicke D."
    )
    scene.play(eps_q.animate.set_value(0.25), run_time=3)
    mu_formula = (
        formula("\\mu=-\\frac{\\Delta D/D}{\\Delta L/L}", TEXT, 1.2, {"\\mu": C_NOTE})
        .to_edge(RIGHT, buff=1.0)
        .shift(UP * 1.2)
    )
    scene.play(FadeIn(mu_formula))
    say(
        "Beides verknüpft die Poissonzahl μ. Das Minuszeichen sorgt dafür, dass μ für die üblichen Materialien positiv "
        "ist: Wird die Länge größer, nimmt die Dicke ab. Es gibt auch Materialien mit negativer Poissonzahl, "
        "die beim Dehnen dicker werden. Für Stahl ist μ ≈ 0,3."
    )
    clear(scene)

    head = heading("Kompression", "Kompressionsmodul K und Kompressibilität κ")
    scene.play(FadeIn(head))
    cube_size = ValueTracker(0.0)
    center = at(-3.0, -0.4)
    cube = always_redraw(
        lambda: Square(
            side_length=2.6 * (1 - cube_size.get_value()),
            color=C_L,
            fill_color=C_L,
            fill_opacity=0.25,
        ).move_to(center)
    )
    outline = DashedVMobject(
        Square(side_length=2.6, color=MUTED, stroke_width=2).move_to(center), num_dashes=32
    )
    arrows = VGroup()
    for angle in range(0, 360, 45):
        direction = np.array([np.cos(np.radians(angle)), np.sin(np.radians(angle)), 0.0])
        arrows.add(
            Arrow(
                center + direction * 2.4,
                center + direction * 1.7,
                buff=0,
                color=C_M,
                stroke_width=5,
            )
        )
    scene.play(FadeIn(outline), FadeIn(cube), FadeIn(arrows))
    scene.play(cube_size.animate.set_value(0.12), run_time=3)
    say(
        "Wirkt von allen Seiten ein Druck p, wird das Volumen kleiner. Das Kompressionsmodul K ist der Druck, den man "
        "ausübt, geteilt durch die relative Volumenänderung, mit negativem Vorzeichen, damit K positiv ist. Die "
        "Kompressibilität κ ist der Kehrwert."
    )
    k_formulas = (
        VGroup(
            formula("K=-\\frac{\\Delta p}{\\Delta V/V}", TEXT, 1.0),
            formula("\\kappa=\\frac{1}{K}=\\frac{3}{E}\\,(1-2\\mu)", C_NOTE, 1.1),
            formula("K=\\frac{E}{3\\,(1-2\\mu)}", TEXT, 1.0),
        )
        .arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        .to_edge(RIGHT, buff=0.8)
        .shift(UP * 1.0)
    )
    scene.play(FadeIn(k_formulas[0]))
    scene.play(FadeIn(k_formulas[1]), Circumscribe(k_formulas[1], color=C_NOTE))
    scene.play(FadeIn(k_formulas[2]))
    say(
        "Diese Beziehung zwischen κ, E und μ hat der Studierende in der Mitschrift hervorgehoben. Sie gilt für einen "
        "isotropen Körper und kleine Verformungen. Herleitung: Unter allseitigem Druck p wird jede Dehnung "
        "ε = −p(1 − 2μ)/E. Das Volumen ändert sich um 3ε."
    )
    k_value = elasticity.bulk_modulus(E_STEEL, MU_STEEL)
    kappa = elasticity.compressibility(E_STEEL, MU_STEEL)
    say(
        f"Für Stahl (E = 210 GPa, μ = 0,3): K = {k_value / 1e9:.0f} GPa, κ = {kappa:.2e} m²/N. Bei 100 MPa Druck sinkt "
        f"das Volumen um {100e6 / k_value * 100:.3f} %."
    )
    clear(scene)

    head = heading("Scherung", "Schubspannung τ und Schubmodul G")
    scene.play(FadeIn(head))
    shear = ValueTracker(0.0)
    base_center = at(-3.0, -1.4)
    block = always_redraw(
        lambda: Polygon(
            base_center + at(-1.3, 0),
            base_center + at(1.3, 0),
            base_center + at(1.3 + 2.6 * np.tan(shear.get_value()), 2.6),
            base_center + at(-1.3 + 2.6 * np.tan(shear.get_value()), 2.6),
            color=C_FIG,
            fill_color=C_FIG,
            fill_opacity=0.25,
        )
    )
    ghost = DashedVMobject(
        Polygon(
            base_center + at(-1.3, 0),
            base_center + at(1.3, 0),
            base_center + at(1.3, 2.6),
            base_center + at(-1.3, 2.6),
            color=MUTED,
            stroke_width=2,
        ),
        num_dashes=32,
    )
    floor = hatch(base_center + at(0, -0.2), 3.4, 0.4)
    force = always_redraw(
        lambda: Arrow(
            base_center + at(-1.3 + 2.6 * np.tan(shear.get_value()) - 1.1, 2.9),
            base_center + at(-1.3 + 2.6 * np.tan(shear.get_value()) + 0.6, 2.9),
            buff=0,
            color=C_M,
            stroke_width=8,
        )
    )
    scene.play(FadeIn(floor), FadeIn(ghost), FadeIn(block), FadeIn(force))
    say(
        "Bei der Scherung bleibt die Kraft nicht senkrecht zur Fläche. Sie greift tangential an der Deckfläche A an, die "
        "Grundfläche ist festgehalten. Das ist genau umgekehrt zur Zugspannung."
    )
    scene.play(shear.animate.set_value(0.35), run_time=3)
    arc = always_redraw(
        lambda: Arc(
            radius=0.9,
            start_angle=PI / 2 - shear.get_value(),
            angle=shear.get_value(),
            arc_center=base_center + at(-1.3, 0),
            color=C_WP,
            stroke_width=5,
        )
    )
    scene.add(arc)
    alpha_label = formula("\\alpha", C_WP, 0.9).move_to(base_center + at(-1.15, 1.05))
    scene.play(FadeIn(alpha_label))
    say(
        "Der Körper verformt sich um den Scherwinkel α. Die Schubspannung ist τ = F/A, mit der tangentialen Kraft. Der "
        "Schubmodul G verbindet beide: G α = τ. Das gilt für kleine Winkel und linear-elastisches Material."
    )
    s_formulas = (
        VGroup(
            formula("\\tau=\\frac{F}{A}", TEXT, 1.0),
            formula("G\\,\\alpha=\\tau=\\frac{F}{A}", C_NOTE, 1.2),
            formula("G=\\frac{E}{2\\,(1+\\mu)}", TEXT, 1.0),
        )
        .arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        .to_edge(RIGHT, buff=1.0)
        .shift(UP * 1.0)
    )
    scene.play(
        FadeIn(s_formulas[0]), FadeIn(s_formulas[1]), Circumscribe(s_formulas[1], color=C_NOTE)
    )
    say(
        "Zusammenhang mit E: Eine reine Scherung ist gleichwertig zu zwei Hauptspannungen +τ und −τ, um 45° gedreht. "
        "Daraus folgt α = 2τ(1 + μ)/E und damit G = E/(2(1 + μ)). Diese Beziehung kündigte der Dozent an, rechnete sie "
        "aber in der Stunde nicht vor."
    )
    scene.play(FadeIn(s_formulas[2]))
    g_value = elasticity.shear_modulus(E_STEEL, MU_STEEL)
    say(
        f"Für Stahl: G = {g_value / 1e9:.1f} GPa. Die Merkregel: Zugspannung σ, Kraft senkrecht zur Fläche. "
        f"Schubspannung τ, Kraft tangential zur Fläche."
    )
    clear(scene)

    head = heading("Zusammenfassung Elastizität", "Stahl: E = 210 GPa, μ = 0,3")
    scene.play(FadeIn(head))
    rows = [
        ("Zugspannung", "σ = F/A = E ε", "F senkrecht zur Fläche"),
        ("Poissonzahl", "μ = −(ΔD/D)/(ΔL/L)", f"{MU_STEEL:.1f}"),
        (
            "Schubmodul",
            "G = E/(2(1+μ))",
            f"{elasticity.shear_modulus(E_STEEL, MU_STEEL) / 1e9:.1f} GPa",
        ),
        (
            "Kompressionsmodul",
            "K = E/(3(1−2μ))",
            f"{elasticity.bulk_modulus(E_STEEL, MU_STEEL) / 1e9:.0f} GPa",
        ),
        (
            "Kompressibilität",
            "κ = 1/K = 3(1−2μ)/E",
            f"{elasticity.compressibility(E_STEEL, MU_STEEL):.2e} m²/N",
        ),
    ]
    lines = VGroup()
    for name, expr, value in rows:
        lines.add(
            VGroup(sans(name, 28, TEXT), sans(expr, 28, C_NOTE), sans(value, 28, MUTED)).arrange(
                RIGHT, buff=0.8
            )
        )
    lines.arrange(DOWN, aligned_edge=LEFT, buff=0.4).next_to(head, DOWN, buff=0.7).align_to(
        head, LEFT
    )
    scene.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in lines], lag_ratio=0.4))
    scene.wait(12)
    clear(scene)
