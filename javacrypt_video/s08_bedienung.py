from manim import *

from javacrypt_video.data import COMMANDS, HEADER_BYTES, JARS, TAG_BYTES
from javacrypt_video.narration import Narration
from javacrypt_video.terminal import Terminal
from javacrypt_video.theme import (
    ACCENT,
    GOLD,
    GREEN,
    MUTED,
    RED,
    TEXT,
    at,
    chip,
    clear,
    mono,
    sans,
    show_rows,
    table,
)

JC = "jc"
DESCRIPTIONS = [
    "Schlüsselpaar erzeugen",
    "Datei verschlüsseln",
    "Datei entschlüsseln",
    "Datei kopieren, ohne Verschlüsselung",
]


def commands(scene):
    need = sans(f"Java ab 17 und {JARS[1]} von der Release-Seite", 26, GOLD).move_to(at(0, 3.0))
    rows = [(c, a, d) for (c, a, _), d in zip(COMMANDS, DESCRIPTIONS)]
    styles = [(mono, ACCENT, 21), (mono, TEXT, 19), (sans, MUTED, 20)]
    body = table(rows, [-6.6, -4.6, 0.3], styles, top=1.6, pitch=0.85)
    options = VGroup(
        chip("-f überschreiben", GOLD, 22),
        chip("-h Hilfe", ACCENT, 22),
        chip("--version", ACCENT, 22),
    )
    options.arrange(RIGHT, buff=0.4).move_to(at(0, -2.0))
    scene.play(FadeIn(need))
    show_rows(scene, body, run_time=0.2, lag=0.2)
    scene.play(FadeIn(options))


def run(scene, term, command, output=(), note=None, pause=0.4):
    line = term.cmd(command)
    scene.play(AddTextLetterByLetter(line, time_per_char=0.02))
    shown = []
    for text, colors in output:
        out = term.out(text, colors)
        scene.play(FadeIn(out, shift=RIGHT * 0.1), run_time=0.25)
        shown.append(out)
    if note:
        scene.play(FadeIn(term.note(shown[-1], note)), run_time=0.25)
    scene.wait(pause)


def caption(text, color=MUTED, size=26):
    return sans(text, size, color).move_to(at(0, -3.5))


def real_run(scene, term):
    run(scene, term, "alias jc='java -jar target/JavaCrypt.jar'")
    run(
        scene,
        term,
        f"{JC} -genkeys priv.key pub.key",
        [
            ("Generated a 3072-bit RSA key pair.", {"Generated": GREEN}),
            ("  Private key: /tmp/demo/priv.key  (keep this secret)", {"(keep this secret)": GOLD}),
            ("  Public key:  /tmp/demo/pub.key", {}),
        ],
    )
    run(scene, term, 'echo "Hello World" > test.txt')
    run(
        scene,
        term,
        f"{JC} -encrypt pub.key test.txt test.enc",
        [("Encrypted test.txt -> test.enc (12 bytes in, 432 bytes out)", {"Encrypted": GREEN})],
    )
    run(
        scene,
        term,
        f"{JC} -decrypt priv.key test.enc test.dec",
        [("Decrypted test.enc -> test.dec (432 bytes in, 12 bytes out)", {"Decrypted": GREEN})],
    )
    run(scene, term, "cat test.dec", [("Hello World", {})])


def failures(scene, term):
    err = {"Error:": RED}
    run(
        scene,
        term,
        f"{JC} -encrypt pub.key test.txt test.enc",
        [("Error: test.enc already exists, use -f to overwrite it", err)],
        note="exit code 2",
    )
    run(scene, term, f"{JC} -genkeys other.key other.pub > /dev/null")
    run(
        scene,
        term,
        f"{JC} -decrypt other.key test.enc x.dec",
        [("Error: The key does not match this file, or the file is damaged", err)],
        note="exit code 2",
    )
    run(scene, term, "ls x.dec", [("ls: cannot access 'x.dec': No such file or directory", {})])


def play(scene):
    narration = Narration(scene, 8)
    narration.beat(0)
    commands(scene)
    narration.beat(1)
    clear(scene)
    term = Terminal(title="echter Lauf", height=5.4, center=DOWN * 0.3)
    scene.play(FadeIn(term.chrome))
    real_run(scene, term)
    total = HEADER_BYTES + 12 + TAG_BYTES
    formula = caption(f"{total} Byte = {HEADER_BYTES} Kopf + 12 Daten + {TAG_BYTES} Siegel", ACCENT)
    scene.play(FadeIn(formula))
    narration.beat(2)
    scene.play(*term.clear(), FadeOut(formula))
    failures(scene, term)
    codes = caption("Exit-Code: 0 Erfolg, 1 falsche Benutzung, 2 Befehl gescheitert", GREEN, 24)
    scene.play(FadeIn(codes))
    narration.finish()
    clear(scene, 0.5)
