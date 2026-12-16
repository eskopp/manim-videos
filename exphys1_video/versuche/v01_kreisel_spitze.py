from manim import *

from exphys1_video.physics import rigid_body
from exphys1_video.theme import *
from exphys1_video.three_d import *
from exphys1_video.versuche.frame import Clip, stage_view

INERTIA = [1.0, 1.0, 1.5]
SPIN = 4.0
KICK = 0.8
L_SCALE = 0.4
W_SCALE = 0.5
SLOW = 0.5


def play(scene):
    stage_view(scene, 68, -55, 1.35)
    clip = Clip(scene, "Der Kreisel auf der Spitze", "Nutation des drehmomentfreien Kreisels", True)
    scene.add(floor_grid(1.6, 0.8, EDGE, -0.05))
    rig = Rig(top_body())
    tip = Dot3D(ORIGIN, radius=0.08, color=C_NOTE)

    clip.step(0)
    scene.play(FadeIn(rig), FadeIn(tip))
    clip.side(legend([(C_NOTE, "Massenmittelpunkt"), (C_FIG, "Figurenachse")], 22))
    clip.say(
        "Der Kreisel steht mit der Spitze in einer Mulde.",
        "Wir sehen einen symmetrischen Kreisel. Er steht mit der Spitze in einer kleinen Mulde. "
        "Sein Massenmittelpunkt, der orange Punkt, liegt ungefähr in dieser Spitze. Die Gewichtskraft "
        "hat dann keinen Hebelarm und erzeugt kein Drehmoment.",
        bild="Kreisel mit grüner Figurenachse, orange Spitze, Bodenraster.",
    )
    clip.say(
        "Die Figurenachse ist die Symmetrieachse des Kreisels.",
        "Die grüne Linie ist die Figurenachse, die Symmetrieachse des Kreisels. Der Kreisel ist also "
        "näherungsweise drehmomentfrei gelagert.",
        bild="Unverändert, der Kreisel steht noch.",
    )

    clip.step(1)
    still = RigidRun(INERTIA, [0.0, 0.0, SPIN], 28.0)
    still.drive(rig)
    l_arrow = arrow3(ORIGIN, OUT * L_SCALE * INERTIA[2] * SPIN, C_L, 11)
    figure = vector_at(lambda: ORIGIN, lambda: still.axis(still.now(), 2) * 2.4, C_FIG, 1.0, 4)
    w_arrow = vector_at(lambda: ORIGIN, lambda: still.omega(still.now()) * W_SCALE, C_W, 1.0, 7)
    scene.add(l_arrow, figure, w_arrow)
    clip.side(legend([(C_L, "L  Drehimpuls"), (C_W, "ω  Winkelgeschwindigkeit")], 22))
    clip.say(
        "Er dreht genau um die Figurenachse: L, ω und Achse zeigen gleich.",
        "Zuerst dreht der Kreisel genau um seine Figurenachse. Die Winkelgeschwindigkeit ω, der "
        "gelbe Pfeil, liegt dann auf der Figurenachse. Auch der Drehimpuls L, der blaue Pfeil, zeigt "
        "in dieselbe Richtung. Es passiert nichts weiter, der Kreisel dreht ruhig.",
        still.playback,
        1.0,
        bild="Blauer Pfeil L, gelber Pfeil ω und grüne Achse liegen übereinander.",
    )
    scene.remove(figure, w_arrow, l_arrow)
    run = RigidRun(INERTIA, [KICK, 0.0, SPIN], 70.0)
    run.drive(rig)
    figure = vector_at(lambda: ORIGIN, lambda: run.axis(run.now(), 2) * 2.4, C_FIG, 1.0, 5)
    w_arrow = vector_at(lambda: ORIGIN, lambda: run.omega(run.now()) * W_SCALE, C_W, 1.0, 7)
    l_run = arrow3(ORIGIN, run.angular_momentum(0.0) * L_SCALE, C_L, 11)
    trace = path_so_far(
        run.samples(lambda t: run.axis(t, 2) * 2.4), run.playback, 1 / 30, C_FIG, 3, 5.0
    )
    scene.add(l_run, figure, w_arrow, trace)
    clip.say(
        "Ein seitlicher Stoß, hier in Zeitlupe.",
        "Jetzt stößt man den Kreisel seitlich an. Wir sehen die Bewegung in Zeitlupe. Durch "
        "den Stoß dreht der Kreisel nicht mehr genau um seine Figurenachse.",
        run.playback,
        SLOW,
        bild="Nach dem Stoß beginnt die Figurenachse zu kippen, grüne Spur.",
    )

    clip.step(2)
    clip.say(
        "Die Figurenachse kippt auf einem Kegel, L bleibt fest: Nutation.",
        "Die Figurenachse kippt dauernd und beschreibt dabei einen Kegel, die Spur zeigt es. Der blaue "
        "Pfeil L bleibt dagegen völlig ruhig. Er ändert weder Betrag noch Richtung. Diese Kippbewegung "
        "heißt Nutation.",
        run.playback,
        SLOW,
        bild="Grüne Spur der Figurenachse, ruhiger blauer Pfeil L.",
    )

    clip.say(
        "Die Nutation ist eine Kippbewegung, kein Umfallen.",
        "Wichtig: Der Kreisel fällt nicht um. Die Figurenachse kippt nur um die feste Richtung von L "
        "und behält dabei ihren Neigungswinkel zu L bei. Deshalb ist die Spur ein geschlossener Kreis.",
        run.playback,
        SLOW,
        bild="Die grüne Spur schließt sich zu einem Kreis.",
    )
    omega, alpha, beta = rigid_body.symmetric_top_cones(INERTIA[0], INERTIA[2], KICK, SPIN)
    reach = W_SCALE * np.hypot(KICK, SPIN)
    ring_w = ring3(
        OUT * reach * np.cos(beta - alpha), OUT, reach * np.sin(beta - alpha), C_W, 3, 0.9
    )
    scene.play(Create(ring_w))
    clip.say(
        "Auch ω läuft auf einem Kegel um L.",
        "Auch die Winkelgeschwindigkeit ω steht nicht still. Der gelbe Pfeil läuft auf einem zweiten, "
        "Kegel um den Drehimpuls herum, bei diesem Kreisel mit einem kleineren Öffnungswinkel. Nur L "
        "selbst bleibt fest im Raum.",
        run.playback,
        SLOW,
        bild="Gelber Kegel um L, auf dem ω läuft.",
    )

    clip.step(3)
    omega, alpha, beta = rigid_body.symmetric_top_cones(INERTIA[0], INERTIA[2], KICK, SPIN)
    law = formula(
        "\\boldsymbol{M}=\\boldsymbol{0} \\Rightarrow \\boldsymbol{L}=\\mathrm{konst.}",
        TEXT,
        0.9,
        {"\\boldsymbol{M}": C_M, "\\boldsymbol{L}": C_L},
    )
    clip.side(law)
    clip.say(
        "Ohne Drehmoment bleibt L konstant: dL/dt = M = 0.",
        "Warum? In der Mulde greift kein Drehmoment an, M ist null. Aus dL nach dt gleich M folgt, dass "
        "der Drehimpuls L konstant bleibt, nach Betrag und Richtung.",
        run.playback,
        SLOW,
        bild="Formel M = 0, also L konstant, in der Seitenleiste.",
    )
    ring_fig = ring3(OUT * 2.4 * np.cos(alpha), OUT, 2.4 * np.sin(alpha), C_FIG, 3, 0.9)
    scene.play(Create(ring_fig))
    clip.say(
        "L und ω zeigen nur auf einer Hauptachse in dieselbe Richtung.",
        "Der Drehimpuls zeigt nicht immer entlang der Drehachse. Nur wenn ω genau auf einer "
        "Hauptachse liegt, sind L und ω parallel. Nach dem Stoß ist das nicht mehr der Fall.",
        run.playback,
        SLOW,
        bild="Grüner Kegel um L, auf dem die Figurenachse läuft.",
    )
    clip.say(
        "Nutation braucht kein Drehmoment, Präzession schon.",
        "Weil L im Raum fest bleibt, läuft die Figurenachse auf dem grünen Kegel um L herum. Merke: "
        "Die Nutation braucht kein Drehmoment, es genügt, dass die Drehung nicht genau um die "
        "Figurenachse erfolgt. Die Präzession um die Senkrechte durch die Schwerkraft braucht dagegen "
        "ein Drehmoment. Manche Bücher nennen die drehmomentfreie Bewegung reguläre Präzession.",
        run.playback,
        SLOW,
        bild="Kegel und Spur laufen weiter.",
    )
    clip.say(
        "Ohne Drehmoment: L fest, Figurenachse nutiert um L.",
        "Zusammengefasst: Ohne Drehmoment bleibt der Drehimpuls konstant. Wird der Kreisel angestoßen, "
        "dreht er nicht mehr um seine Figurenachse, und die Figurenachse nutiert um L.",
        run.playback,
        SLOW,
        minimum=8.0,
        bild="Alle Pfeile und Kegel laufen weiter.",
    )
    clip.end()
