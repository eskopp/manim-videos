from manim import *

from javacrypt_video.narration import Narration
from javacrypt_video.theme import (
    ACCENT,
    EDGE,
    GOLD,
    GREEN,
    MUTED,
    PANEL,
    PURPLE,
    RED,
    TEXT,
    at,
    clear,
    mono,
    sans,
)

COUNT = 5
WIDTH = 1.5
GAP = 0.08
ROW_Y = 1.6
TAG_Y = 0.8


def chunk_x(index):
    return -3.9 + index * (WIDTH + GAP)


def build():
    header = Rectangle(width=0.9, height=0.7, color=PURPLE).set_fill(PURPLE, 0.35)
    header.move_to(at(-5.3, ROW_Y))
    header_label = sans("Kopf", 20).move_to(header)
    chunks, labels, tags, tag_labels = [], [], [], []
    for i in range(COUNT):
        box = Rectangle(width=WIDTH, height=0.7, color=ACCENT).set_fill(ACCENT, 0.4)
        chunks.append(box.move_to(at(chunk_x(i), ROW_Y)))
        labels.append(mono("64 KiB", 16).move_to(box))
        tag = Rectangle(width=0.7, height=0.34, color=GOLD).set_fill(GOLD, 0.5)
        tags.append(tag.move_to(at(chunk_x(i), TAG_Y)))
        tag_labels.append(mono("16 B", 14).move_to(tag))
    return header, header_label, chunks, labels, tags, tag_labels


def play(scene):
    narration = Narration(scene, 6)
    header, header_label, chunks, labels, tags, tag_labels = build()

    narration.beat(0)
    scene.play(FadeIn(header), FadeIn(header_label))
    scene.play(LaggedStart(*[FadeIn(VGroup(c, l)) for c, l in zip(chunks, labels)], lag_ratio=0.25))
    cut = sans("jedes Stück einzeln verschlüsseln", 26, ACCENT).move_to(at(0, 2.7))
    scene.play(FadeIn(cut))

    gcm = sans("GCM: verschlüsseln und ein Siegel berechnen", 26, GOLD).move_to(at(0, 2.7))
    scene.play(Transform(cut, gcm))
    scene.play(
        LaggedStart(*[FadeIn(VGroup(t, l)) for t, l in zip(tags, tag_labels)], lag_ratio=0.25)
    )
    flip = Dot(chunks[2].get_center() + RIGHT * 0.3, color=RED, radius=0.1)
    scene.play(FadeIn(flip, scale=2))
    scene.play(tags[2].animate.set_fill(RED, 0.8).set_stroke(RED), Indicate(tags[2], color=RED))
    stop = sans("ein Bit geändert: das Siegel passt nicht, nichts wird freigegeben", 24, RED)
    stop.move_to(at(0, -0.2))
    scene.play(FadeIn(stop))

    narration.beat(1)
    scene.play(FadeOut(stop), FadeOut(flip), tags[2].animate.set_fill(GOLD, 0.5).set_stroke(GOLD))
    scene.play(FadeOut(cut))
    title = sans("Nonce: 12 Byte, nie zweimal dieselbe", 28, TEXT).move_to(at(0, -0.4))
    parts = [
        ("7 Zufallsbytes", GOLD, 3.0),
        ("Nummer", ACCENT, 2.0),
        ("letztes?", GREEN, 1.6),
    ]
    boxes = VGroup()
    for text, color, width in parts:
        box = Rectangle(width=width, height=0.6, color=color).set_fill(color, 0.3)
        boxes.add(VGroup(box, sans(text, 20).move_to(box)))
    boxes.arrange(RIGHT, buff=0.1).move_to(at(0, -1.2))
    first = mono("Stück 0:   Nummer 0   letztes? 0", 20, MUTED).move_to(at(0, -2.1))
    last = mono("Stück 4:   Nummer 4   letztes? 1", 20, MUTED).move_to(at(0, -2.6))
    scene.play(FadeIn(title))
    scene.play(LaggedStart(*[FadeIn(b) for b in boxes], lag_ratio=0.4))
    scene.play(FadeIn(first), FadeIn(last))

    narration.beat(2)
    scene.play(FadeOut(title), FadeOut(boxes), FadeOut(first), FadeOut(last))
    scene.play(chunks[4].animate.set_stroke(GREEN, 4), Indicate(labels[4], color=GREEN))
    scene.play(FadeOut(VGroup(chunks[4], labels[4], tags[4], tag_labels[4]), shift=RIGHT))
    scene.play(
        chunks[3].animate.set_stroke(GOLD, 4), tags[3].animate.set_fill(RED, 0.8).set_stroke(RED)
    )
    clash = sans("abgeschnitten: Stück 3 wird jetzt als letztes geprüft", 24, RED).move_to(
        at(0, -0.3)
    )
    clash2 = sans("geschrieben als nicht letztes, die Nonce passt nicht", 24, RED).move_to(
        at(0, -0.8)
    )
    scene.play(FadeIn(clash), FadeIn(clash2))
    others = (
        VGroup(
            sans("angehängt: das alte Ende war als letztes geschrieben", 24, GOLD),
            sans("vertauscht: die Nummer stimmt nicht", 24, GOLD),
        )
        .arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        .move_to(at(0, -1.9))
    )
    scene.play(LaggedStart(*[FadeIn(o, shift=UP * 0.1) for o in others], lag_ratio=0.5))
    protect = [
        DashedLine(header.get_bottom(), tags[i].get_top(), color=PURPLE, stroke_width=2)
        for i in range(4)
    ]
    note = sans("der Kopf steckt in jedem Siegel mit drin", 24, PURPLE).move_to(at(0, -3.0))
    scene.play(*[Create(p) for p in protect], FadeIn(note))
    narration.finish()
    clear(scene, 0.5)
