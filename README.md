# Open Floorball Vocabulary 🏑

🇩🇪 [Deutsch](README.de.md)

**A shared language for describing goals in floorball** – for video analysis, statistics apps, coaching and research.

> **Draft for discussion (v0.4).** Terms, structure and translations are open for change. Feedback is very welcome!

### 👉 [Open the term browser](https://jarse32.github.io/Open-Floorball-Vocabulary/)

Search all terms, switch languages and see which questions each tagging profile asks.

## The idea

Every team and tool counts goals differently, so statistics can't be compared. This vocabulary describes each goal by a few independent attributes, grouped by how a goal comes about:

| Phase | Attributes |
|---|---|
| **Game situation** | Strength state · Game context |
| **How the attack started** | Origin · Set piece · Turnover zone · Turnover action |
| **The finish** | Last pass · Shot technique · Finishing situation · Shot zone · Defensive pressure · Additional features |
| **Goals against** | Error cause |

A goal can be a *power play* goal from a *counter attack* with a *drag shot* after a *cross-slot pass*, all at once.

## As simple or as detailed as you need

| Profile | Effort per goal |
|---|---|
| **Basic** | 3 clicks: origin, shot technique, last pass – for clubs and quick statistics |
| **Extended** | about 5–8 clicks, for coaching and match analysis |
| **Detailed** | everything, for research and scouting |

Strength state and game context come from league data without a click. All profiles share one vocabulary, so their data fits together.

## Scope

The vocabulary deliberately starts with **goals**. More areas are conceivable – tactical systems, defensive formations, penalties and more – but they will be added step by step, each as its own module, once the goal module has proven itself.

**New: the shots module** (draft, since v0.4) describes every shot attempt, not only goals. Only the shot result is new – on target (goal, saved), off target (wide, post) or blocked. Strength state, origin, finish and technique are reused from the goals module, so a shot and a goal speak the same language. It also defines standard metrics such as shooting and save percentage, and aligns with the beta shot data of the German Saisonmanager. Only with all shots can questions like *from which situations do we score best?* or an expected-goals model be answered. [Browse the shots module](https://jarse32.github.io/Open-Floorball-Vocabulary/?module=shots). Ideas for further modules are collected in [Discussions](../../discussions).

## Get involved

- 💬 **Ideas and questions:** [Discussions](../../discussions)
- ✏️ **Propose or change a term:** [open an issue](../../issues/new/choose)
- 🌍 **Help translate:** Swedish, Finnish and Czech are drafts and need review by floorball people – [translation issue](../../issues/new/choose)

No GitHub or JSON skills needed: a good definition and a video example help most.

## More

- [How the vocabulary works and changes](GOVERNANCE.md) – structure, rules, versioning, using it in a tool
- Goals: [English](docs/terms.md) · [Deutsch](docs/begriffe.md) · [Svenska](docs/terms.sv.md) · [Suomi](docs/terms.fi.md) · [Čeština](docs/terms.cs.md)
- Shots: [English](docs/shots.md) · [Deutsch](docs/schuesse.md) · [Svenska](docs/shots.sv.md) · [Suomi](docs/shots.fi.md) · [Čeština](docs/shots.cs.md)
- [Alignment with other classifications](docs/mappings.md): the KIHU goal analysis of the 2016 World Floorball Championships and the German Saisonmanager
- [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)

**License:** the vocabulary is [CC0 1.0](LICENSE) – free to use for anyone, without conditions. Scripts are [MIT](LICENSE-CODE). The repository contains no player or game data.
