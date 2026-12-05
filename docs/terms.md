# Open Floorball Vocabulary – v0.4.0

Easier to browse: the [interactive term browser](https://jarse32.github.io/Open-Floorball-Vocabulary/).

Other languages: [Deutsch](begriffe.md) · [Svenska](terms.sv.md) · [Suomi](terms.fi.md) · [Čeština](terms.cs.md)

Modules: **Goals** · [Shots](shots.md)

Controlled vocabulary for describing goals in floorball, organised in attributes.

## Contents

- **Game situation:** [Strength state](#strength) · [Game context](#context)
- **How the attack started:** [Origin](#origin) · [Set piece](#setpiece) · [Turnover zone](#turnover) · [Turnover action](#turnover_action)
- **The finish:** [Last pass](#pass) · [Shot technique](#shot) · [Finishing situation](#finish) · [Shot zone](#zone) · [Defensive pressure](#pressure) · [Additional features](#tag)
- **Goals against:** [Error cause (goal against)](#cause)
- [Tagging profiles](#profiles) · [Raw fields](#raw-fields)


## Game situation

<a id="strength"></a>
### Strength state

Number of field players on court from the scoring team's perspective, whether it results from penalties or a pulled goalkeeper. Whether a goal was empty is captured by the additional features “empty net” and “own net empty”. Largely derivable from penalty data in league systems such as the German Saisonmanager.

_derivable from league data_

| Term | Deutsch | Definition | ID |
|---|---|---|---|
| **Even strength** | Gleichzahl | Both teams have the same number of field players on court. Whether a goal is empty is captured by the additional features. | `fb:strength.even` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 5 on 5 | 5 gegen 5 | Regular even strength. | `fb:strength.even.5v5` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 4 on 4 | 4 gegen 4 | Even strength due to one penalty on each team. | `fb:strength.even.4v4` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 3 on 3 | 3 gegen 3 | Even strength due to two penalties on each team. | `fb:strength.even.3v3` |
| **Power play** | Überzahl | The scoring team has more field players on court than the opponent, due to an opponent penalty or its own pulled goalkeeper. | `fb:strength.pp` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 5 on 4 | 5 gegen 4 | Single power play. | `fb:strength.pp.5v4` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 5 on 3 | 5 gegen 3 | Double power play. | `fb:strength.pp.5v3` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 4 on 3 | 4 gegen 3 | Power play with penalties on both teams. | `fb:strength.pp.4v3` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 6 on 5 | 6 gegen 5 | Special case of power play: the scoring team has pulled its own goalkeeper for a sixth field player, leaving its own goal empty.<br>_Also: Extra attacker_ | `fb:strength.pp.6v5` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 6 on 4 | 6 gegen 4 | Special case of power play: opponent penalty plus own goalkeeper pulled for a sixth field player.<br>_Also: Power play with extra attacker_ | `fb:strength.pp.6v4` |
| **Shorthanded** | Unterzahl | The scoring team has fewer field players on court than the opponent, due to its own penalty or because the opponent has pulled its goalkeeper. | `fb:strength.sh` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 4 on 5 | 4 gegen 5 | Single short-handed situation. | `fb:strength.sh.4v5` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 3 on 5 | 3 gegen 5 | Double short-handed situation. | `fb:strength.sh.3v5` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 3 on 4 | 3 gegen 4 | Short-handed with penalties on both teams. | `fb:strength.sh.3v4` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 5 on 6 (empty net) | 5 gegen 6 (leeres Tor) | Special case of short-handed play: the opponent has pulled its goalkeeper for a sixth field player and the goal is scored into the empty net.<br>_Also: Empty net_ | `fb:strength.sh.5v6` |

<a id="context"></a>
### Game context

Significance of the goal for the score. Fully derivable from league data, do not tag.

_derivable from league data_

| Term | Deutsch | Definition | ID |
|---|---|---|---|
| **Equalizer** | Ausgleich | Goal that ties the game. | `fb:context.equalizer` |
| **Go-ahead goal** | Führungstreffer | Goal that gives the lead from a tie. | `fb:context.go_ahead` |
| **Extends lead** | Ausbau der Führung | Goal while already leading. | `fb:context.extend_lead` |
| **Reduces deficit** | Anschlusstreffer | Goal while trailing, without tying the game. | `fb:context.reduce_deficit` |
| **Game-winning goal** | Siegtor | The goal after which the winning team stayed ahead until the end (ice hockey definition: GWG). | `fb:context.game_winning` |


## How the attack started

<a id="origin"></a>
### Origin

How the attack that led to the goal developed.

_**required**_

| Term | Deutsch | Definition | ID |
|---|---|---|---|
| **Organised attack** | Organisierter Angriff | Structured attack against a set defence. Parent concept for direct attack and set offense. | `fb:origin.organised` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Direct attack | Direktangriff | Attack against a set defence with at most 2 passes in the opponent half. Derivable from the raw field pass_count (threshold: <= 2). | `fb:origin.organised.direct` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Set offense | Positionsangriff | Attack against a set defence with more than 2 passes in the opponent half (ice hockey: cycle). Derivable from the raw field pass_count (threshold: > 2). | `fb:origin.organised.set_offense` |
| **Fast attack** | Schneller Angriff | Quick attack from the own half against a defence that is already set. | `fb:origin.fast_attack` |
| **Transition / counter attack** | Konter | Quick attack immediately after winning the ball, before the opponent has organised its defence. | `fb:origin.transition` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Turnaround | Umschaltangriff | Attack straight at goal directly after a turnover, often with an immediate shot, without numerical advantage in the attacking situation. | `fb:origin.transition.turnaround` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Counter attack | Konter mit Überzahl | Quick attack after a turnover with numerical advantage in the attacking situation (1-0, 2-1, 3-2). | `fb:origin.transition.counter` |
| **Forecheck / high press** | Nach Pressing | Goal after winning the ball through pressing in the opponent half. | `fb:origin.pressing` |
| **Set piece** | Nach Standard | Goal directly from a set piece; details in the attribute set piece. | `fb:origin.set_piece` |
| **Other origin** | Sonstige Entstehung | None of the categories fits. Please add a comment. | `fb:origin.other` |

<a id="setpiece"></a>
### Set piece

Whether and which set piece directly preceded the goal. Only meaningful if origin = fb:origin.set_piece; otherwise fb:setpiece.none.

_Asked only if Origin = Set piece._

| Term | Deutsch | Definition | ID |
|---|---|---|---|
| **No set piece** | Keine Standardsituation | No set piece preceded the goal. | `fb:setpiece.none` |
| **Free hit** | Freischlag | Goal from or after a free hit. | `fb:setpiece.free_hit` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Free hit, direct | Freischlag direkt | Free hit converted directly or with one touch. | `fb:setpiece.free_hit.direct` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Free hit, played | Freischlag ausgespielt | Free hit with a rehearsed variation over several passes. | `fb:setpiece.free_hit.played` |
| **Hit-in** | Einschlag | Goal after a hit-in from the side boards. | `fb:setpiece.hit_in` |
| **Face-off** | Bully | Goal directly after a won face-off. | `fb:setpiece.faceoff` |
| **Penalty shot** | Penalty | Penalty shot during regular playing time. | `fb:setpiece.penalty_shot` |
| **Shootout** | Penaltyschießen | Goal in a penalty shootout after the end of the game. | `fb:setpiece.shootout` |
| **Other set piece** | Sonstige Standardsituation | Other set piece. Please add a comment. | `fb:setpiece.other` |

<a id="turnover"></a>
### Turnover zone

Where the ball was won before the attack. Relevant for transition and pressing; otherwise fb:turnover.none.

_Asked only if Origin = Transition / counter attack, Forecheck / high press._

| Term | Deutsch | Definition | ID |
|---|---|---|---|
| **No turnover** | Kein Ballgewinn | The attack did not result from a turnover (e.g. own build-up, set piece). | `fb:turnover.none` |
| **Defensive third** | Eigenes Drittel | Ball won in the own third. | `fb:turnover.defensive` |
| **Middle third** | Mittelzone | Ball won in the middle third. | `fb:turnover.middle` |
| **Offensive third** | Angriffsdrittel | Ball won in the opponent third (football: high turnover). | `fb:turnover.offensive` |

<a id="turnover_action"></a>
### Turnover action

Action by which the scoring team won the ball. Complements the attribute turnover zone.

_Asked only if Origin = Transition / counter attack, Forecheck / high press._

| Term | Deutsch | Definition | ID |
|---|---|---|---|
| **No turnover** | Kein Ballgewinn | The attack did not result from a turnover in play (e.g. own build-up). | `fb:turnover_action.none` |
| **Restart** | Spielfortsetzung | Possession from a free hit, hit-in or face-off. | `fb:turnover_action.restart` |
| **Opponent loss of control** | Ballverlust Gegner | The opponent loses the ball without direct influence, e.g. a failed reception. | `fb:turnover_action.opponent_error` |
| **Interception** | Abgefangener Pass | An opponent pass is intercepted or cut off. | `fb:turnover_action.interception` |
| **Duel** | Zweikampf | Ball won in a direct duel. | `fb:turnover_action.duel` |
| **Blocked shot** | Geblockter Schuss | Ball won after blocking an opponent shot. | `fb:turnover_action.blocked_shot` |
| **Pressure** | Druck | Under pressure, the opponent misplaces a pass or loses the ball. | `fb:turnover_action.pressure` |
| **Steal** | Ball abgenommen | The ball is actively taken off the opponent's stick. | `fb:turnover_action.steal` |
| **First to the ball** | Erster am Ball | Ball won by reaching a loose ball first. | `fb:turnover_action.loose_ball` |
| **Goalkeeper** | Torhüter | Possession through a caught ball or throw-out by the own goalkeeper. | `fb:turnover_action.goalie` |
| **Other** | Sonstiger Ballgewinn | Other type. Please add a comment. | `fb:turnover_action.other` |


## The finish

<a id="pass"></a>
### Last pass

Type of the last pass before the shot.

_**required**_

| Term | Deutsch | Definition | ID |
|---|---|---|---|
| **Unassisted** | Ohne Vorlage | Individual action, no pass immediately before the shot. | `fb:pass.none` |
| **Royal road pass** | Querpass durch den Slot | Pass that crosses the imaginary centre line between the goals in front of the net and forces the goalkeeper to move laterally. | `fb:pass.royal_road` |
| **Cut-back** | Rückpass von der Grundlinie | Pass from the end line or goal line back into the area behind. | `fb:pass.cutback` |
| **Pass from behind the net** | Pass von hinter dem Tor | Pass from the area behind the goal to the front of the goal. | `fb:pass.behind_net` |
| **Through pass** | Steilpass | Pass into depth behind the defence, often before breakaways. | `fb:pass.through` |
| **Lateral pass** | Seitlicher Pass | Pass parallel to the end line without crossing the slot. | `fb:pass.lateral` |
| **Other pass** | Sonstige Vorlage | Other pass type. Please add a comment. | `fb:pass.other` |

<a id="shot"></a>
### Shot technique

Movement used to bring the ball towards the goal. Independent of the finishing situation (attribute finishing situation): a one-timer can, for example, be a slap shot or a wrist shot.

_**required**_

| Term | Deutsch | Definition | ID |
|---|---|---|---|
| **Slap shot** | Schlagschuss | Shot with a backswing in which the stick hits the ball from the swing. | `fb:shot.slap` |
| **Drag shot** | Schlenzer | The ball is carried on the blade without a backswing and accelerated by a pulling motion. | `fb:shot.drag` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Drag shot from curved run | Schlenzer aus dem Bogenlauf | Drag shot in which the shooter carries the ball in a curve on the blade and shoots out of this motion. A drag shot from a standing position counts here, as the ball is carried in a very short curve.<br>_Also: Sweeper_ | `fb:shot.drag.curve` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Drag shot from straight run | Schlenzer aus geradlinigem Lauf | Drag shot in which the shooter carries the ball in a straight line and shoots without a curve. | `fb:shot.drag.straight` |
| **Wrist shot** | Handgelenkschuss | The ball is shot briefly from the wrist, without a backswing and without carrying it for long. | `fb:shot.wrist` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Snap shot | Schneller Handgelenkschuss | Very short, explosive wrist shot, often directly after receiving the ball. | `fb:shot.wrist.snap` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Pure wrist shot | Klassischer Handgelenkschuss | Wrist shot with a short, controlled carry of the ball. | `fb:shot.wrist.pure` |
| **No shot motion** | Keine Schussbewegung | The ball goes in without an actual shot, e.g. deflected, poked in or placed with a zorro. | `fb:shot.none` |
| **Other technique** | Sonstige Schusstechnik | Other technique. Please add a comment. | `fb:shot.other` |

<a id="finish"></a>
### Finishing situation

Situation in which the goal is finished: from possession, directly from a pass, after a rebound, etc.

| Term | Deutsch | Definition | ID |
|---|---|---|---|
| **From possession** | Aus der Ballführung | Shot after receiving the ball or out of a dribble. | `fb:finish.controlled` |
| **One-timer** | Direktabnahme | The ball is converted directly from the pass without receiving it. | `fb:finish.one_timer` |
| **Volley** | Volley | The ball is converted out of the air. | `fb:finish.volley` |
| **Rebound** | Nachschuss | Conversion of a ball that has rebounded and become loose, whether off the goalkeeper, the post, a field player or the boards. | `fb:finish.rebound` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ After a save | Nach Torhüterparade | The ball rebounds off the goalkeeper after a save and is converted. | `fb:finish.rebound.goalie` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Off the post or crossbar | Nach Pfosten oder Latte | The ball rebounds off the post or crossbar and is converted. | `fb:finish.rebound.post` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ After a block | Nach Block | The ball rebounds off a field player, usually after a blocked shot, and is converted. | `fb:finish.rebound.block` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Off the boards | Nach Bande | The ball rebounds off the boards, for example after a shot wide of the goal, and is converted. | `fb:finish.rebound.board` |
| **Deflection / tip-in** | Ablenkung | An attacker deliberately redirects a shot or pass. A ball that first becomes loose and is then converted is a rebound. | `fb:finish.deflection` |
| **Deke** | Ausspielen | The goalkeeper is beaten with a feint and the ball is pushed into the goal. | `fb:finish.deke` |
| **Wraparound** | Ums Tor | The attacker goes around the goal and finishes from the side. | `fb:finish.wraparound` |
| **Airhook / Zorro** | Zorro | The ball is lifted on the blade from behind the goal and placed over the crossbar. | `fb:finish.zorro` |
| **Other** | Sonstige Abschlusssituation | Other situation. Please add a comment. | `fb:finish.other` |

<a id="zone"></a>
### Shot zone

Zone of the shot. Calculated from the raw coordinates shot_location if available.

| Term | Deutsch | Definition | ID |
|---|---|---|---|
| **Slot** | Slot | Central area directly in front of the goal (high-danger area). | `fb:zone.slot` |
| **Half-space** | Halbraum | Area beside the slot at medium distance. | `fb:zone.halfspace` |
| **Long range** | Distanz | Shot from a longer distance, central or from the half-space. | `fb:zone.distance` |
| **Sharp angle** | Spitzer Winkel | Shot from a sharp angle close to the end line. | `fb:zone.sharp_angle` |
| **Behind the goal** | Hinter dem Tor | Shot from the area behind the goal (e.g. zorro). | `fb:zone.behind_goal` |

<a id="pressure"></a>
### Defensive pressure

Pressure by defenders on the shooter at the moment of the shot.

| Term | Deutsch | Definition | ID |
|---|---|---|---|
| **No pressure** | Kein Druck | Nearest defender about 2 m or further away. | `fb:pressure.none` |
| **Small pressure** | Geringer Druck | One defender about 1 m away. | `fb:pressure.low` |
| **Moderate pressure** | Mittlerer Druck | One defender right at the shooter, disturbing the shot. | `fb:pressure.moderate` |
| **High pressure** | Hoher Druck | Two or more defenders right at the shooter. | `fb:pressure.high` |

<a id="tag"></a>
### Additional features

Freely combinable features (multi-select). An empty list means: checked, nothing applies. A missing field means: not captured.

_multiple choice_

| Term | Deutsch | Definition | ID |
|---|---|---|---|
| **Screen** | Sichtbehinderung | Players blocked the goalkeeper's view of the ball. | `fb:tag.screen` |
| **Defender deflection** | Abgefälscht durch Verteidiger | The ball was deflected directly and unstoppably into the goal by a defending player. If it rebounds and is converted afterwards, it is a rebound after a block. | `fb:tag.defender_deflection` |
| **Bad change (opponent)** | Wechselfehler Gegner | The goal happens during or because of a faulty line change by the opponent. | `fb:tag.bad_change` |
| **Breakaway** | Durchbruch | The attacker runs alone towards the goalkeeper. | `fb:tag.breakaway` |
| **Goalie out of position** | Torhüter außer Position | The goalkeeper was not in basic position (e.g. after a save, after leaving the crease). | `fb:tag.goalie_out` |
| **Empty net** | Ins leere Tor | The opponent's goal was empty when the goal was scored because the opponent had pulled its goalkeeper. Always set, also in addition to 5 on 6 or at even strength on court. | `fb:tag.empty_net` |
| **Own net empty** | Eigenes Tor leer | The scoring team played without a goalkeeper when scoring. Always set, also in addition to 6 on 5 or 6 on 4, or when a penalised team has pulled its goalkeeper despite the penalty. | `fb:tag.own_net_empty` |
| **Own goal** | Eigentor | The ball was put into their own goal by a defending player. | `fb:tag.own_goal` |
| **East-west movement** | Querbewegung (East-West) | The shooter moves across the goal before or while shooting, forcing the goalkeeper to shift. In ice hockey, east-west movement is one of the strongest factors for goals. A cross-slot pass is captured in the attribute last pass.<br>_Also: Lateral movement_ | `fb:tag.lateral_movement` |
| **Shot while rushing** | Abschluss aus dem Lauf | The shooter finishes at high running speed towards the goal. | `fb:tag.rush` |
| **Backhand** | Rückhand | Shot with the backhand side of the blade; combinable with any shot technique. | `fb:tag.backhand` |


## Goals against

<a id="cause"></a>
### Error cause (goal against)

Errors that led to the goal against, from the defending team's perspective. Multiple choice, because goals against often result from a chain of errors.

_multiple choice_

_Only for goals against._

| Term | Deutsch | Definition | ID |
|---|---|---|---|
| **No apparent error** | Kein erkennbarer Fehler | Goal against without a clear individual or tactical error. Not combined with other error causes. | `fb:cause.none` |
| **Turnover in build-up** | Ballverlust im Aufbau | Loss of possession in the own half during the build-up. | `fb:cause.turnover_buildup` |
| **Lost duel** | Verlorener Zweikampf | A decisive duel was lost. | `fb:cause.lost_duel` |
| **Marking error** | Zuordnungsfehler | An opponent was unmarked or a space was left open. | `fb:cause.marking` |
| **Bad change (own)** | Eigener Wechselfehler | Goal against during or because of an own faulty line change. | `fb:cause.bad_change` |
| **Goalie error** | Torhüterfehler | Stoppable shot that went in because of a goalkeeper error. | `fb:cause.goalie_error` |
| **Missed block** | Verpasster Block | A defender could have blocked the shot. | `fb:cause.missed_block` |
| **Weak pressure** | Zu wenig Druck | The opponent in possession was not put under sufficient pressure. | `fb:cause.weak_pressure` |
| **Poor ball protection** | Schwache Ballsicherung | The ball was lost due to insufficient shielding. | `fb:cause.ball_protection` |
| **Failed short pass** | Misslungener Kurzpass | A short pass does not arrive and starts the opponent's attack.<br>_Note: Distinction from fb:cause.turnover_buildup: this concept describes the action, turnover_buildup the phase of play._ | `fb:cause.failed_pass` |
| **Other cause** | Sonstige Ursache | Other cause. Please add a comment. | `fb:cause.other` |


<a id="profiles"></a>
## Tagging profiles

Which attributes a tool asks, and how deep.

- **Basic:** Only the required attributes at top level, plus what can be derived automatically. A few seconds per goal – for clubs and quick statistics.
- **Extended:** All levels of the required attributes, plus set piece, turnover zone, finishing situation, shot zone, additional features and error cause for goals against – for coaching and match analysis.
- **Detailed:** All attributes at all levels and all raw fields – for research and scouting.

| Attribute | Basic | Extended | Detailed |
|---|---|---|---|
| Strength state | top level | all levels | all levels |
| Game context | all levels | all levels | all levels |
| Origin | top level | all levels | all levels |
| Set piece | – | top level | all levels |
| Turnover zone | – | all levels | all levels |
| Turnover action | – | – | all levels |
| Last pass | top level | all levels | all levels |
| Shot technique | top level | all levels | all levels |
| Finishing situation | – | all levels | all levels |
| Shot zone | – | all levels | all levels |
| Defensive pressure | – | – | all levels |
| Additional features | – | all levels | all levels |
| Error cause (goal against) | – | all levels | all levels |

<a id="raw-fields"></a>
## Raw fields

Measurable values from which categories are calculated.

- **`pass_count`** – Passes in opponent half: Number of passes by the attacking team in the opponent half before the goal. Basis for fb:origin.organised.direct and fb:origin.organised.set_offense.
- **`shot_location`** – Shot location: Shot coordinates in metres: x = 0 at the own end line to 40 at the opponent's, y = 0 to 20 from left to right in the direction of attack. Basis for the attribute shot zone.
- **`time_to_goal_s`** – Time from turnover to goal: Seconds between winning the ball and the goal. KIHU uses the thresholds 3, 6, 10 and 30 seconds.
- **`players_involved`** – Players involved: Number of distinct players of the scoring team touching the ball from the turnover to the goal, including the scorer.

---
_Generated from `vocabulary/floorball-goals.json` – please do not edit by hand._
