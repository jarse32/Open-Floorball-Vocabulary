# Offenes Floorball-Vokabular – v0.4.0

Bequemer zum Stöbern: die [interaktive Begriffsübersicht](https://jarse32.github.io/Open-Floorball-Vocabulary/?lang=de).

Andere Sprachen: [English](terms.md) · [Svenska](terms.sv.md) · [Suomi](terms.fi.md) · [Čeština](terms.cs.md)

Module: **Tore** · [Schüsse](schuesse.md)

Kontrolliertes Vokabular zur Beschreibung von Toren im Floorball, gegliedert in Merkmale.

## Inhalt

- **Spielsituation:** [Spielstärke](#strength) · [Spielkontext](#context)
- **Wie der Angriff begann:** [Entstehung](#origin) · [Standardsituation](#setpiece) · [Ballgewinn-Zone](#turnover) · [Art des Ballgewinns](#turnover_action)
- **Der Abschluss:** [Letzte Vorlage](#pass) · [Schusstechnik](#shot) · [Abschlusssituation](#finish) · [Abschlusszone](#zone) · [Defensivdruck](#pressure) · [Zusatzmerkmale](#tag)
- **Gegentore:** [Fehlerursache (Gegentor)](#cause)
- [Tagging-Profile](#profiles) · [Rohfelder](#raw-fields)


## Spielsituation

<a id="strength"></a>
### Spielstärke

Anzahl der Feldspieler auf dem Feld aus Sicht des torschießenden Teams, unabhängig davon, ob sie durch Strafen oder einen herausgenommenen Torhüter entsteht. Ob ein Tor leer war, erfassen die Zusatzmerkmale „Ins leere Tor“ und „Eigenes Tor leer“. Weitgehend aus den Strafzeiten im Saisonmanager ableitbar.

_aus Ligadaten ableitbar_

| Begriff | English | Definition | ID |
|---|---|---|---|
| **Gleichzahl** | Even strength | Beide Teams haben gleich viele Feldspieler auf dem Feld. Ob ein Tor leer ist, erfassen die Zusatzmerkmale. | `fb:strength.even` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 5 gegen 5 | 5 on 5 | Reguläre Gleichzahl. | `fb:strength.even.5v5` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 4 gegen 4 | 4 on 4 | Gleichzahl bei je einer Zeitstrafe auf beiden Seiten. | `fb:strength.even.4v4` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 3 gegen 3 | 3 on 3 | Gleichzahl bei doppelten Zeitstrafen auf beiden Seiten. | `fb:strength.even.3v3` |
| **Überzahl** | Power play | Das torschießende Team hat mehr Feldspieler auf dem Feld als der Gegner, durch eine gegnerische Strafe oder einen herausgenommenen eigenen Torhüter. | `fb:strength.pp` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 5 gegen 4 | 5 on 4 | Einfache Überzahl. | `fb:strength.pp.5v4` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 5 gegen 3 | 5 on 3 | Doppelte Überzahl. | `fb:strength.pp.5v3` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 4 gegen 3 | 4 on 3 | Überzahl bei beidseitigen Strafen. | `fb:strength.pp.4v3` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 6 gegen 5 | 6 on 5 | Sonderfall der Überzahl: Das torschießende Team hat den eigenen Torhüter für einen sechsten Feldspieler herausgenommen, das eigene Tor ist leer.<br>_Auch: Sechster Feldspieler_ | `fb:strength.pp.6v5` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 6 gegen 4 | 6 on 4 | Sonderfall der Überzahl: gegnerische Strafe und zusätzlich der eigene Torhüter für einen sechsten Feldspieler herausgenommen.<br>_Auch: Überzahl mit sechstem Feldspieler_ | `fb:strength.pp.6v4` |
| **Unterzahl** | Shorthanded | Das torschießende Team hat weniger Feldspieler auf dem Feld als der Gegner, durch eine eigene Strafe oder weil der Gegner seinen Torhüter herausgenommen hat. | `fb:strength.sh` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 4 gegen 5 | 4 on 5 | Einfache Unterzahl. | `fb:strength.sh.4v5` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 3 gegen 5 | 3 on 5 | Doppelte Unterzahl. | `fb:strength.sh.3v5` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 3 gegen 4 | 3 on 4 | Unterzahl bei beidseitigen Strafen. | `fb:strength.sh.3v4` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 5 gegen 6 (leeres Tor) | 5 on 6 (empty net) | Sonderfall der Unterzahl: Der Gegner hat seinen Torhüter für einen sechsten Feldspieler herausgenommen, das Tor fällt ins leere Tor.<br>_Auch: Leeres Tor_ | `fb:strength.sh.5v6` |

<a id="context"></a>
### Spielkontext

Bedeutung des Tors für den Spielstand. Vollständig aus Saisonmanager-Daten ableitbar, nicht taggen.

_aus Ligadaten ableitbar_

| Begriff | English | Definition | ID |
|---|---|---|---|
| **Ausgleich** | Equalizer | Tor zum Ausgleich. | `fb:context.equalizer` |
| **Führungstreffer** | Go-ahead goal | Tor zur Führung aus einem Unentschieden. | `fb:context.go_ahead` |
| **Ausbau der Führung** | Extends lead | Tor bei bereits bestehender Führung. | `fb:context.extend_lead` |
| **Anschlusstreffer** | Reduces deficit | Tor bei Rückstand, ohne auszugleichen. | `fb:context.reduce_deficit` |
| **Siegtor** | Game-winning goal | Das Tor, nach dem das siegreiche Team bis zum Ende vorne blieb (Eishockey-Definition: GWG). | `fb:context.game_winning` |


## Wie der Angriff begann

<a id="origin"></a>
### Entstehung

Wie der Angriff entstanden ist, der zum Tor führte.

_**Pflicht**_

| Begriff | English | Definition | ID |
|---|---|---|---|
| **Organisierter Angriff** | Organised attack | Strukturierter Angriff gegen eine formierte Abwehr. Oberbegriff für Direkt- und Positionsangriff. | `fb:origin.organised` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Direktangriff | Direct attack | Angriff gegen formierte Abwehr mit höchstens 2 Pässen in der gegnerischen Hälfte. Aus Rohfeld pass_count ableitbar (Schwelle: <= 2). | `fb:origin.organised.direct` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Positionsangriff | Set offense | Angriff gegen formierte Abwehr mit mehr als 2 Pässen in der gegnerischen Hälfte (Eishockey: Cycle). Aus Rohfeld pass_count ableitbar (Schwelle: > 2). | `fb:origin.organised.set_offense` |
| **Schneller Angriff** | Fast attack | Schneller Angriff aus der eigenen Hälfte gegen eine bereits formierte Abwehr. | `fb:origin.fast_attack` |
| **Konter** | Transition / counter attack | Schneller Angriff unmittelbar nach Ballgewinn, bevor der Gegner seine Defensive formiert hat. | `fb:origin.transition` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Umschaltangriff | Turnaround | Angriff direkt nach Ballgewinn, der ohne Umweg aufs Tor geht, häufig mit sofortigem Abschluss, ohne Überzahl in der Angriffssituation. | `fb:origin.transition.turnaround` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Konter mit Überzahl | Counter attack | Schneller Angriff nach Ballgewinn mit Überzahl in der Angriffssituation (1-0, 2-1, 3-2). | `fb:origin.transition.counter` |
| **Nach Pressing** | Forecheck / high press | Tor nach Ballgewinn durch Pressing in der gegnerischen Hälfte. | `fb:origin.pressing` |
| **Nach Standard** | Set piece | Tor unmittelbar aus einer Standardsituation; Details im Merkmal Standardsituation. | `fb:origin.set_piece` |
| **Sonstige Entstehung** | Other origin | Keine der Kategorien passt. Bitte Kommentar ergänzen. | `fb:origin.other` |

<a id="setpiece"></a>
### Standardsituation

Ob und welche Standardsituation dem Tor unmittelbar vorausging. Nur sinnvoll, wenn origin = fb:origin.set_piece; sonst fb:setpiece.none.

_Nur gefragt, wenn Entstehung = Nach Standard._

| Begriff | English | Definition | ID |
|---|---|---|---|
| **Keine Standardsituation** | No set piece | Dem Tor ging keine Standardsituation voraus. | `fb:setpiece.none` |
| **Freischlag** | Free hit | Tor aus oder nach einem Freischlag. | `fb:setpiece.free_hit` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Freischlag direkt | Free hit, direct | Freischlag wird direkt oder mit einer Ballberührung verwertet. | `fb:setpiece.free_hit.direct` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Freischlag ausgespielt | Free hit, played | Freischlag mit einstudierter Variante über mehrere Stationen. | `fb:setpiece.free_hit.played` |
| **Einschlag** | Hit-in | Tor nach Einschlag von der Seitenbande. | `fb:setpiece.hit_in` |
| **Bully** | Face-off | Tor unmittelbar nach gewonnenem Bully. | `fb:setpiece.faceoff` |
| **Penalty** | Penalty shot | Penaltyschuss während der regulären Spielzeit. | `fb:setpiece.penalty_shot` |
| **Penaltyschießen** | Shootout | Tor im Penaltyschießen nach Spielende. | `fb:setpiece.shootout` |
| **Sonstige Standardsituation** | Other set piece | Andere Standardsituation. Bitte Kommentar ergänzen. | `fb:setpiece.other` |

<a id="turnover"></a>
### Ballgewinn-Zone

Wo der Ball vor dem Angriff gewonnen wurde. Relevant bei Transition und Pressing; sonst fb:turnover.none.

_Nur gefragt, wenn Entstehung = Konter, Nach Pressing._

| Begriff | English | Definition | ID |
|---|---|---|---|
| **Kein Ballgewinn** | No turnover | Angriff entstand nicht aus einem Ballgewinn (z. B. eigener Aufbau, Standard). | `fb:turnover.none` |
| **Eigenes Drittel** | Defensive third | Ballgewinn im eigenen Drittel. | `fb:turnover.defensive` |
| **Mittelzone** | Middle third | Ballgewinn im mittleren Drittel. | `fb:turnover.middle` |
| **Angriffsdrittel** | Offensive third | Ballgewinn im gegnerischen Drittel (Fußball: High Turnover). | `fb:turnover.offensive` |

<a id="turnover_action"></a>
### Art des Ballgewinns

Aktion, mit der das torschießende Team den Ball gewonnen hat. Ergänzt das Merkmal Ballgewinn-Zone.

_Nur gefragt, wenn Entstehung = Konter, Nach Pressing._

| Begriff | English | Definition | ID |
|---|---|---|---|
| **Kein Ballgewinn** | No turnover | Angriff entstand nicht aus einem Ballgewinn im Spiel (z. B. eigener Aufbau). | `fb:turnover_action.none` |
| **Spielfortsetzung** | Restart | Ballbesitz durch Freischlag, Einschlag oder Bully. | `fb:turnover_action.restart` |
| **Ballverlust Gegner** | Opponent loss of control | Gegner verliert den Ball ohne direkte Einwirkung, z. B. Annahmefehler. | `fb:turnover_action.opponent_error` |
| **Abgefangener Pass** | Interception | Pass des Gegners wird abgefangen oder zugestellt. | `fb:turnover_action.interception` |
| **Zweikampf** | Duel | Ballgewinn im direkten Zweikampf. | `fb:turnover_action.duel` |
| **Geblockter Schuss** | Blocked shot | Ballgewinn nach geblocktem Schuss des Gegners. | `fb:turnover_action.blocked_shot` |
| **Druck** | Pressure | Gegner spielt unter Druck einen Fehlpass oder verliert den Ball. | `fb:turnover_action.pressure` |
| **Ball abgenommen** | Steal | Ball wird dem Gegner aktiv vom Schläger gespielt. | `fb:turnover_action.steal` |
| **Erster am Ball** | First to the ball | Ballgewinn durch schnelleres Erreichen eines freien Balls. | `fb:turnover_action.loose_ball` |
| **Torhüter** | Goalkeeper | Ballbesitz durch gefangenen Ball oder Abwurf des eigenen Torhüters. | `fb:turnover_action.goalie` |
| **Sonstiger Ballgewinn** | Other | Andere Art. Bitte Kommentar ergänzen. | `fb:turnover_action.other` |


## Der Abschluss

<a id="pass"></a>
### Letzte Vorlage

Art des letzten Passes vor dem Abschluss.

_**Pflicht**_

| Begriff | English | Definition | ID |
|---|---|---|---|
| **Ohne Vorlage** | Unassisted | Einzelaktion, kein Pass unmittelbar vor dem Abschluss. | `fb:pass.none` |
| **Querpass durch den Slot** | Royal road pass | Pass, der die gedachte Mittellinie zwischen den Toren vor dem Tor kreuzt und den Torhüter zur Querbewegung zwingt. | `fb:pass.royal_road` |
| **Rückpass von der Grundlinie** | Cut-back | Pass von der Grundlinie oder Torlinie zurück in den Rückraum. | `fb:pass.cutback` |
| **Pass von hinter dem Tor** | Pass from behind the net | Pass aus dem Raum hinter dem Tor vor das Tor. | `fb:pass.behind_net` |
| **Steilpass** | Through pass | Pass in die Tiefe hinter die Abwehr, häufig vor Durchbrüchen. | `fb:pass.through` |
| **Seitlicher Pass** | Lateral pass | Pass parallel zur Grundlinie, ohne den Slot zu kreuzen. | `fb:pass.lateral` |
| **Sonstige Vorlage** | Other pass | Andere Passart. Bitte Kommentar ergänzen. | `fb:pass.other` |

<a id="shot"></a>
### Schusstechnik

Bewegung, mit der der Ball aufs Tor gebracht wird. Unabhängig von der Abschlusssituation (Merkmal Abschlusssituation): Eine Direktabnahme kann z. B. als Schlagschuss oder als Handgelenkschuss ausgeführt werden.

_**Pflicht**_

| Begriff | English | Definition | ID |
|---|---|---|---|
| **Schlagschuss** | Slap shot | Schuss mit Ausholbewegung, bei dem der Schläger den Ball aus dem Schwung trifft. | `fb:shot.slap` |
| **Schlenzer** | Drag shot | Ball wird ohne Ausholen am Schläger geführt und durch eine Zugbewegung beschleunigt. | `fb:shot.drag` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Schlenzer aus dem Bogenlauf | Drag shot from curved run | Schlenzer, bei dem der Schütze den Ball in einem Bogen am Schläger mitführt und aus dieser Bewegung heraus abschließt. Ein Schlenzer aus dem Stand zählt hierzu, weil der Ball dabei in einem sehr kurzen Bogen geführt wird.<br>_Auch: Sweeper, Schlenzer aus dem Stand_ | `fb:shot.drag.curve` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Schlenzer aus geradlinigem Lauf | Drag shot from straight run | Schlenzer, bei dem der Schütze den Ball auf einer geraden Linie mitführt und ohne Bogen abschließt. | `fb:shot.drag.straight` |
| **Handgelenkschuss** | Wrist shot | Ball wird ohne Ausholen und ohne lange Ballführung kurz aus dem Handgelenk geschossen. | `fb:shot.wrist` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Schneller Handgelenkschuss | Snap shot | Sehr kurzer, explosiver Handgelenkschuss, oft direkt nach der Annahme. | `fb:shot.wrist.snap` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Klassischer Handgelenkschuss | Pure wrist shot | Handgelenkschuss mit kurzer, kontrollierter Ballführung. | `fb:shot.wrist.pure` |
| **Keine Schussbewegung** | No shot motion | Ball wird ohne eigentlichen Schuss ins Tor gebracht, z. B. abgefälscht, eingeschoben oder per Zorro eingelegt. | `fb:shot.none` |
| **Sonstige Schusstechnik** | Other technique | Andere Technik. Bitte Kommentar ergänzen. | `fb:shot.other` |

<a id="finish"></a>
### Abschlusssituation

In welcher Situation der Abschluss erfolgt: aus der Ballführung, direkt aus dem Pass, nach Abpraller usw.

| Begriff | English | Definition | ID |
|---|---|---|---|
| **Aus der Ballführung** | From possession | Abschluss nach Ballannahme oder aus dem Dribbling. | `fb:finish.controlled` |
| **Direktabnahme** | One-timer | Ball wird ohne Annahme direkt aus dem Pass verwertet. | `fb:finish.one_timer` |
| **Volley** | Volley | Ball wird aus der Luft verwertet. | `fb:finish.volley` |
| **Nachschuss** | Rebound | Verwertung eines abgeprallten und dadurch freien Balls, egal ob er vom Torhüter, vom Pfosten, von einem Feldspieler oder von der Bande abgeprallt ist. | `fb:finish.rebound` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Nach Torhüterparade | After a save | Der Ball prallt nach einer Parade vom Torhüter ab und wird verwertet. | `fb:finish.rebound.goalie` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Nach Pfosten oder Latte | Off the post or crossbar | Der Ball prallt vom Pfosten oder von der Latte ab und wird verwertet. | `fb:finish.rebound.post` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Nach Block | After a block | Der Ball prallt von einem Feldspieler ab, meist nach einem geblockten Schuss, und wird verwertet. | `fb:finish.rebound.block` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Nach Bande | Off the boards | Der Ball prallt von der Bande ab, etwa nach einem Schuss am Tor vorbei, und wird verwertet. | `fb:finish.rebound.board` |
| **Ablenkung** | Deflection / tip-in | Angreifer lenkt einen Schuss oder Pass gezielt ab. Ein Ball, der erst frei wird und dann verwertet wird, ist ein Nachschuss. | `fb:finish.deflection` |
| **Ausspielen** | Deke | Torhüter wird mit Finte ausgespielt, Ball wird ins Tor geschoben. | `fb:finish.deke` |
| **Ums Tor** | Wraparound | Angreifer umläuft das Tor und schließt von der Seite ab. | `fb:finish.wraparound` |
| **Zorro** | Airhook / Zorro | Ball wird auf der Kelle von hinter dem Tor über die Latte eingelegt. | `fb:finish.zorro` |
| **Sonstige Abschlusssituation** | Other | Andere Situation. Bitte Kommentar ergänzen. | `fb:finish.other` |

<a id="zone"></a>
### Abschlusszone

Zone des Abschlusses. Wird aus den Rohkoordinaten shot_location berechnet, sofern vorhanden.

| Begriff | English | Definition | ID |
|---|---|---|---|
| **Slot** | Slot | Zentraler Raum direkt vor dem Tor (High-Danger-Bereich). | `fb:zone.slot` |
| **Halbraum** | Half-space | Raum seitlich des Slots in mittlerer Distanz. | `fb:zone.halfspace` |
| **Distanz** | Long range | Abschluss aus größerer Entfernung, zentral oder halbseitig. | `fb:zone.distance` |
| **Spitzer Winkel** | Sharp angle | Abschluss nahe der Grundlinie aus spitzem Winkel. | `fb:zone.sharp_angle` |
| **Hinter dem Tor** | Behind the goal | Abschluss aus dem Raum hinter dem Tor (z. B. Zorro). | `fb:zone.behind_goal` |

<a id="pressure"></a>
### Defensivdruck

Druck durch Verteidiger auf den Schützen im Moment des Abschlusses.

| Begriff | English | Definition | ID |
|---|---|---|---|
| **Kein Druck** | No pressure | Nächster Verteidiger etwa 2 m oder weiter entfernt. | `fb:pressure.none` |
| **Geringer Druck** | Small pressure | Ein Verteidiger in etwa 1 m Entfernung. | `fb:pressure.low` |
| **Mittlerer Druck** | Moderate pressure | Ein Verteidiger direkt am Schützen, stört den Abschluss. | `fb:pressure.moderate` |
| **Hoher Druck** | High pressure | Zwei oder mehr Verteidiger direkt am Schützen. | `fb:pressure.high` |

<a id="tag"></a>
### Zusatzmerkmale

Frei kombinierbare Merkmale (Mehrfachauswahl). Leere Liste bedeutet: geprüft, nichts zutreffend. Fehlendes Feld bedeutet: nicht erfasst.

_Mehrfachauswahl_

| Begriff | English | Definition | ID |
|---|---|---|---|
| **Sichtbehinderung** | Screen | Torhüter hatte durch Spieler keine freie Sicht auf den Ball. | `fb:tag.screen` |
| **Abgefälscht durch Verteidiger** | Defender deflection | Ball wurde von einem verteidigenden Spieler direkt und unhaltbar ins Tor abgefälscht. Prallt der Ball dagegen ab und wird erst danach verwertet, ist es ein Nachschuss nach Block. | `fb:tag.defender_deflection` |
| **Wechselfehler Gegner** | Bad change (opponent) | Tor entsteht, während oder weil der Gegner fehlerhaft wechselt. | `fb:tag.bad_change` |
| **Durchbruch** | Breakaway | Angreifer läuft allein auf den Torhüter zu. | `fb:tag.breakaway` |
| **Torhüter außer Position** | Goalie out of position | Torhüter war nicht in Grundposition (z. B. nach Parade, Ausflug). | `fb:tag.goalie_out` |
| **Ins leere Tor** | Empty net | Das gegnerische Tor war beim Treffer leer, weil der Gegner seinen Torhüter herausgenommen hatte. Immer setzen, auch zusätzlich zu 5 gegen 6 oder bei Gleichzahl auf dem Feld. | `fb:tag.empty_net` |
| **Eigenes Tor leer** | Own net empty | Das torschießende Team spielte beim Treffer ohne Torhüter. Immer setzen, auch zusätzlich zu 6 gegen 5 oder 6 gegen 4, oder wenn ein bestraftes Team trotz Strafe den Torhüter herausgenommen hat. | `fb:tag.own_net_empty` |
| **Eigentor** | Own goal | Ball wurde von einem verteidigenden Spieler ins eigene Tor befördert. | `fb:tag.own_goal` |
| **Querbewegung (East-West)** | East-west movement | Schütze bewegt sich vor oder während des Abschlusses quer zum Tor und zwingt den Torhüter zum Mitverschieben. Im Eishockey als „east-west movement“ einer der stärksten Faktoren für Tore. Ein Querpass durch den Slot wird über das Merkmal Letzte Vorlage erfasst.<br>_Auch: Seitwärtsbewegung_ | `fb:tag.lateral_movement` |
| **Abschluss aus dem Lauf** | Shot while rushing | Schütze schließt in hoher Laufgeschwindigkeit in Richtung Tor ab. | `fb:tag.rush` |
| **Rückhand** | Backhand | Abschluss mit der Rückhandseite des Schlägers; mit jeder Schusstechnik kombinierbar. | `fb:tag.backhand` |


## Gegentore

<a id="cause"></a>
### Fehlerursache (Gegentor)

Fehler, die zum Gegentor geführt haben, aus Sicht der verteidigenden Mannschaft. Mehrfachauswahl, weil Gegentore oft aus einer Kette von Fehlern entstehen.

_Mehrfachauswahl_

_Nur bei Gegentoren._

| Begriff | English | Definition | ID |
|---|---|---|---|
| **Kein erkennbarer Fehler** | No apparent error | Gegentor ohne klaren individuellen oder taktischen Fehler. Wird nicht mit anderen Fehlerursachen kombiniert. | `fb:cause.none` |
| **Ballverlust im Aufbau** | Turnover in build-up | Ballverlust in der eigenen Hälfte während des Spielaufbaus. | `fb:cause.turnover_buildup` |
| **Verlorener Zweikampf** | Lost duel | Entscheidender Zweikampf wurde verloren. | `fb:cause.lost_duel` |
| **Zuordnungsfehler** | Marking error | Gegenspieler war ungedeckt oder Raum unbesetzt. | `fb:cause.marking` |
| **Eigener Wechselfehler** | Bad change (own) | Gegentor während oder wegen eines eigenen fehlerhaften Wechsels. | `fb:cause.bad_change` |
| **Torhüterfehler** | Goalie error | Haltbarer Ball, der durch einen Torhüterfehler ins Tor ging. | `fb:cause.goalie_error` |
| **Verpasster Block** | Missed block | Schuss hätte von einem Verteidiger geblockt werden können. | `fb:cause.missed_block` |
| **Zu wenig Druck** | Weak pressure | Ballführender Gegner wurde nicht ausreichend unter Druck gesetzt. | `fb:cause.weak_pressure` |
| **Schwache Ballsicherung** | Poor ball protection | Ball wurde durch unzureichende Abschirmung verloren. | `fb:cause.ball_protection` |
| **Misslungener Kurzpass** | Failed short pass | Kurzer Pass kommt nicht an und leitet den Gegenangriff ein.<br>_Hinweis: Abgrenzung zu fb:cause.turnover_buildup: dieser Begriff beschreibt die Aktion, turnover_buildup die Spielphase._ | `fb:cause.failed_pass` |
| **Sonstige Ursache** | Other cause | Andere Ursache. Bitte Kommentar ergänzen. | `fb:cause.other` |


<a id="profiles"></a>
## Tagging-Profile

Welche Merkmale ein Tool abfragt und wie tief.

- **Basis:** Nur die Pflichtmerkmale auf oberster Ebene, dazu was sich automatisch ableiten lässt. Wenige Sekunden pro Tor – für Vereine und schnelle Statistik.
- **Erweitert:** Alle Ebenen der Pflichtmerkmale, dazu Standardsituation, Ballgewinn-Zone, Abschlusssituation, Abschlusszone, Zusatzmerkmale und Fehlerursache bei Gegentoren – für Training und Spielanalyse.
- **Detail:** Alle Merkmale auf allen Ebenen und alle Rohfelder – für Forschung und Scouting.

| Merkmal | Basis | Erweitert | Detail |
|---|---|---|---|
| Spielstärke | oberste Ebene | alle Ebenen | alle Ebenen |
| Spielkontext | alle Ebenen | alle Ebenen | alle Ebenen |
| Entstehung | oberste Ebene | alle Ebenen | alle Ebenen |
| Standardsituation | – | oberste Ebene | alle Ebenen |
| Ballgewinn-Zone | – | alle Ebenen | alle Ebenen |
| Art des Ballgewinns | – | – | alle Ebenen |
| Letzte Vorlage | oberste Ebene | alle Ebenen | alle Ebenen |
| Schusstechnik | oberste Ebene | alle Ebenen | alle Ebenen |
| Abschlusssituation | – | alle Ebenen | alle Ebenen |
| Abschlusszone | – | alle Ebenen | alle Ebenen |
| Defensivdruck | – | – | alle Ebenen |
| Zusatzmerkmale | – | alle Ebenen | alle Ebenen |
| Fehlerursache (Gegentor) | – | alle Ebenen | alle Ebenen |

<a id="raw-fields"></a>
## Rohfelder

Messbare Werte, aus denen Kategorien berechnet werden.

- **`pass_count`** – Pässe in der gegnerischen Hälfte: Anzahl der Pässe des angreifenden Teams in der gegnerischen Hälfte vor dem Tor. Grundlage für fb:origin.organised.direct und fb:origin.organised.set_offense.
- **`shot_location`** – Abschlussposition: Koordinaten des Abschlusses in Metern: x = 0 an der eigenen Grundlinie bis 40 an der gegnerischen, y = 0 bis 20 von links nach rechts in Angriffsrichtung. Grundlage für das Merkmal Abschlusszone.
- **`time_to_goal_s`** – Zeit vom Ballgewinn bis zum Tor: Sekunden zwischen Ballgewinn und Tor. KIHU nutzt die Schwellen 3, 6, 10 und 30 Sekunden.
- **`players_involved`** – Beteiligte Spieler: Anzahl unterschiedlicher Spieler des torschießenden Teams mit Ballkontakt vom Ballgewinn bis zum Tor, inklusive Torschütze.

---
_Erzeugt aus `vocabulary/floorball-goals.json` – bitte nicht von Hand bearbeiten._
