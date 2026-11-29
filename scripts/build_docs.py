#!/usr/bin/env python3
"""Erzeugt aus dem Vokabular lesbare Markdown-Seiten.

Aufruf:
    python scripts/build_docs.py vocabulary/floorball-goals.json --all
    python scripts/build_docs.py vocabulary/floorball-goals.json docs/terms.md en

--all schreibt eine Begriffsliste je deklarierter Sprache und docs/kihu-mapping.md.
Fehlt ein Text in der gewünschten Sprache, wird die englische Fassung verwendet.
"""
import json
import sys
from pathlib import Path

BROWSER = "https://jarse32.github.io/Open-Floorball-Vocabulary/"

# Oberflächentexte; Sprachen ohne eigene Einträge nutzen Englisch
T = {
    "en": {
        "auto": "Generated from `vocabulary/floorball-goals.json` – please do not edit by hand.",
        "browser": "Easier to browse: the [interactive term browser]({url}).",
        "contents": "Contents", "term": "Term", "def": "Definition", "id": "ID",
        "required": "required", "multi": "multiple choice", "derivable": "derivable from league data",
        "asked": "Asked only if", "against": "Only for goals against.",
        "also": "Also", "note": "Note", "deprecated": "deprecated since", "replaced": "replaced by",
        "profiles": "Tagging profiles", "profiles_intro": "Which attributes a tool asks, and how deep.",
        "facet": "Attribute", "lv_off": "–", "lv_top": "top level", "lv_all": "all levels",
        "raw": "Raw fields", "raw_intro": "Measurable values from which categories are calculated.",
        "other": "Other languages",
        "draft": "⚠️ **Draft translation.** These labels have not been reviewed by native floorball experts yet. Definitions are shown in English. [Help improve them](../../../issues/new/choose).",
    },
    "de": {
        "auto": "Erzeugt aus `vocabulary/floorball-goals.json` – bitte nicht von Hand bearbeiten.",
        "browser": "Bequemer zum Stöbern: die [interaktive Begriffsübersicht]({url}?lang=de).",
        "contents": "Inhalt", "term": "Begriff", "def": "Definition", "id": "ID",
        "required": "Pflicht", "multi": "Mehrfachauswahl", "derivable": "aus Ligadaten ableitbar",
        "asked": "Nur gefragt, wenn", "against": "Nur bei Gegentoren.",
        "also": "Auch", "note": "Hinweis", "deprecated": "veraltet seit", "replaced": "ersetzt durch",
        "profiles": "Tagging-Profile", "profiles_intro": "Welche Merkmale ein Tool abfragt und wie tief.",
        "facet": "Merkmal", "lv_off": "–", "lv_top": "oberste Ebene", "lv_all": "alle Ebenen",
        "raw": "Rohfelder", "raw_intro": "Messbare Werte, aus denen Kategorien berechnet werden.",
        "other": "Andere Sprachen", "draft": "",
    },
}
DOC_FILE = {"en": "terms.md", "de": "begriffe.md"}


def doc_file(code: str) -> str:
    return DOC_FILE.get(code, f"terms.{code}.md")


def esc(s: str) -> str:
    # Senkrechte Striche würden Markdown-Tabellen zerschießen
    return s.replace("|", "\\|")


def build_terms(data: dict, dst: str, lang: str) -> None:
    t = T.get(lang, T["en"])
    langs = {l["code"]: l for l in data["languages"]}
    other = "de" if lang == "en" else "en"

    def tr(obj: dict) -> str:
        return obj.get(lang) or obj["en"]

    concepts = data["concepts"]
    by = {c["id"]: c for c in concepts}
    facets = data["facets"]
    links = " · ".join(f"[{l['name']}]({doc_file(c)})" for c, l in langs.items() if c != lang)

    L = [f"# {tr(data['title'])} – v{data['version']}", "",
         t["browser"].format(url=BROWSER), "", f"{t['other']}: {links}", ""]
    if langs.get(lang, {}).get("status") == "draft":
        L += [T["en"]["draft"], ""]

    # Inhaltsverzeichnis nach Phasen
    L += [f"## {t['contents']}", ""]
    for ph in data.get("phases", []):
        items = " · ".join(f"[{tr(f['label'])}](#{f['id']})" for f in facets if f.get("phase") == ph["id"])
        L.append(f"- **{tr(ph['label'])}:** {items}")
    L += [f"- [{t['profiles']}](#profiles) · [{t['raw']}](#raw-fields)", ""]

    # Facetten je Phase, Begriffe als Tabelle
    for ph in data.get("phases", []):
        L += ["", f"## {tr(ph['label'])}", ""]
        for f in [f for f in facets if f.get("phase") == ph["id"]]:
            flags = []
            if f["required"]:
                flags.append(f"**{t['required']}**")
            if f["cardinality"] == "multi":
                flags.append(t["multi"])
            if f["derivable"]:
                flags.append(t["derivable"])
            L += [f'<a id="{f["id"]}"></a>', f"### {tr(f['label'])}", "", tr(f["definition"]), ""]
            if flags:
                L += ["_" + " · ".join(flags) + "_", ""]
            if f.get("askWhen"):
                names = ", ".join(tr(by[c]["label"]) for c in f["askWhen"]["concepts"])
                fl = tr(next(x["label"] for x in facets if x["id"] == f["askWhen"]["facet"]))
                L += [f"_{t['asked']} {fl} = {names}._", ""]
            if f.get("perspective") == "against":
                L += [f"_{t['against']}_", ""]
            L += [f"| {t['term']} | {langs[other]['name']} | {t['def']} | {t['id']} |", "|---|---|---|---|"]
            items = [c for c in concepts if c["facet"] == f["id"]]

            # Oberbegriffe, darunter eingerückt ihre Unterbegriffe
            def emit(parent, depth):
                for c in items:
                    if c.get("broader") != parent:
                        continue
                    name = tr(c["label"])
                    name = f"~~{name}~~" if c["status"] == "deprecated" else (f"**{name}**" if depth == 0 else name)
                    prefix = "&nbsp;&nbsp;&nbsp;&nbsp;" * depth + ("↳ " if depth else "")
                    extra = []
                    alts = [a.get(lang) or a.get("en") for a in c.get("altLabels", []) if a.get(lang) or a.get("en")]
                    if alts:
                        extra.append(f"_{t['also']}: {', '.join(alts)}_")
                    if c.get("notes"):
                        extra.append(f"_{t['note']}: {tr(c['notes'])}_")
                    if c["status"] == "deprecated":
                        dep = f"_{t['deprecated']} {c.get('deprecatedIn')}"
                        dep += f", {t['replaced']} `{c['replacedBy']}`_" if c.get("replacedBy") else "_"
                        extra.append(dep)
                    definition = tr(c["definition"]) + ("<br>" + "<br>".join(extra) if extra else "")
                    L.append(f"| {prefix}{esc(name)} | {esc(c['label'][other])} | {esc(definition)} | `{c['id']}` |")
                    emit(c["id"], depth + 1)

            emit(None, 0)
            L.append("")

    # Profile als Matrix
    profiles = data.get("profiles", [])
    L += ["", '<a id="profiles"></a>', f"## {t['profiles']}", "", t["profiles_intro"], ""]
    for pr in profiles:
        L.append(f"- **{tr(pr['label'])}:** {tr(pr['definition'])}")
    L += ["", f"| {t['facet']} | " + " | ".join(tr(pr["label"]) for pr in profiles) + " |",
          "|---|" + "---|" * len(profiles)]
    for f in facets:
        L.append(f"| {tr(f['label'])} | " + " | ".join(t["lv_" + f["profiles"][pr["id"]]] for pr in profiles) + " |")

    # Rohfelder
    L += ["", '<a id="raw-fields"></a>', f"## {t['raw']}", "", t["raw_intro"], ""]
    for r in data.get("rawFields", []):
        L.append(f"- **`{r['id']}`** – {tr(r['label'])}: {tr(r['definition'])}")

    L += ["", "---", f"_{t['auto']}_"]
    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    Path(dst).write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"Docs written: {dst}")


def build_mapping(data: dict, dst: str) -> None:
    # Abgleichstabellen je externem Schema, zweisprachig
    concepts = data["concepts"]
    facets = {f["id"]: f for f in data["facets"]}
    L = ["# Alignment with external classifications / Abgleich mit externen Systematiken", "",
         "Relations follow SKOS: `exactMatch` same meaning · `closeMatch` very similar · "
         "`broadMatch` external term is broader · `narrowMatch` external term is narrower · `relatedMatch` related.", "",
         "Beziehungen nach SKOS: `exactMatch` gleiche Bedeutung · `closeMatch` sehr ähnlich · "
         "`broadMatch` externer Begriff weiter gefasst · `narrowMatch` externer Begriff enger gefasst · `relatedMatch` verwandt.", ""]
    for s in data.get("mappingSchemes", []):
        L += [f"## {s['title']}", "", s["citation"], ""]
        if s.get("url"):
            L += [f"Source / Quelle: {s['url']}", ""]
        L += ["| External term | Relation | Term (EN) | Begriff (DE) | Attribute | ID |", "|---|---|---|---|---|---|"]
        rows = [(m["label"], m["match"], c) for c in concepts for m in c.get("mappings", []) if m["scheme"] == s["id"]]
        for label, match, c in sorted(rows, key=lambda r: r[0].lower()):
            L.append(f"| {esc(label)} | {match} | {c['label']['en']} | {c['label']['de']} | "
                     f"{facets[c['facet']]['label']['en']} | `{c['id']}` |")
        mapped = {c["id"] for _, _, c in rows}
        L += ["", f"{len(mapped)} of {len(concepts)} terms are linked to this classification.", ""]
    L += ["---", "_Generated from `vocabulary/floorball-goals.json` – please do not edit by hand._"]
    Path(dst).write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"Docs written: {dst}")


def main_all(src: str) -> None:
    data = json.loads(Path(src).read_text(encoding="utf-8"))
    for l in data["languages"]:
        build_terms(data, f"docs/{doc_file(l['code'])}", l["code"])
    build_mapping(data, "docs/kihu-mapping.md")


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[2] == "--all":
        main_all(sys.argv[1])
    else:
        src, dst, lang = sys.argv[1], sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else "en")
        build_terms(json.loads(Path(src).read_text(encoding="utf-8")), dst, lang)
