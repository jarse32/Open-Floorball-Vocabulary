# Open Floorball Vocabulary – Laukaukset – v0.1.0

Easier to browse: the [interactive term browser](https://jarse32.github.io/Open-Floorball-Vocabulary/?lang=fi&module=shots).

Other languages: [English](shots.md) · [Deutsch](schuesse.md) · [Svenska](shots.sv.md) · [Čeština](shots.cs.md)

Modules: [Maalit](terms.fi.md) · **Laukaukset**

Module for all shot attempts, not only goals. Only the shot result is new; strength state, attack origin, finish and technique are reused from the goals module by ID. Their definitions are phrased for goals and apply equally to any shot.

⚠️ **Draft translation.** These labels have not been reviewed by native floorball experts yet. Definitions are shown in English. [Help improve them](../../../issues/new/choose).

## Contents

- **Laukauksen lopputulos:** [Laukauksen tulos](#shot_result)
- **Pelitilanne:** [Kentällisten määrä](#strength)
- **Hyökkäyksen synty:** [Syntytapa](#origin) · [Erikoistilanne](#setpiece)
- **Viimeistely:** [Viimeistelytilanne](#finish) · [Viimeinen syöttö](#pass) · [Laukaustekniikka](#shot) · [Laukausalue](#zone) · [Lisätunnisteet](#tag)
- [Tagging profiles](#profiles) · [Raw fields](#raw-fields) · [Metrics](#metrics)


## Laukauksen lopputulos

<a id="shot_result"></a>
### Laukauksen tulos

What became of the shot. Every attempt to shoot at goal counts as a shot, including blocked ones. Hitting the post or crossbar does not count as a shot on target, as in ice hockey and the German Saisonmanager. Can be imported where the league system provides shot data for the game (currently beta in the German Saisonmanager).

_**required**_

| Term | English | Definition | ID |
|---|---|---|---|
| **Maalia kohti** | On target | The shot goes in or is saved by the goalkeeper. | `fb:shot_result.on_target` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Maali | Goal | The shot results directly in a goal. The goals module describes how it came about. | `fb:shot_result.on_target.goal` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Torjuttu | Saved | The goalkeeper stops a shot that would otherwise have gone in. | `fb:shot_result.on_target.saved` |
| **Ohi maalin** | Off target | The shot misses the goal without being blocked. | `fb:shot_result.off_target` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Ohi | Wide | The shot goes wide of or over the goal. | `fb:shot_result.off_target.wide` |
| &nbsp;&nbsp;&nbsp;&nbsp;↳ Tolppa tai rima | Post or crossbar | The shot hits the post or crossbar and does not go in. If the ball then goes in, it is a goal. | `fb:shot_result.off_target.post` |
| **Blokattu** | Blocked | A field player of the defending team stops the shot before it reaches the goal. | `fb:shot_result.blocked` |


## Pelitilanne

<a id="strength"></a>
### Kentällisten määrä

Number of field players on court from the scoring team's perspective, whether it results from penalties or a pulled goalkeeper. Whether a goal was empty is captured by the additional features “empty net” and “own net empty”. Largely derivable from penalty data in league systems such as the German Saisonmanager.

_derivable from league data_

Reused from the module [Maalit](terms.fi.md#strength). The German Saisonmanager currently provides the strength state only for shots that led to a goal.


## Hyökkäyksen synty

<a id="origin"></a>
### Syntytapa

How the attack that led to the goal developed.

Reused from the module [Maalit](terms.fi.md#origin).

<a id="setpiece"></a>
### Erikoistilanne

Whether and which set piece directly preceded the goal. Only meaningful if origin = fb:origin.set_piece; otherwise fb:setpiece.none.

_Asked only if Syntytapa = Erikoistilanteesta._

Reused from the module [Maalit](terms.fi.md#setpiece). The German Saisonmanager flags free hits and penalty shots for each shot.


## Viimeistely

<a id="finish"></a>
### Viimeistelytilanne

Situation in which the goal is finished: from possession, directly from a pass, after a rebound, etc.

Reused from the module [Maalit](terms.fi.md#finish).

<a id="pass"></a>
### Viimeinen syöttö

Type of the last pass before the shot.

Reused from the module [Maalit](terms.fi.md#pass).

<a id="shot"></a>
### Laukaustekniikka

Movement used to bring the ball towards the goal. Independent of the finishing situation (attribute finishing situation): a one-timer can, for example, be a slap shot or a wrist shot.

Reused from the module [Maalit](terms.fi.md#shot).

<a id="zone"></a>
### Laukausalue

Zone of the shot. Calculated from the raw coordinates shot_location if available.

Reused from the module [Maalit](terms.fi.md#zone).

<a id="tag"></a>
### Lisätunnisteet

Freely combinable features (multi-select). An empty list means: checked, nothing applies. A missing field means: not captured.

_multiple choice_

Reused from the module [Maalit](terms.fi.md#tag). “Empty net” and “own net empty” are provided per shot by the German Saisonmanager.


<a id="profiles"></a>
## Tagging profiles

Which attributes a tool asks, and how deep.

- **Perus:** Only the shot result, plus what can be derived automatically. One question per shot – manageable at 40 to 50 shots per game.
- **Laajennettu:** Result, strength state, attack origin and finishing situation, plus the shot location – for coaching and match analysis.
- **Yksityiskohtainen:** Adds shot technique, pass before the shot, shot zone and additional features – for research and scouting.

| Attribute | Perus | Laajennettu | Yksityiskohtainen |
|---|---|---|---|
| Laukauksen tulos | all levels | all levels | all levels |
| Kentällisten määrä | top level | all levels | all levels |
| Syntytapa | – | top level | all levels |
| Erikoistilanne | – | top level | all levels |
| Viimeistelytilanne | – | all levels | all levels |
| Viimeinen syöttö | – | – | all levels |
| Laukaustekniikka | – | – | all levels |
| Laukausalue | – | – | all levels |
| Lisätunnisteet | – | – | all levels |

<a id="raw-fields"></a>
## Raw fields

Measurable values from which categories are calculated.

- **`shot_location`** – Shot location: Shot coordinates in metres: x = 0 at the own end line to 40 at the opponent's, y = 0 to 20 from left to right in the direction of attack. Basis for the attribute shot zone.

<a id="metrics"></a>
## Metrics

Standard figures calculated from the terms. `count(x)` counts all tags of term x including its narrower terms.

- **Shots** (`shots`): All shot attempts including blocked ones.  
  `count(fb:shot_result)`
- **Shots on target** (`shots_on_target`): Goals plus saved shots.  
  `count(fb:shot_result.on_target)`
- **Unblocked shots** (`unblocked_shots`): Shots excluding blocked ones. More telling about shooting quality, because a block is usually to the defence's credit.  
  `count(fb:shot_result.on_target) + count(fb:shot_result.off_target)`
- **Shooting percentage** (`shooting_pct`): Share of shots that result in a goal.  
  `count(fb:shot_result.on_target.goal) / count(fb:shot_result)`
- **On-target percentage** (`on_target_pct`): Share of shots that are on target.  
  `count(fb:shot_result.on_target) / count(fb:shot_result)`
- **Save percentage** (`save_pct`): Share of shots on target that the goalkeeper saves. From the defending team's perspective.  
  `count(fb:shot_result.on_target.saved) / count(fb:shot_result.on_target)`

---
_Generated from `vocabulary/floorball-shots.json` – please do not edit by hand._
