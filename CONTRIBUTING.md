# Contributing

🇩🇪 [Deutsche Fassung](CONTRIBUTING.de.md)

Great that you want to help! 🙌

## The easy way: open an issue

Most contributions are proposals for new or changed terms. There are [issue templates](../../issues/new/choose) for that, and you can write in English or German. The most important part of a good proposal is the **distinction**: how can you tell clearly in a scene that this term applies and not a similar one?

## The direct way: pull request

1. Fork the repository and create a branch.
2. Edit `vocabulary/floorball-goals.json`:
   - **New term:** add an entry with a new ID, label and definition in German **and** English, `since` = new version, `status: active`, `replacedBy: null`.
   - **Retire a term:** `status: deprecated`, `deprecatedIn` = new version, optionally `replacedBy` with the target ID.
   - **Bump the version** at the top of the file (see README).
3. Validate locally and regenerate the docs:
   ```bash
   python scripts/validate.py vocabulary/floorball-goals.json
   python scripts/build_docs.py vocabulary/floorball-goals.json --all
   ```
4. Add an entry with a short reason to `CHANGELOG.md`.
5. Open a pull request and reference the related issue.

If you can only provide one language, that's fine: open the pull request anyway and mention it, and a maintainer will help with the translation.

## ID conventions

- Pattern: `fb:<attribute>.<term>[.<narrower>]` (attributes are called *facets* in the data model)
- Lowercase letters, digits and underscores only, English words (e.g. `fb:finish.one_timer`)
- Narrower terms extend the ID of the broader term (`fb:origin.transition` → `fb:origin.transition.counter`)
- IDs are never reused, not even after deprecation

## Good definitions

A definition is good if **two people would tag the same scene the same way independently**. Observable criteria ("at most 2 passes in the opponent half") are better than judgements ("quick attack").

## Code of conduct

We discuss like good sports: every perspective from training, games and analysis is welcome.
