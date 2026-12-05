# Open Floorball Vocabulary – v0.4.0

Easier to browse: the [interactive term browser](https://jarse32.github.io/Open-Floorball-Vocabulary/?lang=sv).

Other languages: [English](terms.md) · [Deutsch](begriffe.md) · [Suomi](terms.fi.md) · [Čeština](terms.cs.md)

Modules: **Mål** · [Skott](shots.sv.md)

Controlled vocabulary for describing goals in floorball, organised in attributes.

⚠️ **Draft translation.** These labels have not been reviewed by native floorball experts yet. Definitions are shown in English. [Help improve them](../../../issues/new/choose).

## Contents

- **Spelsituation:** [Spelstyrka](#strength) · [Matchsammanhang](#context)
- **Hur anfallet började:** [Ursprung](#origin) · [Fast situation](#setpiece) · [Zon för bollvinst](#turnover) · [Typ av bollvinst](#turnover_action)
- **Avslutet:** [Sista passning](#pass) · [Skotteknik](#shot) · [Avslutningssituation](#finish) · [Skottzon](#zone) · [Defensiv press](#pressure) · [Ytterligare kännetecken](#tag)
- **Insläppta mål:** [Felorsak (insläppt mål)](#cause)
- [Tagging profiles](#profiles) · [Raw fields](#raw-fields)


## Spelsituation

<a id="strength"></a>
### Spelstyrka

Number of field players on court from the scoring team's perspective, whether it results from penalties or a pulled goalkeeper. Whether a goal was empty is captured by the additional features “empty net” and “own net empty”. Largely derivable from penalty data in league systems such as the German Saisonmanager.

_derivable from league data_

| Term | English | Definition | ID |
|---|---|---|---|
| **Lika antal** | Even strength | Both teams have the same number of field players on court. Whether a goal is empty is captured by the additional features. | `fb:strength.even` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 5 mot 5 | 5 on 5 | Regular even strength. | `fb:strength.even.5v5` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 4 mot 4 | 4 on 4 | Even strength due to one penalty on each team. | `fb:strength.even.4v4` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 3 mot 3 | 3 on 3 | Even strength due to two penalties on each team. | `fb:strength.even.3v3` |
| **Powerplay** | Power play | The scoring team has more field players on court than the opponent, due to an opponent penalty or its own pulled goalkeeper. | `fb:strength.pp` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 5 mot 4 | 5 on 4 | Single power play. | `fb:strength.pp.5v4` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 5 mot 3 | 5 on 3 | Double power play. | `fb:strength.pp.5v3` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 4 mot 3 | 4 on 3 | Power play with penalties on both teams. | `fb:strength.pp.4v3` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 6 mot 5 | 6 on 5 | Special case of power play: the scoring team has pulled its own goalkeeper for a sixth field player, leaving its own goal empty.<br>_Also: Extra attacker_ | `fb:strength.pp.6v5` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 6 mot 4 | 6 on 4 | Special case of power play: opponent penalty plus own goalkeeper pulled for a sixth field player.<br>_Also: Power play with extra attacker_ | `fb:strength.pp.6v4` |
| **Boxplay** | Shorthanded | The scoring team has fewer field players on court than the opponent, due to its own penalty or because the opponent has pulled its goalkeeper. | `fb:strength.sh` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 4 mot 5 | 4 on 5 | Single short-handed situation. | `fb:strength.sh.4v5` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 3 mot 5 | 3 on 5 | Double short-handed situation. | `fb:strength.sh.3v5` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 3 mot 4 | 3 on 4 | Short-handed with penalties on both teams. | `fb:strength.sh.3v4` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 5 mot 6 (tom bur) | 5 on 6 (empty net) | Special case of short-handed play: the opponent has pulled its goalkeeper for a sixth field player and the goal is scored into the empty net.<br>_Also: Empty net_ | `fb:strength.sh.5v6` |

<a id="context"></a>
### Matchsammanhang

Significance of the goal for the score. Fully derivable from league data, do not tag.

_derivable from league data_

| Term | English | Definition | ID |
|---|---|---|---|
| **Kvittering** | Equalizer | Goal that ties the game. | `fb:context.equalizer` |
| **Ledningsmål** | Go-ahead goal | Goal that gives the lead from a tie. | `fb:context.go_ahead` |
| **Utökad ledning** | Extends lead | Goal while already leading. | `fb:context.extend_lead` |
| **Reducering** | Reduces deficit | Goal while trailing, without tying the game. | `fb:context.reduce_deficit` |
| **Matchvinnande mål** | Game-winning goal | The goal after which the winning team stayed ahead until the end (ice hockey definition: GWG). | `fb:context.game_winning` |


## Hur anfallet började

<a id="origin"></a>
### Ursprung

How the attack that led to the goal developed.

_**required**_

| Term | English | Definition | ID |
|---|---|---|---|
| **Organiserat anfall** | Organised attack | Structured attack against a set defence. Parent concept for direct attack and set offense. | `fb:origin.organised` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Direktanfall | Direct attack | Attack against a set defence with at most 2 passes in the opponent half. Derivable from the raw field pass_count (threshold: <= 2). | `fb:origin.organised.direct` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Positionsanfall | Set offense | Attack against a set defence with more than 2 passes in the opponent half (ice hockey: cycle). Derivable from the raw field pass_count (threshold: > 2). | `fb:origin.organised.set_offense` |
| **Snabbt anfall** | Fast attack | Quick attack from the own half against a defence that is already set. | `fb:origin.fast_attack` |
| **Kontring** | Transition / counter attack | Quick attack immediately after winning the ball, before the opponent has organised its defence. | `fb:origin.transition` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Omställning | Turnaround | Attack straight at goal directly after a turnover, often with an immediate shot, without numerical advantage in the attacking situation. | `fb:origin.transition.turnaround` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Kontring i numerärt överläge | Counter attack | Quick attack after a turnover with numerical advantage in the attacking situation (1-0, 2-1, 3-2). | `fb:origin.transition.counter` |
| **Efter press** | Forecheck / high press | Goal after winning the ball through pressing in the opponent half. | `fb:origin.pressing` |
| **Efter fast situation** | Set piece | Goal directly from a set piece; details in the attribute set piece. | `fb:origin.set_piece` |
| **Annat ursprung** | Other origin | None of the categories fits. Please add a comment. | `fb:origin.other` |

<a id="setpiece"></a>
### Fast situation

Whether and which set piece directly preceded the goal. Only meaningful if origin = fb:origin.set_piece; otherwise fb:setpiece.none.

_Asked only if Ursprung = Efter fast situation._

| Term | English | Definition | ID |
|---|---|---|---|
| **Ingen fast situation** | No set piece | No set piece preceded the goal. | `fb:setpiece.none` |
| **Frislag** | Free hit | Goal from or after a free hit. | `fb:setpiece.free_hit` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Frislag, direkt | Free hit, direct | Free hit converted directly or with one touch. | `fb:setpiece.free_hit.direct` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Frislag, inövad variant | Free hit, played | Free hit with a rehearsed variation over several passes. | `fb:setpiece.free_hit.played` |
| **Inslag** | Hit-in | Goal after a hit-in from the side boards. | `fb:setpiece.hit_in` |
| **Tekning** | Face-off | Goal directly after a won face-off. | `fb:setpiece.faceoff` |
| **Straffslag** | Penalty shot | Penalty shot during regular playing time. | `fb:setpiece.penalty_shot` |
| **Straffläggning** | Shootout | Goal in a penalty shootout after the end of the game. | `fb:setpiece.shootout` |
| **Annan fast situation** | Other set piece | Other set piece. Please add a comment. | `fb:setpiece.other` |

<a id="turnover"></a>
### Zon för bollvinst

Where the ball was won before the attack. Relevant for transition and pressing; otherwise fb:turnover.none.

_Asked only if Ursprung = Kontring, Efter press._

| Term | English | Definition | ID |
|---|---|---|---|
| **Ingen bollvinst** | No turnover | The attack did not result from a turnover (e.g. own build-up, set piece). | `fb:turnover.none` |
| **Egen tredjedel** | Defensive third | Ball won in the own third. | `fb:turnover.defensive` |
| **Mittzon** | Middle third | Ball won in the middle third. | `fb:turnover.middle` |
| **Anfallstredjedel** | Offensive third | Ball won in the opponent third (football: high turnover). | `fb:turnover.offensive` |

<a id="turnover_action"></a>
### Typ av bollvinst

Action by which the scoring team won the ball. Complements the attribute turnover zone.

_Asked only if Ursprung = Kontring, Efter press._

| Term | English | Definition | ID |
|---|---|---|---|
| **Ingen bollvinst** | No turnover | The attack did not result from a turnover in play (e.g. own build-up). | `fb:turnover_action.none` |
| **Spelstart** | Restart | Possession from a free hit, hit-in or face-off. | `fb:turnover_action.restart` |
| **Motståndarens bolltapp** | Opponent loss of control | The opponent loses the ball without direct influence, e.g. a failed reception. | `fb:turnover_action.opponent_error` |
| **Brytning** | Interception | An opponent pass is intercepted or cut off. | `fb:turnover_action.interception` |
| **Närkamp** | Duel | Ball won in a direct duel. | `fb:turnover_action.duel` |
| **Blockerat skott** | Blocked shot | Ball won after blocking an opponent shot. | `fb:turnover_action.blocked_shot` |
| **Press** | Pressure | Under pressure, the opponent misplaces a pass or loses the ball. | `fb:turnover_action.pressure` |
| **Bollen tagen** | Steal | The ball is actively taken off the opponent's stick. | `fb:turnover_action.steal` |
| **Först på bollen** | First to the ball | Ball won by reaching a loose ball first. | `fb:turnover_action.loose_ball` |
| **Målvakt** | Goalkeeper | Possession through a caught ball or throw-out by the own goalkeeper. | `fb:turnover_action.goalie` |
| **Annan bollvinst** | Other | Other type. Please add a comment. | `fb:turnover_action.other` |


## Avslutet

<a id="pass"></a>
### Sista passning

Type of the last pass before the shot.

_**required**_

| Term | English | Definition | ID |
|---|---|---|---|
| **Utan passning** | Unassisted | Individual action, no pass immediately before the shot. | `fb:pass.none` |
| **Tvärpassning genom slottet** | Royal road pass | Pass that crosses the imaginary centre line between the goals in front of the net and forces the goalkeeper to move laterally. | `fb:pass.royal_road` |
| **Inspel bakåt från kortlinjen** | Cut-back | Pass from the end line or goal line back into the area behind. | `fb:pass.cutback` |
| **Passning bakom målet** | Pass from behind the net | Pass from the area behind the goal to the front of the goal. | `fb:pass.behind_net` |
| **Djupledspassning** | Through pass | Pass into depth behind the defence, often before breakaways. | `fb:pass.through` |
| **Sidledspassning** | Lateral pass | Pass parallel to the end line without crossing the slot. | `fb:pass.lateral` |
| **Annan passning** | Other pass | Other pass type. Please add a comment. | `fb:pass.other` |

<a id="shot"></a>
### Skotteknik

Movement used to bring the ball towards the goal. Independent of the finishing situation (attribute finishing situation): a one-timer can, for example, be a slap shot or a wrist shot.

_**required**_

| Term | English | Definition | ID |
|---|---|---|---|
| **Slagskott** | Slap shot | Shot with a backswing in which the stick hits the ball from the swing. | `fb:shot.slap` |
| **Dragskott** | Drag shot | The ball is carried on the blade without a backswing and accelerated by a pulling motion. | `fb:shot.drag` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Dragskott ur båge | Drag shot from curved run | Drag shot in which the shooter carries the ball in a curve on the blade and shoots out of this motion. A drag shot from a standing position counts here, as the ball is carried in a very short curve.<br>_Also: Sweeper_ | `fb:shot.drag.curve` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Dragskott ur rak löpning | Drag shot from straight run | Drag shot in which the shooter carries the ball in a straight line and shoots without a curve. | `fb:shot.drag.straight` |
| **Handledsskott** | Wrist shot | The ball is shot briefly from the wrist, without a backswing and without carrying it for long. | `fb:shot.wrist` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Snabbt handledsskott | Snap shot | Very short, explosive wrist shot, often directly after receiving the ball. | `fb:shot.wrist.snap` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Klassiskt handledsskott | Pure wrist shot | Wrist shot with a short, controlled carry of the ball. | `fb:shot.wrist.pure` |
| **Ingen skottrörelse** | No shot motion | The ball goes in without an actual shot, e.g. deflected, poked in or placed with a zorro. | `fb:shot.none` |
| **Annan skotteknik** | Other technique | Other technique. Please add a comment. | `fb:shot.other` |

<a id="finish"></a>
### Avslutningssituation

Situation in which the goal is finished: from possession, directly from a pass, after a rebound, etc.

| Term | English | Definition | ID |
|---|---|---|---|
| **Ur bollinnehav** | From possession | Shot after receiving the ball or out of a dribble. | `fb:finish.controlled` |
| **Direktskott** | One-timer | The ball is converted directly from the pass without receiving it. | `fb:finish.one_timer` |
| **Volley** | Volley | The ball is converted out of the air. | `fb:finish.volley` |
| **Retur** | Rebound | Conversion of a ball that has rebounded and become loose, whether off the goalkeeper, the post, a field player or the boards. | `fb:finish.rebound` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Retur efter räddning | After a save | The ball rebounds off the goalkeeper after a save and is converted. | `fb:finish.rebound.goalie` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Retur från stolpe eller ribba | Off the post or crossbar | The ball rebounds off the post or crossbar and is converted. | `fb:finish.rebound.post` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Retur efter blockering | After a block | The ball rebounds off a field player, usually after a blocked shot, and is converted. | `fb:finish.rebound.block` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Retur från sargen | Off the boards | The ball rebounds off the boards, for example after a shot wide of the goal, and is converted. | `fb:finish.rebound.board` |
| **Styrning** | Deflection / tip-in | An attacker deliberately redirects a shot or pass. A ball that first becomes loose and is then converted is a rebound. | `fb:finish.deflection` |
| **Finta målvakten** | Deke | The goalkeeper is beaten with a feint and the ball is pushed into the goal. | `fb:finish.deke` |
| **Runt målet** | Wraparound | The attacker goes around the goal and finishes from the side. | `fb:finish.wraparound` |
| **Zorro** | Airhook / Zorro | The ball is lifted on the blade from behind the goal and placed over the crossbar. | `fb:finish.zorro` |
| **Annan avslutningssituation** | Other | Other situation. Please add a comment. | `fb:finish.other` |

<a id="zone"></a>
### Skottzon

Zone of the shot. Calculated from the raw coordinates shot_location if available.

| Term | English | Definition | ID |
|---|---|---|---|
| **Slottet** | Slot | Central area directly in front of the goal (high-danger area). | `fb:zone.slot` |
| **Halvyta** | Half-space | Area beside the slot at medium distance. | `fb:zone.halfspace` |
| **Distans** | Long range | Shot from a longer distance, central or from the half-space. | `fb:zone.distance` |
| **Snäv vinkel** | Sharp angle | Shot from a sharp angle close to the end line. | `fb:zone.sharp_angle` |
| **Bakom målet** | Behind the goal | Shot from the area behind the goal (e.g. zorro). | `fb:zone.behind_goal` |

<a id="pressure"></a>
### Defensiv press

Pressure by defenders on the shooter at the moment of the shot.

| Term | English | Definition | ID |
|---|---|---|---|
| **Ingen press** | No pressure | Nearest defender about 2 m or further away. | `fb:pressure.none` |
| **Lite press** | Small pressure | One defender about 1 m away. | `fb:pressure.low` |
| **Måttlig press** | Moderate pressure | One defender right at the shooter, disturbing the shot. | `fb:pressure.moderate` |
| **Hög press** | High pressure | Two or more defenders right at the shooter. | `fb:pressure.high` |

<a id="tag"></a>
### Ytterligare kännetecken

Freely combinable features (multi-select). An empty list means: checked, nothing applies. A missing field means: not captured.

_multiple choice_

| Term | English | Definition | ID |
|---|---|---|---|
| **Skymning** | Screen | Players blocked the goalkeeper's view of the ball. | `fb:tag.screen` |
| **Styrd av försvarare** | Defender deflection | The ball was deflected directly and unstoppably into the goal by a defending player. If it rebounds and is converted afterwards, it is a rebound after a block. | `fb:tag.defender_deflection` |
| **Felbyte motståndare** | Bad change (opponent) | The goal happens during or because of a faulty line change by the opponent. | `fb:tag.bad_change` |
| **Friläge** | Breakaway | The attacker runs alone towards the goalkeeper. | `fb:tag.breakaway` |
| **Målvakt ur position** | Goalie out of position | The goalkeeper was not in basic position (e.g. after a save, after leaving the crease). | `fb:tag.goalie_out` |
| **I tom bur** | Empty net | The opponent's goal was empty when the goal was scored because the opponent had pulled its goalkeeper. Always set, also in addition to 5 on 6 or at even strength on court. | `fb:tag.empty_net` |
| **Egen bur tom** | Own net empty | The scoring team played without a goalkeeper when scoring. Always set, also in addition to 6 on 5 or 6 on 4, or when a penalised team has pulled its goalkeeper despite the penalty. | `fb:tag.own_net_empty` |
| **Självmål** | Own goal | The ball was put into their own goal by a defending player. | `fb:tag.own_goal` |
| **Sidledsrörelse (east-west)** | East-west movement | The shooter moves across the goal before or while shooting, forcing the goalkeeper to shift. In ice hockey, east-west movement is one of the strongest factors for goals. A cross-slot pass is captured in the attribute last pass.<br>_Also: Lateral movement_ | `fb:tag.lateral_movement` |
| **Skott i fart** | Shot while rushing | The shooter finishes at high running speed towards the goal. | `fb:tag.rush` |
| **Backhand** | Backhand | Shot with the backhand side of the blade; combinable with any shot technique. | `fb:tag.backhand` |


## Insläppta mål

<a id="cause"></a>
### Felorsak (insläppt mål)

Errors that led to the goal against, from the defending team's perspective. Multiple choice, because goals against often result from a chain of errors.

_multiple choice_

_Only for goals against._

| Term | English | Definition | ID |
|---|---|---|---|
| **Inget tydligt fel** | No apparent error | Goal against without a clear individual or tactical error. Not combined with other error causes. | `fb:cause.none` |
| **Bolltapp i uppspelet** | Turnover in build-up | Loss of possession in the own half during the build-up. | `fb:cause.turnover_buildup` |
| **Förlorad närkamp** | Lost duel | A decisive duel was lost. | `fb:cause.lost_duel` |
| **Markeringsfel** | Marking error | An opponent was unmarked or a space was left open. | `fb:cause.marking` |
| **Eget felbyte** | Bad change (own) | Goal against during or because of an own faulty line change. | `fb:cause.bad_change` |
| **Målvaktsmisstag** | Goalie error | Stoppable shot that went in because of a goalkeeper error. | `fb:cause.goalie_error` |
| **Missad blockering** | Missed block | A defender could have blocked the shot. | `fb:cause.missed_block` |
| **För lite press** | Weak pressure | The opponent in possession was not put under sufficient pressure. | `fb:cause.weak_pressure` |
| **Svagt bollskydd** | Poor ball protection | The ball was lost due to insufficient shielding. | `fb:cause.ball_protection` |
| **Misslyckad kort passning** | Failed short pass | A short pass does not arrive and starts the opponent's attack.<br>_Note: Distinction from fb:cause.turnover_buildup: this concept describes the action, turnover_buildup the phase of play._ | `fb:cause.failed_pass` |
| **Annan orsak** | Other cause | Other cause. Please add a comment. | `fb:cause.other` |


<a id="profiles"></a>
## Tagging profiles

Which attributes a tool asks, and how deep.

- **Bas:** Only the required attributes at top level, plus what can be derived automatically. A few seconds per goal – for clubs and quick statistics.
- **Utökad:** All levels of the required attributes, plus set piece, turnover zone, finishing situation, shot zone, additional features and error cause for goals against – for coaching and match analysis.
- **Detaljerad:** All attributes at all levels and all raw fields – for research and scouting.

| Attribute | Bas | Utökad | Detaljerad |
|---|---|---|---|
| Spelstyrka | top level | all levels | all levels |
| Matchsammanhang | all levels | all levels | all levels |
| Ursprung | top level | all levels | all levels |
| Fast situation | – | top level | all levels |
| Zon för bollvinst | – | all levels | all levels |
| Typ av bollvinst | – | – | all levels |
| Sista passning | top level | all levels | all levels |
| Skotteknik | top level | all levels | all levels |
| Avslutningssituation | – | all levels | all levels |
| Skottzon | – | all levels | all levels |
| Defensiv press | – | – | all levels |
| Ytterligare kännetecken | – | all levels | all levels |
| Felorsak (insläppt mål) | – | all levels | all levels |

<a id="raw-fields"></a>
## Raw fields

Measurable values from which categories are calculated.

- **`pass_count`** – Passes in opponent half: Number of passes by the attacking team in the opponent half before the goal. Basis for fb:origin.organised.direct and fb:origin.organised.set_offense.
- **`shot_location`** – Shot location: Shot coordinates in metres: x = 0 at the own end line to 40 at the opponent's, y = 0 to 20 from left to right in the direction of attack. Basis for the attribute shot zone.
- **`time_to_goal_s`** – Time from turnover to goal: Seconds between winning the ball and the goal. KIHU uses the thresholds 3, 6, 10 and 30 seconds.
- **`players_involved`** – Players involved: Number of distinct players of the scoring team touching the ball from the turnover to the goal, including the scorer.

---
_Generated from `vocabulary/floorball-goals.json` – please do not edit by hand._
