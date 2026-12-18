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
    "stufe1": 90.5,
    "stufe2": 134.0,
    "versuch": 174.5,
    "redox": 225.5,
    "gleichgewicht": 269.5,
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
    "stufe2.bilanz2": 91.5,
    "stufe2.katalysator": 107.5,
    "versuch.aufbau": 135.0,
    "versuch.reaktion": 153.5,
    "versuch.abzug": 168.5,
    "redox.zahlen": 175.5,
    "redox.regel": 186.0,
    "redox.elektronen": 197.5,
    "redox.name": 212.5,
    "gleichgewicht.umkehrbar": 226.5,
    "gleichgewicht.verschieben": 239.0,
    "gleichgewicht.abtrennen": 254.5,
    "fazit.kuerzen": 270.5,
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
