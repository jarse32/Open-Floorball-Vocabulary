# Open Floorball Vocabulary – v0.4.0

Easier to browse: the [interactive term browser](https://jarse32.github.io/Open-Floorball-Vocabulary/?lang=fi).

Other languages: [English](terms.md) · [Deutsch](begriffe.md) · [Svenska](terms.sv.md) · [Čeština](terms.cs.md)

Modules: **Maalit** · [Laukaukset](shots.fi.md)

Controlled vocabulary for describing goals in floorball, organised in attributes.

⚠️ **Draft translation.** These labels have not been reviewed by native floorball experts yet. Definitions are shown in English. [Help improve them](../../../issues/new/choose).

## Contents

- **Pelitilanne:** [Kentällisten määrä](#strength) · [Ottelutilanne](#context)
- **Hyökkäyksen synty:** [Syntytapa](#origin) · [Erikoistilanne](#setpiece) · [Pallonriiston alue](#turnover) · [Pallonriiston tapa](#turnover_action)
- **Viimeistely:** [Viimeinen syöttö](#pass) · [Laukaustekniikka](#shot) · [Viimeistelytilanne](#finish) · [Laukausalue](#zone) · [Puolustuksen paine](#pressure) · [Lisätunnisteet](#tag)
- **Päästetyt maalit:** [Virheen syy (päästetty maali)](#cause)
- [Tagging profiles](#profiles) · [Raw fields](#raw-fields)


## Pelitilanne

<a id="strength"></a>
### Kentällisten määrä

Number of field players on court from the scoring team's perspective, whether it results from penalties or a pulled goalkeeper. Whether a goal was empty is captured by the additional features “empty net” and “own net empty”. Largely derivable from penalty data in league systems such as the German Saisonmanager.

_derivable from league data_

| Term | English | Definition | ID |
|---|---|---|---|
| **Tasakentällisin** | Even strength | Both teams have the same number of field players on court. Whether a goal is empty is captured by the additional features. | `fb:strength.even` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 5 vastaan 5 | 5 on 5 | Regular even strength. | `fb:strength.even.5v5` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 4 vastaan 4 | 4 on 4 | Even strength due to one penalty on each team. | `fb:strength.even.4v4` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 3 vastaan 3 | 3 on 3 | Even strength due to two penalties on each team. | `fb:strength.even.3v3` |
| **Ylivoima** | Power play | The scoring team has more field players on court than the opponent, due to an opponent penalty or its own pulled goalkeeper. | `fb:strength.pp` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 5 vastaan 4 | 5 on 4 | Single power play. | `fb:strength.pp.5v4` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 5 vastaan 3 | 5 on 3 | Double power play. | `fb:strength.pp.5v3` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 4 vastaan 3 | 4 on 3 | Power play with penalties on both teams. | `fb:strength.pp.4v3` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 6 vastaan 5 | 6 on 5 | Special case of power play: the scoring team has pulled its own goalkeeper for a sixth field player, leaving its own goal empty.<br>_Also: Extra attacker_ | `fb:strength.pp.6v5` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 6 vastaan 4 | 6 on 4 | Special case of power play: opponent penalty plus own goalkeeper pulled for a sixth field player.<br>_Also: Power play with extra attacker_ | `fb:strength.pp.6v4` |
| **Alivoima** | Shorthanded | The scoring team has fewer field players on court than the opponent, due to its own penalty or because the opponent has pulled its goalkeeper. | `fb:strength.sh` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 4 vastaan 5 | 4 on 5 | Single short-handed situation. | `fb:strength.sh.4v5` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 3 vastaan 5 | 3 on 5 | Double short-handed situation. | `fb:strength.sh.3v5` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 3 vastaan 4 | 3 on 4 | Short-handed with penalties on both teams. | `fb:strength.sh.3v4` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ 5 vastaan 6 (tyhjä maali) | 5 on 6 (empty net) | Special case of short-handed play: the opponent has pulled its goalkeeper for a sixth field player and the goal is scored into the empty net.<br>_Also: Empty net_ | `fb:strength.sh.5v6` |

<a id="context"></a>
### Ottelutilanne

Significance of the goal for the score. Fully derivable from league data, do not tag.

_derivable from league data_

| Term | English | Definition | ID |
|---|---|---|---|
| **Tasoitus** | Equalizer | Goal that ties the game. | `fb:context.equalizer` |
| **Johtomaali** | Go-ahead goal | Goal that gives the lead from a tie. | `fb:context.go_ahead` |
| **Johdon kasvatus** | Extends lead | Goal while already leading. | `fb:context.extend_lead` |
| **Kavennus** | Reduces deficit | Goal while trailing, without tying the game. | `fb:context.reduce_deficit` |
| **Voittomaali** | Game-winning goal | The goal after which the winning team stayed ahead until the end (ice hockey definition: GWG). | `fb:context.game_winning` |


## Hyökkäyksen synty

<a id="origin"></a>
### Syntytapa

How the attack that led to the goal developed.

_**required**_

| Term | English | Definition | ID |
|---|---|---|---|
| **Asetettu hyökkäys** | Organised attack | Structured attack against a set defence. Parent concept for direct attack and set offense. | `fb:origin.organised` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Suora hyökkäys | Direct attack | Attack against a set defence with at most 2 passes in the opponent half. Derivable from the raw field pass_count (threshold: <= 2). | `fb:origin.organised.direct` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Asemahyökkäys | Set offense | Attack against a set defence with more than 2 passes in the opponent half (ice hockey: cycle). Derivable from the raw field pass_count (threshold: > 2). | `fb:origin.organised.set_offense` |
| **Nopea hyökkäys** | Fast attack | Quick attack from the own half against a defence that is already set. | `fb:origin.fast_attack` |
| **Vastahyökkäys** | Transition / counter attack | Quick attack immediately after winning the ball, before the opponent has organised its defence. | `fb:origin.transition` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Nopea käännös | Turnaround | Attack straight at goal directly after a turnover, often with an immediate shot, without numerical advantage in the attacking situation. | `fb:origin.transition.turnaround` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Vastahyökkäys ylivoimalla | Counter attack | Quick attack after a turnover with numerical advantage in the attacking situation (1-0, 2-1, 3-2). | `fb:origin.transition.counter` |
| **Prässin jälkeen** | Forecheck / high press | Goal after winning the ball through pressing in the opponent half. | `fb:origin.pressing` |
| **Erikoistilanteesta** | Set piece | Goal directly from a set piece; details in the attribute set piece. | `fb:origin.set_piece` |
| **Muu syntytapa** | Other origin | None of the categories fits. Please add a comment. | `fb:origin.other` |

<a id="setpiece"></a>
### Erikoistilanne

Whether and which set piece directly preceded the goal. Only meaningful if origin = fb:origin.set_piece; otherwise fb:setpiece.none.

_Asked only if Syntytapa = Erikoistilanteesta._

| Term | English | Definition | ID |
|---|---|---|---|
| **Ei erikoistilannetta** | No set piece | No set piece preceded the goal. | `fb:setpiece.none` |
| **Vapaalyönti** | Free hit | Goal from or after a free hit. | `fb:setpiece.free_hit` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Vapaalyönti, suora | Free hit, direct | Free hit converted directly or with one touch. | `fb:setpiece.free_hit.direct` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Vapaalyönti, harjoiteltu kuvio | Free hit, played | Free hit with a rehearsed variation over several passes. | `fb:setpiece.free_hit.played` |
| **Sivurajalyönti** | Hit-in | Goal after a hit-in from the side boards. | `fb:setpiece.hit_in` |
| **Aloitus** | Face-off | Goal directly after a won face-off. | `fb:setpiece.faceoff` |
| **Rangaistuslaukaus** | Penalty shot | Penalty shot during regular playing time. | `fb:setpiece.penalty_shot` |
| **Voittolaukauskilpailu** | Shootout | Goal in a penalty shootout after the end of the game. | `fb:setpiece.shootout` |
| **Muu erikoistilanne** | Other set piece | Other set piece. Please add a comment. | `fb:setpiece.other` |

<a id="turnover"></a>
### Pallonriiston alue

Where the ball was won before the attack. Relevant for transition and pressing; otherwise fb:turnover.none.

_Asked only if Syntytapa = Vastahyökkäys, Prässin jälkeen._

| Term | English | Definition | ID |
|---|---|---|---|
| **Ei pallonriistoa** | No turnover | The attack did not result from a turnover (e.g. own build-up, set piece). | `fb:turnover.none` |
| **Oma kolmannes** | Defensive third | Ball won in the own third. | `fb:turnover.defensive` |
| **Keskialue** | Middle third | Ball won in the middle third. | `fb:turnover.middle` |
| **Hyökkäyskolmannes** | Offensive third | Ball won in the opponent third (football: high turnover). | `fb:turnover.offensive` |

<a id="turnover_action"></a>
### Pallonriiston tapa

Action by which the scoring team won the ball. Complements the attribute turnover zone.

_Asked only if Syntytapa = Vastahyökkäys, Prässin jälkeen._

| Term | English | Definition | ID |
|---|---|---|---|
| **Ei pallonriistoa** | No turnover | The attack did not result from a turnover in play (e.g. own build-up). | `fb:turnover_action.none` |
| **Pelin uudelleenaloitus** | Restart | Possession from a free hit, hit-in or face-off. | `fb:turnover_action.restart` |
| **Vastustajan pallonmenetys** | Opponent loss of control | The opponent loses the ball without direct influence, e.g. a failed reception. | `fb:turnover_action.opponent_error` |
| **Syötönkatko** | Interception | An opponent pass is intercepted or cut off. | `fb:turnover_action.interception` |
| **Kaksinkamppailu** | Duel | Ball won in a direct duel. | `fb:turnover_action.duel` |
| **Blokattu laukaus** | Blocked shot | Ball won after blocking an opponent shot. | `fb:turnover_action.blocked_shot` |
| **Paine** | Pressure | Under pressure, the opponent misplaces a pass or loses the ball. | `fb:turnover_action.pressure` |
| **Pallonriisto mailalta** | Steal | The ball is actively taken off the opponent's stick. | `fb:turnover_action.steal` |
| **Ensimmäisenä pallolla** | First to the ball | Ball won by reaching a loose ball first. | `fb:turnover_action.loose_ball` |
| **Maalivahti** | Goalkeeper | Possession through a caught ball or throw-out by the own goalkeeper. | `fb:turnover_action.goalie` |
| **Muu pallonriisto** | Other | Other type. Please add a comment. | `fb:turnover_action.other` |


## Viimeistely

<a id="pass"></a>
### Viimeinen syöttö

Type of the last pass before the shot.

_**required**_

| Term | English | Definition | ID |
|---|---|---|---|
| **Ilman syöttöä** | Unassisted | Individual action, no pass immediately before the shot. | `fb:pass.none` |
| **Poikittaissyöttö maalin edestä** | Royal road pass | Pass that crosses the imaginary centre line between the goals in front of the net and forces the goalkeeper to move laterally. | `fb:pass.royal_road` |
| **Takaisinveto päätyrajalta** | Cut-back | Pass from the end line or goal line back into the area behind. | `fb:pass.cutback` |
| **Syöttö maalin takaa** | Pass from behind the net | Pass from the area behind the goal to the front of the goal. | `fb:pass.behind_net` |
| **Syvyyssyöttö** | Through pass | Pass into depth behind the defence, often before breakaways. | `fb:pass.through` |
| **Sivuttaissyöttö** | Lateral pass | Pass parallel to the end line without crossing the slot. | `fb:pass.lateral` |
| **Muu syöttö** | Other pass | Other pass type. Please add a comment. | `fb:pass.other` |

<a id="shot"></a>
### Laukaustekniikka

Movement used to bring the ball towards the goal. Independent of the finishing situation (attribute finishing situation): a one-timer can, for example, be a slap shot or a wrist shot.

_**required**_

| Term | English | Definition | ID |
|---|---|---|---|
| **Lyöntilaukaus** | Slap shot | Shot with a backswing in which the stick hits the ball from the swing. | `fb:shot.slap` |
| **Vetolaukaus** | Drag shot | The ball is carried on the blade without a backswing and accelerated by a pulling motion. | `fb:shot.drag` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Vetolaukaus kaarresta | Drag shot from curved run | Drag shot in which the shooter carries the ball in a curve on the blade and shoots out of this motion. A drag shot from a standing position counts here, as the ball is carried in a very short curve.<br>_Also: Sweeper_ | `fb:shot.drag.curve` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Vetolaukaus suoraan | Drag shot from straight run | Drag shot in which the shooter carries the ball in a straight line and shoots without a curve. | `fb:shot.drag.straight` |
| **Rannelaukaus** | Wrist shot | The ball is shot briefly from the wrist, without a backswing and without carrying it for long. | `fb:shot.wrist` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Nopea rannelaukaus | Snap shot | Very short, explosive wrist shot, often directly after receiving the ball. | `fb:shot.wrist.snap` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Perinteinen rannelaukaus | Pure wrist shot | Wrist shot with a short, controlled carry of the ball. | `fb:shot.wrist.pure` |
| **Ei laukausliikettä** | No shot motion | The ball goes in without an actual shot, e.g. deflected, poked in or placed with a zorro. | `fb:shot.none` |
| **Muu laukaustekniikka** | Other technique | Other technique. Please add a comment. | `fb:shot.other` |

<a id="finish"></a>
### Viimeistelytilanne

Situation in which the goal is finished: from possession, directly from a pass, after a rebound, etc.

| Term | English | Definition | ID |
|---|---|---|---|
| **Pallonhallinnasta** | From possession | Shot after receiving the ball or out of a dribble. | `fb:finish.controlled` |
| **Suoraan syötöstä** | One-timer | The ball is converted directly from the pass without receiving it. | `fb:finish.one_timer` |
| **Ilmasta** | Volley | The ball is converted out of the air. | `fb:finish.volley` |
| **Irtopallo** | Rebound | Conversion of a ball that has rebounded and become loose, whether off the goalkeeper, the post, a field player or the boards. | `fb:finish.rebound` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Torjunnan jälkeen | After a save | The ball rebounds off the goalkeeper after a save and is converted. | `fb:finish.rebound.goalie` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Tolpasta tai ylärimasta | Off the post or crossbar | The ball rebounds off the post or crossbar and is converted. | `fb:finish.rebound.post` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Blokin jälkeen | After a block | The ball rebounds off a field player, usually after a blocked shot, and is converted. | `fb:finish.rebound.block` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Laidan kautta | Off the boards | The ball rebounds off the boards, for example after a shot wide of the goal, and is converted. | `fb:finish.rebound.board` |
| **Ohjaus** | Deflection / tip-in | An attacker deliberately redirects a shot or pass. A ball that first becomes loose and is then converted is a rebound. | `fb:finish.deflection` |
| **Maalivahdin harhautus** | Deke | The goalkeeper is beaten with a feint and the ball is pushed into the goal. | `fb:finish.deke` |
| **Maalin ympäri** | Wraparound | The attacker goes around the goal and finishes from the side. | `fb:finish.wraparound` |
| **Zorro** | Airhook / Zorro | The ball is lifted on the blade from behind the goal and placed over the crossbar. | `fb:finish.zorro` |
| **Muu viimeistelytilanne** | Other | Other situation. Please add a comment. | `fb:finish.other` |

<a id="zone"></a>
### Laukausalue

Zone of the shot. Calculated from the raw coordinates shot_location if available.

| Term | English | Definition | ID |
|---|---|---|---|
| **Maalin edusta** | Slot | Central area directly in front of the goal (high-danger area). | `fb:zone.slot` |
| **Puoliväli** | Half-space | Area beside the slot at medium distance. | `fb:zone.halfspace` |
| **Kaukaa** | Long range | Shot from a longer distance, central or from the half-space. | `fb:zone.distance` |
| **Ahdas kulma** | Sharp angle | Shot from a sharp angle close to the end line. | `fb:zone.sharp_angle` |
| **Maalin takaa** | Behind the goal | Shot from the area behind the goal (e.g. zorro). | `fb:zone.behind_goal` |

<a id="pressure"></a>
### Puolustuksen paine

Pressure by defenders on the shooter at the moment of the shot.

| Term | English | Definition | ID |
|---|---|---|---|
| **Ei painetta** | No pressure | Nearest defender about 2 m or further away. | `fb:pressure.none` |
| **Vähän painetta** | Small pressure | One defender about 1 m away. | `fb:pressure.low` |
| **Kohtalainen paine** | Moderate pressure | One defender right at the shooter, disturbing the shot. | `fb:pressure.moderate` |
| **Kova paine** | High pressure | Two or more defenders right at the shooter. | `fb:pressure.high` |

<a id="tag"></a>
### Lisätunnisteet

Freely combinable features (multi-select). An empty list means: checked, nothing applies. A missing field means: not captured.

_multiple choice_

| Term | English | Definition | ID |
|---|---|---|---|
| **Maskaus** | Screen | Players blocked the goalkeeper's view of the ball. | `fb:tag.screen` |
| **Puolustajan ohjaama** | Defender deflection | The ball was deflected directly and unstoppably into the goal by a defending player. If it rebounds and is converted afterwards, it is a rebound after a block. | `fb:tag.defender_deflection` |
| **Vastustajan vaihtovirhe** | Bad change (opponent) | The goal happens during or because of a faulty line change by the opponent. | `fb:tag.bad_change` |
| **Läpiajo** | Breakaway | The attacker runs alone towards the goalkeeper. | `fb:tag.breakaway` |
| **Maalivahti pois paikaltaan** | Goalie out of position | The goalkeeper was not in basic position (e.g. after a save, after leaving the crease). | `fb:tag.goalie_out` |
| **Tyhjään maaliin** | Empty net | The opponent's goal was empty when the goal was scored because the opponent had pulled its goalkeeper. Always set, also in addition to 5 on 6 or at even strength on court. | `fb:tag.empty_net` |
| **Oma maali tyhjä** | Own net empty | The scoring team played without a goalkeeper when scoring. Always set, also in addition to 6 on 5 or 6 on 4, or when a penalised team has pulled its goalkeeper despite the penalty. | `fb:tag.own_net_empty` |
| **Oma maali** | Own goal | The ball was put into their own goal by a defending player. | `fb:tag.own_goal` |
| **Sivuttaisliike (east-west)** | East-west movement | The shooter moves across the goal before or while shooting, forcing the goalkeeper to shift. In ice hockey, east-west movement is one of the strongest factors for goals. A cross-slot pass is captured in the attribute last pass.<br>_Also: Lateral movement_ | `fb:tag.lateral_movement` |
| **Laukaus vauhdista** | Shot while rushing | The shooter finishes at high running speed towards the goal. | `fb:tag.rush` |
| **Rysty** | Backhand | Shot with the backhand side of the blade; combinable with any shot technique. | `fb:tag.backhand` |


## Päästetyt maalit

<a id="cause"></a>
### Virheen syy (päästetty maali)

Errors that led to the goal against, from the defending team's perspective. Multiple choice, because goals against often result from a chain of errors.

_multiple choice_

_Only for goals against._

| Term | English | Definition | ID |
|---|---|---|---|
| **Ei selvää virhettä** | No apparent error | Goal against without a clear individual or tactical error. Not combined with other error causes. | `fb:cause.none` |
| **Pallonmenetys avauksessa** | Turnover in build-up | Loss of possession in the own half during the build-up. | `fb:cause.turnover_buildup` |
| **Hävitty kaksinkamppailu** | Lost duel | A decisive duel was lost. | `fb:cause.lost_duel` |
| **Peittovirhe** | Marking error | An opponent was unmarked or a space was left open. | `fb:cause.marking` |
| **Oma vaihtovirhe** | Bad change (own) | Goal against during or because of an own faulty line change. | `fb:cause.bad_change` |
| **Maalivahdin virhe** | Goalie error | Stoppable shot that went in because of a goalkeeper error. | `fb:cause.goalie_error` |
| **Epäonnistunut blokki** | Missed block | A defender could have blocked the shot. | `fb:cause.missed_block` |
| **Liian vähän painetta** | Weak pressure | The opponent in possession was not put under sufficient pressure. | `fb:cause.weak_pressure` |
| **Heikko pallonsuojaus** | Poor ball protection | The ball was lost due to insufficient shielding. | `fb:cause.ball_protection` |
| **Epäonnistunut lyhyt syöttö** | Failed short pass | A short pass does not arrive and starts the opponent's attack.<br>_Note: Distinction from fb:cause.turnover_buildup: this concept describes the action, turnover_buildup the phase of play._ | `fb:cause.failed_pass` |
| **Muu syy** | Other cause | Other cause. Please add a comment. | `fb:cause.other` |


<a id="profiles"></a>
## Tagging profiles

Which attributes a tool asks, and how deep.

- **Perus:** Only the required attributes at top level, plus what can be derived automatically. A few seconds per goal – for clubs and quick statistics.
- **Laajennettu:** All levels of the required attributes, plus set piece, turnover zone, finishing situation, shot zone, additional features and error cause for goals against – for coaching and match analysis.
- **Yksityiskohtainen:** All attributes at all levels and all raw fields – for research and scouting.

| Attribute | Perus | Laajennettu | Yksityiskohtainen |
|---|---|---|---|
| Kentällisten määrä | top level | all levels | all levels |
| Ottelutilanne | all levels | all levels | all levels |
| Syntytapa | top level | all levels | all levels |
| Erikoistilanne | – | top level | all levels |
| Pallonriiston alue | – | all levels | all levels |
| Pallonriiston tapa | – | – | all levels |
| Viimeinen syöttö | top level | all levels | all levels |
| Laukaustekniikka | top level | all levels | all levels |
| Viimeistelytilanne | – | all levels | all levels |
| Laukausalue | – | all levels | all levels |
| Puolustuksen paine | – | – | all levels |
| Lisätunnisteet | – | all levels | all levels |
| Virheen syy (päästetty maali) | – | all levels | all levels |

<a id="raw-fields"></a>
## Raw fields

Measurable values from which categories are calculated.

- **`pass_count`** – Passes in opponent half: Number of passes by the attacking team in the opponent half before the goal. Basis for fb:origin.organised.direct and fb:origin.organised.set_offense.
- **`shot_location`** – Shot location: Shot coordinates in metres: x = 0 at the own end line to 40 at the opponent's, y = 0 to 20 from left to right in the direction of attack. Basis for the attribute shot zone.
- **`time_to_goal_s`** – Time from turnover to goal: Seconds between winning the ball and the goal. KIHU uses the thresholds 3, 6, 10 and 30 seconds.
- **`players_involved`** – Players involved: Number of distinct players of the scoring team touching the ball from the turnover to the goal, including the scorer.

---
_Generated from `vocabulary/floorball-goals.json` – please do not edit by hand._
