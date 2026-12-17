"""Zentrale Zeiten des Claus-Videos (Sekunden ab Videobeginn).

Die Abschnittsgrenzen und die Einsätze jedes Absatzes im Sprechtext stehen nur hier. Alle Szenen
und die Prüfung lesen sie von hier, und `sprechtexte/claus_prozess.md` nennt dieselben Zeiten.

Nach der eigenen Sprachaufnahme genügt es, die Zeiten in `audio/claus_timing.json` zu überschreiben.
Schlüssel wie "stufe1.bilanz1" ändern den Einsatz eines Absatzes, Schlüssel wie "stufe1" das Ende des
Abschnitts. Alles andere bleibt, wie es ist.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SECTION_ENDS = {
    "frage": 51.0,
    "stufe1": 97.5,
    "stufe2": 142.5,
    "redox": 197.0,
    "gleichgewicht": 242.0,
    "fazit": 274.0,
}

BEATS = {
    "frage.thema": 1.0,
    "frage.molekuel": 14.5,
    "frage.ziel": 25.5,
    "frage.idee": 38.0,
    "stufe1.bilanz1": 52.0,
    "stufe1.redox1": 69.5,
    "stufe1.verhaeltnis": 83.0,
    "stufe2.bilanz2": 98.5,
    "stufe2.katalysator": 115.0,
    "stufe2.mechanismus": 132.0,
    "redox.zahlen": 143.5,
    "redox.regel": 156.0,
    "redox.elektronen": 168.0,
    "redox.name": 183.0,
    "gleichgewicht.umkehrbar": 198.0,
    "gleichgewicht.verschieben": 210.5,
    "gleichgewicht.abtrennen": 226.0,
    "fazit.kuerzen": 243.0,
    "fazit.summe": 253.0,
    "fazit.schluss": 263.0,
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
