from manim import *

from exphys1_video.physics import earth
from exphys1_video.theme import *
from exphys1_video.three_d import *

EPS = earth.OBLIQUITY
R_EQ = 1.55
R_POL = 1.42
TILT = rotation_about(UP, EPS)
AXIS = TILT @ OUT
SPIN = 2.2
PRECESSION_SECONDS = 26.0
ARCSEC_SUN = 15.9489
ARCSEC_MOON = 34.4577


def earth_body():
    rings = VGroup()
    for lat in np.radians([-60, -30, 30, 60]):
        rings.add(ring3(OUT * R_POL * np.sin(lat), OUT, R_EQ * np.cos(lat), EDGE, 1, 0.9))
    for k in range(6):
        ellipse = Ellipse(width=2 * R_EQ, height=2 * R_POL, color=EDGE, stroke_width=1.5)
        ellipse.rotate(PI / 2, axis=RIGHT).rotate(PI * k / 6, axis=OUT)
        ellipse.set_shade_in_3d(True)
        rings.add(ellipse)
    equator = ring3(ORIGIN, OUT, R_EQ, C_NOTE, 5, 1.0)
    mark = Dot3D(np.array([R_EQ, 0.0, 0.0]), radius=0.07, color=C_NOTE)
    return VGroup(rings, equator, mark)


def cone_rings(radius_scale=3.0):
    top = ring3(OUT * radius_scale * np.cos(EPS), OUT, radius_scale * np.sin(EPS), C_WP, 2, 0.7)
    bottom = ring3(-OUT * radius_scale * np.cos(EPS), OUT, radius_scale * np.sin(EPS), C_WP, 2, 0.7)
    sides = VGroup(
        *[
            line3(
                ORIGIN,
                radius_scale
                * np.array([np.sin(EPS) * np.cos(a), np.sin(EPS) * np.sin(a), np.cos(EPS)]),
                C_WP,
                1,
                0.5,
            )
            for a in TAU * np.arange(0, 1, 1 / 6)
        ]
    )
    return VGroup(top, bottom, sides)


def axis_direction(psi, wobble=0.0):
    tilt = EPS + wobble
    return np.array([np.sin(tilt) * np.cos(psi), np.sin(tilt) * np.sin(psi), np.cos(tilt)])


def play(scene):
    setup(scene, 68, -68)
    say = Say(scene, fixed=True)
    title = heading("Die Erde als symmetrischer Kreisel", "Abschnitt 5.5")
    hud_in(scene, title)
    body = Rig(earth_body())
    state = {"psi": 0.0, "wobble": 0.0}
    clock = Playback(60.0)

    def pose(mob, time):
        axis = axis_direction(state["psi"], state["wobble"])
        mob.pose(rotation_to(axis) @ rotation_about(OUT, SPIN * time))

    clock.bind(body, pose)
    ecliptic = ring3(ORIGIN, OUT, 4.2, EDGE, 2, 0.8)
    pole_line = DashedLine(OUT * -3.0, OUT * 3.4, color=C_AXIS)
    sun = Dot3D(np.array([5.0, 0.0, 0.0]), radius=0.3, color=C_NOTE)
    sun_label = sans("Sonne", 24, C_NOTE).move_to(np.array([5.0, 0.0, 0.7]))
    scene.add_fixed_orientation_mobjects(sun_label)
    scene.play(FadeIn(body), Create(ecliptic), Create(pole_line), FadeIn(sun), FadeIn(sun_label))
    axis_arrow = vector_at(
        lambda: ORIGIN, lambda: axis_direction(state["psi"], state["wobble"]) * 2.7, C_L, 1.0, 8
    )
    scene.add(axis_arrow)
    key = legend([(C_L, "L  Drehimpuls, entlang der Erdachse"), (C_AXIS, "Pol der Ekliptik")], 22)
    key.to_corner(UL, buff=0.5).shift(DOWN * 1.2)
    hud_in(scene, key)
    say(
        "Die Erde dreht sich um ihre Achse, sie ist ein Kreisel. Die Achse ist um 23,5° gegen den Pol der "
        "Ekliptik geneigt, das ist die Senkrechte auf der Bahnebene um die Sonne."
    )
    scene.begin_ambient_camera_rotation(rate=0.02)
    clock.run(scene, 4.0, 1.0)
    scene.stop_ambient_camera_rotation()

    tagline = tag("Wulst stark übertrieben, Kräfte nicht maßstäblich", C_NOTE, 20).to_corner(
        UR, buff=0.4
    )
    hud_in(scene, tagline)
    say(
        "Die Erde ist keine ideale Kugel. Durch die Rotation hat sie einen Äquatorwulst: Der Äquatordurchmesser "
        "ist 12 756 km, der Poldurchmesser 12 713 km. Hier ist der Wulst stark übertrieben gezeichnet."
    )
    near = np.array([np.cos(EPS), 0.0, -np.sin(EPS)]) * R_EQ
    far = -near
    f_near = arrow3(near, near + RIGHT * 1.5, C_G, 7)
    f_far = arrow3(far, far + RIGHT * 0.9, C_G, 5)
    scene.play(FadeIn(f_near), FadeIn(f_far))
    say(
        "Die Sonne zieht stärker am sonnennahen Teil des Wulstes, denn der ist näher (F_Z). Am sonnenfernen Teil "
        "zieht sie schwächer (F_A). Der Dozent nannte nur die Sonne. Der Mond wirkt ebenso und liefert sogar den "
        "größeren Anteil."
    )
    torque = arrow3(ORIGIN, -UP * 1.8, C_M, 9)
    dl = arrow3(AXIS * 2.7, AXIS * 2.7 - UP * 0.9, C_DL, 7)
    scene.play(FadeIn(torque), FadeIn(dl))
    key2 = legend(
        [(C_G, "Gravitation von Sonne und Mond"), (C_M, "M  Drehmoment"), (C_DL, "dL")], 22
    )
    key2.next_to(key, DOWN, buff=0.4).align_to(key, LEFT)
    hud_in(scene, key2)
    say(
        "Aus F_Z > F_A folgt ein Drehmoment M. Es will die Erdachse aufrichten, also den Äquatorwulst in die "
        "Bahnebene ziehen. M steht senkrecht auf L, und dL zeigt in Richtung von M: ein schwerer Kreisel."
    )
    scene.play(FadeOut(f_near), FadeOut(f_far), FadeOut(torque), FadeOut(dl))
    say(
        "Die Erde dreht sich, und was ein gekippter Kreisel tut, haben wir gesehen: Er weicht senkrecht aus. "
        "Die Erdachse beschreibt einen Kegel um den Pol der Ekliptik. Das ist die Präzession."
    )
    cone = cone_rings(3.0)
    scene.play(Create(cone))
    trace = path_so_far(
        [
            axis_direction(-2 * np.pi * t / PRECESSION_SECONDS) * 3.0
            for t in np.arange(0, 60.0, 1 / 30)
        ],
        clock,
        1 / 30,
        C_WP,
        4,
    )
    state_psi = lambda time: -2 * np.pi * time / PRECESSION_SECONDS  # noqa: E731
    scene.add(trace)
    body.clear_updaters()
    clock.bind(
        body,
        lambda mob, time: mob.pose(
            rotation_to(axis_direction(state_psi(time))) @ rotation_about(OUT, SPIN * time)
        ),
    )
    scene.remove(axis_arrow)
    axis_arrow = vector_at(
        lambda: ORIGIN, lambda: axis_direction(state_psi(clock.now())) * 2.7, C_L, 1.0, 8
    )
    scene.add(axis_arrow)
    period = sans(
        f"Zeitraffer: ein Umlauf ≙ {PRECESSION_SECONDS:.0f} s ≙ 25 850 Jahre (Platonisches Jahr)",
        22,
        MUTED,
    )
    period.to_corner(DR, buff=0.5)
    hud_in(scene, period)
    scene.begin_ambient_camera_rotation(rate=0.015)
    clock.run(scene, 26.0, 1.0)
    scene.stop_ambient_camera_rotation()
    say(
        "Beobachtung: Die Achse wandert im Uhrzeigersinn um den Ekliptikpol, wenn man von oben schaut. Die Erde selbst "
        "dreht sich gegen den Uhrzeigersinn. Die Präzession ist rückläufig. Ihre Periode ist das Platonische Jahr "
        "von etwa 25 850 Jahren (Folie)."
    )
    hud_out(scene, period)

    ratio = ARCSEC_MOON / ARCSEC_SUN
    card_values = card(
        paragraph(
            [
                "Beiträge erster Ordnung zur Präzessionsrate (Williams 1994, Literatur)",
                f"Sonne:  {ARCSEC_SUN:.2f} Bogensekunden pro Jahr",
                f"Mond:   {ARCSEC_MOON:.2f} Bogensekunden pro Jahr   (das {ratio:.1f}-fache)",
                f"Summe:  {ARCSEC_SUN + ARCSEC_MOON:.1f}″ pro Jahr  ⇒  360° / Rate ≈ 25 700 Jahre",
                "Weitere, kleinere Korrekturterme kommen hinzu.",
            ],
            22,
            TEXT,
        ),
        color=C_NOTE,
    ).to_corner(DR, buff=0.4)
    hud_in(scene, card_values)
    say(
        "Zahlen aus der Fachliteratur: Die Sonne trägt etwa 16 Bogensekunden pro Jahr bei, der Mond mit 34 fast "
        "das Doppelte. Zusammen sind es rund 50 Bogensekunden pro Jahr. Das passt zum Platonischen Jahr."
    )
    sun_rate = earth.to_arcsec_per_year(earth.mean_precession_rate(earth.GM_SUN, earth.AU))
    say(
        f"Nachgerechnet mit dem Modell M = 3 G M_Sonne (C − A) (s·n)(s×n)/r³ ergibt sich für die Sonne "
        f"{sun_rate:.2f} Bogensekunden pro Jahr. Die Rechnung gilt für ein konstantes oder gemitteltes Drehmoment."
    )
    hud_out(scene, card_values)
    scene.play(FadeOut(cone), FadeOut(trace))

    scene.remove(axis_arrow)
    wobble_amp = 0.10
    wobble_cycles = 14
    body.clear_updaters()
    state_nut = lambda time: (  # noqa: E731
        state_psi(time),
        wobble_amp * np.sin(2 * np.pi * wobble_cycles * time / PRECESSION_SECONDS),
    )
    clock.bind(
        body,
        lambda mob, time: mob.pose(
            rotation_to(axis_direction(*state_nut(time))) @ rotation_about(OUT, SPIN * time)
        ),
    )
    nut_arrow = vector_at(
        lambda: ORIGIN, lambda: axis_direction(*state_nut(clock.now())) * 2.7, C_L, 1.0, 8
    )
    nut_trace = path_so_far(
        [axis_direction(*state_nut(t)) * 3.0 for t in np.arange(0, 60.0, 1 / 30)],
        clock,
        1 / 30,
        C_WP,
        3,
    )
    scene.add(nut_arrow, nut_trace)
    clock.rewind()
    nut_tag = tag("Nutation stark übertrieben, nicht maßstäblich", C_NOTE, 20).to_corner(
        DR, buff=0.5
    )
    hud_in(scene, nut_tag)
    scene.begin_ambient_camera_rotation(rate=0.015)
    clock.run(scene, 20.0, 1.0)
    scene.stop_ambient_camera_rotation()
    say(
        "Außer der Präzession macht die Erdachse eine Nutation: ein kleines Nicken. Der Dozent sagte, ihre Periode sei "
        "deutlich kleiner, unter einem Jahr. Nach der Literatur hat der Hauptanteil rund 18,6 Jahre Periode, "
        "verursacht durch die Mondbahn, mit einer Amplitude von etwa 9,2 Bogensekunden. Daneben gibt es kürzere Anteile."
    )
    hud_out(scene, nut_tag)
    scene.play(FadeOut(nut_arrow), FadeOut(nut_trace))
    say(
        "Weitere Planeten und der Mond sorgen für periodische Störungen, die der Präzession überlagert sind. "
        "Das Nicken, das der Dozent beim angestoßenen Kreisel gezeigt hat, ist dasselbe Prinzip."
    )
    scene.play(FadeOut(*scene.mobjects))
    seasons(scene, say)
    pole_path(scene, say)
    say(
        "Ergebnis: Der Äquatorwulst macht die Erde zum schweren Kreisel. Sonne und Mond üben ein Drehmoment aus, die "
        "Erdachse präzediert rückläufig in etwa 25 850 Jahren und nutiert zusätzlich. Ohne Wulst, bei einer idealen "
        "Kugel, gäbe es keine Präzession."
    )
    scene.play(FadeOut(*scene.mobjects))


def seasons(scene, say):
    scene.set_camera_orientation(phi=38 * DEGREES, theta=-90 * DEGREES, zoom=1.0)
    title = heading("Das Drehmoment im Lauf des Jahres", "Folie 91")
    hud_in(scene, title)
    sun = Dot3D(ORIGIN, radius=0.35, color=C_NOTE)
    orbit = ring3(ORIGIN, OUT, 3.0, EDGE, 2, 0.8)
    scene.play(FadeIn(sun), Create(orbit))
    names = {0: "Solstitium", 90: "Äquinoktium", 180: "Solstitium", 270: "Äquinoktium"}
    axis = np.array([np.sin(EPS), 0.0, np.cos(EPS)])
    arrows = VGroup()
    peak = 0.0
    torques = {}
    for degrees in names:
        lon = np.radians(degrees)
        place = 3.0 * np.array([np.cos(lon), np.sin(lon), 0.0])
        to_sun = -place / np.linalg.norm(place)
        torque = earth.bulge_torque(to_sun, axis, 1.0, 1.0)
        torques[degrees] = (place, torque)
        peak = max(peak, np.linalg.norm(torque))
    for degrees, (place, torque) in torques.items():
        small = Rig(earth_body().scale(0.28))
        small.pose(TILT, place)
        arrows.add(small)
        arrows.add(arrow3(place, place + axis * 0.9, C_L, 5))
        arrows.add(arrow3(place + axis * 0.9, place + axis * 0.9 + torque / peak * 1.2, C_M, 7))
    scene.play(FadeIn(arrows))
    for degrees, (place, torque) in torques.items():
        label = sans(
            f"{names[degrees]}: M {'≠ 0' if np.linalg.norm(torque) > 1e-9 else '= 0'}", 22, TEXT
        ).move_to(place + np.array([0.0, 0.0, 1.5]))
        scene.add_fixed_orientation_mobjects(label)
        scene.add(label)
    say(
        "Bei der Bewegung um die Sonne bleibt das von der Sonne bewirkte Drehmoment nicht konstant. An den Äquinoktien, "
        "im März und September, ist das Drehmoment der Sonne auf die Erdachse null. An den Solstitien, im Juni und "
        "Dezember, ist die Achse zur Sonne hin oder von ihr weg geneigt, und es gibt ein endliches Drehmoment."
    )
    longitudes = np.radians(np.linspace(0, 360, 361))
    values = earth.torque_over_year(longitudes)
    graph = Axes(
        x_range=[0, 360, 90],
        y_range=[0, 1, 0.5],
        x_length=4.2,
        y_length=2.0,
        tips=False,
        axis_config={"stroke_width": 2, "color": MUTED},
    ).to_corner(DR, buff=0.6)
    curve = VMobject(color=C_M, stroke_width=3).set_points_as_corners(
        [graph.c2p(np.degrees(l), v / values.max()) for l, v in zip(longitudes, values)]
    )
    caption_graph = sans("|M| der Sonne ∝ sin 2δ über das Jahr (Modell)", 20, MUTED).next_to(
        graph, UP, buff=0.15
    )
    caption_graph.align_to(graph, RIGHT)
    for item in (graph, curve, caption_graph):
        scene.add_fixed_in_frame_mobjects(item)
    scene.play(Create(graph), Create(curve), FadeIn(caption_graph))
    say(
        "Zur Kontrolle ein Modell, nicht aus der Vorlesung: Das Drehmoment der Sonne ist proportional zu sin 2δ, mit der "
        "Deklination δ der Sonne. Es verschwindet an den Äquinoktien und ist an den Solstitien am größten. "
        "Das Drehmoment des Mondes folgt diesem Jahresgang nicht."
    )
    scene.play(FadeOut(*scene.mobjects))


def pole_path(scene, say):
    scene.set_camera_orientation(phi=0, theta=-90 * DEGREES, zoom=1.0)
    title = heading("Wohin zeigt die Erdachse?", "Bahn der Erdachsenspitze, Folie 90")
    hud_in(scene, title)
    circle = Circle(radius=2.2, color=C_WP, stroke_width=3).shift(DOWN * 0.3)
    scene.add_fixed_in_frame_mobjects(circle)
    stars = {
        1950: "heute: Polarstern",
        8400: "8400 n. Chr.",
        14850: "14 850 n. Chr.: Sternbild Leier",
        -4500: "4500 v. Chr.",
    }
    marks = VGroup()
    for year, label in stars.items():
        angle = PI / 2 - 2 * np.pi * (year - 1950) / 25850
        point = circle.get_center() + 2.2 * np.array([np.cos(angle), np.sin(angle), 0.0])
        dot = Dot(point, radius=0.09, color=C_NOTE)
        text = sans(label, 22, TEXT).next_to(
            dot, np.array([np.cos(angle), np.sin(angle), 0.0]), buff=0.2
        )
        marks.add(dot, text)
    scene.add_fixed_in_frame_mobjects(marks)
    scene.play(Create(circle), FadeIn(marks))
    say(
        "Weil die Erdachse einen Kegel beschreibt, zeigt sie zu verschiedenen Zeiten auf verschiedene Sterne. Heute ist "
        "der Polarstern fast genau der Pol. In rund 12 900 Jahren, nach der halben Periode, wäre es das Sternbild Leier. "
        "Der Polarstern zeigt dann nicht mehr die Drehachse der Erde an."
    )
    scene.play(FadeOut(*scene.mobjects))
