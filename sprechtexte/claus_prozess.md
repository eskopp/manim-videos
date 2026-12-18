# Der Claus-Prozess – Schwefel aus Schwefelwasserstoff

Sprechtext zum Manim-Video `claus_prozess.py`, ein Chemievideo über die Reaktionen. Länge des Videos: 4:59 min.

Gesprochen wird nur, was in den Zitatblöcken (`>`) steht. Kursive Zeilen mit „Regie“ sagen, was im Bild passiert, sie werden nicht vorgelesen. Formeln sind so ausgeschrieben, wie man sie spricht: „H zwei S“ für H₂S, „S O zwei“ für SO₂, „S acht“ für S₈, „F e S“ für FeS.

Zeitmarken: Jede Marke gibt an, wann der Absatz im Video beginnen soll. Das Tempo ist mit etwa 2,15 Wörtern pro Sekunde geplant, dazu kommt eine Pause von einer Sekunde zwischen den Absätzen und Zeit am Ende jedes Abschnitts für die Animation. Sprich ruhig und atme an den Absatzgrenzen.

Passt deine Aufnahme zeitlich nicht, trage die tatsächlichen Einsätze in `audio/claus_timing.json` ein (zum Beispiel `{"stufe1.bilanz1": 53.2, "stufe1": 98.5}`). Die Namen stehen hinter jeder Zeitmarke. Ein Schlüssel ohne Punkt ändert das Ende des Abschnitts. Danach `tools/check_claus.py` laufen lassen, es meldet Animationen, die dem Text hinterherlaufen.




## Die Frage (0:00 bis 0:47)

**0:01** · `frage.thema`

_Regie: Titelkarte, dann das gewinkelte H₂S-Molekül mit Formel und Name. Hinweis: giftig, Geruch nach faulen Eiern. Die Frage erscheint oben._

> Schwefelwasserstoff ist ein giftiges Gas mit dem Geruch nach faulen Eiern. Die Chemie fragt: Wie wird aus diesem Gas elementarer Schwefel?

**0:11** · `frage.molekuel`

_Regie: Der Bindungswinkel von etwa 92 Grad wird als Bogen eingezeichnet._

> Schwefelwasserstoff, H zwei S, besteht aus einem Schwefelatom und zwei Wasserstoffatomen. Das Molekül ist gewinkelt, der Winkel beträgt etwa zweiundneunzig Grad.

**0:22** · `frage.ziel`

_Regie: Rechts erscheint der S₈-Ring als gewellte Krone. Zwischen beiden Molekülen ein Pfeil mit Fragezeichen._

> Elementarer Schwefel besteht aus Ringen mit acht Atomen, S acht. Aus H zwei S muss also der Wasserstoff verschwinden, und die Schwefelatome müssen sich zusammenschließen.

**0:35** · `frage.idee`

_Regie: Unten ein Sauerstoffmolekül, das zu Wasser wird. Hinweis: Claus-Prozess in zwei Schritten._

> Das gelingt mit Sauerstoff. Er nimmt dem Schwefel Elektronen ab und bindet den Wasserstoff als Wasser. Der Claus-Prozess erreicht das in zwei Schritten.

## Erster Schritt: Verbrennen (0:47 bis 1:30)

**0:48** · `stufe1.bilanz1`

_Regie: Gleichung. Sechs H₂S-Moleküle, zwei davon reagieren mit drei O₂. Die Atome wandern zu zwei SO₂ und zwei H₂O. Darunter die Atombilanz._

> Im ersten Schritt verbrennt ein Teil des Schwefelwasserstoffs. Die Gleichung lautet: H zwei S plus drei Halbe O zwei ergibt S O zwei plus H zwei O. Jedes Atom, das links steht, steht auch rechts.

**1:05** · `stufe1.redox1`

_Regie: Schwefel geht von minus zwei auf plus vier und gibt sechs Elektronen ab. Drei Sauerstoffatome nehmen sie auf, von null auf minus zwei._

> Dabei wird der Schwefel oxidiert, von minus zwei auf plus vier. Jedes Schwefelatom gibt sechs Elektronen ab. Der Sauerstoff nimmt sie auf: Aus null wird minus zwei.

**1:18** · `stufe1.verhaeltnis`

_Regie: Nach der Verbrennung: vier H₂S und zwei SO₂, geordnet zu zwei Gruppen aus zwei H₂S und einem SO₂._

> Es verbrennt nur ein Drittel des Schwefelwasserstoffs. Auf ein Schwefeldioxid kommen dann genau zwei Schwefelwasserstoff, und dieses Verhältnis braucht der zweite Schritt.

## Zweiter Schritt: Komproportionierung (1:30 bis 2:14)

**1:31** · `stufe2.bilanz2`

_Regie: Gleichung. Die Atome wandern: Drei Schwefelatome besetzen drei von acht Plätzen eines S₈-Rings, der Rest wird zu zwei Wassermolekülen._

> Im zweiten Schritt reagieren Schwefelwasserstoff und Schwefeldioxid miteinander: Zwei H zwei S plus S O zwei ergibt drei Achtel S acht plus zwei H zwei O. Drei Achtel eines Rings sind drei Schwefelatome.

**1:47** · `stufe2.katalysator`

_Regie: Energiediagramm mit hoher Hürde ohne und niedrigerer Hürde mit Katalysator. Hinweise: ca. 200 bis 330 Grad, Katalysator Aluminiumoxid, im Versuch Wasser, Gleichung ist eine Bilanz._

> Diese Stufe läuft deutlich kühler als die Verbrennung, bei ungefähr zweihundert bis dreihundertdreißig Grad. Damit die Reaktion dort schnell genug läuft, nutzt man einen Katalysator, in der Technik meist Aluminiumoxid, im Versuch Wasser. Er senkt die Hürde und wird nicht verbraucht. Die Gleichung selbst ist nur eine Bilanz, den Reaktionsweg zeigt sie nicht.

## Der Versuch (2:14 bis 2:54)

**2:15** · `versuch.aufbau`

_Regie: Das Foto des Versuchsaufbaus aus der Vorlesung, drei Bereiche markiert (1 links, 2 rechts, 3 Glaskugel). Daneben das Schema. Tropfen Salzsäure fallen auf Eisensulfid, darunter die Gleichung._

> So sieht der zweite Schritt im Labor aus. Links und rechts steht je ein Gasentwickler. Rechts entsteht Schwefelwasserstoff: Eisensulfid reagiert mit Salzsäure, F e S plus zwei H Cl ergibt H zwei S plus F e Cl zwei.

**2:33** · `versuch.reaktion`

_Regie: Beide Gase strömen als Punkte in die Kugel. Blaue Wassertropfen laufen an der Kugelwand herunter, Hinweis: Wasser als Katalysator. Die Kugel färbt sich gelb, gelbe Schwefelteilchen erscheinen. Darunter die Gleichung des zweiten Schritts._

> Auf der anderen Seite entsteht Schwefeldioxid. Beide Gase strömen in die Glaskugel in der Mitte. Dort ist Wasser der Katalysator: Wo es an der Glaswand herunterläuft, setzt sich gelber Schwefel ab.

**2:48** · `versuch.abzug`

_Regie: Hinweis: im Abzug, Schwefelwasserstoff ist giftig._

> Der Aufbau steht im Abzug, denn Schwefelwasserstoff ist giftig.

## Warum die Reaktion funktioniert (2:54 bis 3:45)

**2:55** · `redox.zahlen`

_Regie: Zahlenstrahl von minus zwei bis plus vier. Nacheinander H₂S bei minus zwei, SO₂ bei plus vier, S₈ bei null._

> Schauen wir auf die Oxidationszahlen. Im Schwefelwasserstoff hat Schwefel die Zahl minus zwei, im Schwefeldioxid plus vier, im elementaren Schwefel null.

**3:06** · `redox.regel`

_Regie: H₂S und SO₂ mit Elektronenpaaren. Die Paare wandern zum Atom, das stärker zieht._

> So kommt die Zahl zustande: Das Elektronenpaar einer Bindung wird dem elektronegativeren Atom zugeordnet. Sauerstoff zieht stärker als Schwefel, Schwefel stärker als Wasserstoff.

**3:17** · `redox.elektronen`

_Regie: Zwei Schwefelatome geben je zwei Elektronen ab, ein Schwefelatom nimmt vier auf. Die Zahlen werden zu null._

> Zwei Schwefelatome gehen von minus zwei auf null. Sie geben formal je zwei Elektronen ab, zusammen vier. Ein Schwefelatom geht von plus vier auf null und nimmt vier Elektronen auf.

**3:32** · `redox.name`

_Regie: Zahlenstrahl mit Pfeilen zur Mitte, dann der Begriff Komproportionierung und der Hinweis zu Oxidationszahlen._

> Abgegeben gleich aufgenommen: Das ist eine Redoxreaktion. Weil dasselbe Element beide Rollen spielt, nennt man sie Komproportionierung. Oxidationszahlen sind aber nur Buchführung, keine echten Ladungen.

## Das Gleichgewicht (3:45 bis 4:29)

**3:46** · `gleichgewicht.umkehrbar`

_Regie: Gleichung mit Gleichgewichtspfeil. Hinreaktion und Rückreaktion gleich schnell, zwei Balken für Ausgangsstoffe und Produkte._

> Die zweite Reaktion läuft nicht vollständig ab. Sie ist umkehrbar, und es stellt sich ein Gleichgewicht ein. Dann bleiben Schwefelwasserstoff und Schwefeldioxid zum Teil übrig.

**3:59** · `gleichgewicht.verschieben`

_Regie: Schwefel wird entfernt, die Balken verschieben sich zu den Produkten. Dann sinkt die Temperatur, die Produkte wachsen weiter._

> Das Gleichgewicht lässt sich verschieben. Nach Le Chatelier weicht das System einem Eingriff aus: Entfernt man Schwefel, bildet sich neuer. Auch eine niedrigere Temperatur hilft, denn die Reaktion gibt Wärme ab.

**4:14** · `gleichgewicht.abtrennen`

_Regie: Kreislauf aus Reaktion, Abkühlen mit Kondensation und weiterer Reaktion. Ein Behälter füllt sich mit flüssigem Schwefel._

> Schwefel lässt sich leicht abtrennen, denn er kondensiert zu einer Flüssigkeit. So verlässt er das Gleichgewicht, und die Reaktion läuft weiter. Wiederholt man beides mehrmals, wird fast alles umgesetzt.

## Zusammenfassung (4:29 bis 4:59)

**4:30** · `fazit.kuerzen`

_Regie: Beide Gleichungen untereinander._

> Schwefelwasserstoff wird teilweise zu Schwefeldioxid verbrannt, und beides reagiert zu Schwefel. Das Schwefeldioxid kürzt sich heraus.

**4:39** · `fazit.summe`

_Regie: Die Gleichungen werden addiert, beide SO₂ werden markiert und fallen weg, die Gesamtgleichung bleibt._

> Insgesamt: drei H zwei S plus drei Halbe O zwei ergibt drei Achtel S acht plus drei H zwei O.

**4:49** · `fazit.schluss`

_Regie: Gesamtgleichung groß oben, darunter drei Merksätze: Oxidation, Komproportionierung, Gleichgewicht._

> Aus einem Giftgas wird elementarer Schwefel. Möglich machen das Oxidation, Komproportionierung und ein Gleichgewicht, das man gezielt verschiebt.

## Umfang

Gesprochene Wörter: 576. Laufzeit des Videos: 4:59 min.

## Fachliche Quellen

Gegengelesen (Volltext):

- Claus process, Wikipedia, https://en.wikipedia.org/wiki/Claus_process (Stand 2026-12-17): nur ein Drittel des H₂S wird zu SO₂ umgesetzt, Ofen über 850 °C, katalytische Stufen bei 315 bis 330 °C, 240 °C und 200 °C, Katalysator aktives Aluminiumoxid oder Titandioxid, Gleichgewicht begrenzt den Umsatz, höherer Umsatz bei tieferer Temperatur, Schwefel wird kondensiert und abgetrennt.

Aus den Unterlagen der Vorlesung vom 2026-12-16 (eskopp/Skripte, Grundlagen-der-Chemie): Foto des Versuchsaufbaus (`claus_video/assets/versuch_claus.jpg`, Kopie von `versuch_claus_gelb.jpg`, ohne Personen, ohne Metadaten), Folie zum Schwefelwasserstoff mit der Gleichung FeS + 2 HCl → H₂S + FeCl₂, Folie zum Claus-Prozess, Oxidationszahlen, alle Reaktionen der Folie als exotherm.

Nur über Zusammenfassungen von Suchergebnissen gelesen, nicht im Volltext geprüft:

- ATSDR zu Schwefelwasserstoff, https://www.atsdr.cdc.gov/toxfaqs/tfacts114.pdf und https://www.vdh.virginia.gov/environmental-health/hydrogen-sulfide/: Geruch nach faulen Eiern, giftig.
- Patentschriften zum Claus-Verfahren (zum Beispiel https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8449860): katalytische Reaktion bei etwa 200 bis 350 °C, Aluminiumoxid als Katalysator.

Aus dem Lehrbuchwissen: Elektronegativitäten nach Pauling (S 2,58, H 2,20, O 3,44), Bindungswinkel (H₂S 92°, SO₂ 119,5°, H₂O 104,5°), S₈ als gewellter Ring, Prinzip von Le Chatelier.

## Vereinfachungen und Grenzen

- **Der Versuch ist aus dem Foto und dem Transkript abgeleitet.** Die Anleitung zum Versuch liegt nicht vor. Im Foto sind zwei Gasentwickler mit Tropftrichter, eine gelb gefärbte Glaskugel in der Mitte, eine Waschflasche und ein Abzug zu sehen. Der rechte Kolben enthält einen dunklen Feststoff, das passt zu Eisensulfid und zur Folie (FeS + 2 HCl). Welche Stoffe der linke Gasentwickler für das Schwefeldioxid nutzt, ist nicht bekannt. Das Video nennt sie deshalb nicht. Dass die Kugel gelben Schwefel enthält, ist aus der Farbe geschlossen, die Aufnahme sagt es nicht ausdrücklich.
- Das Schema rechts im Bild ist stark vereinfacht und gibt nicht jedes Teil des Aufbaus wieder, die Waschflasche fehlt.
- Die Bilanz mit S₈ ist eine Vereinfachung. Im Schwefeldampf liegen S₂, S₆ und S₈ nebeneinander vor, im Ofen vor allem S₂.
- Die Gleichungen sind Bilanzen. Der Reaktionsmechanismus am Katalysator wird nicht gezeigt.
- **Katalysator im Versuch:** Dass im Versuch Wasser der Katalysator ist, steht so im stark gestörten Transkript der Vorlesung (0:42, 0:49 bis 0:51: "der Katalysator ist ein Wasser", Wasser wird "reingespült", etwas bildet sich dort, "wo das Wasser runtergelaufen ist"). Die Deutung ist nicht gesichert. In der Technik ist aktives Aluminiumoxid üblich (Wikipedia, Volltext gelesen).
- Die Balken im Gleichgewichtsteil sind schematisch und nicht maßstäblich, es stehen keine Zahlenwerte darauf.
- Das Video behandelt die Chemie. Die technische Anlage kommt nicht vor, nur der Hinweis, dass man Reaktion und Abtrennung mehrmals wiederholt.
