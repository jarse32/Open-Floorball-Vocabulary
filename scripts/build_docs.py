#!/usr/bin/env python3
"""Erzeugt aus dem Vokabular lesbare Markdown-Seiten.

Aufruf:
    python scripts/build_docs.py --all
    python scripts/build_docs.py vocabulary/floorball-goals.json docs/terms.md en

--all schreibt für jedes Modul in vocabulary/ eine Begriffsliste je deklarierter Sprache
und für alle Module zusammen docs/mappings.md.
Fehlt ein Text in der gewünschten Sprache, wird die englische Fassung verwendet.
"""
import json
import sys
from pathlib import Path

BROWSER = "https://jarse32.github.io/Open-Floorball-Vocabulary/"

# Oberflächentexte; Sprachen ohne eigene Einträge nutzen Englisch
T = {
    "en": {
        "auto": "Generated from `vocabulary/{src}` – please do not edit by hand.",
        "browser": "Easier to browse: the [interactive term browser]({url}).",
        "modules": "Modules", "reused": "Reused from the module", "metrics": "Metrics",
        "metrics_intro": "Standard figures calculated from the terms. `count(x)` counts all tags of term x including its narrower terms.",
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
        "auto": "Erzeugt aus `vocabulary/{src}` – bitte nicht von Hand bearbeiten.",
        "browser": "Bequemer zum Stöbern: die [interaktive Begriffsübersicht]({url}).",
        "modules": "Module", "reused": "Übernommen aus dem Modul", "metrics": "Kennzahlen",
        "metrics_intro": "Standardwerte, die sich aus den Begriffen berechnen. `count(x)` zählt alle Markierungen von Begriff x samt Unterbegriffen.",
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
VOCAB = Path(__file__).resolve().parent.parent / "vocabulary"
# Dateinamen der Begriffslisten je Modul; das Tor-Modul behält seine ursprünglichen Namen
DOC_FILE = {
    "floorball-goals": ({"en": "terms.md", "de": "begriffe.md"}, "terms"),
    "floorball-shots": ({"en": "shots.md", "de": "schuesse.md"}, "shots"),
}
# Kurzname des Moduls für die Begriffsübersicht (?module=…)
BROWSER_MODULE = {"floorball-goals": "", "floorball-shots": "shots"}
# Kurze Modulnamen für die Navigation zwischen den Modulen
MODULE_NAME = {
    "floorball-goals": {"de": "Tore", "en": "Goals", "sv": "Mål", "fi": "Maalit", "cs": "Góly"},
    "floorball-shots": {"de": "Schüsse", "en": "Shots", "sv": "Skott", "fi": "Laukaukset", "cs": "Střely"},
}


def doc_file(code: str, module: str = "floorball-goals") -> str:
    names, stem = DOC_FILE.get(module, ({}, module))
    return names.get(code, f"{stem}.{code}.md")


def load_modules() -> dict[str, dict]:
    return {f.stem: json.loads(f.read_text(encoding="utf-8")) for f in sorted(VOCAB.glob("*.json"))}


def esc(s: str) -> str:
    # Senkrechte Striche würden Markdown-Tabellen zerschießen
    return s.replace("|", "\\|")


def build_terms(data: dict, dst: str, lang: str, module: str = "floorball-goals", modules: dict | None = None) -> None:
    t = T.get(lang, T["en"])
    modules = modules or {module: data}
    langs = {l["code"]: l for l in data["languages"]}
    other = "de" if lang == "en" else "en"

    def tr(obj: dict) -> str:
        return obj.get(lang) or obj["en"]

    concepts = data["concepts"]
    by = {c["id"]: c for c in concepts}
    facets = list(data["facets"])
    used = {}
    for u in data.get("uses", []):
        src = modules[u["module"]]
        f = next(x for x in src["facets"] if x["id"] == u["facet"])
        # Pflicht gilt nur im eigenen Modul
        facets.append(dict(f, phase=u["phase"], profiles=u["profiles"], required=False))
        used[u["facet"]] = u
        by.update({c["id"]: c for c in src["concepts"] if c["facet"] == u["facet"]})
    links = " · ".join(f"[{l['name']}]({doc_file(c, module)})" for c, l in langs.items() if c != lang)
    # Link zur Begriffsübersicht mit Sprache und Modul
    q = "&".join(x for x in (f"lang={lang}" if lang != "en" else "",
                             f"module={BROWSER_MODULE.get(module)}" if BROWSER_MODULE.get(module) else "") if x)
    mname = lambda mid: tr(MODULE_NAME.get(mid, {"en": mid}))
    mods = " · ".join(f"**{mname(mid)}**" if mid == module else f"[{mname(mid)}]({doc_file(lang, mid)})"
                      for mid in modules)

    L = [f"# {tr(data['title'])} – v{data['version']}", "",
         t["browser"].format(url=BROWSER + ("?" + q if q else "")), "", f"{t['other']}: {links}", "",
         f"{t['modules']}: {mods}", ""]
    if len(modules) > 1 and data.get("description"):
        L += [tr(data["description"]), ""]
    if langs.get(lang, {}).get("status") == "draft":
        L += [T["en"]["draft"], ""]

    # Inhaltsverzeichnis nach Phasen
    L += [f"## {t['contents']}", ""]
    for ph in data.get("phases", []):
        items = " · ".join(f"[{tr(f['label'])}](#{f['id']})" for f in facets if f.get("phase") == ph["id"])
        L.append(f"- **{tr(ph['label'])}:** {items}")
    extra = f" · [{t['metrics']}](#metrics)" if data.get("metrics") else ""
    L += [f"- [{t['profiles']}](#profiles) · [{t['raw']}](#raw-fields){extra}", ""]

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
            if f["id"] in used:
                u = used[f["id"]]
                src = modules[u["module"]]
                L += [f"{t['reused']} [{mname(u['module'])}]({doc_file(lang, u['module'])}#{f['id']})."
                      + (f" {tr(u['notes'])}" if u.get("notes") else ""), ""]
                continue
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

    # Kennzahlen
    if data.get("metrics"):
        L += ["", '<a id="metrics"></a>', f"## {t['metrics']}", "", t["metrics_intro"], ""]
        for m in data["metrics"]:
            L.append(f"- **{tr(m['label'])}** (`{m['id']}`): {tr(m['definition'])}  \n  `{m['formula']}`")

    L += ["", "---", "_" + t["auto"].format(src=module + ".json") + "_"]
    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    Path(dst).write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"Docs written: {dst}")


def build_mapping(modules: dict[str, dict], dst: str) -> None:
    # Abgleichstabellen je externem Schema über alle Module, zweisprachig
    concepts = [c for m in modules.values() for c in m["concepts"]]
    facets = {f["id"]: f for m in modules.values() for f in m["facets"]}
    schemes = {}
    for m in modules.values():
        for sch in m.get("mappingSchemes", []):
            schemes.setdefault(sch["id"], sch)
    L = ["# Alignment with external classifications / Abgleich mit externen Systematiken", "",
         "Relations follow SKOS: `exactMatch` same meaning · `closeMatch` very similar · "
         "`broadMatch` external term is broader · `narrowMatch` external term is narrower · `relatedMatch` related.", "",
         "Beziehungen nach SKOS: `exactMatch` gleiche Bedeutung · `closeMatch` sehr ähnlich · "
         "`broadMatch` externer Begriff weiter gefasst · `narrowMatch` externer Begriff enger gefasst · `relatedMatch` verwandt.", ""]
    for s in schemes.values():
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
    L += ["---", "_Generated from " + ", ".join(f"`vocabulary/{n}.json`" for n in modules) + " – please do not edit by hand._"]
    Path(dst).write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"Docs written: {dst}")


def main_all() -> None:
    modules = load_modules()
    for name, data in modules.items():
        for l in data["languages"]:
            build_terms(data, f"docs/{doc_file(l['code'], name)}", l["code"], name, modules)
    build_mapping(modules, "docs/mappings.md")


if __name__ == "__main__":
    if "--all" in sys.argv:
        main_all()
    else:
        src, dst, lang = sys.argv[1], sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else "en")
        name = Path(src).stem
        build_terms(json.loads(Path(src).read_text(encoding="utf-8")), dst, lang, name, load_modules())
