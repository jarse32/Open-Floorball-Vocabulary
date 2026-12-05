#!/usr/bin/env python3
"""Prüft das Floorball-Vokabular auf Schema- und Konsistenzfehler.

Meldungen sind auf Englisch, damit internationale Beitragende sie verstehen.

Aufruf:
    python scripts/validate.py vocabulary/floorball-goals.json
    python scripts/validate.py vocabulary/floorball-goals.json --previous alte-version.json
    python scripts/validate.py vocabulary/floorball-shots.json

Mit --previous werden zusätzlich die Änderungsregeln geprüft:
keine gelöschten IDs, keine Facettenwechsel, Warnung bei geänderter Definition.
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = ROOT / "schema" / "vocabulary.schema.json"

errors: list[str] = []
warnings: list[str] = []


def semver(v: str) -> tuple[int, ...]:
    return tuple(int(x) for x in v.split("."))


def check_schema(data: dict) -> None:
    # Schema-Prüfung, falls jsonschema installiert ist
    try:
        import jsonschema
    except ImportError:
        warnings.append("jsonschema not installed – schema check skipped (pip install jsonschema).")
        return
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    validator = jsonschema.Draft202012Validator(schema)
    for err in sorted(validator.iter_errors(data), key=lambda e: list(e.path)):
        pfad = "/".join(str(p) for p in err.path) or "(root)"
        errors.append(f"Schema: {pfad}: {err.message}")


def check_consistency(data: dict) -> None:
    facets = {f["id"]: f for f in data.get("facets", [])}
    concepts = data.get("concepts", [])
    by_id: dict[str, dict] = {}
    version = data.get("version", "0.0.0")

    # Facetten-IDs eindeutig
    if len(facets) != len(data.get("facets", [])):
        errors.append("Facet IDs are not unique.")

    for c in concepts:
        cid = c["id"]
        # Eindeutigkeit der Begriffs-IDs
        if cid in by_id:
            errors.append(f"{cid}: duplicate ID.")
        by_id[cid] = c
        # Facette muss existieren und zum ID-Präfix passen
        if c["facet"] not in facets:
            errors.append(f"{cid}: unknown facet '{c['facet']}'.")
        if not cid.startswith(f"fb:{c['facet']}."):
            errors.append(f"{cid}: ID must start with 'fb:{c['facet']}.'.")
        # since darf nicht neuer als die Vokabularversion sein
        if semver(c["since"]) > semver(version):
            errors.append(f"{cid}: since {c['since']} is newer than vocabulary version {version}.")

    for cid, c in by_id.items():
        # Oberbegriff muss existieren und in derselben Facette liegen
        br = c.get("broader")
        if br:
            if br not in by_id:
                errors.append(f"{cid}: broader concept {br} does not exist.")
            elif by_id[br]["facet"] != c["facet"]:
                errors.append(f"{cid}: broader concept {br} is in a different facet.")
            elif not cid.startswith(br + "."):
                warnings.append(f"{cid}: ID path does not match broader concept {br}.")
        # Zyklen in der Hierarchie erkennen
        seen, cur = {cid}, br
        while cur and cur in by_id:
            if cur in seen:
                errors.append(f"{cid}: cycle in broader hierarchy.")
                break
            seen.add(cur)
            cur = by_id[cur].get("broader")
        # Regeln für deprecated/replacedBy
        rb = c.get("replacedBy")
        if c["status"] == "active" and rb:
            errors.append(f"{cid}: active concepts must not have replacedBy.")
        if c["status"] == "deprecated":
            if "deprecatedIn" not in c:
                errors.append(f"{cid}: deprecated without deprecatedIn version.")
            if rb and rb not in by_id:
                errors.append(f"{cid}: replacedBy {rb} does not exist.")
            elif rb and by_id[rb]["status"] != "active":
                errors.append(f"{cid}: replacedBy {rb} is not active itself.")
            elif rb and by_id[rb]["facet"] != c["facet"]:
                errors.append(f"{cid}: replacedBy {rb} is in a different facet.")
        if br and br in by_id and by_id[br]["status"] == "deprecated" and c["status"] == "active":
            warnings.append(f"{cid}: active concept under deprecated broader concept {br}.")

    # Mappings müssen auf deklarierte externe Schemata verweisen
    schemes = {s["id"] for s in data.get("mappingSchemes", [])}
    for cid, c in by_id.items():
        for m in c.get("mappings", []):
            if m["scheme"] not in schemes:
                errors.append(f"{cid}: mapping to unknown scheme '{m['scheme']}'.")
        # Exakte Entsprechungen sollten pro Schema-Begriff eindeutig sein
    exact: dict[tuple[str, str], str] = {}
    for cid, c in by_id.items():
        for m in c.get("mappings", []):
            if m["match"] == "exactMatch":
                key = (m["scheme"], m["label"])
                if key in exact:
                    warnings.append(f"{cid}: exactMatch to '{m['label']}' ({m['scheme']}) already used by {exact[key]}.")
                exact[key] = cid

    # Phasen: jede Facette muss einer deklarierten Phase zugeordnet sein
    phases = {ph["id"] for ph in data.get("phases", [])}
    if phases:
        for fid, f in facets.items():
            if f.get("phase") not in phases:
                errors.append(f"Facet {fid}: phase '{f.get('phase')}' is not declared in phases.")

    # Sprachen: jede verwendete Sprache muss deklariert sein, Pflichtsprachen überall vorhanden
    langs = {l["code"]: l for l in data.get("languages", [])}
    for req in ("de", "en"):
        if langs.get(req, {}).get("status") != "required":
            errors.append(f"Language {req} must be declared with status 'required'.")

    def i18n_objects():
        # Alle mehrsprachigen Felder durchlaufen
        for f in data.get("facets", []):
            yield f"facet {f['id']}", f["label"]
        for pr in data.get("profiles", []):
            yield f"profile {pr['id']}", pr["label"]
        for ph in data.get("phases", []):
            yield f"phase {ph['id']}", ph["label"]
        for c in data.get("concepts", []):
            yield c["id"], c["label"]
            yield c["id"], c["definition"]

    missing: dict[str, int] = {}
    for where, obj in i18n_objects():
        for code in obj:
            if code not in langs:
                errors.append(f"{where}: language '{code}' is not declared in languages.")
    for code, l in langs.items():
        if l["status"] == "required":
            continue
        # Wie vollständig ist eine optionale Sprache? Nur als Hinweis
        n = sum(1 for c in concepts if code not in c["label"])
        if n:
            missing[code] = n
    for code, n in missing.items():
        warnings.append(f"Language {code}: {n} concept labels not translated yet.")

    # Profile: jede Facette braucht eine Angabe für jedes Profil
    profiles = {p["id"]: p for p in data.get("profiles", [])}
    raw_ids = {r["id"] for r in data.get("rawFields", [])}
    for pid, p in profiles.items():
        for rid in p.get("rawFields", []):
            if rid not in raw_ids:
                errors.append(f"Profile {pid}: unknown raw field '{rid}'.")
    for fid, f in facets.items():
        fp = f.get("profiles", {})
        for pid in profiles:
            if pid not in fp:
                errors.append(f"Facet {fid}: no setting for profile '{pid}'.")
        for pid in fp:
            if pid not in profiles:
                errors.append(f"Facet {fid}: unknown profile '{pid}'.")
        # Pflichtfacetten dürfen in keinem Profil abgeschaltet sein
        if f.get("required") and any(v == "off" for v in fp.values()):
            errors.append(f"Facet {fid}: required facets must not be 'off' in any profile.")
        # Bedingte Facetten: Bezug muss existieren und in denselben Profilen gefragt werden
        aw = f.get("askWhen")
        if aw:
            if aw["facet"] not in facets:
                errors.append(f"Facet {fid}: askWhen refers to unknown facet '{aw['facet']}'.")
            else:
                for cid in aw["concepts"]:
                    if cid not in by_id or by_id[cid]["facet"] != aw["facet"]:
                        errors.append(f"Facet {fid}: askWhen concept {cid} is not in facet {aw['facet']}.")
                dep = facets[aw["facet"]].get("profiles", {})
                for pid, v in fp.items():
                    if v != "off" and dep.get(pid) == "off":
                        errors.append(f"Facet {fid}: asked in profile '{pid}', but its condition facet {aw['facet']} is off there.")
    # Profile sollten von Basis nach Detail nicht weniger fragen
    levels = {"off": 0, "top": 1, "all": 2}
    pids = list(profiles)
    for fid, f in facets.items():
        vals = [levels[f.get("profiles", {}).get(pid, "off")] for pid in pids]
        if vals != sorted(vals):
            warnings.append(f"Facet {fid}: a later profile asks for less than an earlier one.")

    # Jede Facette braucht mindestens einen aktiven Begriff
    for fid in facets:
        if not any(c["facet"] == fid and c["status"] == "active" for c in concepts):
            errors.append(f"Facet {fid}: no active concepts.")


def check_modules(path: Path, data: dict) -> None:
    # IDs müssen über alle Module (Dateien im selben Ordner) hinweg eindeutig sein
    own_facets = {f["id"] for f in data.get("facets", [])}
    own_concepts = {c["id"] for c in data.get("concepts", [])}
    for other in sorted(path.resolve().parent.glob("*.json")):
        if other == path.resolve():
            continue
        try:
            od = json.loads(other.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            errors.append(f"Module {other.name}: could not be read as JSON.")
            continue
        for fid in own_facets & {f["id"] for f in od.get("facets", [])}:
            errors.append(f"Facet {fid}: ID also used in module {other.name}. Facet IDs must be unique across modules.")
        for cid in own_concepts & {c["id"] for c in od.get("concepts", [])}:
            errors.append(f"{cid}: ID also used in module {other.name}. Reuse it by reference instead of defining it twice.")
        # Alle Module tragen dieselbe Versionsnummer (= Release-Tag)
        if od.get("version") != data.get("version"):
            errors.append(f"Version {data.get('version')} differs from module {other.name} ({od.get('version')}). All modules share one version.")
        theirs = {r["id"]: r for r in od.get("rawFields", [])}
        for r in data.get("rawFields", []):
            if r["id"] in theirs and theirs[r["id"]] != r:
                errors.append(f"Raw field {r['id']}: defined differently in module {other.name}. Shared raw fields must be identical.")


def check_uses(path: Path, data: dict) -> None:
    # Merkmale aus anderen Modulen: Quelle muss existieren, Profile und Bedingungen müssen passen
    own = {f["id"]: f for f in data.get("facets", [])}
    profiles = [p["id"] for p in data.get("profiles", [])]
    phases = {ph["id"] for ph in data.get("phases", [])}
    used: dict[str, dict] = {}
    concepts = {c["id"]: c for c in data.get("concepts", [])}
    for u in data.get("uses", []):
        fid, mod = u["facet"], u["module"]
        src = path.resolve().parent / f"{mod}.json"
        if not src.exists():
            errors.append(f"uses {fid}: module '{mod}' not found ({src.name}).")
            continue
        sd = json.loads(src.read_text(encoding="utf-8"))
        sf = next((f for f in sd.get("facets", []) if f["id"] == fid), None)
        if sf is None:
            errors.append(f"uses {fid}: facet not defined in module '{mod}'.")
            continue
        if fid in own or fid in used:
            errors.append(f"uses {fid}: facet is defined or used twice in this module.")
        if u["phase"] not in phases:
            errors.append(f"uses {fid}: phase '{u['phase']}' is not declared in phases.")
        for pid in profiles:
            if pid not in u["profiles"]:
                errors.append(f"uses {fid}: no setting for profile '{pid}'.")
        for pid in u["profiles"]:
            if pid not in profiles:
                errors.append(f"uses {fid}: unknown profile '{pid}'.")
        used[fid] = dict(sf, profiles=u["profiles"], phase=u["phase"])
        for c in sd.get("concepts", []):
            if c["facet"] == fid:
                concepts[c["id"]] = c
    # Bedingte Merkmale brauchen ihr Bezugsmerkmal im selben Modul, mindestens gleich oft gefragt
    allf = {**own, **used}
    for fid, f in used.items():
        aw = f.get("askWhen")
        if not aw:
            continue
        dep = allf.get(aw["facet"])
        if dep is None:
            errors.append(f"uses {fid}: asked only when {aw['facet']} matches, but {aw['facet']} is not part of this module.")
            continue
        for pid, v in f["profiles"].items():
            if v != "off" and dep["profiles"].get(pid) == "off":
                errors.append(f"uses {fid}: asked in profile '{pid}', but its condition facet {aw['facet']} is off there.")
    levels = {"off": 0, "top": 1, "all": 2}
    for fid, f in used.items():
        vals = [levels[f["profiles"].get(pid, "off")] for pid in profiles]
        if vals != sorted(vals):
            warnings.append(f"uses {fid}: a later profile asks for less than an earlier one.")
    # Kennzahlen dürfen nur bekannte Begriffe zählen
    for m in data.get("metrics", []):
        for cid in re.findall(r"fb:[a-z_]+(?:\.[a-z0-9_]+)*", m["formula"]):
            if cid not in concepts and not any(c["facet"] == cid[3:] for c in concepts.values()):
                errors.append(f"Metric {m['id']}: unknown term or facet {cid} in formula.")
    ids = [m["id"] for m in data.get("metrics", [])]
    if len(ids) != len(set(ids)):
        errors.append("Metric IDs are not unique.")


def check_changes(data: dict, prev: dict) -> None:
    old = {c["id"]: c for c in prev.get("concepts", [])}
    new = {c["id"]: c for c in data.get("concepts", [])}

    # Versionsnummer muss steigen, wenn sich etwas geändert hat
    if old != new and semver(data["version"]) <= semver(prev["version"]):
        errors.append(f"Concepts changed, but version {data['version']} is not higher than {prev['version']}.")

    for cid, o in old.items():
        # Löschen ist verboten – nur deprecaten
        if cid not in new:
            errors.append(f"{cid}: concept was deleted. Set status 'deprecated' instead.")
            continue
        n = new[cid]
        if o["facet"] != n["facet"]:
            errors.append(f"{cid}: facet must not change ({o['facet']} → {n['facet']}).")
        if o["since"] != n["since"]:
            errors.append(f"{cid}: since must not change.")
        if o["status"] == "deprecated" and n["status"] == "active":
            warnings.append(f"{cid}: deprecated concept was reactivated – please explain in CHANGELOG.")
        # Definitionsänderung = mögliche Bedeutungsänderung
        if o["definition"] != n["definition"]:
            warnings.append(
                f"{cid}: definition changed. Clarification is fine – if the meaning changes, "
                "a new ID is required (deprecate the old one).")

    for cid, n in new.items():
        if cid not in old and n["since"] != data["version"]:
            errors.append(f"{cid}: new concept, since must be {data['version']}.")


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate the floorball vocabulary")
    ap.add_argument("vocabulary", type=Path)
    ap.add_argument("--previous", type=Path, help="Previous version for comparison")
    args = ap.parse_args()

    data = json.loads(args.vocabulary.read_text(encoding="utf-8"))
    check_schema(data)
    if not errors:
        check_consistency(data)
        check_modules(args.vocabulary, data)
        check_uses(args.vocabulary, data)
    if args.previous and args.previous.exists() and args.previous.stat().st_size > 0:
        prev = json.loads(args.previous.read_text(encoding="utf-8"))
        check_changes(data, prev)

    for w in warnings:
        print(f"⚠️  {w}")
        # In GitHub Actions als Annotation ausgeben
        print(f"::warning::{w}")
    for e in errors:
        print(f"❌ {e}")
        print(f"::error::{e}")

    aktiv = sum(1 for c in data.get("concepts", []) if c.get("status") == "active")
    if errors:
        print(f"\n{len(errors)} errors, {len(warnings)} warnings.")
        return 1
    print(f"\n✅ Vocabulary v{data['version']} valid: {aktiv} active concepts, {len(warnings)} warnings.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
