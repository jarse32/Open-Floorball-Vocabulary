# Changelog

All changes to the vocabulary are documented here. Format based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), versioning according to [SemVer](https://semver.org/). Entries are in English; German labels and definitions are part of the vocabulary itself.

## [0.4.0] – 2026-12-05

### Added
- **Shots module** (`vocabulary/floorball-shots.json`, draft) for every shot attempt, not only goals. New attribute **shot result** (`shot_result`): on target (goal, saved), off target (wide, post or crossbar) and blocked. Posts and crossbar do not count as shots on target, as in ice hockey and the German Saisonmanager. Strength state, origin, set piece, finishing situation, last pass, shot technique, shot zone and additional features are reused from the goals module with profiles suited to 40–50 shots per game.
- **Metrics** for shots: shots, shots on target, unblocked shots, shooting percentage, on-target percentage and save percentage, each with a formula over the terms.
- **Rebound off the boards** (`fb:finish.rebound.board`) as a fourth narrower term of rebound.
- **Alignment with the German Saisonmanager** (`saisonmanager`, beta shot data of API v2.10.0): shot results, strength values, free hit, penalty shot, empty net and extra attacker. Its `situation` counts penalties only and is therefore only `relatedMatch` to our strength state, which counts field players. The scheme also documents how its normalised shot coordinates convert to `shot_location`.
- Schema: `uses` (reuse facets of other modules) and `metrics`. Validator checks both, plus identical shared raw fields.
- All modules share one version number, which is also the release tag.
- Term browser: switch between the goals and shots modules (`?module=shots`), metrics, mappings grouped by classification.

### Changed
- `fb:finish.rebound` now also names the boards in its definition (meaning unchanged in spirit: any loose rebound).
- `docs/kihu-mapping.md` is now `docs/mappings.md` and covers all modules and classifications. `build_docs.py --all` builds all modules.

## [0.3.0] – 2026-11-30

### Changed
- **Error cause** (`cause`) is now **multiple choice**, because goals against often result from a chain of errors. `fb:cause.none` is not combined with other causes. Tools must store this attribute as a list; existing single values can be converted to a list with one entry. Statistics count goals in which an error was involved, so shares no longer add up to 100 %.

## [0.2.0] – 2026-11-30

### Added
- Rebounds by origin, as narrower terms of `fb:finish.rebound`: **after a save** (`.goalie`), **off the post or crossbar** (`.post`) and **after a block** (`.block`, ball rebounds off a field player). Swedish, Finnish and Czech labels as drafts.

### Changed
- `fb:finish.rebound` now covers every ball that rebounds and becomes loose, including off field players (previously goalkeeper and post only). The meaning was widened, not changed: everything tagged as a rebound before is still a rebound, so the ID stays.
- Clearer distinction in the definitions of `fb:finish.deflection` (deliberate redirection by an attacker) and `fb:tag.defender_deflection` (ball goes in directly) from rebounds.

## [0.1.3] – 2026-11-29

### Changed
- User-facing wording: facets are now called **attributes** (*Merkmale*) in READMEs, term lists, the term browser and issue templates. The data model keeps `facets`.
- Definitions no longer mention facet IDs in running text (e.g. "details in the facet setpiece" → "details in the attribute set piece").

## [0.1.2] – 2026-11-29

### Changed
- Tagging profiles renamed by level of detail, so names and IDs follow one logic: **Basic · Extended · Detailed** (`basic`, `extended`, `detailed`), previously Basic · Coach · Analysis (`basic`, `coach`, `analysis`). The intended audience is now part of each profile's description. Tools using the old profile IDs need to be updated.

### Documentation
- Scope section in the READMEs: the vocabulary starts with goals; all shots are the next planned module.
- Modules in `GOVERNANCE.md`: one file per area, when a new module starts, IDs unique across modules.
- The validator checks that facet and term IDs are unique across all files in `vocabulary/`.

## [0.1.1] – 2026-11-29

### Added
- Phases (`phases`, `facet.phase`) grouping the facets by how a goal comes about: game situation, how the attack started, the finish, goals against.

### Changed
- `fb:strength.even`: definition clarified – even strength counts field players only; whether a goal is empty is captured by the additional features. Consistent with the strength-state logic of 0.1.0.
- Facet `zone` is no longer marked as derivable: it can only be calculated when shot coordinates are captured (most detailed profile), otherwise it is tagged by hand.

### Documentation
- Interactive term browser on GitHub Pages (`site/`), with search, language switch and profile filter.
- Shorter READMEs; structure, rules and versioning moved to `GOVERNANCE.md`.
- Term lists as tables per facet; KIHU alignment moved to `docs/kihu-mapping.md`.

## [0.1.0] – 2026-11-28

First public release.

### Content
- 13 facets: strength state, origin, set piece, turnover zone, turnover action, shot technique, finishing situation, last pass, shot zone, defensive pressure, additional features, game context, error cause.
- 110 terms, each with label and definition in German and English.
- Draft labels in Swedish, Finnish and Czech (status `draft`, not yet reviewed); definitions fall back to English. Languages and their status are declared in `languages`.
- Raw fields `pass_count`, `shot_location`, `time_to_goal_s`, `players_involved`.
- Alignment with the KIHU goal classification of the 2016 World Floorball Championships (Kauppi et al., 2018) via `mappings` with SKOS relations.

- Three tagging profiles (`basic`, `coach`, `analysis`) defining per facet whether it is asked (`off`, `top`, `all`), plus `askWhen` conditions and `perspective` for facets that only apply to goals against.

### Design decisions
- **Strength state by count, not by cause.** Power play means more field players on court than the opponent, whether through an opponent penalty or a pulled goalkeeper. 6 on 5 and 6 on 4 are special cases of power play, 5 on 6 (empty net) a special case of short-handed play. Whether a goal was empty is captured separately by the additional features `empty_net` and `own_net_empty`, because it is independent of the field-player count (e.g. a penalised team that pulls its goalkeeper plays 5 on 5 with an empty net).
- **Shot technique and finishing situation are separate.** The technique (slap shot, drag shot, wrist shot) describes the movement, the situation (one-timer, rebound, deflection, zorro …) the context. A one-timer can be a slap shot or a wrist shot. Backhand is a combinable additional feature.
- **Drag shot by ball path:** drag shot from a curved run (equivalent to the sweeper, including a drag shot from a standing position) and drag shot from a straight run. The curve refers to the ball being carried on the blade, not to the run before receiving the pass.
- **East-west movement** as an additional feature, distinct from the cross-slot pass in the facet last pass.
- **Counter attacks by an objective criterion:** `counter` (with numerical advantage) and `turnaround` (without) under `transition`, as in KIHU.
- **Organised attack** as the broader term for direct attack (≤ 2 passes) and set offense (> 2 passes); the threshold can be calculated from the raw field `pass_count`.
