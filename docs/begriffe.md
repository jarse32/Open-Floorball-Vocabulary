# Offenes Floorball-Vokabular – Version 0.1.0

> Diese Seite wird automatisch aus `vocabulary/floorball-goals.json` erzeugt. Bitte nicht von Hand bearbeiten.

Andere Sprachen: [English](terms.md) · [Svenska](terms.sv.md) · [Suomi](terms.fi.md) · [Čeština](terms.cs.md)

Kontrolliertes Vokabular zur Beschreibung von Toren im Floorball, gegliedert in Facetten.

## Facetten

| Facette | Auswahl | Pflicht | Ableitbar |
|---|---|---|---|
| [Spielstärke](#strength) | Einfach | – | ja |
| [Entstehung](#origin) | Einfach | ja | – |
| [Standardsituation](#setpiece) | Einfach | – | – |
| [Ballgewinn-Zone](#turnover) | Einfach | – | – |
| [Schusstechnik](#shot) | Einfach | ja | – |
| [Abschlusssituation](#finish) | Einfach | – | – |
| [Letzte Vorlage](#pass) | Einfach | ja | – |
| [Abschlusszone](#zone) | Einfach | – | ja |
| [Zusatzmerkmale](#tag) | Mehrfach | – | – |
| [Spielkontext](#context) | Einfach | – | ja |
| [Fehlerursache (Gegentor)](#cause) | Einfach | – | – |
| [Art des Ballgewinns](#turnover_action) | Einfach | – | – |
| [Defensivdruck](#pressure) | Einfach | – | – |

## Tagging-Profile

Welche Facetten ein Tagging-Tool abfragt und wie tief. Alle Profile nutzen dasselbe Vokabular, ihre Daten lassen sich also auf der gemeinsamen Ebene zusammen auswerten.

- **Basis**: Schnelles Taggen für Vereine: nur die Pflichtfacetten auf oberster Ebene, dazu was sich automatisch ableiten lässt. Wenige Sekunden pro Tor. Rohfelder: –
- **Trainer**: Für die Trainingsarbeit: alle Ebenen der Pflichtfacetten, dazu Standardsituation, Ballgewinn-Zone, Abschlusssituation, Abschlusszone, Zusatzmerkmale und Fehlerursache bei Gegentoren. Rohfelder: `pass_count`
- **Analyse**: Vollständige Analyse, z. B. für Forschung oder Scouting: alle Facetten auf allen Ebenen und alle Rohfelder. Rohfelder: `pass_count`, `shot_location`, `time_to_goal_s`, `players_involved`

| Facette | Basis | Trainer | Analyse |
|---|---|---|---|
| Spielstärke | oberste Ebene | alle Ebenen | alle Ebenen |
| Entstehung | oberste Ebene | alle Ebenen | alle Ebenen |
| Standardsituation | – | oberste Ebene | alle Ebenen |
| Ballgewinn-Zone | – | alle Ebenen | alle Ebenen |
| Schusstechnik | oberste Ebene | alle Ebenen | alle Ebenen |
| Abschlusssituation | – | alle Ebenen | alle Ebenen |
| Letzte Vorlage | oberste Ebene | alle Ebenen | alle Ebenen |
| Abschlusszone | – | alle Ebenen | alle Ebenen |
| Zusatzmerkmale | – | alle Ebenen | alle Ebenen |
| Spielkontext | alle Ebenen | alle Ebenen | alle Ebenen |
| Fehlerursache (Gegentor) | – | alle Ebenen | alle Ebenen |
| Art des Ballgewinns | – | – | alle Ebenen |
| Defensivdruck | – | – | alle Ebenen |

## Rohfelder

Messbare Werte, aus denen Kategorien berechnet werden. Schwellen können sich ändern, die Rohdaten bleiben gültig.

- **`pass_count`** (integer) – Pässe in der gegnerischen Hälfte: Anzahl der Pässe des angreifenden Teams in der gegnerischen Hälfte vor dem Tor. Grundlage für fb:origin.organised.direct und fb:origin.organised.set_offense.
- **`shot_location`** (point) – Abschlussposition: Koordinaten des Abschlusses in Metern: x = 0 an der eigenen Grundlinie bis 40 an der gegnerischen, y = 0 bis 20 von links nach rechts in Angriffsrichtung. Grundlage für die Facette zone.
- **`time_to_goal_s`** (number) – Zeit vom Ballgewinn bis zum Tor: Sekunden zwischen Ballgewinn und Tor. KIHU nutzt die Schwellen 3, 6, 10 und 30 Sekunden.
- **`players_involved`** (integer) – Beteiligte Spieler: Anzahl unterschiedlicher Spieler des torschießenden Teams mit Ballkontakt vom Ballgewinn bis zum Tor, inklusive Torschütze.

<a id="strength"></a>
## Spielstärke (Strength state)

Anzahl der Feldspieler auf dem Feld aus Sicht des torschießenden Teams, unabhängig davon, ob sie durch Strafen oder einen herausgenommenen Torhüter entsteht. Ob ein Tor leer war, erfassen die Zusatzmerkmale „Ins leere Tor“ und „Eigenes Tor leer“. Weitgehend aus den Strafzeiten im Saisonmanager ableitbar.

- **Gleichzahl** · _Even strength_ · `fb:strength.even`  
  Beide Teams mit gleicher Anzahl Feldspieler und Torhüter im Tor.  
  - **5 gegen 5** · _5 on 5_ · `fb:strength.even.5v5`  
    Reguläre Gleichzahl.  
    ↔ KIHU2016: “5v5 (special situations overview)” (exactMatch)  
  - **4 gegen 4** · _4 on 4_ · `fb:strength.even.4v4`  
    Gleichzahl bei je einer Zeitstrafe auf beiden Seiten.  
  - **3 gegen 3** · _3 on 3_ · `fb:strength.even.3v3`  
    Gleichzahl bei doppelten Zeitstrafen auf beiden Seiten.  
- **Überzahl** · _Power play_ · `fb:strength.pp`  
  Das torschießende Team hat mehr Feldspieler auf dem Feld als der Gegner, durch eine gegnerische Strafe oder einen herausgenommenen eigenen Torhüter.  
  ↔ KIHU2016: “Power play” (narrowMatch)  
  - **5 gegen 4** · _5 on 4_ · `fb:strength.pp.5v4`  
    Einfache Überzahl.  
  - **5 gegen 3** · _5 on 3_ · `fb:strength.pp.5v3`  
    Doppelte Überzahl.  
  - **4 gegen 3** · _4 on 3_ · `fb:strength.pp.4v3`  
    Überzahl bei beidseitigen Strafen.  
  - **6 gegen 5** · _6 on 5_ · `fb:strength.pp.6v5`  
    Sonderfall der Überzahl: Das torschießende Team hat den eigenen Torhüter für einen sechsten Feldspieler herausgenommen, das eigene Tor ist leer.  
    _Auch: Sechster Feldspieler_  
    ↔ KIHU2016: “Without goalkeeper” (broadMatch)  
  - **6 gegen 4** · _6 on 4_ · `fb:strength.pp.6v4`  
    Sonderfall der Überzahl: gegnerische Strafe und zusätzlich der eigene Torhüter für einen sechsten Feldspieler herausgenommen.  
    _Auch: Überzahl mit sechstem Feldspieler_  
    ↔ KIHU2016: “Without goalkeeper” (broadMatch)  
- **Unterzahl** · _Shorthanded_ · `fb:strength.sh`  
  Das torschießende Team hat weniger Feldspieler auf dem Feld als der Gegner, durch eine eigene Strafe oder weil der Gegner seinen Torhüter herausgenommen hat.  
  ↔ KIHU2016: “Short-handed” (narrowMatch)  
  - **4 gegen 5** · _4 on 5_ · `fb:strength.sh.4v5`  
    Einfache Unterzahl.  
  - **3 gegen 5** · _3 on 5_ · `fb:strength.sh.3v5`  
    Doppelte Unterzahl.  
  - **3 gegen 4** · _3 on 4_ · `fb:strength.sh.3v4`  
    Unterzahl bei beidseitigen Strafen.  
  - **5 gegen 6 (leeres Tor)** · _5 on 6 (empty net)_ · `fb:strength.sh.5v6`  
    Sonderfall der Unterzahl: Der Gegner hat seinen Torhüter für einen sechsten Feldspieler herausgenommen, das Tor fällt ins leere Tor.  
    _Auch: Leeres Tor_  
    ↔ KIHU2016: “Without goalkeeper” (broadMatch)  

<a id="origin"></a>
## Entstehung (Origin)

Wie der Angriff entstanden ist, der zum Tor führte.

- **Organisierter Angriff** · _Organised attack_ · `fb:origin.organised`  
  Strukturierter Angriff gegen eine formierte Abwehr. Oberbegriff für Direkt- und Positionsangriff.  
  ↔ KIHU2016: “Organised attack” (exactMatch)  
  - **Direktangriff** · _Direct attack_ · `fb:origin.organised.direct`  
    Angriff gegen formierte Abwehr mit höchstens 2 Pässen in der gegnerischen Hälfte. Aus Rohfeld pass_count ableitbar (Schwelle: <= 2).  
  - **Positionsangriff** · _Set offense_ · `fb:origin.organised.set_offense`  
    Angriff gegen formierte Abwehr mit mehr als 2 Pässen in der gegnerischen Hälfte (Eishockey: Cycle). Aus Rohfeld pass_count ableitbar (Schwelle: > 2).  
- **Schneller Angriff** · _Fast attack_ · `fb:origin.fast_attack`  
  Schneller Angriff aus der eigenen Hälfte gegen eine bereits formierte Abwehr.  
  ↔ KIHU2016: “Fast attack” (exactMatch)  
- **Konter** · _Transition / counter attack_ · `fb:origin.transition`  
  Schneller Angriff unmittelbar nach Ballgewinn, bevor der Gegner seine Defensive formiert hat.  
  - **Umschaltangriff** · _Turnaround_ · `fb:origin.transition.turnaround`  
    Angriff direkt nach Ballgewinn, der ohne Umweg aufs Tor geht, häufig mit sofortigem Abschluss, ohne Überzahl in der Angriffssituation.  
    ↔ KIHU2016: “Turnaround” (exactMatch)  
  - **Konter mit Überzahl** · _Counter attack_ · `fb:origin.transition.counter`  
    Schneller Angriff nach Ballgewinn mit Überzahl in der Angriffssituation (1-0, 2-1, 3-2).  
    ↔ KIHU2016: “Counter attack” (exactMatch)  
- **Nach Pressing** · _Forecheck / high press_ · `fb:origin.pressing`  
  Tor nach Ballgewinn durch Pressing in der gegnerischen Hälfte.  
  ↔ KIHU2016: “Turnaround / Counter attack + turnover zone: offensive” (relatedMatch)  
- **Nach Standard** · _Set piece_ · `fb:origin.set_piece`  
  Tor unmittelbar aus einer Standardsituation; Details in Facette setpiece.  
- **Sonstige Entstehung** · _Other origin_ · `fb:origin.other`  
  Keine der Kategorien passt. Bitte Kommentar ergänzen.  

<a id="setpiece"></a>
## Standardsituation (Set piece)

Ob und welche Standardsituation dem Tor unmittelbar vorausging. Nur sinnvoll, wenn origin = fb:origin.set_piece; sonst fb:setpiece.none.

_Nur gefragt, wenn Entstehung = Nach Standard._

- **Keine Standardsituation** · _No set piece_ · `fb:setpiece.none`  
  Dem Tor ging keine Standardsituation voraus.  
- **Freischlag** · _Free hit_ · `fb:setpiece.free_hit`  
  Tor aus oder nach einem Freischlag.  
  ↔ KIHU2016: “Free hit” (exactMatch)  
  - **Freischlag direkt** · _Free hit, direct_ · `fb:setpiece.free_hit.direct`  
    Freischlag wird direkt oder mit einer Ballberührung verwertet.  
  - **Freischlag ausgespielt** · _Free hit, played_ · `fb:setpiece.free_hit.played`  
    Freischlag mit einstudierter Variante über mehrere Stationen.  
- **Einschlag** · _Hit-in_ · `fb:setpiece.hit_in`  
  Tor nach Einschlag von der Seitenbande.  
  ↔ KIHU2016: “Hit-in” (exactMatch)  
- **Bully** · _Face-off_ · `fb:setpiece.faceoff`  
  Tor unmittelbar nach gewonnenem Bully.  
- **Penalty** · _Penalty shot_ · `fb:setpiece.penalty_shot`  
  Penaltyschuss während der regulären Spielzeit.  
  ↔ KIHU2016: “Penalty shot” (exactMatch)  
- **Penaltyschießen** · _Shootout_ · `fb:setpiece.shootout`  
  Tor im Penaltyschießen nach Spielende.  
- **Sonstige Standardsituation** · _Other set piece_ · `fb:setpiece.other`  
  Andere Standardsituation. Bitte Kommentar ergänzen.  

<a id="turnover"></a>
## Ballgewinn-Zone (Turnover zone)

Wo der Ball vor dem Angriff gewonnen wurde. Relevant bei Transition und Pressing; sonst fb:turnover.none.

_Nur gefragt, wenn Entstehung = Konter, Nach Pressing._

- **Kein Ballgewinn** · _No turnover_ · `fb:turnover.none`  
  Angriff entstand nicht aus einem Ballgewinn (z. B. eigener Aufbau, Standard).  
- **Eigenes Drittel** · _Defensive third_ · `fb:turnover.defensive`  
  Ballgewinn im eigenen Drittel.  
  ↔ KIHU2016: “Defensive zone” (exactMatch)  
- **Mittelzone** · _Middle third_ · `fb:turnover.middle`  
  Ballgewinn im mittleren Drittel.  
  ↔ KIHU2016: “Neutral zone” (exactMatch)  
- **Angriffsdrittel** · _Offensive third_ · `fb:turnover.offensive`  
  Ballgewinn im gegnerischen Drittel (Fußball: High Turnover).  
  ↔ KIHU2016: “Offensive zone” (exactMatch)  

<a id="shot"></a>
## Schusstechnik (Shot technique)

Bewegung, mit der der Ball aufs Tor gebracht wird. Unabhängig von der Abschlusssituation (Facette finish): Eine Direktabnahme kann z. B. als Schlagschuss oder als Handgelenkschuss ausgeführt werden.

- **Schlagschuss** · _Slap shot_ · `fb:shot.slap`  
  Schuss mit Ausholbewegung, bei dem der Schläger den Ball aus dem Schwung trifft.  
  ↔ KIHU2016: “Slap shot” (exactMatch)  
- **Schlenzer** · _Drag shot_ · `fb:shot.drag`  
  Ball wird ohne Ausholen am Schläger geführt und durch eine Zugbewegung beschleunigt.  
  ↔ KIHU2016: “Drag shot” (narrowMatch)  
  ↔ KIHU2016: “Sweeper” (narrowMatch)  
  - **Schlenzer aus dem Bogenlauf** · _Drag shot from curved run_ · `fb:shot.drag.curve`  
    Schlenzer, bei dem der Schütze den Ball in einem Bogen am Schläger mitführt und aus dieser Bewegung heraus abschließt. Ein Schlenzer aus dem Stand zählt hierzu, weil der Ball dabei in einem sehr kurzen Bogen geführt wird.  
    _Auch: Sweeper, Schlenzer aus dem Stand_  
    ↔ KIHU2016: “Sweeper” (exactMatch)  
  - **Schlenzer aus geradlinigem Lauf** · _Drag shot from straight run_ · `fb:shot.drag.straight`  
    Schlenzer, bei dem der Schütze den Ball auf einer geraden Linie mitführt und ohne Bogen abschließt.  
    ↔ KIHU2016: “Drag shot” (closeMatch)  
- **Handgelenkschuss** · _Wrist shot_ · `fb:shot.wrist`  
  Ball wird ohne Ausholen und ohne lange Ballführung kurz aus dem Handgelenk geschossen.  
  - **Schneller Handgelenkschuss** · _Snap shot_ · `fb:shot.wrist.snap`  
    Sehr kurzer, explosiver Handgelenkschuss, oft direkt nach der Annahme.  
    ↔ KIHU2016: “Fast wrist / snap shot” (exactMatch)  
  - **Klassischer Handgelenkschuss** · _Pure wrist shot_ · `fb:shot.wrist.pure`  
    Handgelenkschuss mit kurzer, kontrollierter Ballführung.  
    ↔ KIHU2016: “Pure wrist shot” (exactMatch)  
- **Keine Schussbewegung** · _No shot motion_ · `fb:shot.none`  
  Ball wird ohne eigentlichen Schuss ins Tor gebracht, z. B. abgefälscht, eingeschoben oder per Zorro eingelegt.  
- **Sonstige Schusstechnik** · _Other technique_ · `fb:shot.other`  
  Andere Technik. Bitte Kommentar ergänzen.  

<a id="finish"></a>
## Abschlusssituation (Finishing situation)

In welcher Situation der Abschluss erfolgt: aus der Ballführung, direkt aus dem Pass, nach Abpraller usw.

- **Aus der Ballführung** · _From possession_ · `fb:finish.controlled`  
  Abschluss nach Ballannahme oder aus dem Dribbling.  
- **Direktabnahme** · _One-timer_ · `fb:finish.one_timer`  
  Ball wird ohne Annahme direkt aus dem Pass verwertet.  
- **Volley** · _Volley_ · `fb:finish.volley`  
  Ball wird aus der Luft verwertet.  
  ↔ KIHU2016: “Volley” (exactMatch)  
- **Nachschuss** · _Rebound_ · `fb:finish.rebound`  
  Verwertung eines Abprallers nach Torhüterparade oder Pfosten.  
  ↔ KIHU2016: “Rebound” (exactMatch)  
- **Ablenkung** · _Deflection / tip-in_ · `fb:finish.deflection`  
  Angreifer lenkt einen Schuss oder Pass gezielt ab.  
  ↔ KIHU2016: “Deflection” (exactMatch)  
  ↔ KIHU2016: “Steered or deflected shot in front of goal” (closeMatch)  
- **Ausspielen** · _Deke_ · `fb:finish.deke`  
  Torhüter wird mit Finte ausgespielt, Ball wird ins Tor geschoben.  
  ↔ KIHU2016: “Feint / dribble against goalkeeper” (exactMatch)  
- **Ums Tor** · _Wraparound_ · `fb:finish.wraparound`  
  Angreifer umläuft das Tor und schließt von der Seite ab.  
- **Zorro** · _Airhook / Zorro_ · `fb:finish.zorro`  
  Ball wird auf der Kelle von hinter dem Tor über die Latte eingelegt.  
  ↔ KIHU2016: “Zorro / oldtimer from behind goal” (exactMatch)  
- **Sonstige Abschlusssituation** · _Other_ · `fb:finish.other`  
  Andere Situation. Bitte Kommentar ergänzen.  

<a id="pass"></a>
## Letzte Vorlage (Last pass)

Art des letzten Passes vor dem Abschluss.

- **Ohne Vorlage** · _Unassisted_ · `fb:pass.none`  
  Einzelaktion, kein Pass unmittelbar vor dem Abschluss.  
- **Querpass durch den Slot** · _Royal road pass_ · `fb:pass.royal_road`  
  Pass, der die gedachte Mittellinie zwischen den Toren vor dem Tor kreuzt und den Torhüter zur Querbewegung zwingt.  
  ↔ KIHU2016: “Shot from cross-pass” (closeMatch)  
- **Rückpass von der Grundlinie** · _Cut-back_ · `fb:pass.cutback`  
  Pass von der Grundlinie oder Torlinie zurück in den Rückraum.  
- **Pass von hinter dem Tor** · _Pass from behind the net_ · `fb:pass.behind_net`  
  Pass aus dem Raum hinter dem Tor vor das Tor.  
  ↔ KIHU2016: “Shot from a pass from behind the goal line” (exactMatch)  
- **Steilpass** · _Through pass_ · `fb:pass.through`  
  Pass in die Tiefe hinter die Abwehr, häufig vor Durchbrüchen.  
- **Seitlicher Pass** · _Lateral pass_ · `fb:pass.lateral`  
  Pass parallel zur Grundlinie, ohne den Slot zu kreuzen.  
- **Sonstige Vorlage** · _Other pass_ · `fb:pass.other`  
  Andere Passart. Bitte Kommentar ergänzen.  

<a id="zone"></a>
## Abschlusszone (Shot zone)

Zone des Abschlusses. Wird aus den Rohkoordinaten shot_location berechnet, sofern vorhanden.

- **Slot** · _Slot_ · `fb:zone.slot`  
  Zentraler Raum direkt vor dem Tor (High-Danger-Bereich).  
  ↔ KIHU2016: “Best scoring area (triangle up to ~8 m)” (closeMatch)  
- **Halbraum** · _Half-space_ · `fb:zone.halfspace`  
  Raum seitlich des Slots in mittlerer Distanz.  
- **Distanz** · _Long range_ · `fb:zone.distance`  
  Abschluss aus größerer Entfernung, zentral oder halbseitig.  
- **Spitzer Winkel** · _Sharp angle_ · `fb:zone.sharp_angle`  
  Abschluss nahe der Grundlinie aus spitzem Winkel.  
  ↔ KIHU2016: “Shot breaking in from side or corner” (closeMatch)  
- **Hinter dem Tor** · _Behind the goal_ · `fb:zone.behind_goal`  
  Abschluss aus dem Raum hinter dem Tor (z. B. Zorro).  

<a id="tag"></a>
## Zusatzmerkmale (Additional features)

Frei kombinierbare Merkmale (Mehrfachauswahl). Leere Liste bedeutet: geprüft, nichts zutreffend. Fehlendes Feld bedeutet: nicht erfasst.

- **Sichtbehinderung** · _Screen_ · `fb:tag.screen`  
  Torhüter hatte durch Spieler keine freie Sicht auf den Ball.  
  ↔ KIHU2016: “Screened shot” (exactMatch)  
- **Abgefälscht durch Verteidiger** · _Defender deflection_ · `fb:tag.defender_deflection`  
  Ball wurde von einem verteidigenden Spieler unhaltbar abgefälscht.  
- **Wechselfehler Gegner** · _Bad change (opponent)_ · `fb:tag.bad_change`  
  Tor entsteht, während oder weil der Gegner fehlerhaft wechselt.  
- **Durchbruch** · _Breakaway_ · `fb:tag.breakaway`  
  Angreifer läuft allein auf den Torhüter zu.  
  ↔ KIHU2016: “Breakaway” (exactMatch)  
- **Torhüter außer Position** · _Goalie out of position_ · `fb:tag.goalie_out`  
  Torhüter war nicht in Grundposition (z. B. nach Parade, Ausflug).  
- **Ins leere Tor** · _Empty net_ · `fb:tag.empty_net`  
  Das gegnerische Tor war beim Treffer leer, weil der Gegner seinen Torhüter herausgenommen hatte. Immer setzen, auch zusätzlich zu 5 gegen 6 oder bei Gleichzahl auf dem Feld.  
- **Eigenes Tor leer** · _Own net empty_ · `fb:tag.own_net_empty`  
  Das torschießende Team spielte beim Treffer ohne Torhüter. Immer setzen, auch zusätzlich zu 6 gegen 5 oder 6 gegen 4, oder wenn ein bestraftes Team trotz Strafe den Torhüter herausgenommen hat.  
- **Eigentor** · _Own goal_ · `fb:tag.own_goal`  
  Ball wurde von einem verteidigenden Spieler ins eigene Tor befördert.  
  ↔ KIHU2016: “Own goal” (exactMatch)  
- **Querbewegung (East-West)** · _East-west movement_ · `fb:tag.lateral_movement`  
  Schütze bewegt sich vor oder während des Abschlusses quer zum Tor und zwingt den Torhüter zum Mitverschieben. Im Eishockey als „east-west movement“ einer der stärksten Faktoren für Tore. Ein Querpass durch den Slot wird über die Facette Letzte Vorlage erfasst.  
  _Auch: Seitwärtsbewegung_  
  ↔ KIHU2016: “Shot after lateral movement” (exactMatch)  
- **Abschluss aus dem Lauf** · _Shot while rushing_ · `fb:tag.rush`  
  Schütze schließt in hoher Laufgeschwindigkeit in Richtung Tor ab.  
  ↔ KIHU2016: “Shot while rushing toward goal” (exactMatch)  
- **Rückhand** · _Backhand_ · `fb:tag.backhand`  
  Abschluss mit der Rückhandseite des Schlägers; mit jeder Schusstechnik kombinierbar.  
  ↔ KIHU2016: “Backhand” (exactMatch)  

<a id="context"></a>
## Spielkontext (Game context)

Bedeutung des Tors für den Spielstand. Vollständig aus Saisonmanager-Daten ableitbar, nicht taggen.

- **Ausgleich** · _Equalizer_ · `fb:context.equalizer`  
  Tor zum Ausgleich.  
- **Führungstreffer** · _Go-ahead goal_ · `fb:context.go_ahead`  
  Tor zur Führung aus einem Unentschieden.  
- **Ausbau der Führung** · _Extends lead_ · `fb:context.extend_lead`  
  Tor bei bereits bestehender Führung.  
- **Anschlusstreffer** · _Reduces deficit_ · `fb:context.reduce_deficit`  
  Tor bei Rückstand, ohne auszugleichen.  
- **Siegtor** · _Game-winning goal_ · `fb:context.game_winning`  
  Das Tor, nach dem das siegreiche Team bis zum Ende vorne blieb (Eishockey-Definition: GWG).  

<a id="cause"></a>
## Fehlerursache (Gegentor) (Error cause (goal against))

Nur für Gegentore aus Sicht der verteidigenden Mannschaft.

_Nur bei Gegentoren._

- **Kein erkennbarer Fehler** · _No apparent error_ · `fb:cause.none`  
  Gegentor ohne klaren individuellen oder taktischen Fehler.  
- **Ballverlust im Aufbau** · _Turnover in build-up_ · `fb:cause.turnover_buildup`  
  Ballverlust in der eigenen Hälfte während des Spielaufbaus.  
- **Verlorener Zweikampf** · _Lost duel_ · `fb:cause.lost_duel`  
  Entscheidender Zweikampf wurde verloren.  
  ↔ KIHU2016: “Lost duel” (exactMatch)  
- **Zuordnungsfehler** · _Marking error_ · `fb:cause.marking`  
  Gegenspieler war ungedeckt oder Raum unbesetzt.  
  ↔ KIHU2016: “Poor marking” (exactMatch)  
- **Eigener Wechselfehler** · _Bad change (own)_ · `fb:cause.bad_change`  
  Gegentor während oder wegen eines eigenen fehlerhaften Wechsels.  
- **Torhüterfehler** · _Goalie error_ · `fb:cause.goalie_error`  
  Haltbarer Ball, der durch einen Torhüterfehler ins Tor ging.  
- **Verpasster Block** · _Missed block_ · `fb:cause.missed_block`  
  Schuss hätte von einem Verteidiger geblockt werden können.  
  ↔ KIHU2016: “Missed block” (exactMatch)  
- **Zu wenig Druck** · _Weak pressure_ · `fb:cause.weak_pressure`  
  Ballführender Gegner wurde nicht ausreichend unter Druck gesetzt.  
  ↔ KIHU2016: “Weak pressure” (exactMatch)  
- **Schwache Ballsicherung** · _Poor ball protection_ · `fb:cause.ball_protection`  
  Ball wurde durch unzureichende Abschirmung verloren.  
  ↔ KIHU2016: “Poor ball protection” (exactMatch)  
- **Misslungener Kurzpass** · _Failed short pass_ · `fb:cause.failed_pass`  
  Kurzer Pass kommt nicht an und leitet den Gegenangriff ein.  
  _Hinweis: Abgrenzung zu fb:cause.turnover_buildup: dieser Begriff beschreibt die Aktion, turnover_buildup die Spielphase._  
  ↔ KIHU2016: “Failed short pass” (exactMatch)  
- **Sonstige Ursache** · _Other cause_ · `fb:cause.other`  
  Andere Ursache. Bitte Kommentar ergänzen.  

<a id="turnover_action"></a>
## Art des Ballgewinns (Turnover action)

Aktion, mit der das torschießende Team den Ball gewonnen hat. Ergänzt die Facette turnover (Zone).

_Nur gefragt, wenn Entstehung = Konter, Nach Pressing._

- **Kein Ballgewinn** · _No turnover_ · `fb:turnover_action.none`  
  Angriff entstand nicht aus einem Ballgewinn im Spiel (z. B. eigener Aufbau).  
- **Spielfortsetzung** · _Restart_ · `fb:turnover_action.restart`  
  Ballbesitz durch Freischlag, Einschlag oder Bully.  
  ↔ KIHU2016: “Free hit or hit-in / Face-off” (closeMatch)  
- **Ballverlust Gegner** · _Opponent loss of control_ · `fb:turnover_action.opponent_error`  
  Gegner verliert den Ball ohne direkte Einwirkung, z. B. Annahmefehler.  
  ↔ KIHU2016: “Possession (opponent's loss of control)” (exactMatch)  
- **Abgefangener Pass** · _Interception_ · `fb:turnover_action.interception`  
  Pass des Gegners wird abgefangen oder zugestellt.  
  ↔ KIHU2016: “Interception or cover” (exactMatch)  
- **Zweikampf** · _Duel_ · `fb:turnover_action.duel`  
  Ballgewinn im direkten Zweikampf.  
  ↔ KIHU2016: “Duel” (exactMatch)  
- **Geblockter Schuss** · _Blocked shot_ · `fb:turnover_action.blocked_shot`  
  Ballgewinn nach geblocktem Schuss des Gegners.  
  ↔ KIHU2016: “Blocked shot” (exactMatch)  
- **Druck** · _Pressure_ · `fb:turnover_action.pressure`  
  Gegner spielt unter Druck einen Fehlpass oder verliert den Ball.  
  ↔ KIHU2016: “Pressure” (exactMatch)  
- **Ball abgenommen** · _Steal_ · `fb:turnover_action.steal`  
  Ball wird dem Gegner aktiv vom Schläger gespielt.  
  ↔ KIHU2016: “Steal” (exactMatch)  
- **Erster am Ball** · _First to the ball_ · `fb:turnover_action.loose_ball`  
  Ballgewinn durch schnelleres Erreichen eines freien Balls.  
  ↔ KIHU2016: “First to the ball” (exactMatch)  
- **Torhüter** · _Goalkeeper_ · `fb:turnover_action.goalie`  
  Ballbesitz durch gefangenen Ball oder Abwurf des eigenen Torhüters.  
- **Sonstiger Ballgewinn** · _Other_ · `fb:turnover_action.other`  
  Andere Art. Bitte Kommentar ergänzen.  
  ↔ KIHU2016: “Other” (exactMatch)  

<a id="pressure"></a>
## Defensivdruck (Defensive pressure)

Druck durch Verteidiger auf den Schützen im Moment des Abschlusses.

- **Kein Druck** · _No pressure_ · `fb:pressure.none`  
  Nächster Verteidiger etwa 2 m oder weiter entfernt.  
  ↔ KIHU2016: “No pressure” (exactMatch)  
- **Geringer Druck** · _Small pressure_ · `fb:pressure.low`  
  Ein Verteidiger in etwa 1 m Entfernung.  
  ↔ KIHU2016: “Small pressure” (exactMatch)  
- **Mittlerer Druck** · _Moderate pressure_ · `fb:pressure.moderate`  
  Ein Verteidiger direkt am Schützen, stört den Abschluss.  
  ↔ KIHU2016: “Moderate pressure” (exactMatch)  
- **Hoher Druck** · _High pressure_ · `fb:pressure.high`  
  Zwei oder mehr Verteidiger direkt am Schützen.  
  ↔ KIHU2016: “High pressure” (exactMatch)  

## Abgleich: Analysis of Goal Scoring in the IFF Men's World Floorball Championships 2016

Kauppi, J., Vänttinen, T., Häyrinen, M., Speldewinde, D., Kettunen, P., Liljelund, J. & Ollikainen, J. (2018). KIHU – Research Institute for Olympic Sports, Finland.

Quelle: https://archive.floorball.sport/cloudfront/2018/11/2018_how_to_score_goals_in_floorball_KIHU_2.pdf

| Externer Begriff | Beziehung | Begriff hier |
|---|---|---|
| 5v5 (special situations overview) | exactMatch | 5 gegen 5 (`fb:strength.even.5v5`) |
| Backhand | exactMatch | Rückhand (`fb:tag.backhand`) |
| Best scoring area (triangle up to ~8 m) | closeMatch | Slot (`fb:zone.slot`) |
| Blocked shot | exactMatch | Geblockter Schuss (`fb:turnover_action.blocked_shot`) |
| Breakaway | exactMatch | Durchbruch (`fb:tag.breakaway`) |
| Counter attack | exactMatch | Konter mit Überzahl (`fb:origin.transition.counter`) |
| Defensive zone | exactMatch | Eigenes Drittel (`fb:turnover.defensive`) |
| Deflection | exactMatch | Ablenkung (`fb:finish.deflection`) |
| Drag shot | narrowMatch | Schlenzer (`fb:shot.drag`) |
| Drag shot | closeMatch | Schlenzer aus geradlinigem Lauf (`fb:shot.drag.straight`) |
| Duel | exactMatch | Zweikampf (`fb:turnover_action.duel`) |
| Failed short pass | exactMatch | Misslungener Kurzpass (`fb:cause.failed_pass`) |
| Fast attack | exactMatch | Schneller Angriff (`fb:origin.fast_attack`) |
| Fast wrist / snap shot | exactMatch | Schneller Handgelenkschuss (`fb:shot.wrist.snap`) |
| Feint / dribble against goalkeeper | exactMatch | Ausspielen (`fb:finish.deke`) |
| First to the ball | exactMatch | Erster am Ball (`fb:turnover_action.loose_ball`) |
| Free hit | exactMatch | Freischlag (`fb:setpiece.free_hit`) |
| Free hit or hit-in / Face-off | closeMatch | Spielfortsetzung (`fb:turnover_action.restart`) |
| High pressure | exactMatch | Hoher Druck (`fb:pressure.high`) |
| Hit-in | exactMatch | Einschlag (`fb:setpiece.hit_in`) |
| Interception or cover | exactMatch | Abgefangener Pass (`fb:turnover_action.interception`) |
| Lost duel | exactMatch | Verlorener Zweikampf (`fb:cause.lost_duel`) |
| Missed block | exactMatch | Verpasster Block (`fb:cause.missed_block`) |
| Moderate pressure | exactMatch | Mittlerer Druck (`fb:pressure.moderate`) |
| Neutral zone | exactMatch | Mittelzone (`fb:turnover.middle`) |
| No pressure | exactMatch | Kein Druck (`fb:pressure.none`) |
| Offensive zone | exactMatch | Angriffsdrittel (`fb:turnover.offensive`) |
| Organised attack | exactMatch | Organisierter Angriff (`fb:origin.organised`) |
| Other | exactMatch | Sonstiger Ballgewinn (`fb:turnover_action.other`) |
| Own goal | exactMatch | Eigentor (`fb:tag.own_goal`) |
| Penalty shot | exactMatch | Penalty (`fb:setpiece.penalty_shot`) |
| Poor ball protection | exactMatch | Schwache Ballsicherung (`fb:cause.ball_protection`) |
| Poor marking | exactMatch | Zuordnungsfehler (`fb:cause.marking`) |
| Possession (opponent's loss of control) | exactMatch | Ballverlust Gegner (`fb:turnover_action.opponent_error`) |
| Power play | narrowMatch | Überzahl (`fb:strength.pp`) |
| Pressure | exactMatch | Druck (`fb:turnover_action.pressure`) |
| Pure wrist shot | exactMatch | Klassischer Handgelenkschuss (`fb:shot.wrist.pure`) |
| Rebound | exactMatch | Nachschuss (`fb:finish.rebound`) |
| Screened shot | exactMatch | Sichtbehinderung (`fb:tag.screen`) |
| Short-handed | narrowMatch | Unterzahl (`fb:strength.sh`) |
| Shot after lateral movement | exactMatch | Querbewegung (East-West) (`fb:tag.lateral_movement`) |
| Shot breaking in from side or corner | closeMatch | Spitzer Winkel (`fb:zone.sharp_angle`) |
| Shot from a pass from behind the goal line | exactMatch | Pass von hinter dem Tor (`fb:pass.behind_net`) |
| Shot from cross-pass | closeMatch | Querpass durch den Slot (`fb:pass.royal_road`) |
| Shot while rushing toward goal | exactMatch | Abschluss aus dem Lauf (`fb:tag.rush`) |
| Slap shot | exactMatch | Schlagschuss (`fb:shot.slap`) |
| Small pressure | exactMatch | Geringer Druck (`fb:pressure.low`) |
| Steal | exactMatch | Ball abgenommen (`fb:turnover_action.steal`) |
| Steered or deflected shot in front of goal | closeMatch | Ablenkung (`fb:finish.deflection`) |
| Sweeper | narrowMatch | Schlenzer (`fb:shot.drag`) |
| Sweeper | exactMatch | Schlenzer aus dem Bogenlauf (`fb:shot.drag.curve`) |
| Turnaround | exactMatch | Umschaltangriff (`fb:origin.transition.turnaround`) |
| Turnaround / Counter attack + turnover zone: offensive | relatedMatch | Nach Pressing (`fb:origin.pressing`) |
| Volley | exactMatch | Volley (`fb:finish.volley`) |
| Weak pressure | exactMatch | Zu wenig Druck (`fb:cause.weak_pressure`) |
| Without goalkeeper | broadMatch | 6 gegen 5 (`fb:strength.pp.6v5`) |
| Without goalkeeper | broadMatch | 6 gegen 4 (`fb:strength.pp.6v4`) |
| Without goalkeeper | broadMatch | 5 gegen 6 (leeres Tor) (`fb:strength.sh.5v6`) |
| Zorro / oldtimer from behind goal | exactMatch | Zorro (`fb:finish.zorro`) |
