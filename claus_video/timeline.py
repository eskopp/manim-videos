"""Zeitplan einer Szene gegen den Sprechtext.

Die Timeline führt eine eigene Uhr. `play` und `wait` laufen immer über sie, `at(zeit)` wartet bis zu
einem Zeitpunkt aus `timing.py`. Ist die Animation schon später dran, wird die Verspätung
gespeichert, damit `tools/check_claus.py` sie melden kann.
"""

TOLERANCE = 0.25


class Timeline:
    def __init__(self, scene, start=0.0):
        self.scene = scene
        self.now = start
        if not hasattr(scene, "claus_late"):
            scene.claus_late = []

    def play(self, *animations, run_time=1.0):
        self.scene.play(*animations, run_time=run_time)
        self.now += run_time

    def wait(self, seconds):
        if seconds > 0.001:
            self.scene.wait(seconds)
            self.now += seconds

    def at(self, moment, name=""):
        if self.now < moment:
            self.wait(moment - self.now)
        elif self.now > moment + TOLERANCE:
            self.scene.claus_late.append((name or f"{moment:.1f} s", self.now - moment))

    def add(self, *mobjects):
        self.scene.add(*mobjects)

    def remove(self, *mobjects):
        self.scene.remove(*mobjects)
