# Open Floorball Vocabulary – Version 0.1.0

> This page is generated automatically from `vocabulary/floorball-goals.json`. Please do not edit it by hand.

Other languages: [Deutsch](begriffe.md) · [Svenska](terms.sv.md) · [Suomi](terms.fi.md) · [Čeština](terms.cs.md)

Controlled vocabulary for describing goals in floorball, organised in facets.

## Facets

| Facet | Selection | Required | Derivable |
|---|---|---|---|
| [Strength state](#strength) | single | – | yes |
| [Origin](#origin) | single | yes | – |
| [Set piece](#setpiece) | single | – | – |
| [Turnover zone](#turnover) | single | – | – |
| [Shot technique](#shot) | single | yes | – |
| [Finishing situation](#finish) | single | – | – |
| [Last pass](#pass) | single | yes | – |
| [Shot zone](#zone) | single | – | yes |
| [Additional features](#tag) | multiple | – | – |
| [Game context](#context) | single | – | yes |
| [Error cause (goal against)](#cause) | single | – | – |
| [Turnover action](#turnover_action) | single | – | – |
| [Defensive pressure](#pressure) | single | – | – |

## Tagging profiles

Which facets a tagging tool asks for, and how deep. All profiles use the same vocabulary, so their data can be analysed together at the shared level.

- **Basic**: Quick tagging for clubs: only the required facets at top level, plus what can be derived automatically. A few seconds per goal. Raw fields: –
- **Coach**: For coaching: all levels of the required facets, plus set piece, turnover zone, finishing situation, shot zone, additional features and error cause for goals against. Raw fields: `pass_count`
- **Analysis**: Full analysis, e.g. for research or scouting: all facets at all levels and all raw fields. Raw fields: `pass_count`, `shot_location`, `time_to_goal_s`, `players_involved`

| Facet | Basic | Coach | Analysis |
|---|---|---|---|
| Strength state | top level | all levels | all levels |
| Origin | top level | all levels | all levels |
| Set piece | – | top level | all levels |
| Turnover zone | – | all levels | all levels |
| Shot technique | top level | all levels | all levels |
| Finishing situation | – | all levels | all levels |
| Last pass | top level | all levels | all levels |
| Shot zone | – | all levels | all levels |
| Additional features | – | all levels | all levels |
| Game context | all levels | all levels | all levels |
| Error cause (goal against) | – | all levels | all levels |
| Turnover action | – | – | all levels |
| Defensive pressure | – | – | all levels |

## Raw fields

Measurable values from which categories are calculated. Thresholds may change, raw data stays valid.

- **`pass_count`** (integer) – Passes in opponent half: Number of passes by the attacking team in the opponent half before the goal. Basis for fb:origin.organised.direct and fb:origin.organised.set_offense.
- **`shot_location`** (point) – Shot location: Shot coordinates in metres: x = 0 at the own end line to 40 at the opponent's, y = 0 to 20 from left to right in the direction of attack. Basis for the facet zone.
- **`time_to_goal_s`** (number) – Time from turnover to goal: Seconds between winning the ball and the goal. KIHU uses the thresholds 3, 6, 10 and 30 seconds.
- **`players_involved`** (integer) – Players involved: Number of distinct players of the scoring team touching the ball from the turnover to the goal, including the scorer.

<a id="strength"></a>
## Strength state (Spielstärke)

Number of field players on court from the scoring team's perspective, whether it results from penalties or a pulled goalkeeper. Whether a goal was empty is captured by the additional features “empty net” and “own net empty”. Largely derivable from penalty data in league systems such as the German Saisonmanager.

- **Even strength** · _Gleichzahl_ · `fb:strength.even`  
  Both teams have the same number of field players and a goalkeeper in goal.  
  - **5 on 5** · _5 gegen 5_ · `fb:strength.even.5v5`  
    Regular even strength.  
    ↔ KIHU2016: “5v5 (special situations overview)” (exactMatch)  
  - **4 on 4** · _4 gegen 4_ · `fb:strength.even.4v4`  
    Even strength due to one penalty on each team.  
  - **3 on 3** · _3 gegen 3_ · `fb:strength.even.3v3`  
    Even strength due to two penalties on each team.  
- **Power play** · _Überzahl_ · `fb:strength.pp`  
  The scoring team has more field players on court than the opponent, due to an opponent penalty or its own pulled goalkeeper.  
  ↔ KIHU2016: “Power play” (narrowMatch)  
  - **5 on 4** · _5 gegen 4_ · `fb:strength.pp.5v4`  
    Single power play.  
  - **5 on 3** · _5 gegen 3_ · `fb:strength.pp.5v3`  
    Double power play.  
  - **4 on 3** · _4 gegen 3_ · `fb:strength.pp.4v3`  
    Power play with penalties on both teams.  
  - **6 on 5** · _6 gegen 5_ · `fb:strength.pp.6v5`  
    Special case of power play: the scoring team has pulled its own goalkeeper for a sixth field player, leaving its own goal empty.  
    _Also: Extra attacker_  
    ↔ KIHU2016: “Without goalkeeper” (broadMatch)  
  - **6 on 4** · _6 gegen 4_ · `fb:strength.pp.6v4`  
    Special case of power play: opponent penalty plus own goalkeeper pulled for a sixth field player.  
    _Also: Power play with extra attacker_  
    ↔ KIHU2016: “Without goalkeeper” (broadMatch)  
- **Shorthanded** · _Unterzahl_ · `fb:strength.sh`  
  The scoring team has fewer field players on court than the opponent, due to its own penalty or because the opponent has pulled its goalkeeper.  
  ↔ KIHU2016: “Short-handed” (narrowMatch)  
  - **4 on 5** · _4 gegen 5_ · `fb:strength.sh.4v5`  
    Single short-handed situation.  
  - **3 on 5** · _3 gegen 5_ · `fb:strength.sh.3v5`  
    Double short-handed situation.  
  - **3 on 4** · _3 gegen 4_ · `fb:strength.sh.3v4`  
    Short-handed with penalties on both teams.  
  - **5 on 6 (empty net)** · _5 gegen 6 (leeres Tor)_ · `fb:strength.sh.5v6`  
    Special case of short-handed play: the opponent has pulled its goalkeeper for a sixth field player and the goal is scored into the empty net.  
    _Also: Empty net_  
    ↔ KIHU2016: “Without goalkeeper” (broadMatch)  

<a id="origin"></a>
## Origin (Entstehung)

How the attack that led to the goal developed.

- **Organised attack** · _Organisierter Angriff_ · `fb:origin.organised`  
  Structured attack against a set defence. Parent concept for direct attack and set offense.  
  ↔ KIHU2016: “Organised attack” (exactMatch)  
  - **Direct attack** · _Direktangriff_ · `fb:origin.organised.direct`  
    Attack against a set defence with at most 2 passes in the opponent half. Derivable from the raw field pass_count (threshold: <= 2).  
  - **Set offense** · _Positionsangriff_ · `fb:origin.organised.set_offense`  
    Attack against a set defence with more than 2 passes in the opponent half (ice hockey: cycle). Derivable from the raw field pass_count (threshold: > 2).  
- **Fast attack** · _Schneller Angriff_ · `fb:origin.fast_attack`  
  Quick attack from the own half against a defence that is already set.  
  ↔ KIHU2016: “Fast attack” (exactMatch)  
- **Transition / counter attack** · _Konter_ · `fb:origin.transition`  
  Quick attack immediately after winning the ball, before the opponent has organised its defence.  
  - **Turnaround** · _Umschaltangriff_ · `fb:origin.transition.turnaround`  
    Attack straight at goal directly after a turnover, often with an immediate shot, without numerical advantage in the attacking situation.  
    ↔ KIHU2016: “Turnaround” (exactMatch)  
  - **Counter attack** · _Konter mit Überzahl_ · `fb:origin.transition.counter`  
    Quick attack after a turnover with numerical advantage in the attacking situation (1-0, 2-1, 3-2).  
    ↔ KIHU2016: “Counter attack” (exactMatch)  
- **Forecheck / high press** · _Nach Pressing_ · `fb:origin.pressing`  
  Goal after winning the ball through pressing in the opponent half.  
  ↔ KIHU2016: “Turnaround / Counter attack + turnover zone: offensive” (relatedMatch)  
- **Set piece** · _Nach Standard_ · `fb:origin.set_piece`  
  Goal directly from a set piece; details in the facet setpiece.  
- **Other origin** · _Sonstige Entstehung_ · `fb:origin.other`  
  None of the categories fits. Please add a comment.  

<a id="setpiece"></a>
## Set piece (Standardsituation)

Whether and which set piece directly preceded the goal. Only meaningful if origin = fb:origin.set_piece; otherwise fb:setpiece.none.

_Asked only if Origin = Set piece._

- **No set piece** · _Keine Standardsituation_ · `fb:setpiece.none`  
  No set piece preceded the goal.  
- **Free hit** · _Freischlag_ · `fb:setpiece.free_hit`  
  Goal from or after a free hit.  
  ↔ KIHU2016: “Free hit” (exactMatch)  
  - **Free hit, direct** · _Freischlag direkt_ · `fb:setpiece.free_hit.direct`  
    Free hit converted directly or with one touch.  
  - **Free hit, played** · _Freischlag ausgespielt_ · `fb:setpiece.free_hit.played`  
    Free hit with a rehearsed variation over several passes.  
- **Hit-in** · _Einschlag_ · `fb:setpiece.hit_in`  
  Goal after a hit-in from the side boards.  
  ↔ KIHU2016: “Hit-in” (exactMatch)  
- **Face-off** · _Bully_ · `fb:setpiece.faceoff`  
  Goal directly after a won face-off.  
- **Penalty shot** · _Penalty_ · `fb:setpiece.penalty_shot`  
  Penalty shot during regular playing time.  
  ↔ KIHU2016: “Penalty shot” (exactMatch)  
- **Shootout** · _Penaltyschießen_ · `fb:setpiece.shootout`  
  Goal in a penalty shootout after the end of the game.  
- **Other set piece** · _Sonstige Standardsituation_ · `fb:setpiece.other`  
  Other set piece. Please add a comment.  

<a id="turnover"></a>
## Turnover zone (Ballgewinn-Zone)

Where the ball was won before the attack. Relevant for transition and pressing; otherwise fb:turnover.none.

_Asked only if Origin = Transition / counter attack, Forecheck / high press._

- **No turnover** · _Kein Ballgewinn_ · `fb:turnover.none`  
  The attack did not result from a turnover (e.g. own build-up, set piece).  
- **Defensive third** · _Eigenes Drittel_ · `fb:turnover.defensive`  
  Ball won in the own third.  
  ↔ KIHU2016: “Defensive zone” (exactMatch)  
- **Middle third** · _Mittelzone_ · `fb:turnover.middle`  
  Ball won in the middle third.  
  ↔ KIHU2016: “Neutral zone” (exactMatch)  
- **Offensive third** · _Angriffsdrittel_ · `fb:turnover.offensive`  
  Ball won in the opponent third (football: high turnover).  
  ↔ KIHU2016: “Offensive zone” (exactMatch)  

<a id="shot"></a>
## Shot technique (Schusstechnik)

Movement used to bring the ball towards the goal. Independent of the finishing situation (facet finish): a one-timer can, for example, be a slap shot or a wrist shot.

- **Slap shot** · _Schlagschuss_ · `fb:shot.slap`  
  Shot with a backswing in which the stick hits the ball from the swing.  
  ↔ KIHU2016: “Slap shot” (exactMatch)  
- **Drag shot** · _Schlenzer_ · `fb:shot.drag`  
  The ball is carried on the blade without a backswing and accelerated by a pulling motion.  
  ↔ KIHU2016: “Drag shot” (narrowMatch)  
  ↔ KIHU2016: “Sweeper” (narrowMatch)  
  - **Drag shot from curved run** · _Schlenzer aus dem Bogenlauf_ · `fb:shot.drag.curve`  
    Drag shot in which the shooter carries the ball in a curve on the blade and shoots out of this motion. A drag shot from a standing position counts here, as the ball is carried in a very short curve.  
    _Also: Sweeper_  
    ↔ KIHU2016: “Sweeper” (exactMatch)  
  - **Drag shot from straight run** · _Schlenzer aus geradlinigem Lauf_ · `fb:shot.drag.straight`  
    Drag shot in which the shooter carries the ball in a straight line and shoots without a curve.  
    ↔ KIHU2016: “Drag shot” (closeMatch)  
- **Wrist shot** · _Handgelenkschuss_ · `fb:shot.wrist`  
  The ball is shot briefly from the wrist, without a backswing and without carrying it for long.  
  - **Snap shot** · _Schneller Handgelenkschuss_ · `fb:shot.wrist.snap`  
    Very short, explosive wrist shot, often directly after receiving the ball.  
    ↔ KIHU2016: “Fast wrist / snap shot” (exactMatch)  
  - **Pure wrist shot** · _Klassischer Handgelenkschuss_ · `fb:shot.wrist.pure`  
    Wrist shot with a short, controlled carry of the ball.  
    ↔ KIHU2016: “Pure wrist shot” (exactMatch)  
- **No shot motion** · _Keine Schussbewegung_ · `fb:shot.none`  
  The ball goes in without an actual shot, e.g. deflected, poked in or placed with a zorro.  
- **Other technique** · _Sonstige Schusstechnik_ · `fb:shot.other`  
  Other technique. Please add a comment.  

<a id="finish"></a>
## Finishing situation (Abschlusssituation)

Situation in which the goal is finished: from possession, directly from a pass, after a rebound, etc.

- **From possession** · _Aus der Ballführung_ · `fb:finish.controlled`  
  Shot after receiving the ball or out of a dribble.  
- **One-timer** · _Direktabnahme_ · `fb:finish.one_timer`  
  The ball is converted directly from the pass without receiving it.  
- **Volley** · _Volley_ · `fb:finish.volley`  
  The ball is converted out of the air.  
  ↔ KIHU2016: “Volley” (exactMatch)  
- **Rebound** · _Nachschuss_ · `fb:finish.rebound`  
  Conversion of a rebound after a goalkeeper save or off the post.  
  ↔ KIHU2016: “Rebound” (exactMatch)  
- **Deflection / tip-in** · _Ablenkung_ · `fb:finish.deflection`  
  An attacker deliberately redirects a shot or pass.  
  ↔ KIHU2016: “Deflection” (exactMatch)  
  ↔ KIHU2016: “Steered or deflected shot in front of goal” (closeMatch)  
- **Deke** · _Ausspielen_ · `fb:finish.deke`  
  The goalkeeper is beaten with a feint and the ball is pushed into the goal.  
  ↔ KIHU2016: “Feint / dribble against goalkeeper” (exactMatch)  
- **Wraparound** · _Ums Tor_ · `fb:finish.wraparound`  
  The attacker goes around the goal and finishes from the side.  
- **Airhook / Zorro** · _Zorro_ · `fb:finish.zorro`  
  The ball is lifted on the blade from behind the goal and placed over the crossbar.  
  ↔ KIHU2016: “Zorro / oldtimer from behind goal” (exactMatch)  
- **Other** · _Sonstige Abschlusssituation_ · `fb:finish.other`  
  Other situation. Please add a comment.  

<a id="pass"></a>
## Last pass (Letzte Vorlage)

Type of the last pass before the shot.

- **Unassisted** · _Ohne Vorlage_ · `fb:pass.none`  
  Individual action, no pass immediately before the shot.  
- **Royal road pass** · _Querpass durch den Slot_ · `fb:pass.royal_road`  
  Pass that crosses the imaginary centre line between the goals in front of the net and forces the goalkeeper to move laterally.  
  ↔ KIHU2016: “Shot from cross-pass” (closeMatch)  
- **Cut-back** · _Rückpass von der Grundlinie_ · `fb:pass.cutback`  
  Pass from the end line or goal line back into the area behind.  
- **Pass from behind the net** · _Pass von hinter dem Tor_ · `fb:pass.behind_net`  
  Pass from the area behind the goal to the front of the goal.  
  ↔ KIHU2016: “Shot from a pass from behind the goal line” (exactMatch)  
- **Through pass** · _Steilpass_ · `fb:pass.through`  
  Pass into depth behind the defence, often before breakaways.  
- **Lateral pass** · _Seitlicher Pass_ · `fb:pass.lateral`  
  Pass parallel to the end line without crossing the slot.  
- **Other pass** · _Sonstige Vorlage_ · `fb:pass.other`  
  Other pass type. Please add a comment.  

<a id="zone"></a>
## Shot zone (Abschlusszone)

Zone of the shot. Calculated from the raw coordinates shot_location if available.

- **Slot** · _Slot_ · `fb:zone.slot`  
  Central area directly in front of the goal (high-danger area).  
  ↔ KIHU2016: “Best scoring area (triangle up to ~8 m)” (closeMatch)  
- **Half-space** · _Halbraum_ · `fb:zone.halfspace`  
  Area beside the slot at medium distance.  
- **Long range** · _Distanz_ · `fb:zone.distance`  
  Shot from a longer distance, central or from the half-space.  
- **Sharp angle** · _Spitzer Winkel_ · `fb:zone.sharp_angle`  
  Shot from a sharp angle close to the end line.  
  ↔ KIHU2016: “Shot breaking in from side or corner” (closeMatch)  
- **Behind the goal** · _Hinter dem Tor_ · `fb:zone.behind_goal`  
  Shot from the area behind the goal (e.g. zorro).  

<a id="tag"></a>
## Additional features (Zusatzmerkmale)

Freely combinable features (multi-select). An empty list means: checked, nothing applies. A missing field means: not captured.

- **Screen** · _Sichtbehinderung_ · `fb:tag.screen`  
  Players blocked the goalkeeper's view of the ball.  
  ↔ KIHU2016: “Screened shot” (exactMatch)  
- **Defender deflection** · _Abgefälscht durch Verteidiger_ · `fb:tag.defender_deflection`  
  The ball was deflected unstoppably by a defending player.  
- **Bad change (opponent)** · _Wechselfehler Gegner_ · `fb:tag.bad_change`  
  The goal happens during or because of a faulty line change by the opponent.  
- **Breakaway** · _Durchbruch_ · `fb:tag.breakaway`  
  The attacker runs alone towards the goalkeeper.  
  ↔ KIHU2016: “Breakaway” (exactMatch)  
- **Goalie out of position** · _Torhüter außer Position_ · `fb:tag.goalie_out`  
  The goalkeeper was not in basic position (e.g. after a save, after leaving the crease).  
- **Empty net** · _Ins leere Tor_ · `fb:tag.empty_net`  
  The opponent's goal was empty when the goal was scored because the opponent had pulled its goalkeeper. Always set, also in addition to 5 on 6 or at even strength on court.  
- **Own net empty** · _Eigenes Tor leer_ · `fb:tag.own_net_empty`  
  The scoring team played without a goalkeeper when scoring. Always set, also in addition to 6 on 5 or 6 on 4, or when a penalised team has pulled its goalkeeper despite the penalty.  
- **Own goal** · _Eigentor_ · `fb:tag.own_goal`  
  The ball was put into their own goal by a defending player.  
  ↔ KIHU2016: “Own goal” (exactMatch)  
- **East-west movement** · _Querbewegung (East-West)_ · `fb:tag.lateral_movement`  
  The shooter moves across the goal before or while shooting, forcing the goalkeeper to shift. In ice hockey, east-west movement is one of the strongest factors for goals. A cross-slot pass is captured in the facet last pass.  
  _Also: Lateral movement_  
  ↔ KIHU2016: “Shot after lateral movement” (exactMatch)  
- **Shot while rushing** · _Abschluss aus dem Lauf_ · `fb:tag.rush`  
  The shooter finishes at high running speed towards the goal.  
  ↔ KIHU2016: “Shot while rushing toward goal” (exactMatch)  
- **Backhand** · _Rückhand_ · `fb:tag.backhand`  
  Shot with the backhand side of the blade; combinable with any shot technique.  
  ↔ KIHU2016: “Backhand” (exactMatch)  

<a id="context"></a>
## Game context (Spielkontext)

Significance of the goal for the score. Fully derivable from league data, do not tag.

- **Equalizer** · _Ausgleich_ · `fb:context.equalizer`  
  Goal that ties the game.  
- **Go-ahead goal** · _Führungstreffer_ · `fb:context.go_ahead`  
  Goal that gives the lead from a tie.  
- **Extends lead** · _Ausbau der Führung_ · `fb:context.extend_lead`  
  Goal while already leading.  
- **Reduces deficit** · _Anschlusstreffer_ · `fb:context.reduce_deficit`  
  Goal while trailing, without tying the game.  
- **Game-winning goal** · _Siegtor_ · `fb:context.game_winning`  
  The goal after which the winning team stayed ahead until the end (ice hockey definition: GWG).  

<a id="cause"></a>
## Error cause (goal against) (Fehlerursache (Gegentor))

Only for goals against, from the defending team's perspective.

_Only for goals against._

- **No apparent error** · _Kein erkennbarer Fehler_ · `fb:cause.none`  
  Goal against without a clear individual or tactical error.  
- **Turnover in build-up** · _Ballverlust im Aufbau_ · `fb:cause.turnover_buildup`  
  Loss of possession in the own half during the build-up.  
- **Lost duel** · _Verlorener Zweikampf_ · `fb:cause.lost_duel`  
  A decisive duel was lost.  
  ↔ KIHU2016: “Lost duel” (exactMatch)  
- **Marking error** · _Zuordnungsfehler_ · `fb:cause.marking`  
  An opponent was unmarked or a space was left open.  
  ↔ KIHU2016: “Poor marking” (exactMatch)  
- **Bad change (own)** · _Eigener Wechselfehler_ · `fb:cause.bad_change`  
  Goal against during or because of an own faulty line change.  
- **Goalie error** · _Torhüterfehler_ · `fb:cause.goalie_error`  
  Stoppable shot that went in because of a goalkeeper error.  
- **Missed block** · _Verpasster Block_ · `fb:cause.missed_block`  
  A defender could have blocked the shot.  
  ↔ KIHU2016: “Missed block” (exactMatch)  
- **Weak pressure** · _Zu wenig Druck_ · `fb:cause.weak_pressure`  
  The opponent in possession was not put under sufficient pressure.  
  ↔ KIHU2016: “Weak pressure” (exactMatch)  
- **Poor ball protection** · _Schwache Ballsicherung_ · `fb:cause.ball_protection`  
  The ball was lost due to insufficient shielding.  
  ↔ KIHU2016: “Poor ball protection” (exactMatch)  
- **Failed short pass** · _Misslungener Kurzpass_ · `fb:cause.failed_pass`  
  A short pass does not arrive and starts the opponent's attack.  
  _Note: Distinction from fb:cause.turnover_buildup: this concept describes the action, turnover_buildup the phase of play._  
  ↔ KIHU2016: “Failed short pass” (exactMatch)  
- **Other cause** · _Sonstige Ursache_ · `fb:cause.other`  
  Other cause. Please add a comment.  

<a id="turnover_action"></a>
## Turnover action (Art des Ballgewinns)

Action by which the scoring team won the ball. Complements the facet turnover (zone).

_Asked only if Origin = Transition / counter attack, Forecheck / high press._

- **No turnover** · _Kein Ballgewinn_ · `fb:turnover_action.none`  
  The attack did not result from a turnover in play (e.g. own build-up).  
- **Restart** · _Spielfortsetzung_ · `fb:turnover_action.restart`  
  Possession from a free hit, hit-in or face-off.  
  ↔ KIHU2016: “Free hit or hit-in / Face-off” (closeMatch)  
- **Opponent loss of control** · _Ballverlust Gegner_ · `fb:turnover_action.opponent_error`  
  The opponent loses the ball without direct influence, e.g. a failed reception.  
  ↔ KIHU2016: “Possession (opponent's loss of control)” (exactMatch)  
- **Interception** · _Abgefangener Pass_ · `fb:turnover_action.interception`  
  An opponent pass is intercepted or cut off.  
  ↔ KIHU2016: “Interception or cover” (exactMatch)  
- **Duel** · _Zweikampf_ · `fb:turnover_action.duel`  
  Ball won in a direct duel.  
  ↔ KIHU2016: “Duel” (exactMatch)  
- **Blocked shot** · _Geblockter Schuss_ · `fb:turnover_action.blocked_shot`  
  Ball won after blocking an opponent shot.  
  ↔ KIHU2016: “Blocked shot” (exactMatch)  
- **Pressure** · _Druck_ · `fb:turnover_action.pressure`  
  Under pressure, the opponent misplaces a pass or loses the ball.  
  ↔ KIHU2016: “Pressure” (exactMatch)  
- **Steal** · _Ball abgenommen_ · `fb:turnover_action.steal`  
  The ball is actively taken off the opponent's stick.  
  ↔ KIHU2016: “Steal” (exactMatch)  
- **First to the ball** · _Erster am Ball_ · `fb:turnover_action.loose_ball`  
  Ball won by reaching a loose ball first.  
  ↔ KIHU2016: “First to the ball” (exactMatch)  
- **Goalkeeper** · _Torhüter_ · `fb:turnover_action.goalie`  
  Possession through a caught ball or throw-out by the own goalkeeper.  
- **Other** · _Sonstiger Ballgewinn_ · `fb:turnover_action.other`  
  Other type. Please add a comment.  
  ↔ KIHU2016: “Other” (exactMatch)  

<a id="pressure"></a>
## Defensive pressure (Defensivdruck)

Pressure by defenders on the shooter at the moment of the shot.

- **No pressure** · _Kein Druck_ · `fb:pressure.none`  
  Nearest defender about 2 m or further away.  
  ↔ KIHU2016: “No pressure” (exactMatch)  
- **Small pressure** · _Geringer Druck_ · `fb:pressure.low`  
  One defender about 1 m away.  
  ↔ KIHU2016: “Small pressure” (exactMatch)  
- **Moderate pressure** · _Mittlerer Druck_ · `fb:pressure.moderate`  
  One defender right at the shooter, disturbing the shot.  
  ↔ KIHU2016: “Moderate pressure” (exactMatch)  
- **High pressure** · _Hoher Druck_ · `fb:pressure.high`  
  Two or more defenders right at the shooter.  
  ↔ KIHU2016: “High pressure” (exactMatch)  

## Alignment: Analysis of Goal Scoring in the IFF Men's World Floorball Championships 2016

Kauppi, J., Vänttinen, T., Häyrinen, M., Speldewinde, D., Kettunen, P., Liljelund, J. & Ollikainen, J. (2018). KIHU – Research Institute for Olympic Sports, Finland.

Source: https://archive.floorball.sport/cloudfront/2018/11/2018_how_to_score_goals_in_floorball_KIHU_2.pdf

| External term | Relation | Term here |
|---|---|---|
| 5v5 (special situations overview) | exactMatch | 5 on 5 (`fb:strength.even.5v5`) |
| Backhand | exactMatch | Backhand (`fb:tag.backhand`) |
| Best scoring area (triangle up to ~8 m) | closeMatch | Slot (`fb:zone.slot`) |
| Blocked shot | exactMatch | Blocked shot (`fb:turnover_action.blocked_shot`) |
| Breakaway | exactMatch | Breakaway (`fb:tag.breakaway`) |
| Counter attack | exactMatch | Counter attack (`fb:origin.transition.counter`) |
| Defensive zone | exactMatch | Defensive third (`fb:turnover.defensive`) |
| Deflection | exactMatch | Deflection / tip-in (`fb:finish.deflection`) |
| Drag shot | narrowMatch | Drag shot (`fb:shot.drag`) |
| Drag shot | closeMatch | Drag shot from straight run (`fb:shot.drag.straight`) |
| Duel | exactMatch | Duel (`fb:turnover_action.duel`) |
| Failed short pass | exactMatch | Failed short pass (`fb:cause.failed_pass`) |
| Fast attack | exactMatch | Fast attack (`fb:origin.fast_attack`) |
| Fast wrist / snap shot | exactMatch | Snap shot (`fb:shot.wrist.snap`) |
| Feint / dribble against goalkeeper | exactMatch | Deke (`fb:finish.deke`) |
| First to the ball | exactMatch | First to the ball (`fb:turnover_action.loose_ball`) |
| Free hit | exactMatch | Free hit (`fb:setpiece.free_hit`) |
| Free hit or hit-in / Face-off | closeMatch | Restart (`fb:turnover_action.restart`) |
| High pressure | exactMatch | High pressure (`fb:pressure.high`) |
| Hit-in | exactMatch | Hit-in (`fb:setpiece.hit_in`) |
| Interception or cover | exactMatch | Interception (`fb:turnover_action.interception`) |
| Lost duel | exactMatch | Lost duel (`fb:cause.lost_duel`) |
| Missed block | exactMatch | Missed block (`fb:cause.missed_block`) |
| Moderate pressure | exactMatch | Moderate pressure (`fb:pressure.moderate`) |
| Neutral zone | exactMatch | Middle third (`fb:turnover.middle`) |
| No pressure | exactMatch | No pressure (`fb:pressure.none`) |
| Offensive zone | exactMatch | Offensive third (`fb:turnover.offensive`) |
| Organised attack | exactMatch | Organised attack (`fb:origin.organised`) |
| Other | exactMatch | Other (`fb:turnover_action.other`) |
| Own goal | exactMatch | Own goal (`fb:tag.own_goal`) |
| Penalty shot | exactMatch | Penalty shot (`fb:setpiece.penalty_shot`) |
| Poor ball protection | exactMatch | Poor ball protection (`fb:cause.ball_protection`) |
| Poor marking | exactMatch | Marking error (`fb:cause.marking`) |
| Possession (opponent's loss of control) | exactMatch | Opponent loss of control (`fb:turnover_action.opponent_error`) |
| Power play | narrowMatch | Power play (`fb:strength.pp`) |
| Pressure | exactMatch | Pressure (`fb:turnover_action.pressure`) |
| Pure wrist shot | exactMatch | Pure wrist shot (`fb:shot.wrist.pure`) |
| Rebound | exactMatch | Rebound (`fb:finish.rebound`) |
| Screened shot | exactMatch | Screen (`fb:tag.screen`) |
| Short-handed | narrowMatch | Shorthanded (`fb:strength.sh`) |
| Shot after lateral movement | exactMatch | East-west movement (`fb:tag.lateral_movement`) |
| Shot breaking in from side or corner | closeMatch | Sharp angle (`fb:zone.sharp_angle`) |
| Shot from a pass from behind the goal line | exactMatch | Pass from behind the net (`fb:pass.behind_net`) |
| Shot from cross-pass | closeMatch | Royal road pass (`fb:pass.royal_road`) |
| Shot while rushing toward goal | exactMatch | Shot while rushing (`fb:tag.rush`) |
| Slap shot | exactMatch | Slap shot (`fb:shot.slap`) |
| Small pressure | exactMatch | Small pressure (`fb:pressure.low`) |
| Steal | exactMatch | Steal (`fb:turnover_action.steal`) |
| Steered or deflected shot in front of goal | closeMatch | Deflection / tip-in (`fb:finish.deflection`) |
| Sweeper | narrowMatch | Drag shot (`fb:shot.drag`) |
| Sweeper | exactMatch | Drag shot from curved run (`fb:shot.drag.curve`) |
| Turnaround | exactMatch | Turnaround (`fb:origin.transition.turnaround`) |
| Turnaround / Counter attack + turnover zone: offensive | relatedMatch | Forecheck / high press (`fb:origin.pressing`) |
| Volley | exactMatch | Volley (`fb:finish.volley`) |
| Weak pressure | exactMatch | Weak pressure (`fb:cause.weak_pressure`) |
| Without goalkeeper | broadMatch | 6 on 5 (`fb:strength.pp.6v5`) |
| Without goalkeeper | broadMatch | 6 on 4 (`fb:strength.pp.6v4`) |
| Without goalkeeper | broadMatch | 5 on 6 (empty net) (`fb:strength.sh.5v6`) |
| Zorro / oldtimer from behind goal | exactMatch | Airhook / Zorro (`fb:finish.zorro`) |
