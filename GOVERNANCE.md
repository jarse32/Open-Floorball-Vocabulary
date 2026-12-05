# How the vocabulary works and changes

🇩🇪 [Deutsche Fassung](GOVERNANCE.de.md) · ← [Back to README](README.md)

This page is for everyone who builds tools on the vocabulary or proposes changes. If you only want to look up terms, the [term browser](https://jarse32.github.io/Open-Floorball-Vocabulary/) is the better place.

## Structure

The vocabulary lives in module files in `vocabulary/` – currently [`floorball-goals.json`](vocabulary/floorball-goals.json) and [`floorball-shots.json`](vocabulary/floorball-shots.json) – checked against [`schema/vocabulary.schema.json`](schema/vocabulary.schema.json).

- **Facets** – shown to users as *attributes* – are independent questions about a goal (origin, shot technique, last pass …). Most are single-select; the additional features and the error cause are multiple choice.
- **Terms** (`concepts`) belong to one facet and may have a broader term (`broader`). Data tagged at a detailed level can always be analysed at the broader level.
- **Raw fields** are measurable values (`pass_count`, `shot_location`, `time_to_goal_s`, `players_involved`) from which categories are calculated.
- **Profiles** (`basic`, `extended`, `detailed`) say per facet whether a tool asks it: `off`, `top` (top level only) or `all`. `askWhen` makes a facet conditional, e.g. the set piece is only asked after origin = set piece. `perspective: against` marks facets only for goals against.
- **Languages** declare each language's status: `required` (English, German), `reviewed` or `draft`. Tools fall back to English where a text is missing.
- **Mappings** link terms to other classifications: the KIHU goal analysis of the 2016 World Championships and the shot data of the German Saisonmanager. See [docs/mappings.md](docs/mappings.md).
- **Uses** (`uses`) reuse a facet of another module by ID, with profile settings of their own in this module.
- **Metrics** (`metrics`) define standard figures as formulas over terms, e.g. save percentage = `count(fb:shot_result.on_target.saved) / count(fb:shot_result.on_target)`. `count(x)` includes narrower terms.

## Modules

The vocabulary grows in **modules**, one file per area in `vocabulary/`. Today there are two: `floorball-goals.json` and `floorball-shots.json`. All modules share one version number, which is also the release tag. A module whose content did not change keeps its content but moves to the new number.

A new module starts only when

1. there is a **real use case**: at least one tool or analysis that needs it, and
2. at least one person **maintains** it, reviews proposals and keeps definitions consistent.

Ideas that don't meet both yet are collected in Discussions, not in the repository.

Modules share one namespace (`fb:`). **Facet and term IDs are unique across all modules**; the validator checks this. A module reuses facets of another module through `uses` instead of copying them, so that a shot and a goal are described with the same terms. Raw fields shared by several modules must be defined identically; the validator checks both.

## Rules for changes

A GitHub Action checks these rules on every pull request.

1. **IDs are forever.** An ID like `fb:origin.transition` is never renamed, reused or deleted.
2. **Labels may change**, IDs may not.
3. **A change in meaning means a new ID.** If what a term means changes, the old one is marked `deprecated` and a new one is created. Clarifying a definition is allowed.
4. **Nothing is deleted.** Terms are retired with `status: deprecated`, `deprecatedIn` and optionally `replacedBy`.
5. **Refine with narrower terms**, so older data stays comparable at the broader level.
6. **Raw data before categories.** Where possible, capture measurable values and calculate categories from them.
7. **English and German are required** for every label and definition. Other languages are optional and stay `draft` until reviewed by native floorball experts.
8. **Required facets are never off** in any profile.
9. **IDs are unique across all modules.**

## Versioning

[Semantic Versioning](https://semver.org/): patch for labels, translations and clarifications, minor for new terms or facets, major for deprecating, merging or splitting terms. While the version starts with 0, minor versions may also deprecate terms.

Tagged data always stores the `vocabulary_version` it was tagged with. Tools should pin a release (e.g. `v0.1.0`) rather than load the latest state of `main`.

## "Not captured" vs. "does not apply"

A missing field means **not captured**. If a facet does not apply, use its `none` term (e.g. `fb:setpiece.none`); for additional features, an empty list. Only then can statistics be calculated correctly across versions and profiles.

## Using the vocabulary in a tool

Download the file of a release when you build your tool and ship it with it, instead of loading it from GitHub or a CDN at runtime. This keeps your tool working offline and avoids sending your users' IP addresses to third parties.

A tagged goal looks like [`examples/beispiel-tor.json`](examples/beispiel-tor.json).
