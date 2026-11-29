# Mitwirken

🇬🇧 [English version](CONTRIBUTING.md)

Schön, dass du mitmachen willst! 🙌

## Der einfache Weg: Issue

Die meisten Beiträge sind Vorschläge für neue oder geänderte Begriffe. Dafür gibt es [Issue-Vorlagen](../../issues/new/choose). Das Wichtigste an einem guten Vorschlag ist die **Abgrenzung**: Woran erkennt man in einer Szene eindeutig, dass dieser Begriff zutrifft und nicht ein ähnlicher?

## Der direkte Weg: Pull Request

1. Fork anlegen und Branch erstellen.
2. `vocabulary/floorball-goals.json` bearbeiten:
   - **Neuer Begriff:** Eintrag mit neuer ID anlegen, Bezeichnung und Definition auf Deutsch **und** Englisch, `since` = neue Version, `status: active`, `replacedBy: null`.
   - **Begriff stilllegen:** `status: deprecated`, `deprecatedIn` = neue Version, ggf. `replacedBy` mit der Ziel-ID.
   - **Versionsnummer** oben in der Datei erhöhen (siehe README).
3. Lokal prüfen und Doku neu erzeugen:
   ```bash
   python scripts/validate.py vocabulary/floorball-goals.json
   python scripts/build_docs.py vocabulary/floorball-goals.json --all
   ```
4. Eintrag in `CHANGELOG.md` mit kurzer Begründung ergänzen.
5. Pull Request öffnen und auf das zugehörige Issue verweisen.

## Konventionen für IDs

- Schema: `fb:<merkmal>.<begriff>[.<unterbegriff>]` (Merkmale heißen im Datenmodell *facets*)
- Nur Kleinbuchstaben, Ziffern und Unterstriche, englische Wörter (z. B. `fb:finish.one_timer`)
- Unterbegriffe verlängern die ID des Oberbegriffs (`fb:origin.transition` → `fb:origin.transition.counter`)
- IDs werden nie wiederverwendet, auch nicht nach dem Deprecaten

## Gute Definitionen

Eine Definition ist gut, wenn **zwei Personen unabhängig voneinander dieselbe Szene gleich taggen würden**. Beobachtbare Kriterien („höchstens 2 Pässe in der gegnerischen Hälfte“) sind besser als Einschätzungen („schneller Angriff“).

## Umgangston

Wir diskutieren sportlich-fair: Jede Sichtweise aus Training, Spielpraxis und Analyse ist willkommen.
