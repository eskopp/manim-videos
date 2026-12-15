"""Timing of the animations against the spoken text.

Every line of text/sNN.txt is one paragraph of the narration. `beat(i)` waits until paragraph i
would start. Without audio the length is estimated from the number of words. If audio/durations.json
exists (seconds per scene, keys "1" to "11"), those real lengths are used instead.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORDS_PER_SECOND = 2.1


class Narration:
    def __init__(self, scene, number):
        self.scene = scene
        text = (ROOT / "text" / f"s{number:02d}.txt").read_text(encoding="utf-8")
        self.lines = [line for line in text.splitlines() if line.strip()]
        words = [len(line.split()) for line in self.lines]
        durations = ROOT / "audio" / "durations.json"
        known = json.loads(durations.read_text()) if durations.exists() else {}
        self.total = known.get(str(number)) or sum(words) / WORDS_PER_SECOND
        self.starts = []
        used = 0
        for count in words:
            self.starts.append(self.total * used / sum(words))
            used += count
        self.begin = scene.time

    def beat(self, index):
        delay = self.begin + self.starts[index] - self.scene.time
        if delay > 0.01:
            self.scene.wait(delay)

    def finish(self, pause=0.4):
        delay = self.begin + self.total + pause - self.scene.time
        if delay > 0.01:
            self.scene.wait(delay)
