# Open Floorball Vocabulary – Schüsse – v0.4.0

Bequemer zum Stöbern: die [interaktive Begriffsübersicht](https://jarse32.github.io/Open-Floorball-Vocabulary/?lang=de&module=shots).

Andere Sprachen: [English](shots.md) · [Svenska](shots.sv.md) · [Suomi](shots.fi.md) · [Čeština](shots.cs.md)

Module: [Tore](begriffe.md) · **Schüsse**

Modul für alle Torschüsse, nicht nur Tore. Neu ist nur das Schussergebnis; Spielstärke, Spielaufbau, Abschluss und Technik werden aus dem Tor-Modul per ID wiederverwendet. Deren Definitionen sind aus Sicht eines Tores formuliert und gelten sinngemäß für jeden Schuss.

## Inhalt

- **Ergebnis des Schusses:** [Schussergebnis](#shot_result)
- **Spielsituation:** [Spielstärke](#strength)
- **Wie der Angriff begann:** [Entstehung](#origin) · [Standardsituation](#setpiece)
- **Der Abschluss:** [Abschlusssituation](#finish) · [Letzte Vorlage](#pass) · [Schusstechnik](#shot) · [Abschlusszone](#zone) · [Zusatzmerkmale](#tag)
- [Tagging-Profile](#profiles) · [Rohfelder](#raw-fields) · [Kennzahlen](#metrics)


## Ergebnis des Schusses

<a id="shot_result"></a>
### Schussergebnis

Was aus dem Schuss wurde. Als Schuss zählt jeder Versuch, aufs Tor zu schießen, auch wenn er geblockt wird. Pfosten und Latte zählen nicht als Schuss aufs Tor, wie im Eishockey und im Saisonmanager. Liefert der Saisonmanager Schussdaten für das Spiel (bisher nur Beta), lässt es sich übernehmen.

_**Pflicht**_

| Begriff | English | Definition | ID |
|---|---|---|---|
| **Aufs Tor** | On target | Der Schuss geht ins Tor oder wird vom Torhüter gehalten. | `fb:shot_result.on_target` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Tor | Goal | Der Schuss führt direkt zum Tor. Wie es dazu kam, beschreibt das Tor-Modul. | `fb:shot_result.on_target.goal` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Gehalten | Saved | Der Torhüter hält den Schuss, der sonst ins Tor gegangen wäre. | `fb:shot_result.on_target.saved` |
| **Nicht aufs Tor** | Off target | Der Schuss verfehlt das Tor, ohne geblockt zu werden. | `fb:shot_result.off_target` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Vorbei | Wide | Der Schuss geht neben oder über das Tor. | `fb:shot_result.off_target.wide` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Pfosten oder Latte | Post or crossbar | Der Schuss trifft Pfosten oder Latte und geht nicht ins Tor. Springt der Ball danach ins Tor, ist es ein Tor. | `fb:shot_result.off_target.post` |
| **Geblockt** | Blocked | Ein Feldspieler der verteidigenden Mannschaft hält den Schuss auf, bevor er das Tor erreicht. | `fb:shot_result.blocked` |


## Spielsituation

<a id="strength"></a>
### Spielstärke

Anzahl der Feldspieler auf dem Feld aus Sicht des torschießenden Teams, unabhängig davon, ob sie durch Strafen oder einen herausgenommenen Torhüter entsteht. Ob ein Tor leer war, erfassen die Zusatzmerkmale „Ins leere Tor“ und „Eigenes Tor leer“. Weitgehend aus den Strafzeiten im Saisonmanager ableitbar.

_aus Ligadaten ableitbar_

Übernommen aus dem Modul [Tore](begriffe.md#strength). Der Saisonmanager liefert die Spielstärke bisher nur für Schüsse, die zu einem Tor führten.


## Wie der Angriff begann

<a id="origin"></a>
### Entstehung

Wie der Angriff entstanden ist, der zum Tor führte.

Übernommen aus dem Modul [Tore](begriffe.md#origin).

<a id="setpiece"></a>
### Standardsituation

Ob und welche Standardsituation dem Tor unmittelbar vorausging. Nur sinnvoll, wenn origin = fb:origin.set_piece; sonst fb:setpiece.none.

_Nur gefragt, wenn Entstehung = Nach Standard._

Übernommen aus dem Modul [Tore](begriffe.md#setpiece). Freischlag und Penalty liefert der Saisonmanager als eigene Kennzeichen pro Schuss.


## Der Abschluss

<a id="finish"></a>
### Abschlusssituation

In welcher Situation der Abschluss erfolgt: aus der Ballführung, direkt aus dem Pass, nach Abpraller usw.

Übernommen aus dem Modul [Tore](begriffe.md#finish).

<a id="pass"></a>
### Letzte Vorlage

Art des letzten Passes vor dem Abschluss.

Übernommen aus dem Modul [Tore](begriffe.md#pass).

<a id="shot"></a>
### Schusstechnik

Bewegung, mit der der Ball aufs Tor gebracht wird. Unabhängig von der Abschlusssituation (Merkmal Abschlusssituation): Eine Direktabnahme kann z. B. als Schlagschuss oder als Handgelenkschuss ausgeführt werden.

Übernommen aus dem Modul [Tore](begriffe.md#shot).

<a id="zone"></a>
### Abschlusszone

Zone des Abschlusses. Wird aus den Rohkoordinaten shot_location berechnet, sofern vorhanden.

Übernommen aus dem Modul [Tore](begriffe.md#zone).

<a id="tag"></a>
### Zusatzmerkmale

Frei kombinierbare Merkmale (Mehrfachauswahl). Leere Liste bedeutet: geprüft, nichts zutreffend. Fehlendes Feld bedeutet: nicht erfasst.

_Mehrfachauswahl_

Übernommen aus dem Modul [Tore](begriffe.md#tag). „Ins leere Tor“ und „Eigenes Tor leer“ liefert der Saisonmanager pro Schuss.


<a id="profiles"></a>
## Tagging-Profile

Welche Merkmale ein Tool abfragt und wie tief.

- **Basis:** Nur das Schussergebnis, dazu was sich automatisch ableiten lässt. Eine Frage pro Schuss – bei 40 bis 50 Schüssen pro Spiel bleibt das machbar.
- **Erweitert:** Ergebnis, Spielstärke, Spielaufbau und Abschlusssituation sowie die Abschlussposition – für Training und Spielanalyse.
- **Detail:** Zusätzlich Schusstechnik, Pass vor dem Abschluss, Abschlusszone und Zusatzmerkmale – für Forschung und Scouting.

| Merkmal | Basis | Erweitert | Detail |
|---|---|---|---|
| Schussergebnis | alle Ebenen | alle Ebenen | alle Ebenen |
| Spielstärke | oberste Ebene | alle Ebenen | alle Ebenen |
| Entstehung | – | oberste Ebene | alle Ebenen |
| Standardsituation | – | oberste Ebene | alle Ebenen |
| Abschlusssituation | – | alle Ebenen | alle Ebenen |
| Letzte Vorlage | – | – | alle Ebenen |
| Schusstechnik | – | – | alle Ebenen |
| Abschlusszone | – | – | alle Ebenen |
| Zusatzmerkmale | – | – | alle Ebenen |

<a id="raw-fields"></a>
## Rohfelder

Messbare Werte, aus denen Kategorien berechnet werden.

- **`shot_location`** – Abschlussposition: Koordinaten des Abschlusses in Metern: x = 0 an der eigenen Grundlinie bis 40 an der gegnerischen, y = 0 bis 20 von links nach rechts in Angriffsrichtung. Grundlage für das Merkmal Abschlusszone.

<a id="metrics"></a>
## Kennzahlen

Standardwerte, die sich aus den Begriffen berechnen. `count(x)` zählt alle Markierungen von Begriff x samt Unterbegriffen.

- **Schüsse** (`shots`): Alle Schussversuche einschließlich geblockter.  
  `count(fb:shot_result)`
- **Schüsse aufs Tor** (`shots_on_target`): Tore und gehaltene Schüsse.  
  `count(fb:shot_result.on_target)`
- **Ungeblockte Schüsse** (`unblocked_shots`): Schüsse ohne die geblockten. Aussagekräftiger für die Abschlussqualität, weil ein Block meist Verdienst der Verteidigung ist.  
  `count(fb:shot_result.on_target) + count(fb:shot_result.off_target)`
- **Schusseffizienz** (`shooting_pct`): Anteil der Schüsse, die zum Tor führen.  
  `count(fb:shot_result.on_target.goal) / count(fb:shot_result)`
- **Quote aufs Tor** (`on_target_pct`): Anteil der Schüsse, die aufs Tor gehen.  
  `count(fb:shot_result.on_target) / count(fb:shot_result)`
- **Fangquote** (`save_pct`): Anteil der Schüsse aufs Tor, die der Torhüter hält. Aus Sicht der verteidigenden Mannschaft.  
  `count(fb:shot_result.on_target.saved) / count(fb:shot_result.on_target)`

---
_Erzeugt aus `vocabulary/floorball-shots.json` – bitte nicht von Hand bearbeiten._
