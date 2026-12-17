# Der Claus-Prozess – Schwefel aus Schwefelwasserstoff

Sprechtext zum Manim-Video `claus_prozess.py`. Länge des Videos: 4:38 min.

Gesprochen wird nur, was in den Zitatblöcken (`>`) steht. Kursive Zeilen mit „Regie“ sagen, was im Bild passiert, sie werden nicht vorgelesen. Formeln sind so ausgeschrieben, wie man sie spricht: „H zwei S“ für H₂S, „S O zwei“ für SO₂, „S acht“ für S₈.

Zeitmarken: Jede Marke gibt an, wann der Absatz im Video beginnen soll. Das Tempo ist mit etwa 2,15 Wörtern pro Sekunde geplant, dazu kommt eine Pause von einer Sekunde zwischen den Absätzen und Zeit am Ende jedes Abschnitts für die Animation. Sprich ruhig und atme an den Absatzgrenzen.

Passt deine Aufnahme zeitlich nicht, trage die tatsächlichen Einsätze in `audio/claus_timing.json` ein (zum Beispiel `{"stufe1.ofen": 45.2, "stufe1": 84.0}`). Die Namen stehen hinter jeder Zeitmarke. Ein Schlüssel ohne Punkt ändert das Ende des Abschnitts. Danach `tools/check_claus.py` laufen lassen, es meldet Animationen, die dem Text hinterherlaufen.

## Das Problem (0:00 bis 0:43)

**0:01** · `problem.erdgas`

_Regie: Titelkarte, dann Bohrung und Gasleitung. Im Gasstrom wandern vereinzelt grüne Punkte: Schwefelwasserstoff._

> Erdgas ist ein wertvoller Energieträger. Manches Erdgas enthält aber einen giftigen Begleiter: Schwefelwasserstoff. Was fängt man damit an?

**0:10** · `problem.molekuel`

_Regie: Das Molekül H₂S groß in der Mitte, Winkel von 92 Grad, Name und Formel._

> Schwefelwasserstoff, H zwei S, besteht aus einem Schwefelatom und zwei Wasserstoffatomen. Das Molekül ist gewinkelt.

**0:18** · `problem.giftig`

_Regie: Molekül wandert nach links. Warndreieck, Balken der Konzentration: Der Geruch ist bei hoher Konzentration nicht mehr wahrnehmbar._

> Das Gas riecht nach faulen Eiern, doch bei hoher Konzentration stumpft der Geruchssinn ab. Dann ist es besonders gefährlich. Schon kleine Mengen reizen Augen und Atemwege.

**0:31** · `problem.waesche`

_Regie: Waschkolonne: Erdgas hinein, gereinigtes Erdgas oben, Säuregas seitlich mit dem Hinweis auf den Claus-Prozess._

> Man wäscht es deshalb aus dem Erdgas heraus, meist mit einer Aminlösung. Der schwefelwasserstoffreiche Rest geht in den Claus-Prozess.

## Erste Stufe: Verbrennung im Reaktionsofen (0:43 bis 1:23)

**0:44** · `stufe1.ofen`

_Regie: Reaktionsofen mit Flamme. Schwefelwasserstoff von links, Luft von unten, Gasgemisch nach rechts._

> Im Reaktionsofen verbrennt man genau ein Drittel des Schwefelwasserstoffs mit Luft. Dabei entstehen Schwefeldioxid und Wasser.

**0:52** · `stufe1.bilanz1`

_Regie: Gleichung, sechs H₂S-Moleküle, zwei davon reagieren mit drei O₂. Die Atome wandern, darunter die Bilanz je Atomsorte._

> Die Gleichung lautet: H zwei S plus drei Halbe O zwei ergibt S O zwei plus H zwei O. Jedes Atom, das links steht, steht auch rechts.

**1:06** · `stufe1.verhaeltnis`

_Regie: Übrig bleiben vier H₂S und zwei SO₂. Sie ordnen sich zu zwei Gruppen aus zwei H₂S und einem SO₂._

> Zwei Drittel des Schwefelwasserstoffs bleiben übrig. Das ist Absicht: Auf ein Molekül Schwefeldioxid kommen zwei Moleküle Schwefelwasserstoff. Dieses Verhältnis braucht die nächste Stufe, und die Luftmenge stellt es ein.

## Zweite Stufe: der katalytische Reaktor (1:23 bis 2:15)

**1:23** · `stufe2.reaktor`

_Regie: Reaktor mit Katalysatorbett aus Aluminiumoxid. Thermometer: Ofen gegen Reaktor._

> Die zweite Stufe läuft im Reaktor an einem Katalysator, meist Aluminiumoxid. Hier ist es deutlich kühler als im Ofen, ungefähr zweihundert bis dreihundertdreißig Grad.

**1:35** · `stufe2.bilanz2`

_Regie: Gleichung. Drei Schwefelatome besetzen drei von acht Plätzen eines S₈-Rings, die übrigen Atome bilden zwei Wassermoleküle._

> Zwei H zwei S plus S O zwei ergibt drei Achtel S acht plus zwei H zwei O. Es entsteht elementarer Schwefel, als Ring aus acht Atomen. Drei Achtel eines Rings sind drei Atome.

**1:52** · `stufe2.katalysator`

_Regie: Energiediagramm: Hürde ohne und mit Katalysator, gleicher Start und gleiches Ziel._

> Der Katalysator beschleunigt die Reaktion, ohne verbraucht zu werden. Er senkt die Hürde, die die Moleküle überwinden müssen. Die Bilanz ändert er nicht.

**2:04** · `stufe2.mechanismus`

_Regie: Kasten mit Fragezeichen zwischen Ausgangsstoffen und Produkten, Hinweis: Bilanz, kein Mechanismus._

> Die Gleichung ist nur eine Bilanz. Wie die Moleküle an der Oberfläche genau reagieren, zeigt sie nicht.

## Warum die Reaktion funktioniert (2:15 bis 3:10)

**2:15** · `redox.zahlen`

_Regie: Zahlenstrahl von minus zwei bis plus vier. Nacheinander H₂S bei minus zwei, SO₂ bei plus vier, S₈ bei null._

> Warum läuft das ab? Schauen wir auf die Oxidationszahlen. Im Schwefelwasserstoff hat Schwefel die Zahl minus zwei, im Schwefeldioxid plus vier, im elementaren Schwefel null.

**2:28** · `redox.regel`

_Regie: H₂S und SO₂ mit Elektronenpaaren. Die Paare wandern zum Atom, das stärker zieht._

> So kommt die Zahl zustande: Das Elektronenpaar einer Bindung wird dem elektronegativeren Atom zugeordnet. Sauerstoff zieht stärker als Schwefel, Schwefel stärker als Wasserstoff.

**2:40** · `redox.elektronen`

_Regie: Zwei Schwefelatome geben je zwei Elektronen ab, ein Schwefelatom nimmt vier auf. Zahlen werden zu null._

> Zwei Schwefelatome gehen von minus zwei auf null. Sie geben formal je zwei Elektronen ab, zusammen vier. Ein Schwefelatom geht von plus vier auf null und nimmt vier Elektronen auf.

**2:55** · `redox.name`

_Regie: Zahlenstrahl mit Pfeilen zur Mitte, dann der Begriff Komproportionierung und der Hinweis zu Oxidationszahlen._

> Abgegeben gleich aufgenommen: Das ist eine Redoxreaktion. Weil dasselbe Element beide Rollen spielt, nennt man sie Komproportionierung. Oxidationszahlen sind aber nur Buchführung, keine echten Ladungen.

## Die industrielle Anlage (3:10 bis 4:05)

**3:10** · `anlage.einlauf`

_Regie: Fließschema: Zufuhr, Luft und Reaktionsofen. Der Rest der Anlage ist noch blass._

> So sieht eine Claus-Anlage vereinfacht aus. Das Gas mit dem Schwefelwasserstoff strömt in den Reaktionsofen.

**3:18** · `anlage.kessel`

_Regie: Abhitzekessel mit Dampf, Kondensator 1 mit flüssigem Schwefel. Hinweis: Schwefel entsteht schon im Ofen._

> Die heißen Gase geben ihre Wärme im Abhitzekessel ab und erzeugen Dampf. Dabei kondensiert Schwefel und läuft flüssig ab. Ein großer Teil des Schwefels entsteht schon im Ofen, ungefähr zwei Drittel.

**3:33** · `anlage.stufen`

_Regie: Aufheizen und Reaktor 1 und 2 mit Kondensatoren 2 und 3, dann Restgasbehandlung._

> Dann folgen meist zwei bis drei katalytische Stufen. Jede besteht aus Aufheizen, Reaktor und Kondensator.

**3:41** · `anlage.gleichgewicht`

_Regie: Gleichung mit Gleichgewichtspfeil, ein Schwefelpunkt kondensiert aus._

> Mehrere Stufen sind nötig, weil sich ein Gleichgewicht einstellt. Entfernt man den Schwefel durch Kondensation, kann die Reaktion weiterlaufen.

**3:51** · `anlage.ausbeute`

_Regie: Drei Balken: nach dem Ofen, nach den Reaktoren, mit Restgasbehandlung._

> So werden neunzig bis achtundneunzig Prozent des Schwefelwasserstoffs zu Schwefel. Eine Nachbehandlung des Restgases hebt den Wert auf weit über neunundneunzig Prozent.

## Zusammenfassung (4:05 bis 4:38)

**4:05** · `fazit.kuerzen`

_Regie: Beide Gleichungen untereinander._

> Fassen wir zusammen. Schwefelwasserstoff wird teilweise zu Schwefeldioxid verbrannt, und beides reagiert zu Schwefel. Das Schwefeldioxid kürzt sich heraus.

**4:15** · `fazit.summe`

_Regie: Die Gleichungen werden addiert, beide SO₂ werden markiert und fallen weg, die Gesamtgleichung bleibt._

> Insgesamt: drei H zwei S plus drei Halbe O zwei ergibt drei Achtel S acht plus drei H zwei O.

**4:25** · `fazit.schluss`

_Regie: Gesamtgleichung groß oben, darunter die drei Merksätze._

> Aus einem Giftgas wird ein Rohstoff: Gasreinigung und Schwefelgewinnung in einem Prozess. Den Schwefel braucht die Industrie zum Beispiel für Schwefelsäure.

## Umfang

Gesprochene Wörter: 513. Laufzeit des Videos: 4:38 min.

## Fachliche Quellen

Gegengelesen (Volltext):

- Claus process, Wikipedia, https://en.wikipedia.org/wiki/Claus_process (Stand 2026-12-17): Ofen über 850 °C (Fußnote 950 bis 1200 °C), nur ein Drittel des H₂S wird zu SO₂ umgesetzt, 60 bis 70 % des Schwefels liegen schon nach der thermischen Stufe vor, Schwefel entsteht dort als S₂, Nebenprodukte COS und CS₂, katalytische Stufen bei 315 bis 330 °C, 240 °C und 200 °C, Kondensatoren mit Austritt bei 130 bis 150 °C, Katalysator aktives Aluminiumoxid oder Titandioxid, höchstens drei katalytische Stufen, Gleichgewicht begrenzt den Umsatz, Aminwäscher als Quelle des Einsatzgases.

Nur über Zusammenfassungen von Suchergebnissen gelesen, nicht im Volltext geprüft:

- Patentschriften zum Claus-Verfahren (zum Beispiel https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8449860): Ofen mit etwa einem Drittel verbranntem H₂S, katalytische Reaktion bei etwa 200 bis 350 °C, 90 bis 98 % Ausbeute bei zwei bis drei Reaktoren, über 99,8 % mit Hydrierung und Hydrolyse des Restgases.
- ATSDR zu Schwefelwasserstoff, https://www.atsdr.cdc.gov/toxfaqs/tfacts114.pdf und https://www.vdh.virginia.gov/environmental-health/hydrogen-sulfide/: Geruch nach faulen Eiern, Ermüdung des Geruchssinns bei hohen Konzentrationen, Reizung von Augen und Atemwegen.
- Amine gas treating, Wikipedia, https://en.wikipedia.org/wiki/Amine_treater: Das H₂S-reiche Gas aus der Aminwäsche geht in den Claus-Prozess.

Aus dem Lehrbuchwissen und den Unterlagen der Vorlesung: Oxidationszahlen (H +1, O −2), Elektronegativitäten nach Pauling (S 2,58, H 2,20, O 3,44), Bindungswinkel (H₂S 92°, SO₂ 119,5°, H₂O 104,5°), S₈ als gewellter Ring.

## Vereinfachungen und Grenzen

- Das Fließschema ist vereinfacht. Echte Anlagen haben weitere Geräte, zum Beispiel Aufheizer mit Dampf oder Brenngas, Brenner und Regelungen.
- Die Bilanz mit S₈ ist eine Vereinfachung. Im Schwefeldampf liegen S₂, S₆ und S₈ nebeneinander vor, im Ofen vor allem S₂.
- Die Gleichungen sind Bilanzen. Der Reaktionsmechanismus am Katalysator wird nicht gezeigt.
- Die Balken der Ausbeute sind Richtwerte aus der Literatur und nicht maßstabsgetreu.
- Ein Drittel verbrannt bezeichnet die Menge an H₂S, die zu SO₂ umgesetzt wird. Im Ofen entsteht daneben schon Schwefel.
