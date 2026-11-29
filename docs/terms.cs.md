# Open Floorball Vocabulary – Version 0.1.0

> This page is generated automatically from `vocabulary/floorball-goals.json`. Please do not edit it by hand.

Other languages: [English](terms.md) · [Deutsch](begriffe.md) · [Svenska](terms.sv.md) · [Suomi](terms.fi.md)

⚠️ **Draft translation.** The labels in this language have not been reviewed by native floorball experts yet. Definitions are shown in English. Corrections are very welcome: [open a translation issue](../../../issues/new/choose).

Controlled vocabulary for describing goals in floorball, organised in facets.

## Facets

| Facet | Selection | Required | Derivable |
|---|---|---|---|
| [Početní stav](#strength) | single | – | yes |
| [Vznik útoku](#origin) | single | yes | – |
| [Standardní situace](#setpiece) | single | – | – |
| [Pásmo zisku míčku](#turnover) | single | – | – |
| [Technika střely](#shot) | single | yes | – |
| [Situace zakončení](#finish) | single | – | – |
| [Poslední přihrávka](#pass) | single | yes | – |
| [Pásmo střely](#zone) | single | – | yes |
| [Doplňující znaky](#tag) | multiple | – | – |
| [Kontext zápasu](#context) | single | – | yes |
| [Příčina chyby (inkasovaný gól)](#cause) | single | – | – |
| [Způsob zisku míčku](#turnover_action) | single | – | – |
| [Obranný tlak](#pressure) | single | – | – |

## Tagging profiles

Which facets a tagging tool asks for, and how deep. All profiles use the same vocabulary, so their data can be analysed together at the shared level.

- **Základní**: Quick tagging for clubs: only the required facets at top level, plus what can be derived automatically. A few seconds per goal. Raw fields: –
- **Trenér**: For coaching: all levels of the required facets, plus set piece, turnover zone, finishing situation, shot zone, additional features and error cause for goals against. Raw fields: `pass_count`
- **Analýza**: Full analysis, e.g. for research or scouting: all facets at all levels and all raw fields. Raw fields: `pass_count`, `shot_location`, `time_to_goal_s`, `players_involved`

| Facet | Základní | Trenér | Analýza |
|---|---|---|---|
| Početní stav | top level | all levels | all levels |
| Vznik útoku | top level | all levels | all levels |
| Standardní situace | – | top level | all levels |
| Pásmo zisku míčku | – | all levels | all levels |
| Technika střely | top level | all levels | all levels |
| Situace zakončení | – | all levels | all levels |
| Poslední přihrávka | top level | all levels | all levels |
| Pásmo střely | – | all levels | all levels |
| Doplňující znaky | – | all levels | all levels |
| Kontext zápasu | all levels | all levels | all levels |
| Příčina chyby (inkasovaný gól) | – | all levels | all levels |
| Způsob zisku míčku | – | – | all levels |
| Obranný tlak | – | – | all levels |

## Raw fields

Measurable values from which categories are calculated. Thresholds may change, raw data stays valid.

- **`pass_count`** (integer) – Passes in opponent half: Number of passes by the attacking team in the opponent half before the goal. Basis for fb:origin.organised.direct and fb:origin.organised.set_offense.
- **`shot_location`** (point) – Shot location: Shot coordinates in metres: x = 0 at the own end line to 40 at the opponent's, y = 0 to 20 from left to right in the direction of attack. Basis for the facet zone.
- **`time_to_goal_s`** (number) – Time from turnover to goal: Seconds between winning the ball and the goal. KIHU uses the thresholds 3, 6, 10 and 30 seconds.
- **`players_involved`** (integer) – Players involved: Number of distinct players of the scoring team touching the ball from the turnover to the goal, including the scorer.

<a id="strength"></a>
## Početní stav (Strength state)

Number of field players on court from the scoring team's perspective, whether it results from penalties or a pulled goalkeeper. Whether a goal was empty is captured by the additional features “empty net” and “own net empty”. Largely derivable from penalty data in league systems such as the German Saisonmanager.

- **Vyrovnaný stav** · _Even strength_ · `fb:strength.even`  
  Both teams have the same number of field players and a goalkeeper in goal.  
  - **5 na 5** · _5 on 5_ · `fb:strength.even.5v5`  
    Regular even strength.  
    ↔ KIHU2016: “5v5 (special situations overview)” (exactMatch)  
  - **4 na 4** · _4 on 4_ · `fb:strength.even.4v4`  
    Even strength due to one penalty on each team.  
  - **3 na 3** · _3 on 3_ · `fb:strength.even.3v3`  
    Even strength due to two penalties on each team.  
- **Přesilovka** · _Power play_ · `fb:strength.pp`  
  The scoring team has more field players on court than the opponent, due to an opponent penalty or its own pulled goalkeeper.  
  ↔ KIHU2016: “Power play” (narrowMatch)  
  - **5 na 4** · _5 on 4_ · `fb:strength.pp.5v4`  
    Single power play.  
  - **5 na 3** · _5 on 3_ · `fb:strength.pp.5v3`  
    Double power play.  
  - **4 na 3** · _4 on 3_ · `fb:strength.pp.4v3`  
    Power play with penalties on both teams.  
  - **6 na 5** · _6 on 5_ · `fb:strength.pp.6v5`  
    Special case of power play: the scoring team has pulled its own goalkeeper for a sixth field player, leaving its own goal empty.  
    _Also: Extra attacker_  
    ↔ KIHU2016: “Without goalkeeper” (broadMatch)  
  - **6 na 4** · _6 on 4_ · `fb:strength.pp.6v4`  
    Special case of power play: opponent penalty plus own goalkeeper pulled for a sixth field player.  
    _Also: Power play with extra attacker_  
    ↔ KIHU2016: “Without goalkeeper” (broadMatch)  
- **Oslabení** · _Shorthanded_ · `fb:strength.sh`  
  The scoring team has fewer field players on court than the opponent, due to its own penalty or because the opponent has pulled its goalkeeper.  
  ↔ KIHU2016: “Short-handed” (narrowMatch)  
  - **4 na 5** · _4 on 5_ · `fb:strength.sh.4v5`  
    Single short-handed situation.  
  - **3 na 5** · _3 on 5_ · `fb:strength.sh.3v5`  
    Double short-handed situation.  
  - **3 na 4** · _3 on 4_ · `fb:strength.sh.3v4`  
    Short-handed with penalties on both teams.  
  - **5 na 6 (prázdná branka)** · _5 on 6 (empty net)_ · `fb:strength.sh.5v6`  
    Special case of short-handed play: the opponent has pulled its goalkeeper for a sixth field player and the goal is scored into the empty net.  
    _Also: Empty net_  
    ↔ KIHU2016: “Without goalkeeper” (broadMatch)  

<a id="origin"></a>
## Vznik útoku (Origin)

How the attack that led to the goal developed.

- **Postupný útok** · _Organised attack_ · `fb:origin.organised`  
  Structured attack against a set defence. Parent concept for direct attack and set offense.  
  ↔ KIHU2016: “Organised attack” (exactMatch)  
  - **Přímý útok** · _Direct attack_ · `fb:origin.organised.direct`  
    Attack against a set defence with at most 2 passes in the opponent half. Derivable from the raw field pass_count (threshold: <= 2).  
  - **Poziční útok** · _Set offense_ · `fb:origin.organised.set_offense`  
    Attack against a set defence with more than 2 passes in the opponent half (ice hockey: cycle). Derivable from the raw field pass_count (threshold: > 2).  
- **Rychlý útok** · _Fast attack_ · `fb:origin.fast_attack`  
  Quick attack from the own half against a defence that is already set.  
  ↔ KIHU2016: “Fast attack” (exactMatch)  
- **Protiútok** · _Transition / counter attack_ · `fb:origin.transition`  
  Quick attack immediately after winning the ball, before the opponent has organised its defence.  
  - **Rychlý obrat** · _Turnaround_ · `fb:origin.transition.turnaround`  
    Attack straight at goal directly after a turnover, often with an immediate shot, without numerical advantage in the attacking situation.  
    ↔ KIHU2016: “Turnaround” (exactMatch)  
  - **Protiútok v přečíslení** · _Counter attack_ · `fb:origin.transition.counter`  
    Quick attack after a turnover with numerical advantage in the attacking situation (1-0, 2-1, 3-2).  
    ↔ KIHU2016: “Counter attack” (exactMatch)  
- **Po napadání** · _Forecheck / high press_ · `fb:origin.pressing`  
  Goal after winning the ball through pressing in the opponent half.  
  ↔ KIHU2016: “Turnaround / Counter attack + turnover zone: offensive” (relatedMatch)  
- **Ze standardní situace** · _Set piece_ · `fb:origin.set_piece`  
  Goal directly from a set piece; details in the facet setpiece.  
- **Jiný vznik** · _Other origin_ · `fb:origin.other`  
  None of the categories fits. Please add a comment.  

<a id="setpiece"></a>
## Standardní situace (Set piece)

Whether and which set piece directly preceded the goal. Only meaningful if origin = fb:origin.set_piece; otherwise fb:setpiece.none.

_Asked only if Vznik útoku = Ze standardní situace._

- **Bez standardní situace** · _No set piece_ · `fb:setpiece.none`  
  No set piece preceded the goal.  
- **Volný úder** · _Free hit_ · `fb:setpiece.free_hit`  
  Goal from or after a free hit.  
  ↔ KIHU2016: “Free hit” (exactMatch)  
  - **Volný úder přímo** · _Free hit, direct_ · `fb:setpiece.free_hit.direct`  
    Free hit converted directly or with one touch.  
  - **Volný úder, nacvičená varianta** · _Free hit, played_ · `fb:setpiece.free_hit.played`  
    Free hit with a rehearsed variation over several passes.  
- **Rozehrání** · _Hit-in_ · `fb:setpiece.hit_in`  
  Goal after a hit-in from the side boards.  
  ↔ KIHU2016: “Hit-in” (exactMatch)  
- **Buly** · _Face-off_ · `fb:setpiece.faceoff`  
  Goal directly after a won face-off.  
- **Trestné střílení** · _Penalty shot_ · `fb:setpiece.penalty_shot`  
  Penalty shot during regular playing time.  
  ↔ KIHU2016: “Penalty shot” (exactMatch)  
- **Samostatné nájezdy** · _Shootout_ · `fb:setpiece.shootout`  
  Goal in a penalty shootout after the end of the game.  
- **Jiná standardní situace** · _Other set piece_ · `fb:setpiece.other`  
  Other set piece. Please add a comment.  

<a id="turnover"></a>
## Pásmo zisku míčku (Turnover zone)

Where the ball was won before the attack. Relevant for transition and pressing; otherwise fb:turnover.none.

_Asked only if Vznik útoku = Protiútok, Po napadání._

- **Bez zisku míčku** · _No turnover_ · `fb:turnover.none`  
  The attack did not result from a turnover (e.g. own build-up, set piece).  
- **Obranná třetina** · _Defensive third_ · `fb:turnover.defensive`  
  Ball won in the own third.  
  ↔ KIHU2016: “Defensive zone” (exactMatch)  
- **Střední pásmo** · _Middle third_ · `fb:turnover.middle`  
  Ball won in the middle third.  
  ↔ KIHU2016: “Neutral zone” (exactMatch)  
- **Útočná třetina** · _Offensive third_ · `fb:turnover.offensive`  
  Ball won in the opponent third (football: high turnover).  
  ↔ KIHU2016: “Offensive zone” (exactMatch)  

<a id="shot"></a>
## Technika střely (Shot technique)

Movement used to bring the ball towards the goal. Independent of the finishing situation (facet finish): a one-timer can, for example, be a slap shot or a wrist shot.

- **Střela golfem** · _Slap shot_ · `fb:shot.slap`  
  Shot with a backswing in which the stick hits the ball from the swing.  
  ↔ KIHU2016: “Slap shot” (exactMatch)  
- **Střela tahem** · _Drag shot_ · `fb:shot.drag`  
  The ball is carried on the blade without a backswing and accelerated by a pulling motion.  
  ↔ KIHU2016: “Drag shot” (narrowMatch)  
  ↔ KIHU2016: “Sweeper” (narrowMatch)  
  - **Střela tahem z oblouku** · _Drag shot from curved run_ · `fb:shot.drag.curve`  
    Drag shot in which the shooter carries the ball in a curve on the blade and shoots out of this motion. A drag shot from a standing position counts here, as the ball is carried in a very short curve.  
    _Also: Sweeper_  
    ↔ KIHU2016: “Sweeper” (exactMatch)  
  - **Střela tahem z přímého pohybu** · _Drag shot from straight run_ · `fb:shot.drag.straight`  
    Drag shot in which the shooter carries the ball in a straight line and shoots without a curve.  
    ↔ KIHU2016: “Drag shot” (closeMatch)  
- **Střela zápěstím** · _Wrist shot_ · `fb:shot.wrist`  
  The ball is shot briefly from the wrist, without a backswing and without carrying it for long.  
  - **Rychlá střela zápěstím** · _Snap shot_ · `fb:shot.wrist.snap`  
    Very short, explosive wrist shot, often directly after receiving the ball.  
    ↔ KIHU2016: “Fast wrist / snap shot” (exactMatch)  
  - **Klasická střela zápěstím** · _Pure wrist shot_ · `fb:shot.wrist.pure`  
    Wrist shot with a short, controlled carry of the ball.  
    ↔ KIHU2016: “Pure wrist shot” (exactMatch)  
- **Bez střeleckého pohybu** · _No shot motion_ · `fb:shot.none`  
  The ball goes in without an actual shot, e.g. deflected, poked in or placed with a zorro.  
- **Jiná technika střely** · _Other technique_ · `fb:shot.other`  
  Other technique. Please add a comment.  

<a id="finish"></a>
## Situace zakončení (Finishing situation)

Situation in which the goal is finished: from possession, directly from a pass, after a rebound, etc.

- **Z vedení míčku** · _From possession_ · `fb:finish.controlled`  
  Shot after receiving the ball or out of a dribble.  
- **Střela z první** · _One-timer_ · `fb:finish.one_timer`  
  The ball is converted directly from the pass without receiving it.  
- **Z voleje** · _Volley_ · `fb:finish.volley`  
  The ball is converted out of the air.  
  ↔ KIHU2016: “Volley” (exactMatch)  
- **Dorážka** · _Rebound_ · `fb:finish.rebound`  
  Conversion of a rebound after a goalkeeper save or off the post.  
  ↔ KIHU2016: “Rebound” (exactMatch)  
- **Tečování** · _Deflection / tip-in_ · `fb:finish.deflection`  
  An attacker deliberately redirects a shot or pass.  
  ↔ KIHU2016: “Deflection” (exactMatch)  
  ↔ KIHU2016: “Steered or deflected shot in front of goal” (closeMatch)  
- **Obejití brankáře** · _Deke_ · `fb:finish.deke`  
  The goalkeeper is beaten with a feint and the ball is pushed into the goal.  
  ↔ KIHU2016: “Feint / dribble against goalkeeper” (exactMatch)  
- **Objetí branky** · _Wraparound_ · `fb:finish.wraparound`  
  The attacker goes around the goal and finishes from the side.  
- **Zorro** · _Airhook / Zorro_ · `fb:finish.zorro`  
  The ball is lifted on the blade from behind the goal and placed over the crossbar.  
  ↔ KIHU2016: “Zorro / oldtimer from behind goal” (exactMatch)  
- **Jiná situace zakončení** · _Other_ · `fb:finish.other`  
  Other situation. Please add a comment.  

<a id="pass"></a>
## Poslední přihrávka (Last pass)

Type of the last pass before the shot.

- **Bez přihrávky** · _Unassisted_ · `fb:pass.none`  
  Individual action, no pass immediately before the shot.  
- **Přihrávka přes osu před brankou** · _Royal road pass_ · `fb:pass.royal_road`  
  Pass that crosses the imaginary centre line between the goals in front of the net and forces the goalkeeper to move laterally.  
  ↔ KIHU2016: “Shot from cross-pass” (closeMatch)  
- **Zpětná přihrávka od zadní čáry** · _Cut-back_ · `fb:pass.cutback`  
  Pass from the end line or goal line back into the area behind.  
- **Přihrávka zpoza branky** · _Pass from behind the net_ · `fb:pass.behind_net`  
  Pass from the area behind the goal to the front of the goal.  
  ↔ KIHU2016: “Shot from a pass from behind the goal line” (exactMatch)  
- **Přihrávka do běhu** · _Through pass_ · `fb:pass.through`  
  Pass into depth behind the defence, often before breakaways.  
- **Boční přihrávka** · _Lateral pass_ · `fb:pass.lateral`  
  Pass parallel to the end line without crossing the slot.  
- **Jiná přihrávka** · _Other pass_ · `fb:pass.other`  
  Other pass type. Please add a comment.  

<a id="zone"></a>
## Pásmo střely (Shot zone)

Zone of the shot. Calculated from the raw coordinates shot_location if available.

- **Prostor před brankou** · _Slot_ · `fb:zone.slot`  
  Central area directly in front of the goal (high-danger area).  
  ↔ KIHU2016: “Best scoring area (triangle up to ~8 m)” (closeMatch)  
- **Polovina prostoru** · _Half-space_ · `fb:zone.halfspace`  
  Area beside the slot at medium distance.  
- **Z dálky** · _Long range_ · `fb:zone.distance`  
  Shot from a longer distance, central or from the half-space.  
- **Ostrý úhel** · _Sharp angle_ · `fb:zone.sharp_angle`  
  Shot from a sharp angle close to the end line.  
  ↔ KIHU2016: “Shot breaking in from side or corner” (closeMatch)  
- **Za brankou** · _Behind the goal_ · `fb:zone.behind_goal`  
  Shot from the area behind the goal (e.g. zorro).  

<a id="tag"></a>
## Doplňující znaky (Additional features)

Freely combinable features (multi-select). An empty list means: checked, nothing applies. A missing field means: not captured.

- **Clonění** · _Screen_ · `fb:tag.screen`  
  Players blocked the goalkeeper's view of the ball.  
  ↔ KIHU2016: “Screened shot” (exactMatch)  
- **Tečováno obráncem** · _Defender deflection_ · `fb:tag.defender_deflection`  
  The ball was deflected unstoppably by a defending player.  
- **Chyba při střídání soupeře** · _Bad change (opponent)_ · `fb:tag.bad_change`  
  The goal happens during or because of a faulty line change by the opponent.  
- **Únik** · _Breakaway_ · `fb:tag.breakaway`  
  The attacker runs alone towards the goalkeeper.  
  ↔ KIHU2016: “Breakaway” (exactMatch)  
- **Brankář mimo pozici** · _Goalie out of position_ · `fb:tag.goalie_out`  
  The goalkeeper was not in basic position (e.g. after a save, after leaving the crease).  
- **Do prázdné branky** · _Empty net_ · `fb:tag.empty_net`  
  The opponent's goal was empty when the goal was scored because the opponent had pulled its goalkeeper. Always set, also in addition to 5 on 6 or at even strength on court.  
- **Vlastní branka prázdná** · _Own net empty_ · `fb:tag.own_net_empty`  
  The scoring team played without a goalkeeper when scoring. Always set, also in addition to 6 on 5 or 6 on 4, or when a penalised team has pulled its goalkeeper despite the penalty.  
- **Vlastní gól** · _Own goal_ · `fb:tag.own_goal`  
  The ball was put into their own goal by a defending player.  
  ↔ KIHU2016: “Own goal” (exactMatch)  
- **Boční pohyb (east-west)** · _East-west movement_ · `fb:tag.lateral_movement`  
  The shooter moves across the goal before or while shooting, forcing the goalkeeper to shift. In ice hockey, east-west movement is one of the strongest factors for goals. A cross-slot pass is captured in the facet last pass.  
  _Also: Lateral movement_  
  ↔ KIHU2016: “Shot after lateral movement” (exactMatch)  
- **Střela z rychlosti** · _Shot while rushing_ · `fb:tag.rush`  
  The shooter finishes at high running speed towards the goal.  
  ↔ KIHU2016: “Shot while rushing toward goal” (exactMatch)  
- **Bekhend** · _Backhand_ · `fb:tag.backhand`  
  Shot with the backhand side of the blade; combinable with any shot technique.  
  ↔ KIHU2016: “Backhand” (exactMatch)  

<a id="context"></a>
## Kontext zápasu (Game context)

Significance of the goal for the score. Fully derivable from league data, do not tag.

- **Vyrovnání** · _Equalizer_ · `fb:context.equalizer`  
  Goal that ties the game.  
- **Vedoucí gól** · _Go-ahead goal_ · `fb:context.go_ahead`  
  Goal that gives the lead from a tie.  
- **Navýšení vedení** · _Extends lead_ · `fb:context.extend_lead`  
  Goal while already leading.  
- **Snížení** · _Reduces deficit_ · `fb:context.reduce_deficit`  
  Goal while trailing, without tying the game.  
- **Vítězný gól** · _Game-winning goal_ · `fb:context.game_winning`  
  The goal after which the winning team stayed ahead until the end (ice hockey definition: GWG).  

<a id="cause"></a>
## Příčina chyby (inkasovaný gól) (Error cause (goal against))

Only for goals against, from the defending team's perspective.

_Only for goals against._

- **Bez zjevné chyby** · _No apparent error_ · `fb:cause.none`  
  Goal against without a clear individual or tactical error.  
- **Ztráta míčku v rozehrávce** · _Turnover in build-up_ · `fb:cause.turnover_buildup`  
  Loss of possession in the own half during the build-up.  
- **Prohraný souboj** · _Lost duel_ · `fb:cause.lost_duel`  
  A decisive duel was lost.  
  ↔ KIHU2016: “Lost duel” (exactMatch)  
- **Chyba v pokrývání** · _Marking error_ · `fb:cause.marking`  
  An opponent was unmarked or a space was left open.  
  ↔ KIHU2016: “Poor marking” (exactMatch)  
- **Vlastní chyba při střídání** · _Bad change (own)_ · `fb:cause.bad_change`  
  Goal against during or because of an own faulty line change.  
- **Chyba brankáře** · _Goalie error_ · `fb:cause.goalie_error`  
  Stoppable shot that went in because of a goalkeeper error.  
- **Nezblokovaná střela** · _Missed block_ · `fb:cause.missed_block`  
  A defender could have blocked the shot.  
  ↔ KIHU2016: “Missed block” (exactMatch)  
- **Slabé napadání** · _Weak pressure_ · `fb:cause.weak_pressure`  
  The opponent in possession was not put under sufficient pressure.  
  ↔ KIHU2016: “Weak pressure” (exactMatch)  
- **Slabé krytí míčku** · _Poor ball protection_ · `fb:cause.ball_protection`  
  The ball was lost due to insufficient shielding.  
  ↔ KIHU2016: “Poor ball protection” (exactMatch)  
- **Nepovedená krátká přihrávka** · _Failed short pass_ · `fb:cause.failed_pass`  
  A short pass does not arrive and starts the opponent's attack.  
  _Note: Distinction from fb:cause.turnover_buildup: this concept describes the action, turnover_buildup the phase of play._  
  ↔ KIHU2016: “Failed short pass” (exactMatch)  
- **Jiná příčina** · _Other cause_ · `fb:cause.other`  
  Other cause. Please add a comment.  

<a id="turnover_action"></a>
## Způsob zisku míčku (Turnover action)

Action by which the scoring team won the ball. Complements the facet turnover (zone).

_Asked only if Vznik útoku = Protiútok, Po napadání._

- **Bez zisku míčku** · _No turnover_ · `fb:turnover_action.none`  
  The attack did not result from a turnover in play (e.g. own build-up).  
- **Navázání hry** · _Restart_ · `fb:turnover_action.restart`  
  Possession from a free hit, hit-in or face-off.  
  ↔ KIHU2016: “Free hit or hit-in / Face-off” (closeMatch)  
- **Ztráta míčku soupeře** · _Opponent loss of control_ · `fb:turnover_action.opponent_error`  
  The opponent loses the ball without direct influence, e.g. a failed reception.  
  ↔ KIHU2016: “Possession (opponent's loss of control)” (exactMatch)  
- **Zachycená přihrávka** · _Interception_ · `fb:turnover_action.interception`  
  An opponent pass is intercepted or cut off.  
  ↔ KIHU2016: “Interception or cover” (exactMatch)  
- **Souboj** · _Duel_ · `fb:turnover_action.duel`  
  Ball won in a direct duel.  
  ↔ KIHU2016: “Duel” (exactMatch)  
- **Zblokovaná střela** · _Blocked shot_ · `fb:turnover_action.blocked_shot`  
  Ball won after blocking an opponent shot.  
  ↔ KIHU2016: “Blocked shot” (exactMatch)  
- **Napadání** · _Pressure_ · `fb:turnover_action.pressure`  
  Under pressure, the opponent misplaces a pass or loses the ball.  
  ↔ KIHU2016: “Pressure” (exactMatch)  
- **Odebraný míček** · _Steal_ · `fb:turnover_action.steal`  
  The ball is actively taken off the opponent's stick.  
  ↔ KIHU2016: “Steal” (exactMatch)  
- **První u míčku** · _First to the ball_ · `fb:turnover_action.loose_ball`  
  Ball won by reaching a loose ball first.  
  ↔ KIHU2016: “First to the ball” (exactMatch)  
- **Brankář** · _Goalkeeper_ · `fb:turnover_action.goalie`  
  Possession through a caught ball or throw-out by the own goalkeeper.  
- **Jiný zisk míčku** · _Other_ · `fb:turnover_action.other`  
  Other type. Please add a comment.  
  ↔ KIHU2016: “Other” (exactMatch)  

<a id="pressure"></a>
## Obranný tlak (Defensive pressure)

Pressure by defenders on the shooter at the moment of the shot.

- **Bez tlaku** · _No pressure_ · `fb:pressure.none`  
  Nearest defender about 2 m or further away.  
  ↔ KIHU2016: “No pressure” (exactMatch)  
- **Malý tlak** · _Small pressure_ · `fb:pressure.low`  
  One defender about 1 m away.  
  ↔ KIHU2016: “Small pressure” (exactMatch)  
- **Střední tlak** · _Moderate pressure_ · `fb:pressure.moderate`  
  One defender right at the shooter, disturbing the shot.  
  ↔ KIHU2016: “Moderate pressure” (exactMatch)  
- **Vysoký tlak** · _High pressure_ · `fb:pressure.high`  
  Two or more defenders right at the shooter.  
  ↔ KIHU2016: “High pressure” (exactMatch)  

## Alignment: Analysis of Goal Scoring in the IFF Men's World Floorball Championships 2016

Kauppi, J., Vänttinen, T., Häyrinen, M., Speldewinde, D., Kettunen, P., Liljelund, J. & Ollikainen, J. (2018). KIHU – Research Institute for Olympic Sports, Finland.

Source: https://archive.floorball.sport/cloudfront/2018/11/2018_how_to_score_goals_in_floorball_KIHU_2.pdf

| External term | Relation | Term here |
|---|---|---|
| 5v5 (special situations overview) | exactMatch | 5 na 5 (`fb:strength.even.5v5`) |
| Backhand | exactMatch | Bekhend (`fb:tag.backhand`) |
| Best scoring area (triangle up to ~8 m) | closeMatch | Prostor před brankou (`fb:zone.slot`) |
| Blocked shot | exactMatch | Zblokovaná střela (`fb:turnover_action.blocked_shot`) |
| Breakaway | exactMatch | Únik (`fb:tag.breakaway`) |
| Counter attack | exactMatch | Protiútok v přečíslení (`fb:origin.transition.counter`) |
| Defensive zone | exactMatch | Obranná třetina (`fb:turnover.defensive`) |
| Deflection | exactMatch | Tečování (`fb:finish.deflection`) |
| Drag shot | narrowMatch | Střela tahem (`fb:shot.drag`) |
| Drag shot | closeMatch | Střela tahem z přímého pohybu (`fb:shot.drag.straight`) |
| Duel | exactMatch | Souboj (`fb:turnover_action.duel`) |
| Failed short pass | exactMatch | Nepovedená krátká přihrávka (`fb:cause.failed_pass`) |
| Fast attack | exactMatch | Rychlý útok (`fb:origin.fast_attack`) |
| Fast wrist / snap shot | exactMatch | Rychlá střela zápěstím (`fb:shot.wrist.snap`) |
| Feint / dribble against goalkeeper | exactMatch | Obejití brankáře (`fb:finish.deke`) |
| First to the ball | exactMatch | První u míčku (`fb:turnover_action.loose_ball`) |
| Free hit | exactMatch | Volný úder (`fb:setpiece.free_hit`) |
| Free hit or hit-in / Face-off | closeMatch | Navázání hry (`fb:turnover_action.restart`) |
| High pressure | exactMatch | Vysoký tlak (`fb:pressure.high`) |
| Hit-in | exactMatch | Rozehrání (`fb:setpiece.hit_in`) |
| Interception or cover | exactMatch | Zachycená přihrávka (`fb:turnover_action.interception`) |
| Lost duel | exactMatch | Prohraný souboj (`fb:cause.lost_duel`) |
| Missed block | exactMatch | Nezblokovaná střela (`fb:cause.missed_block`) |
| Moderate pressure | exactMatch | Střední tlak (`fb:pressure.moderate`) |
| Neutral zone | exactMatch | Střední pásmo (`fb:turnover.middle`) |
| No pressure | exactMatch | Bez tlaku (`fb:pressure.none`) |
| Offensive zone | exactMatch | Útočná třetina (`fb:turnover.offensive`) |
| Organised attack | exactMatch | Postupný útok (`fb:origin.organised`) |
| Other | exactMatch | Jiný zisk míčku (`fb:turnover_action.other`) |
| Own goal | exactMatch | Vlastní gól (`fb:tag.own_goal`) |
| Penalty shot | exactMatch | Trestné střílení (`fb:setpiece.penalty_shot`) |
| Poor ball protection | exactMatch | Slabé krytí míčku (`fb:cause.ball_protection`) |
| Poor marking | exactMatch | Chyba v pokrývání (`fb:cause.marking`) |
| Possession (opponent's loss of control) | exactMatch | Ztráta míčku soupeře (`fb:turnover_action.opponent_error`) |
| Power play | narrowMatch | Přesilovka (`fb:strength.pp`) |
| Pressure | exactMatch | Napadání (`fb:turnover_action.pressure`) |
| Pure wrist shot | exactMatch | Klasická střela zápěstím (`fb:shot.wrist.pure`) |
| Rebound | exactMatch | Dorážka (`fb:finish.rebound`) |
| Screened shot | exactMatch | Clonění (`fb:tag.screen`) |
| Short-handed | narrowMatch | Oslabení (`fb:strength.sh`) |
| Shot after lateral movement | exactMatch | Boční pohyb (east-west) (`fb:tag.lateral_movement`) |
| Shot breaking in from side or corner | closeMatch | Ostrý úhel (`fb:zone.sharp_angle`) |
| Shot from a pass from behind the goal line | exactMatch | Přihrávka zpoza branky (`fb:pass.behind_net`) |
| Shot from cross-pass | closeMatch | Přihrávka přes osu před brankou (`fb:pass.royal_road`) |
| Shot while rushing toward goal | exactMatch | Střela z rychlosti (`fb:tag.rush`) |
| Slap shot | exactMatch | Střela golfem (`fb:shot.slap`) |
| Small pressure | exactMatch | Malý tlak (`fb:pressure.low`) |
| Steal | exactMatch | Odebraný míček (`fb:turnover_action.steal`) |
| Steered or deflected shot in front of goal | closeMatch | Tečování (`fb:finish.deflection`) |
| Sweeper | narrowMatch | Střela tahem (`fb:shot.drag`) |
| Sweeper | exactMatch | Střela tahem z oblouku (`fb:shot.drag.curve`) |
| Turnaround | exactMatch | Rychlý obrat (`fb:origin.transition.turnaround`) |
| Turnaround / Counter attack + turnover zone: offensive | relatedMatch | Po napadání (`fb:origin.pressing`) |
| Volley | exactMatch | Z voleje (`fb:finish.volley`) |
| Weak pressure | exactMatch | Slabé napadání (`fb:cause.weak_pressure`) |
| Without goalkeeper | broadMatch | 6 na 5 (`fb:strength.pp.6v5`) |
| Without goalkeeper | broadMatch | 6 na 4 (`fb:strength.pp.6v4`) |
| Without goalkeeper | broadMatch | 5 na 6 (prázdná branka) (`fb:strength.sh.5v6`) |
| Zorro / oldtimer from behind goal | exactMatch | Zorro (`fb:finish.zorro`) |
