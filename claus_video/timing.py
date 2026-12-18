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
    "frage": 47.0,
    "stufe1": 92.5,
    "stufe2": 133.0,
    "versuch": 171.0,
    "redox": 224.5,
    "gleichgewicht": 268.0,
    "fazit": 299.0,
}

BEATS = {
    "frage.thema": 1.0,
    "frage.molekuel": 11.5,
    "frage.ziel": 22.5,
    "frage.idee": 35.0,
    "stufe1.bilanz1": 48.0,
    "stufe1.redox1": 65.0,
    "stufe1.verhaeltnis": 78.5,
    "stufe2.bilanz2": 93.5,
    "stufe2.katalysator": 109.5,
    "versuch.aufbau": 134.0,
    "versuch.reaktion": 152.5,
    "versuch.abzug": 165.5,
    "redox.zahlen": 172.0,
    "redox.regel": 184.5,
    "redox.elektronen": 196.5,
    "redox.name": 211.0,
    "gleichgewicht.umkehrbar": 225.5,
    "gleichgewicht.verschieben": 238.0,
    "gleichgewicht.abtrennen": 253.0,
    "fazit.kuerzen": 269.0,
    "fazit.summe": 279.0,
    "fazit.schluss": 289.0,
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
