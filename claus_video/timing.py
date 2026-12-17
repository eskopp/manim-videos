"""Zentrale Zeiten des Claus-Videos (Sekunden ab Videobeginn).

Die Abschnittsgrenzen und die Einsätze jedes Absatzes im Sprechtext stehen nur hier. Alle Szenen
und die Prüfung lesen sie von hier, und `sprechtexte/claus_prozess.md` nennt dieselben Zeiten.

Nach der eigenen Sprachaufnahme genügt es, die Zeiten in `audio/claus_timing.json` zu überschreiben.
Schlüssel wie "stufe1.ofen" ändern den Einsatz eines Absatzes, Schlüssel wie "stufe1" das Ende des
Abschnitts. Alles andere bleibt, wie es ist.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SECTION_ENDS = {
    "problem": 43.0,
    "stufe1": 83.0,
    "stufe2": 135.0,
    "redox": 190.0,
    "anlage": 245.0,
    "fazit": 278.0,
}

BEATS = {
    "problem.erdgas": 1.0,
    "problem.molekuel": 10.5,
    "problem.giftig": 18.5,
    "problem.waesche": 31.5,
    "stufe1.ofen": 44.0,
    "stufe1.bilanz1": 52.5,
    "stufe1.verhaeltnis": 66.0,
    "stufe2.reaktor": 83.5,
    "stufe2.bilanz2": 95.5,
    "stufe2.katalysator": 112.5,
    "stufe2.mechanismus": 124.0,
    "redox.zahlen": 135.5,
    "redox.regel": 148.5,
    "redox.elektronen": 160.0,
    "redox.name": 175.0,
    "anlage.einlauf": 190.5,
    "anlage.kessel": 198.0,
    "anlage.stufen": 213.5,
    "anlage.gleichgewicht": 221.5,
    "anlage.ausbeute": 231.5,
    "fazit.kuerzen": 245.5,
    "fazit.summe": 255.0,
    "fazit.schluss": 265.5,
}

OVERRIDE_FILE = ROOT / "audio" / "claus_timing.json"


def _load():
    if not OVERRIDE_FILE.exists():
        return dict(SECTION_ENDS), dict(BEATS)
    known = json.loads(OVERRIDE_FILE.read_text(encoding="utf-8"))
    ends = {k: float(known.get(k, v)) for k, v in SECTION_ENDS.items()}
    beats = {k: float(known.get(k, v)) for k, v in BEATS.items()}
    return ends, beats


ENDS, TIMES = _load()
SECTIONS = list(ENDS)
TOTAL = ENDS[SECTIONS[-1]]


def beat(name):
    return TIMES[name]


def section_start(name):
    index = SECTIONS.index(name)
    return 0.0 if index == 0 else ENDS[SECTIONS[index - 1]]


def section_end(name):
    return ENDS[name]
