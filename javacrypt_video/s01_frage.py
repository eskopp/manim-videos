from manim import *

from javacrypt_video.narration import Narration
from javacrypt_video.theme import (
    ACCENT,
    EDGE,
    GOLD,
    GREEN,
    MUTED,
    RED,
    TEXT,
    at,
    chip,
    clear,
    computer,
    eye,
    file_icon,
    key_icon,
    laptop,
    lock_icon,
    sans,
)

HOPS = [-3.3, -1.1, 1.1, 3.3]
LANE = -1.3


def play(scene):
    narration = Narration(scene, 1)
    you = laptop("du", ACCENT).move_to(at(-5.6, 0.1))
    me = laptop("ich", GREEN).move_to(at(5.6, 0.1))
    hops = VGroup(*[computer().move_to(at(x, 0.5)) for x in HOPS])
    track = Line(at(-4.3, 0.5), at(4.3, 0.5), color=EDGE, stroke_width=2)
    watchers = [eye().next_to(hop, UP, buff=0.35) for hop in hops]
    file = file_icon(TEXT, 0.9).move_to(at(-4.3, LANE))

    narration.beat(0)
    scene.play(
        FadeIn(you),
        FadeIn(me),
        Create(track),
        LaggedStart(*[FadeIn(hop) for hop in hops], lag_ratio=0.2),
    )
    scene.play(FadeIn(file))
    for x, watcher in zip(HOPS, watchers):
        scene.play(file.animate.move_to(at(x, LANE)), FadeIn(watcher, scale=1.4), run_time=0.9)
    scene.play(file.animate.move_to(at(4.3, LANE)), run_time=0.9)

    narration.beat(1)
    lock = lock_icon(GOLD, 0.9).move_to(at(-4.3, LANE))
    scene.play(FadeOut(*watchers), file.animate.move_to(at(-4.3, LANE)), run_time=0.8)
    packet = VGroup(file, lock)
    scene.play(file.animate.set_color(GOLD), FadeIn(lock))
    scene.play(packet.animate.move_to(at(4.3, LANE)), run_time=2.0)
    question = sans("Und der Schlüssel?", 40, GOLD).move_to(at(0, 2.6))
    scene.play(Write(question))
    key = key_icon(GOLD, 1.1).move_to(at(-4.3, LANE))
    scene.play(FadeOut(packet), FadeIn(key))
    for x, watcher in zip(HOPS, watchers):
        scene.play(key.animate.move_to(at(x, LANE)), FadeIn(watcher, scale=1.4), run_time=0.8)
    scene.play(Indicate(question, color=RED))

    narration.beat(2)
    clear(scene)
    title = sans("JavaCrypt", 84, weight=BOLD).move_to(at(0, 1.3))
    subtitle = sans("eine Demo mit den Bausteinen der großen Werkzeuge", 30, MUTED)
    subtitle.next_to(title, DOWN, buff=0.3)
    topics = ["wie es funktioniert", "wie man es benutzt", "wie der Code gebaut ist"]
    chips = VGroup(*[chip(t) for t in topics]).arrange(RIGHT, buff=0.4).move_to(at(0, -1.6))
    scene.play(Write(title), run_time=1.2)
    scene.play(FadeIn(subtitle, shift=UP * 0.2))
    scene.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in chips], lag_ratio=0.4))
    narration.finish()
    clear(scene, 0.5)
