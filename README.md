# manim-videos

Manim-Videos auf Deutsch, im Stil von 3Blue1Brown. Das erste: **JavaCrypt, wie Dateiverschlüsselung funktioniert**, mit der aktuellen Version 3.1.1. Etwa 6 Minuten für YouTube.

## Rendern

Voraussetzungen: Manim Community 0.21, `ffmpeg`, `latex`.

```bash
cd /data/git/manim-videos
manim -qh javacrypt_guide.py JavaCryptGuide
```

Das Video liegt danach in `media/videos/javacrypt_guide/1080p60/JavaCryptGuide.mp4`.

Vorschau in niedriger Qualität, öffnet den Player:

```bash
manim -pql javacrypt_guide.py JavaCryptGuide
```

Zusätzlich eine Datei je Abschnitt (frage, symmetrisch, briefkasten, rsa, hybrid, siegel, datei, bedienung, aufbau, versprechen, ende), praktisch zum Nachbessern und zum Schneiden mit der Sprachaufnahme:

```bash
manim -qh --save_sections javacrypt_guide.py JavaCryptGuide
```

## Aufbau des Videos

| Nr. | Abschnitt | Inhalt |
|---|---|---|
| 1 | frage | Wie schickt man ein Geheimnis über fremde Rechner? |
| 2 | symmetrisch | Caesar-Rad, Buchstabenhäufigkeit, eine echte AES-Runde, Lawineneffekt (53 von 128 Bit) |
| 3 | briefkasten | Öffentlicher und privater Schlüssel |
| 4 | rsa | RSA auf einer Uhr mit 55 Stunden, dann die 3072-Bit-Uhr von JavaCrypt |
| 5 | hybrid | Warum AES und RSA zusammen, OAEP |
| 6 | siegel | Stücke, GCM-Siegel, Nonce, abgeschnittene und vertauschte Dateien |
| 7 | datei | Eine echte Testdatei Byte für Byte, die vier Testdateien |
| 8 | bedienung | Download, vier Befehle, ein echter Lauf, Fehlerfälle, Exit-Codes |
| 9 | aufbau | Klassendiagramm und Sequenzdiagramm, nur die drei wichtigen Bausteine |
| 10 | versprechen | Testdateien für jede Formatversion |
| 11 | ende | Grenzen und die drei Bausteine |

## Sprechtext und Zeitsteuerung

`text/s01.txt` bis `text/s11.txt` enthalten den Sprechtext, eine Zeile je Absatz. Jede Animation hängt an einem Absatz (`narration.beat(n)`). Ohne Aufnahme wird die Länge aus der Wortzahl geschätzt (2,1 Wörter je Sekunde).

Hast du den Text eingesprochen, lege die echten Längen in Sekunden in `audio/durations.json` ab, dann richten sich alle Szenen danach:

```json
{"1": 51.1, "2": 79.7, "3": 36.3, "4": 113.4, "5": 59.0, "6": 103.8, "7": 55.1, "8": 40.9, "9": 60.0, "10": 35.0, "11": 40.0}
```

## Prüfen ohne Rendern

```bash
~/.local/share/pipx/venvs/manim/bin/python tools/check_layout.py
```

Das Skript baut alle Szenen, ohne ein Bild zu erzeugen. Es meldet Objekte, die über den Rand ragen, und Animationen, die dem Sprechtext hinterherlaufen. Zeilen mit `overlap` sind teils Messartefakte von Animationen, die denselben Text zweimal anfassen.

## Woher die Zahlen kommen

Alles stammt aus dem JavaCrypt-Repository (3.1.1) oder aus echten Läufen:

- Ausgaben des Programms aus einem echten Lauf, Pfade zu `/tmp/demo` gekürzt. `--version` zeigt 3.1.1, weil sich `src/main` seit 3.1.0 nicht geändert hat und das Jar des Laufs als 3.1.0 gebaut war.
- Die Bytes und Größen stammen aus `src/test/resources/compat/v1`.
- Der Lawineneffekt ist mit `openssl` gerechnet: AES-256, Schlüssel `00 01 ... 1f`, ein Eingabebit geändert, 53 von 128 Ausgabebits anders.
- Die AES-Runde rechnet `javacrypt_video/aes_round.py`, geprüft gegen die bekannten Testwerte für S-Box und MixColumns. Der Rundenschlüssel ist vereinfacht.
- Die Buchstabenhäufigkeiten sind die üblichen Näherungswerte für deutsche Texte.

Formatiert mit `black .` (Zeilenlänge 100, siehe `pyproject.toml`).


# Experimentalphysik 1, 15.12.2026

## Experimentvideos (15.12.2026)

Neun stumme Einzelvideos, je etwa 3 Minuten, nur zu den tatsächlich gezeigten Versuchen. Zu jedem
Video gibt es eine Markdown-Datei mit dem Sprechtext, den du selbst einsprichst. Es gibt keine
KI-Stimme, keine Musik und keine Originalmedien. Die Notation ist die der Vorlesung. Modellwerte
sind keine Messwerte.

| Video | Versuch |
|---|---|
| V01 | Kreisel auf der Spitze, Nutation |
| V02 | Farbscheibe, momentane Drehachse |
| V03 | Kardanisch aufgehängter Kreisel, Zusatzgewicht |
| V04 | Fahrrad-Vorderrad, Hand und Schlinge |
| V05 | Kinderkreisel, Präzession und Nutation |
| V06 | Quader mit drei Hauptachsen (Video der Vorlesung, nachgerechnet) |
| V07 | Kreisel unter Zwang und Kreiselkompass (Ausgang des Versuchs nicht gesichert) |
| V08 | Keltisches Wackelholz (Schema, Erklärung aus der Literatur) |
| V09 | Stehaufkreisel (Schema mit exakter Höhe des Schwerpunkts, Erklärung aus der Literatur) |

Der schwebende Kreisel kam im Hörsaal nicht zustande und ist nicht dabei. Erdpräzession und
Elastizität gehören zu keinem Versuch und sind deshalb nicht Teil dieser Videos.

Jedes Video hat vier Schritte: Aufbau, Durchführung, Beobachtung, Erklärung. Das Bild ist in feste
Bereiche geteilt (Titel, Bühne, Seitenleiste, Bildzeile), damit sich nichts überlappt. Die
Bildzeile ist kurz, das Gesprochene steht in der Markdown-Datei. Dort stehen die Zeitmarken je
Abschnitt, was im Bild zu sehen ist und der Sprechtext in ruhigem Tempo.

Prüfen ohne Rendern (Szenen laufen durch, Länge höchstens 3 Minuten, nichts verlässt seinen Bereich
oder überlappt, schreibt die Sprechtexte):

    ~/.local/share/pipx/venvs/manim/bin/python tools/check_versuche.py --sprechtexte sprechtexte

Alles rendern, Zeit messen und die Sprechtexte neben die Videos legen:

    cd /data/git/manim-videos && ./render_versuche_151226.sh

Ausgabe: `output/2026-12-15-versuche/` mit je einer MP4-Datei (1080p60, ohne Ton) und einer
Markdown-Datei. Das Skript prüft Auflösung, Bildrate, fehlende Tonspur und die Dauer und bricht bei
jedem Fehler ab. Manim-Caching ist aus, weil das Hashen der Simulations-Updater unter Python 3.14
mit einem TypeError abbricht.

## Claus-Video (Entwicklungsstand, nur im Branch `todo`)

Erklärvideo **Der Claus-Prozess, Schwefel aus Schwefelwasserstoff**, rund 5:00 Minuten, ein Chemievideo über die Reaktionen, 1920 x 1080, 60 FPS, ohne Ton. Ich spreche den Text später selbst ein. Bis auf ein Foto des Versuchsaufbaus aus der Vorlesung ist alles mit Manim gezeichnet.

| Datei | Inhalt |
|---|---|
| `claus_prozess.py` | Szene `ClausProzess`, setzt die sieben Abschnitte zusammen |
| `claus_video/timing.py` | **Alle Zeiten an einem Ort**: Abschnittsenden und Einsatz jedes Absatzes. Überschreibbar mit `audio/claus_timing.json` |
| `claus_video/s1_frage.py` bis `s7_fazit.py` | Die Abschnitte: Frage, Schritt 1 (Verbrennen), Schritt 2 (Komproportionierung), Versuch (Foto und Schema), Oxidationszahlen, Gleichgewicht, Zusammenfassung |
| `claus_video/assets/versuch_claus.jpg` | Foto des Versuchsaufbaus aus der Vorlesung vom 2026-12-16 (Kopie aus eskopp/Skripte, ohne Personen) |
| `claus_video/chem.py` | Reaktionsgleichungen als Zahlen, Moleküle mit echten Bindungswinkeln, S8-Ring |
| `sprechtexte/claus_prozess.md` | Sprechtext mit Zeitmarken, Regieanweisungen getrennt, Quellen und Grenzen |
| `tools/check_claus.py` | Prüfung ohne Rendern |
| `tests/test_claus.py` | Tests für Bilanzen, Oxidationszahlen, Geometrie, Zeiten, Sprechtext, Szenen |
| `render_claus.sh`, `mux_claus.sh` | Rendern mit Zeitmessung, Ton einfügen |

Prüfen ohne Rendern:

    ~/.local/share/pipx/venvs/manim/bin/python tools/check_claus.py
    ~/.local/share/pipx/venvs/manim/bin/python -m unittest tests.test_claus

Rendern (dauert eine Weile, zeigt am Ende die Gesamtzeit):

    cd /data/git/manim-videos && git checkout todo && ./render_claus.sh

Ergebnis: `output/claus/ClausProzess.mp4`. Danach den Ton einfügen (Bild wird nicht neu kodiert, optional mit Versatz in Sekunden):

    ./mux_claus.sh meine_aufnahme.wav
    ./mux_claus.sh meine_aufnahme.wav 0.5

Ergebnis: `output/claus/ClausProzess_mit_Ton.mp4`.

Das Video bleibt im Branch `todo`, bis es gerendert und angesehen wurde. Stand der Prüfung: programmiert und ohne Rendern geprüft, **nicht gerendert und nicht angesehen**.

