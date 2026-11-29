#!/usr/bin/env python3
"""Erzeugt aus dem Vokabular eine lesbare Markdown-Übersicht in einer Sprache.

Aufruf:
    python scripts/build_docs.py vocabulary/floorball-goals.json docs/terms.md en
    python scripts/build_docs.py vocabulary/floorball-goals.json docs/begriffe.md de
    python scripts/build_docs.py vocabulary/floorball-goals.json docs/terms.sv.md sv
    python scripts/build_docs.py vocabulary/floorball-goals.json --all   (alle deklarierten Sprachen)

Fehlt ein Text in der gewünschten Sprache, wird die englische Fassung verwendet.
"""
import json
import sys
from pathlib import Path

# Oberflächentexte; Sprachen ohne eigene Einträge nutzen Englisch
T = {
    "en": {
        "version": "Version", "auto": "This page is generated automatically from `vocabulary/floorball-goals.json`. Please do not edit it by hand.",
        "facets": "Facets", "facet": "Facet", "sel": "Selection", "req": "Required", "der": "Derivable",
        "single": "single", "multi": "multiple", "yes": "yes",
        "raw": "Raw fields", "raw_intro": "Measurable values from which categories are calculated. Thresholds may change, raw data stays valid.",
        "deprecated": "deprecated since", "replaced": "replaced by", "note": "Note", "also": "Also",
        "mapping": "Alignment", "ext": "External term", "rel": "Relation", "here": "Term here", "source": "Source",
        "profiles": "Tagging profiles", "profiles_intro": "Which facets a tagging tool asks for, and how deep. All profiles use the same vocabulary, so their data can be analysed together at the shared level.",
        "lv_off": "–", "lv_top": "top level", "lv_all": "all levels", "asked": "Asked only if", "against": "Only for goals against.", "raw_in": "Raw fields",
        "other_versions": "Other languages",
        "draft": "⚠️ **Draft translation.** The labels in this language have not been reviewed by native floorball experts yet. Definitions are shown in English. Corrections are very welcome: [open a translation issue](../../../issues/new/choose).",
    },
    "de": {
        "version": "Version", "auto": "Diese Seite wird automatisch aus `vocabulary/floorball-goals.json` erzeugt. Bitte nicht von Hand bearbeiten.",
        "facets": "Facetten", "facet": "Facette", "sel": "Auswahl", "req": "Pflicht", "der": "Ableitbar",
        "single": "Einfach", "multi": "Mehrfach", "yes": "ja",
        "raw": "Rohfelder", "raw_intro": "Messbare Werte, aus denen Kategorien berechnet werden. Schwellen können sich ändern, die Rohdaten bleiben gültig.",
        "deprecated": "veraltet seit", "replaced": "ersetzt durch", "note": "Hinweis", "also": "Auch",
        "mapping": "Abgleich", "ext": "Externer Begriff", "rel": "Beziehung", "here": "Begriff hier", "source": "Quelle",
        "profiles": "Tagging-Profile", "profiles_intro": "Welche Facetten ein Tagging-Tool abfragt und wie tief. Alle Profile nutzen dasselbe Vokabular, ihre Daten lassen sich also auf der gemeinsamen Ebene zusammen auswerten.",
        "lv_off": "–", "lv_top": "oberste Ebene", "lv_all": "alle Ebenen", "asked": "Nur gefragt, wenn", "against": "Nur bei Gegentoren.", "raw_in": "Rohfelder",
        "other_versions": "Andere Sprachen",
        "draft": "",
    },
}
# Dateinamen der Doku je Sprache
DOC_FILE = {"en": "terms.md", "de": "begriffe.md"}


def doc_file(code: str) -> str:
    return DOC_FILE.get(code, f"terms.{code}.md")


def main(src: str, dst: str, lang: str = "en") -> None:
    t = T.get(lang, T["en"])
    data = json.loads(Path(src).read_text(encoding="utf-8"))
    langs = {l["code"]: l for l in data["languages"]}
    status = langs.get(lang, {}).get("status")

    def tr(obj: dict) -> str:
        # Text in der Zielsprache, sonst Englisch
        return obj.get(lang) or obj["en"]

    # Zweitsprache in Klammern: Englisch, auf der englischen Seite Deutsch
    other = "de" if lang == "en" else "en"
    concepts = data["concepts"]
    schemes = {s["id"]: s["id"].upper() for s in data.get("mappingSchemes", [])}
    links = " · ".join(f"[{l['name']}]({doc_file(c)})" for c, l in langs.items() if c != lang)
    lines = [f"# {tr(data['title'])} – {t['version']} {data['version']}", "", f"> {t['auto']}", "",
             f"{t['other_versions']}: {links}", ""]
    if status == "draft":
        lines += [T["en"]["draft"], ""]
    lines += [tr(data.get("description", {"en": ""})), "",
              f"## {t['facets']}", "",
              f"| {t['facet']} | {t['sel']} | {t['req']} | {t['der']} |", "|---|---|---|---|"]
    for f in data["facets"]:
        lines.append(
            f"| [{tr(f['label'])}](#{f['id']}) | {t[f['cardinality']]} | "
            f"{t['yes'] if f['required'] else '–'} | {t['yes'] if f['derivable'] else '–'} |")

    # Tagging-Profile als Matrix Facette × Profil
    profiles = data.get("profiles", [])
    if profiles:
        lines += ["", f"## {t['profiles']}", "", t["profiles_intro"], ""]
        for pr in profiles:
            raw = ", ".join(f"`{r}`" for r in pr.get("rawFields", [])) or "–"
            lines.append(f"- **{tr(pr['label'])}**: {tr(pr['definition'])} {t['raw_in']}: {raw}")
        lines += ["", "| " + t["facet"] + " | " + " | ".join(tr(pr["label"]) for pr in profiles) + " |",
                  "|---|" + "---|" * len(profiles)]
        for f in data["facets"]:
            cells = [t["lv_" + f["profiles"][pr["id"]]] for pr in profiles]
            lines.append(f"| {tr(f['label'])} | " + " | ".join(cells) + " |")

    if data.get("rawFields"):
        lines += ["", f"## {t['raw']}", "", t["raw_intro"], ""]
        for r in data["rawFields"]:
            lines.append(f"- **`{r['id']}`** ({r['type']}) – {tr(r['label'])}: {tr(r['definition'])}")

    for f in data["facets"]:
        lines += ["", f'<a id="{f["id"]}"></a>', f"## {tr(f['label'])} ({f['label'][other]})", "",
                  tr(f["definition"]), ""]
        if f.get("askWhen"):
            names = ", ".join(tr(next(c["label"] for c in concepts if c["id"] == cid)) for cid in f["askWhen"]["concepts"])
            fl = tr(next(x["label"] for x in data["facets"] if x["id"] == f["askWhen"]["facet"]))
            lines += [f"_{t['asked']} {fl} = {names}._", ""]
        if f.get("perspective") == "against":
            lines += [f"_{t['against']}_", ""]
        items = [c for c in concepts if c["facet"] == f["id"]]

        # Begriffe hierarchisch ausgeben: erst Oberbegriffe, dann Unterbegriffe eingerückt
        def emit(parent, depth):
            for c in items:
                if c.get("broader") != parent:
                    continue
                ind = "  " * depth
                old = c["status"] == "deprecated"
                name = f"~~{tr(c['label'])}~~" if old else f"**{tr(c['label'])}**"
                extra = ""
                if old:
                    extra = f" _({t['deprecated']} {c.get('deprecatedIn')}"
                    extra += f", {t['replaced']} `{c['replacedBy']}`)_" if c.get("replacedBy") else ")_"
                lines.append(f"{ind}- {name} · _{c['label'][other]}_ · `{c['id']}`{extra}  ")
                lines.append(f"{ind}  {tr(c['definition'])}  ")
                alts = [a.get(lang) or a.get("en") for a in c.get("altLabels", []) if a.get(lang) or a.get("en")]
                if alts:
                    lines.append(f"{ind}  _{t['also']}: {', '.join(alts)}_  ")
                if c.get("notes"):
                    lines.append(f"{ind}  _{t['note']}: {tr(c['notes'])}_  ")
                for m in c.get("mappings", []):
                    lines.append(f"{ind}  ↔ {schemes[m['scheme']]}: “{m['label']}” ({m['match']})  ")
                emit(c["id"], depth + 1)

        emit(None, 0)

    # Abgleichstabellen je externem Schema
    for s in data.get("mappingSchemes", []):
        lines += ["", f"## {t['mapping']}: {s['title']}", "", s["citation"], ""]
        if s.get("url"):
            lines += [f"{t['source']}: {s['url']}", ""]
        lines += [f"| {t['ext']} | {t['rel']} | {t['here']} |", "|---|---|---|"]
        rows = [(m["label"], m["match"], c) for c in concepts for m in c.get("mappings", []) if m["scheme"] == s["id"]]
        for label, match, c in sorted(rows, key=lambda r: r[0].lower()):
            lines.append(f"| {label} | {match} | {tr(c['label'])} (`{c['id']}`) |")

    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    Path(dst).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Docs written: {dst}")


def main_all(src: str) -> None:
    # Doku für jede deklarierte Sprache nach docs/ schreiben
    data = json.loads(Path(src).read_text(encoding="utf-8"))
    for l in data["languages"]:
        main(src, f"docs/{doc_file(l['code'])}", l["code"])


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[2] == "--all":
        main_all(sys.argv[1])
    else:
        main(*sys.argv[1:4])
