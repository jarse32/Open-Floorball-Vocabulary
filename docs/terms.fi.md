# Open Floorball Vocabulary – Version 0.1.0

> This page is generated automatically from `vocabulary/floorball-goals.json`. Please do not edit it by hand.

Other languages: [English](terms.md) · [Deutsch](begriffe.md) · [Svenska](terms.sv.md) · [Čeština](terms.cs.md)

⚠️ **Draft translation.** The labels in this language have not been reviewed by native floorball experts yet. Definitions are shown in English. Corrections are very welcome: [open a translation issue](../../../issues/new/choose).

Controlled vocabulary for describing goals in floorball, organised in facets.

## Facets

| Facet | Selection | Required | Derivable |
|---|---|---|---|
| [Kentällisten määrä](#strength) | single | – | yes |
| [Syntytapa](#origin) | single | yes | – |
| [Erikoistilanne](#setpiece) | single | – | – |
| [Pallonriiston alue](#turnover) | single | – | – |
| [Laukaustekniikka](#shot) | single | yes | – |
| [Viimeistelytilanne](#finish) | single | – | – |
| [Viimeinen syöttö](#pass) | single | yes | – |
| [Laukausalue](#zone) | single | – | yes |
| [Lisätunnisteet](#tag) | multiple | – | – |
| [Ottelutilanne](#context) | single | – | yes |
| [Virheen syy (päästetty maali)](#cause) | single | – | – |
| [Pallonriiston tapa](#turnover_action) | single | – | – |
| [Puolustuksen paine](#pressure) | single | – | – |

## Tagging profiles

Which facets a tagging tool asks for, and how deep. All profiles use the same vocabulary, so their data can be analysed together at the shared level.

- **Perus**: Quick tagging for clubs: only the required facets at top level, plus what can be derived automatically. A few seconds per goal. Raw fields: –
- **Valmentaja**: For coaching: all levels of the required facets, plus set piece, turnover zone, finishing situation, shot zone, additional features and error cause for goals against. Raw fields: `pass_count`
- **Analyysi**: Full analysis, e.g. for research or scouting: all facets at all levels and all raw fields. Raw fields: `pass_count`, `shot_location`, `time_to_goal_s`, `players_involved`

| Facet | Perus | Valmentaja | Analyysi |
|---|---|---|---|
| Kentällisten määrä | top level | all levels | all levels |
| Syntytapa | top level | all levels | all levels |
| Erikoistilanne | – | top level | all levels |
| Pallonriiston alue | – | all levels | all levels |
| Laukaustekniikka | top level | all levels | all levels |
| Viimeistelytilanne | – | all levels | all levels |
| Viimeinen syöttö | top level | all levels | all levels |
| Laukausalue | – | all levels | all levels |
| Lisätunnisteet | – | all levels | all levels |
| Ottelutilanne | all levels | all levels | all levels |
| Virheen syy (päästetty maali) | – | all levels | all levels |
| Pallonriiston tapa | – | – | all levels |
| Puolustuksen paine | – | – | all levels |

## Raw fields

Measurable values from which categories are calculated. Thresholds may change, raw data stays valid.

- **`pass_count`** (integer) – Passes in opponent half: Number of passes by the attacking team in the opponent half before the goal. Basis for fb:origin.organised.direct and fb:origin.organised.set_offense.
- **`shot_location`** (point) – Shot location: Shot coordinates in metres: x = 0 at the own end line to 40 at the opponent's, y = 0 to 20 from left to right in the direction of attack. Basis for the facet zone.
- **`time_to_goal_s`** (number) – Time from turnover to goal: Seconds between winning the ball and the goal. KIHU uses the thresholds 3, 6, 10 and 30 seconds.
- **`players_involved`** (integer) – Players involved: Number of distinct players of the scoring team touching the ball from the turnover to the goal, including the scorer.

<a id="strength"></a>
## Kentällisten määrä (Strength state)

Number of field players on court from the scoring team's perspective, whether it results from penalties or a pulled goalkeeper. Whether a goal was empty is captured by the additional features “empty net” and “own net empty”. Largely derivable from penalty data in league systems such as the German Saisonmanager.

- **Tasakentällisin** · _Even strength_ · `fb:strength.even`  
  Both teams have the same number of field players and a goalkeeper in goal.  
  - **5 vastaan 5** · _5 on 5_ · `fb:strength.even.5v5`  
    Regular even strength.  
    ↔ KIHU2016: “5v5 (special situations overview)” (exactMatch)  
  - **4 vastaan 4** · _4 on 4_ · `fb:strength.even.4v4`  
    Even strength due to one penalty on each team.  
  - **3 vastaan 3** · _3 on 3_ · `fb:strength.even.3v3`  
    Even strength due to two penalties on each team.  
- **Ylivoima** · _Power play_ · `fb:strength.pp`  
  The scoring team has more field players on court than the opponent, due to an opponent penalty or its own pulled goalkeeper.  
  ↔ KIHU2016: “Power play” (narrowMatch)  
  - **5 vastaan 4** · _5 on 4_ · `fb:strength.pp.5v4`  
    Single power play.  
  - **5 vastaan 3** · _5 on 3_ · `fb:strength.pp.5v3`  
    Double power play.  
  - **4 vastaan 3** · _4 on 3_ · `fb:strength.pp.4v3`  
    Power play with penalties on both teams.  
  - **6 vastaan 5** · _6 on 5_ · `fb:strength.pp.6v5`  
    Special case of power play: the scoring team has pulled its own goalkeeper for a sixth field player, leaving its own goal empty.  
    _Also: Extra attacker_  
    ↔ KIHU2016: “Without goalkeeper” (broadMatch)  
  - **6 vastaan 4** · _6 on 4_ · `fb:strength.pp.6v4`  
    Special case of power play: opponent penalty plus own goalkeeper pulled for a sixth field player.  
    _Also: Power play with extra attacker_  
    ↔ KIHU2016: “Without goalkeeper” (broadMatch)  
- **Alivoima** · _Shorthanded_ · `fb:strength.sh`  
  The scoring team has fewer field players on court than the opponent, due to its own penalty or because the opponent has pulled its goalkeeper.  
  ↔ KIHU2016: “Short-handed” (narrowMatch)  
  - **4 vastaan 5** · _4 on 5_ · `fb:strength.sh.4v5`  
    Single short-handed situation.  
  - **3 vastaan 5** · _3 on 5_ · `fb:strength.sh.3v5`  
    Double short-handed situation.  
  - **3 vastaan 4** · _3 on 4_ · `fb:strength.sh.3v4`  
    Short-handed with penalties on both teams.  
  - **5 vastaan 6 (tyhjä maali)** · _5 on 6 (empty net)_ · `fb:strength.sh.5v6`  
    Special case of short-handed play: the opponent has pulled its goalkeeper for a sixth field player and the goal is scored into the empty net.  
    _Also: Empty net_  
    ↔ KIHU2016: “Without goalkeeper” (broadMatch)  

<a id="origin"></a>
## Syntytapa (Origin)

How the attack that led to the goal developed.

- **Asetettu hyökkäys** · _Organised attack_ · `fb:origin.organised`  
  Structured attack against a set defence. Parent concept for direct attack and set offense.  
  ↔ KIHU2016: “Organised attack” (exactMatch)  
  - **Suora hyökkäys** · _Direct attack_ · `fb:origin.organised.direct`  
    Attack against a set defence with at most 2 passes in the opponent half. Derivable from the raw field pass_count (threshold: <= 2).  
  - **Asemahyökkäys** · _Set offense_ · `fb:origin.organised.set_offense`  
    Attack against a set defence with more than 2 passes in the opponent half (ice hockey: cycle). Derivable from the raw field pass_count (threshold: > 2).  
- **Nopea hyökkäys** · _Fast attack_ · `fb:origin.fast_attack`  
  Quick attack from the own half against a defence that is already set.  
  ↔ KIHU2016: “Fast attack” (exactMatch)  
- **Vastahyökkäys** · _Transition / counter attack_ · `fb:origin.transition`  
  Quick attack immediately after winning the ball, before the opponent has organised its defence.  
  - **Nopea käännös** · _Turnaround_ · `fb:origin.transition.turnaround`  
    Attack straight at goal directly after a turnover, often with an immediate shot, without numerical advantage in the attacking situation.  
    ↔ KIHU2016: “Turnaround” (exactMatch)  
  - **Vastahyökkäys ylivoimalla** · _Counter attack_ · `fb:origin.transition.counter`  
    Quick attack after a turnover with numerical advantage in the attacking situation (1-0, 2-1, 3-2).  
    ↔ KIHU2016: “Counter attack” (exactMatch)  
- **Prässin jälkeen** · _Forecheck / high press_ · `fb:origin.pressing`  
  Goal after winning the ball through pressing in the opponent half.  
  ↔ KIHU2016: “Turnaround / Counter attack + turnover zone: offensive” (relatedMatch)  
- **Erikoistilanteesta** · _Set piece_ · `fb:origin.set_piece`  
  Goal directly from a set piece; details in the facet setpiece.  
- **Muu syntytapa** · _Other origin_ · `fb:origin.other`  
  None of the categories fits. Please add a comment.  

<a id="setpiece"></a>
## Erikoistilanne (Set piece)

Whether and which set piece directly preceded the goal. Only meaningful if origin = fb:origin.set_piece; otherwise fb:setpiece.none.

_Asked only if Syntytapa = Erikoistilanteesta._

- **Ei erikoistilannetta** · _No set piece_ · `fb:setpiece.none`  
  No set piece preceded the goal.  
- **Vapaalyönti** · _Free hit_ · `fb:setpiece.free_hit`  
  Goal from or after a free hit.  
  ↔ KIHU2016: “Free hit” (exactMatch)  
  - **Vapaalyönti, suora** · _Free hit, direct_ · `fb:setpiece.free_hit.direct`  
    Free hit converted directly or with one touch.  
  - **Vapaalyönti, harjoiteltu kuvio** · _Free hit, played_ · `fb:setpiece.free_hit.played`  
    Free hit with a rehearsed variation over several passes.  
- **Sivurajalyönti** · _Hit-in_ · `fb:setpiece.hit_in`  
  Goal after a hit-in from the side boards.  
  ↔ KIHU2016: “Hit-in” (exactMatch)  
- **Aloitus** · _Face-off_ · `fb:setpiece.faceoff`  
  Goal directly after a won face-off.  
- **Rangaistuslaukaus** · _Penalty shot_ · `fb:setpiece.penalty_shot`  
  Penalty shot during regular playing time.  
  ↔ KIHU2016: “Penalty shot” (exactMatch)  
- **Voittolaukauskilpailu** · _Shootout_ · `fb:setpiece.shootout`  
  Goal in a penalty shootout after the end of the game.  
- **Muu erikoistilanne** · _Other set piece_ · `fb:setpiece.other`  
  Other set piece. Please add a comment.  

<a id="turnover"></a>
## Pallonriiston alue (Turnover zone)

Where the ball was won before the attack. Relevant for transition and pressing; otherwise fb:turnover.none.

_Asked only if Syntytapa = Vastahyökkäys, Prässin jälkeen._

- **Ei pallonriistoa** · _No turnover_ · `fb:turnover.none`  
  The attack did not result from a turnover (e.g. own build-up, set piece).  
- **Oma kolmannes** · _Defensive third_ · `fb:turnover.defensive`  
  Ball won in the own third.  
  ↔ KIHU2016: “Defensive zone” (exactMatch)  
- **Keskialue** · _Middle third_ · `fb:turnover.middle`  
  Ball won in the middle third.  
  ↔ KIHU2016: “Neutral zone” (exactMatch)  
- **Hyökkäyskolmannes** · _Offensive third_ · `fb:turnover.offensive`  
  Ball won in the opponent third (football: high turnover).  
  ↔ KIHU2016: “Offensive zone” (exactMatch)  

<a id="shot"></a>
## Laukaustekniikka (Shot technique)

Movement used to bring the ball towards the goal. Independent of the finishing situation (facet finish): a one-timer can, for example, be a slap shot or a wrist shot.

- **Lyöntilaukaus** · _Slap shot_ · `fb:shot.slap`  
  Shot with a backswing in which the stick hits the ball from the swing.  
  ↔ KIHU2016: “Slap shot” (exactMatch)  
- **Vetolaukaus** · _Drag shot_ · `fb:shot.drag`  
  The ball is carried on the blade without a backswing and accelerated by a pulling motion.  
  ↔ KIHU2016: “Drag shot” (narrowMatch)  
  ↔ KIHU2016: “Sweeper” (narrowMatch)  
  - **Vetolaukaus kaarresta** · _Drag shot from curved run_ · `fb:shot.drag.curve`  
    Drag shot in which the shooter carries the ball in a curve on the blade and shoots out of this motion. A drag shot from a standing position counts here, as the ball is carried in a very short curve.  
    _Also: Sweeper_  
    ↔ KIHU2016: “Sweeper” (exactMatch)  
  - **Vetolaukaus suoraan** · _Drag shot from straight run_ · `fb:shot.drag.straight`  
    Drag shot in which the shooter carries the ball in a straight line and shoots without a curve.  
    ↔ KIHU2016: “Drag shot” (closeMatch)  
- **Rannelaukaus** · _Wrist shot_ · `fb:shot.wrist`  
  The ball is shot briefly from the wrist, without a backswing and without carrying it for long.  
  - **Nopea rannelaukaus** · _Snap shot_ · `fb:shot.wrist.snap`  
    Very short, explosive wrist shot, often directly after receiving the ball.  
    ↔ KIHU2016: “Fast wrist / snap shot” (exactMatch)  
  - **Perinteinen rannelaukaus** · _Pure wrist shot_ · `fb:shot.wrist.pure`  
    Wrist shot with a short, controlled carry of the ball.  
    ↔ KIHU2016: “Pure wrist shot” (exactMatch)  
- **Ei laukausliikettä** · _No shot motion_ · `fb:shot.none`  
  The ball goes in without an actual shot, e.g. deflected, poked in or placed with a zorro.  
- **Muu laukaustekniikka** · _Other technique_ · `fb:shot.other`  
  Other technique. Please add a comment.  

<a id="finish"></a>
## Viimeistelytilanne (Finishing situation)

Situation in which the goal is finished: from possession, directly from a pass, after a rebound, etc.

- **Pallonhallinnasta** · _From possession_ · `fb:finish.controlled`  
  Shot after receiving the ball or out of a dribble.  
- **Suoraan syötöstä** · _One-timer_ · `fb:finish.one_timer`  
  The ball is converted directly from the pass without receiving it.  
- **Ilmasta** · _Volley_ · `fb:finish.volley`  
  The ball is converted out of the air.  
  ↔ KIHU2016: “Volley” (exactMatch)  
- **Irtopallo** · _Rebound_ · `fb:finish.rebound`  
  Conversion of a rebound after a goalkeeper save or off the post.  
  ↔ KIHU2016: “Rebound” (exactMatch)  
- **Ohjaus** · _Deflection / tip-in_ · `fb:finish.deflection`  
  An attacker deliberately redirects a shot or pass.  
  ↔ KIHU2016: “Deflection” (exactMatch)  
  ↔ KIHU2016: “Steered or deflected shot in front of goal” (closeMatch)  
- **Maalivahdin harhautus** · _Deke_ · `fb:finish.deke`  
  The goalkeeper is beaten with a feint and the ball is pushed into the goal.  
  ↔ KIHU2016: “Feint / dribble against goalkeeper” (exactMatch)  
- **Maalin ympäri** · _Wraparound_ · `fb:finish.wraparound`  
  The attacker goes around the goal and finishes from the side.  
- **Zorro** · _Airhook / Zorro_ · `fb:finish.zorro`  
  The ball is lifted on the blade from behind the goal and placed over the crossbar.  
  ↔ KIHU2016: “Zorro / oldtimer from behind goal” (exactMatch)  
- **Muu viimeistelytilanne** · _Other_ · `fb:finish.other`  
  Other situation. Please add a comment.  

<a id="pass"></a>
## Viimeinen syöttö (Last pass)

Type of the last pass before the shot.

- **Ilman syöttöä** · _Unassisted_ · `fb:pass.none`  
  Individual action, no pass immediately before the shot.  
- **Poikittaissyöttö maalin edestä** · _Royal road pass_ · `fb:pass.royal_road`  
  Pass that crosses the imaginary centre line between the goals in front of the net and forces the goalkeeper to move laterally.  
  ↔ KIHU2016: “Shot from cross-pass” (closeMatch)  
- **Takaisinveto päätyrajalta** · _Cut-back_ · `fb:pass.cutback`  
  Pass from the end line or goal line back into the area behind.  
- **Syöttö maalin takaa** · _Pass from behind the net_ · `fb:pass.behind_net`  
  Pass from the area behind the goal to the front of the goal.  
  ↔ KIHU2016: “Shot from a pass from behind the goal line” (exactMatch)  
- **Syvyyssyöttö** · _Through pass_ · `fb:pass.through`  
  Pass into depth behind the defence, often before breakaways.  
- **Sivuttaissyöttö** · _Lateral pass_ · `fb:pass.lateral`  
  Pass parallel to the end line without crossing the slot.  
- **Muu syöttö** · _Other pass_ · `fb:pass.other`  
  Other pass type. Please add a comment.  

<a id="zone"></a>
## Laukausalue (Shot zone)

Zone of the shot. Calculated from the raw coordinates shot_location if available.

- **Maalin edusta** · _Slot_ · `fb:zone.slot`  
  Central area directly in front of the goal (high-danger area).  
  ↔ KIHU2016: “Best scoring area (triangle up to ~8 m)” (closeMatch)  
- **Puoliväli** · _Half-space_ · `fb:zone.halfspace`  
  Area beside the slot at medium distance.  
- **Kaukaa** · _Long range_ · `fb:zone.distance`  
  Shot from a longer distance, central or from the half-space.  
- **Ahdas kulma** · _Sharp angle_ · `fb:zone.sharp_angle`  
  Shot from a sharp angle close to the end line.  
  ↔ KIHU2016: “Shot breaking in from side or corner” (closeMatch)  
- **Maalin takaa** · _Behind the goal_ · `fb:zone.behind_goal`  
  Shot from the area behind the goal (e.g. zorro).  

<a id="tag"></a>
## Lisätunnisteet (Additional features)

Freely combinable features (multi-select). An empty list means: checked, nothing applies. A missing field means: not captured.

- **Maskaus** · _Screen_ · `fb:tag.screen`  
  Players blocked the goalkeeper's view of the ball.  
  ↔ KIHU2016: “Screened shot” (exactMatch)  
- **Puolustajan ohjaama** · _Defender deflection_ · `fb:tag.defender_deflection`  
  The ball was deflected unstoppably by a defending player.  
- **Vastustajan vaihtovirhe** · _Bad change (opponent)_ · `fb:tag.bad_change`  
  The goal happens during or because of a faulty line change by the opponent.  
- **Läpiajo** · _Breakaway_ · `fb:tag.breakaway`  
  The attacker runs alone towards the goalkeeper.  
  ↔ KIHU2016: “Breakaway” (exactMatch)  
- **Maalivahti pois paikaltaan** · _Goalie out of position_ · `fb:tag.goalie_out`  
  The goalkeeper was not in basic position (e.g. after a save, after leaving the crease).  
- **Tyhjään maaliin** · _Empty net_ · `fb:tag.empty_net`  
  The opponent's goal was empty when the goal was scored because the opponent had pulled its goalkeeper. Always set, also in addition to 5 on 6 or at even strength on court.  
- **Oma maali tyhjä** · _Own net empty_ · `fb:tag.own_net_empty`  
  The scoring team played without a goalkeeper when scoring. Always set, also in addition to 6 on 5 or 6 on 4, or when a penalised team has pulled its goalkeeper despite the penalty.  
- **Oma maali** · _Own goal_ · `fb:tag.own_goal`  
  The ball was put into their own goal by a defending player.  
  ↔ KIHU2016: “Own goal” (exactMatch)  
- **Sivuttaisliike (east-west)** · _East-west movement_ · `fb:tag.lateral_movement`  
  The shooter moves across the goal before or while shooting, forcing the goalkeeper to shift. In ice hockey, east-west movement is one of the strongest factors for goals. A cross-slot pass is captured in the facet last pass.  
  _Also: Lateral movement_  
  ↔ KIHU2016: “Shot after lateral movement” (exactMatch)  
- **Laukaus vauhdista** · _Shot while rushing_ · `fb:tag.rush`  
  The shooter finishes at high running speed towards the goal.  
  ↔ KIHU2016: “Shot while rushing toward goal” (exactMatch)  
- **Rysty** · _Backhand_ · `fb:tag.backhand`  
  Shot with the backhand side of the blade; combinable with any shot technique.  
  ↔ KIHU2016: “Backhand” (exactMatch)  

<a id="context"></a>
## Ottelutilanne (Game context)

Significance of the goal for the score. Fully derivable from league data, do not tag.

- **Tasoitus** · _Equalizer_ · `fb:context.equalizer`  
  Goal that ties the game.  
- **Johtomaali** · _Go-ahead goal_ · `fb:context.go_ahead`  
  Goal that gives the lead from a tie.  
- **Johdon kasvatus** · _Extends lead_ · `fb:context.extend_lead`  
  Goal while already leading.  
- **Kavennus** · _Reduces deficit_ · `fb:context.reduce_deficit`  
  Goal while trailing, without tying the game.  
- **Voittomaali** · _Game-winning goal_ · `fb:context.game_winning`  
  The goal after which the winning team stayed ahead until the end (ice hockey definition: GWG).  

<a id="cause"></a>
## Virheen syy (päästetty maali) (Error cause (goal against))

Only for goals against, from the defending team's perspective.

_Only for goals against._

- **Ei selvää virhettä** · _No apparent error_ · `fb:cause.none`  
  Goal against without a clear individual or tactical error.  
- **Pallonmenetys avauksessa** · _Turnover in build-up_ · `fb:cause.turnover_buildup`  
  Loss of possession in the own half during the build-up.  
- **Hävitty kaksinkamppailu** · _Lost duel_ · `fb:cause.lost_duel`  
  A decisive duel was lost.  
  ↔ KIHU2016: “Lost duel” (exactMatch)  
- **Peittovirhe** · _Marking error_ · `fb:cause.marking`  
  An opponent was unmarked or a space was left open.  
  ↔ KIHU2016: “Poor marking” (exactMatch)  
- **Oma vaihtovirhe** · _Bad change (own)_ · `fb:cause.bad_change`  
  Goal against during or because of an own faulty line change.  
- **Maalivahdin virhe** · _Goalie error_ · `fb:cause.goalie_error`  
  Stoppable shot that went in because of a goalkeeper error.  
- **Epäonnistunut blokki** · _Missed block_ · `fb:cause.missed_block`  
  A defender could have blocked the shot.  
  ↔ KIHU2016: “Missed block” (exactMatch)  
- **Liian vähän painetta** · _Weak pressure_ · `fb:cause.weak_pressure`  
  The opponent in possession was not put under sufficient pressure.  
  ↔ KIHU2016: “Weak pressure” (exactMatch)  
- **Heikko pallonsuojaus** · _Poor ball protection_ · `fb:cause.ball_protection`  
  The ball was lost due to insufficient shielding.  
  ↔ KIHU2016: “Poor ball protection” (exactMatch)  
- **Epäonnistunut lyhyt syöttö** · _Failed short pass_ · `fb:cause.failed_pass`  
  A short pass does not arrive and starts the opponent's attack.  
  _Note: Distinction from fb:cause.turnover_buildup: this concept describes the action, turnover_buildup the phase of play._  
  ↔ KIHU2016: “Failed short pass” (exactMatch)  
- **Muu syy** · _Other cause_ · `fb:cause.other`  
  Other cause. Please add a comment.  

<a id="turnover_action"></a>
## Pallonriiston tapa (Turnover action)

Action by which the scoring team won the ball. Complements the facet turnover (zone).

_Asked only if Syntytapa = Vastahyökkäys, Prässin jälkeen._

- **Ei pallonriistoa** · _No turnover_ · `fb:turnover_action.none`  
  The attack did not result from a turnover in play (e.g. own build-up).  
- **Pelin uudelleenaloitus** · _Restart_ · `fb:turnover_action.restart`  
  Possession from a free hit, hit-in or face-off.  
  ↔ KIHU2016: “Free hit or hit-in / Face-off” (closeMatch)  
- **Vastustajan pallonmenetys** · _Opponent loss of control_ · `fb:turnover_action.opponent_error`  
  The opponent loses the ball without direct influence, e.g. a failed reception.  
  ↔ KIHU2016: “Possession (opponent's loss of control)” (exactMatch)  
- **Syötönkatko** · _Interception_ · `fb:turnover_action.interception`  
  An opponent pass is intercepted or cut off.  
  ↔ KIHU2016: “Interception or cover” (exactMatch)  
- **Kaksinkamppailu** · _Duel_ · `fb:turnover_action.duel`  
  Ball won in a direct duel.  
  ↔ KIHU2016: “Duel” (exactMatch)  
- **Blokattu laukaus** · _Blocked shot_ · `fb:turnover_action.blocked_shot`  
  Ball won after blocking an opponent shot.  
  ↔ KIHU2016: “Blocked shot” (exactMatch)  
- **Paine** · _Pressure_ · `fb:turnover_action.pressure`  
  Under pressure, the opponent misplaces a pass or loses the ball.  
  ↔ KIHU2016: “Pressure” (exactMatch)  
- **Pallonriisto mailalta** · _Steal_ · `fb:turnover_action.steal`  
  The ball is actively taken off the opponent's stick.  
  ↔ KIHU2016: “Steal” (exactMatch)  
- **Ensimmäisenä pallolla** · _First to the ball_ · `fb:turnover_action.loose_ball`  
  Ball won by reaching a loose ball first.  
  ↔ KIHU2016: “First to the ball” (exactMatch)  
- **Maalivahti** · _Goalkeeper_ · `fb:turnover_action.goalie`  
  Possession through a caught ball or throw-out by the own goalkeeper.  
- **Muu pallonriisto** · _Other_ · `fb:turnover_action.other`  
  Other type. Please add a comment.  
  ↔ KIHU2016: “Other” (exactMatch)  

<a id="pressure"></a>
## Puolustuksen paine (Defensive pressure)

Pressure by defenders on the shooter at the moment of the shot.

- **Ei painetta** · _No pressure_ · `fb:pressure.none`  
  Nearest defender about 2 m or further away.  
  ↔ KIHU2016: “No pressure” (exactMatch)  
- **Vähän painetta** · _Small pressure_ · `fb:pressure.low`  
  One defender about 1 m away.  
  ↔ KIHU2016: “Small pressure” (exactMatch)  
- **Kohtalainen paine** · _Moderate pressure_ · `fb:pressure.moderate`  
  One defender right at the shooter, disturbing the shot.  
  ↔ KIHU2016: “Moderate pressure” (exactMatch)  
- **Kova paine** · _High pressure_ · `fb:pressure.high`  
  Two or more defenders right at the shooter.  
  ↔ KIHU2016: “High pressure” (exactMatch)  

## Alignment: Analysis of Goal Scoring in the IFF Men's World Floorball Championships 2016

Kauppi, J., Vänttinen, T., Häyrinen, M., Speldewinde, D., Kettunen, P., Liljelund, J. & Ollikainen, J. (2018). KIHU – Research Institute for Olympic Sports, Finland.

Source: https://archive.floorball.sport/cloudfront/2018/11/2018_how_to_score_goals_in_floorball_KIHU_2.pdf

| External term | Relation | Term here |
|---|---|---|
| 5v5 (special situations overview) | exactMatch | 5 vastaan 5 (`fb:strength.even.5v5`) |
| Backhand | exactMatch | Rysty (`fb:tag.backhand`) |
| Best scoring area (triangle up to ~8 m) | closeMatch | Maalin edusta (`fb:zone.slot`) |
| Blocked shot | exactMatch | Blokattu laukaus (`fb:turnover_action.blocked_shot`) |
| Breakaway | exactMatch | Läpiajo (`fb:tag.breakaway`) |
| Counter attack | exactMatch | Vastahyökkäys ylivoimalla (`fb:origin.transition.counter`) |
| Defensive zone | exactMatch | Oma kolmannes (`fb:turnover.defensive`) |
| Deflection | exactMatch | Ohjaus (`fb:finish.deflection`) |
| Drag shot | narrowMatch | Vetolaukaus (`fb:shot.drag`) |
| Drag shot | closeMatch | Vetolaukaus suoraan (`fb:shot.drag.straight`) |
| Duel | exactMatch | Kaksinkamppailu (`fb:turnover_action.duel`) |
| Failed short pass | exactMatch | Epäonnistunut lyhyt syöttö (`fb:cause.failed_pass`) |
| Fast attack | exactMatch | Nopea hyökkäys (`fb:origin.fast_attack`) |
| Fast wrist / snap shot | exactMatch | Nopea rannelaukaus (`fb:shot.wrist.snap`) |
| Feint / dribble against goalkeeper | exactMatch | Maalivahdin harhautus (`fb:finish.deke`) |
| First to the ball | exactMatch | Ensimmäisenä pallolla (`fb:turnover_action.loose_ball`) |
| Free hit | exactMatch | Vapaalyönti (`fb:setpiece.free_hit`) |
| Free hit or hit-in / Face-off | closeMatch | Pelin uudelleenaloitus (`fb:turnover_action.restart`) |
| High pressure | exactMatch | Kova paine (`fb:pressure.high`) |
| Hit-in | exactMatch | Sivurajalyönti (`fb:setpiece.hit_in`) |
| Interception or cover | exactMatch | Syötönkatko (`fb:turnover_action.interception`) |
| Lost duel | exactMatch | Hävitty kaksinkamppailu (`fb:cause.lost_duel`) |
| Missed block | exactMatch | Epäonnistunut blokki (`fb:cause.missed_block`) |
| Moderate pressure | exactMatch | Kohtalainen paine (`fb:pressure.moderate`) |
| Neutral zone | exactMatch | Keskialue (`fb:turnover.middle`) |
| No pressure | exactMatch | Ei painetta (`fb:pressure.none`) |
| Offensive zone | exactMatch | Hyökkäyskolmannes (`fb:turnover.offensive`) |
| Organised attack | exactMatch | Asetettu hyökkäys (`fb:origin.organised`) |
| Other | exactMatch | Muu pallonriisto (`fb:turnover_action.other`) |
| Own goal | exactMatch | Oma maali (`fb:tag.own_goal`) |
| Penalty shot | exactMatch | Rangaistuslaukaus (`fb:setpiece.penalty_shot`) |
| Poor ball protection | exactMatch | Heikko pallonsuojaus (`fb:cause.ball_protection`) |
| Poor marking | exactMatch | Peittovirhe (`fb:cause.marking`) |
| Possession (opponent's loss of control) | exactMatch | Vastustajan pallonmenetys (`fb:turnover_action.opponent_error`) |
| Power play | narrowMatch | Ylivoima (`fb:strength.pp`) |
| Pressure | exactMatch | Paine (`fb:turnover_action.pressure`) |
| Pure wrist shot | exactMatch | Perinteinen rannelaukaus (`fb:shot.wrist.pure`) |
| Rebound | exactMatch | Irtopallo (`fb:finish.rebound`) |
| Screened shot | exactMatch | Maskaus (`fb:tag.screen`) |
| Short-handed | narrowMatch | Alivoima (`fb:strength.sh`) |
| Shot after lateral movement | exactMatch | Sivuttaisliike (east-west) (`fb:tag.lateral_movement`) |
| Shot breaking in from side or corner | closeMatch | Ahdas kulma (`fb:zone.sharp_angle`) |
| Shot from a pass from behind the goal line | exactMatch | Syöttö maalin takaa (`fb:pass.behind_net`) |
| Shot from cross-pass | closeMatch | Poikittaissyöttö maalin edestä (`fb:pass.royal_road`) |
| Shot while rushing toward goal | exactMatch | Laukaus vauhdista (`fb:tag.rush`) |
| Slap shot | exactMatch | Lyöntilaukaus (`fb:shot.slap`) |
| Small pressure | exactMatch | Vähän painetta (`fb:pressure.low`) |
| Steal | exactMatch | Pallonriisto mailalta (`fb:turnover_action.steal`) |
| Steered or deflected shot in front of goal | closeMatch | Ohjaus (`fb:finish.deflection`) |
| Sweeper | narrowMatch | Vetolaukaus (`fb:shot.drag`) |
| Sweeper | exactMatch | Vetolaukaus kaarresta (`fb:shot.drag.curve`) |
| Turnaround | exactMatch | Nopea käännös (`fb:origin.transition.turnaround`) |
| Turnaround / Counter attack + turnover zone: offensive | relatedMatch | Prässin jälkeen (`fb:origin.pressing`) |
| Volley | exactMatch | Ilmasta (`fb:finish.volley`) |
| Weak pressure | exactMatch | Liian vähän painetta (`fb:cause.weak_pressure`) |
| Without goalkeeper | broadMatch | 6 vastaan 5 (`fb:strength.pp.6v5`) |
| Without goalkeeper | broadMatch | 6 vastaan 4 (`fb:strength.pp.6v4`) |
| Without goalkeeper | broadMatch | 5 vastaan 6 (tyhjä maali) (`fb:strength.sh.5v6`) |
| Zorro / oldtimer from behind goal | exactMatch | Zorro (`fb:finish.zorro`) |
