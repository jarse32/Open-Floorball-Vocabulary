# Open Floorball Vocabulary 🏑

🇩🇪 [Deutsche Fassung](README.de.md)

> **Draft for discussion – feedback very welcome!** This is version 0.1. Terms, structure and translations are open for change. Please share your thoughts in [Discussions](../../discussions) or open an [issue](../../issues/new/choose).

An open, community-maintained vocabulary for **describing goals in floorball consistently**: for video analysis, statistics apps, coaching and research.

Today every team, tool and coach counts differently. A "counter attack" means one thing to one team and something else to the next, and statistics can't be compared. This project wants to change that: together we define **which terms exist and what they mean**, and we version them carefully so data stays usable after changes.

👉 **[Browse all terms](docs/terms.md)** · [Deutsch](docs/begriffe.md) · [Svenska](docs/terms.sv.md) · [Suomi](docs/terms.fi.md) · [Čeština](docs/terms.cs.md)

## Core idea: facets instead of one list

A goal is not put into *one* category. It is described along several independent **facets**. A goal can be a power play goal, a counter attack with numerical advantage and a slap shot one-timer after a cross-slot pass, all at the same time.

| Facet | Example | Note |
|---|---|---|
| Strength state | 5 on 4 | derivable from penalties |
| Origin | Counter attack | **required** |
| Set piece | Free hit, direct | |
| Turnover zone | Middle third | |
| Turnover action | Interception | |
| Shot technique | Drag shot | **required** |
| Finishing situation | One-timer | |
| Last pass | Cross-slot pass (royal road) | **required** |
| Shot zone | Slot | derivable from coordinates |
| Defensive pressure | Small pressure | |
| Additional features | Screen, backhand, own goal | multi-select |
| Game context | Equalizer, game-winning goal | fully derivable |
| Error cause | Turnover in build-up | goals against only |

Only three facets are required. Everything else is optional, so teams can start small and add detail when they need it.

### Tagging profiles

The vocabulary is not a form. Nobody goes through all terms when tagging a goal: a tool asks a few short questions, each with a handful of answers. Three **profiles** define which facets are asked, and how deep:

| Profile | For | Effort per goal |
|---|---|---|
| **Basic** | clubs, quick statistics | 3 clicks: origin, shot technique, last pass, top level only |
| **Coach** | training and match analysis | about 5–8 clicks, all levels plus finishing situation, turnover zone, additional features |
| **Analysis** | research, scouting | everything, including defensive pressure, turnover action and raw fields |

Some facets are only asked when they apply (`askWhen`): the set piece only after "set piece", the turnover zone only after a counter attack or pressing, the error cause only for goals against. Strength state and game context are derived from league data without any click. Because all profiles share one vocabulary, a "counter attack" tagged in Basic and a "counter attack with numerical advantage" tagged in Analysis can be analysed together at the level "counter attack". The full matrix is in [docs/terms.md](docs/terms.md).

The floorball-specific foundation is the goal analysis of the 2016 Men's World Floorball Championships by the Finnish research institute KIHU (Kauppi et al., 2018), published by the IFF. Wherever possible, each term is linked to the KIHU categories (`mappings`), so data stays comparable in both directions. Further ideas come from ice hockey (strength state, royal road, east-west movement, rush/cycle/forecheck) and football (high turnover, cut-back, expected goals).

### Languages

| Language | Status |
|---|---|
| English, Deutsch | complete, required for every term |
| Svenska, Suomi, Čeština | **draft**: labels only, not yet reviewed, definitions fall back to English |

Floorball terminology differs between countries, so draft translations need review by people who play, coach or referee in that language. If you can help, please use the [translation issue template](../../issues/new/choose). A tool that finds no text in a language shows the English one. Each language's status is declared in the vocabulary (`languages`), so tools can show a draft notice too.

### Alignment with external schemes

Links to other classifications follow SKOS semantics: `exactMatch` (same meaning), `closeMatch` (very similar), `broadMatch` (external term is broader), `narrowMatch` (external term is narrower), `relatedMatch` (related, not translatable). The full table is at the end of [docs/terms.md](docs/terms.md).

## Repository structure

```
vocabulary/floorball-goals.json   The vocabulary (single source of truth, German and English)
schema/vocabulary.schema.json     JSON Schema for the vocabulary
scripts/validate.py               Checks schema, consistency and change rules
scripts/build_docs.py             Generates docs/terms.md (en) and docs/begriffe.md (de)
docs/                             Human-readable overviews (generated)
examples/beispiel-tor.json        What a tagged goal looks like
```

## Rules for changes

To keep tagged data valid, a few fixed rules apply. A GitHub Action checks them automatically.

1. **IDs are forever.** An ID like `fb:origin.transition` is never renamed, reused or deleted.
2. **Labels may change**, IDs may not. The display text ("Counter attack") is separate from the ID.
3. **A change in meaning means a new ID.** If *what* a term means changes, the old one is marked `deprecated` and a new one is created. Clarifying a definition is allowed.
4. **Nothing is deleted.** Terms are retired with `status: deprecated`, `deprecatedIn` and optionally `replacedBy`.
5. **Refine with narrower terms.** New levels of detail are added as narrower terms (`broader`), so older data remains comparable at the higher level.
6. **Raw data before categories.** Where possible, measurable values are captured (e.g. `pass_count`, `shot_location`) from which categories are calculated. Thresholds may change, raw data stays.
7. **German and English are both required** for every label and definition. Other languages are optional and marked as draft until reviewed.

### Versioning

We use [Semantic Versioning](https://semver.org/):

- **Patch** (0.1.0 → 0.1.1): labels, translations, clarified definitions
- **Minor** (0.1 → 0.2): new terms or facets
- **Major** (1.x → 2.0): terms are deprecated, merged or split

As long as the version starts with 0, the vocabulary is in a trial phase and minor versions may also deprecate terms. From 1.0 on, the rule applies strictly.

Tagged data always stores the `vocabulary_version` it was tagged with, so every analysis knows which terms existed at the time.

### "Not captured" vs. "does not apply"

A missing field means **not captured**. If a facet does not apply, the matching `none` term is used (e.g. `fb:setpiece.none`); for additional features, an empty list. This is the only way to calculate statistics correctly across versions.

## Contributing

- **Concrete proposal** for a new or changed term → [open an issue](../../issues/new/choose)
- **Open question or idea** → [Discussions](../../discussions)
- **Change it directly** → pull request on `vocabulary/floorball-goals.json`, see [CONTRIBUTING.md](CONTRIBUTING.md)

You don't need to know JSON to contribute. An issue with a good definition and a video example helps more than any pull request. Issues are welcome in English or German.

## Validate locally

```bash
pip install jsonschema
python scripts/validate.py vocabulary/floorball-goals.json
python scripts/build_docs.py vocabulary/floorball-goals.json --all
```

## Privacy

This repository contains **only the vocabulary**, no game or player data. Please don't put personal data into issues, examples or pull requests. Link to public videos for examples.

## License

The vocabulary (`vocabulary/`, `schema/`, `docs/`, `examples/`) is released under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). It may be used without restriction, including commercially and without attribution. The full text is in [LICENSE](LICENSE). The code in `scripts/` and the workflows in `.github/` are under the [MIT License](LICENSE-CODE).
