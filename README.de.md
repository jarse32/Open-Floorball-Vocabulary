# Offenes Floorball-Vokabular 🏑

🇬🇧 [English version](README.md)

> **Entwurf zur Diskussion – Feedback ausdrücklich erwünscht!** Das ist Version 0.1. Begriffe, Struktur und Übersetzungen sind offen für Änderungen. Teile deine Gedanken in den [Discussions](../../discussions) oder lege ein [Issue](../../issues/new/choose) an.

Ein offenes, gemeinsam gepflegtes Vokabular, mit dem sich **Tore im Floorball einheitlich beschreiben** lassen: für Videoanalyse, Statistik-Apps, Trainerarbeit und Forschung.

Bisher zählt jedes Team, jedes Tool und jeder Trainer anders. „Konter“ heißt bei der einen Mannschaft etwas anderes als bei der nächsten, und Statistiken lassen sich nicht vergleichen. Dieses Projekt will das ändern: Wir legen gemeinsam fest, **welche Begriffe es gibt und was sie bedeuten**, und versionieren das sauber, damit Daten auch nach Änderungen auswertbar bleiben.

👉 **[Alle Begriffe ansehen](docs/begriffe.md)** · [English](docs/terms.md) · [Svenska](docs/terms.sv.md) · [Suomi](docs/terms.fi.md) · [Čeština](docs/terms.cs.md)

## Grundidee: Facetten statt einer Liste

Ein Tor wird nicht in *eine* Kategorie gesteckt, sondern in mehreren unabhängigen **Facetten** beschrieben. Ein Tor kann also gleichzeitig ein Powerplay-Tor, ein Konter mit Überzahl und ein Schlagschuss als Direktabnahme nach Querpass sein.

| Facette | Beispiel | Hinweis |
|---|---|---|
| Spielstärke | 5 gegen 4 | aus Strafzeiten ableitbar |
| Entstehung | Konter mit Überzahl | **Pflicht** |
| Standardsituation | Freischlag direkt | |
| Ballgewinn-Zone | Mittelzone | |
| Art des Ballgewinns | Abgefangener Pass | |
| Schusstechnik | Schlenzer | **Pflicht** |
| Abschlusssituation | Direktabnahme | |
| Letzte Vorlage | Querpass durch den Slot | **Pflicht** |
| Abschlusszone | Slot | aus Koordinaten ableitbar |
| Defensivdruck | Geringer Druck | |
| Zusatzmerkmale | Sichtbehinderung, Rückhand, Eigentor | Mehrfachauswahl |
| Spielkontext | Ausgleich, Siegtor | vollständig ableitbar |
| Fehlerursache | Ballverlust im Aufbau | nur Gegentore |

Pflicht sind nur drei Facetten. Alles andere ist optional, damit Teams klein anfangen und bei Bedarf mehr Details erfassen können.

### Tagging-Profile

Das Vokabular ist kein Formular. Niemand geht beim Taggen eines Tors alle Begriffe durch: Ein Tool stellt ein paar kurze Fragen mit jeweils einer Handvoll Antworten. Drei **Profile** legen fest, welche Facetten gefragt werden und wie tief:

| Profil | Für | Aufwand pro Tor |
|---|---|---|
| **Basis** | Vereine, schnelle Statistik | 3 Klicks: Entstehung, Schusstechnik, letzte Vorlage, nur oberste Ebene |
| **Trainer** | Trainings- und Spielanalyse | etwa 5–8 Klicks, alle Ebenen plus Abschlusssituation, Ballgewinn-Zone, Zusatzmerkmale |
| **Analyse** | Forschung, Scouting | alles, inklusive Defensivdruck, Art des Ballgewinns und Rohfelder |

Manche Facetten werden nur gefragt, wenn sie passen (`askWhen`): die Standardsituation nur nach „Nach Standard“, die Ballgewinn-Zone nur nach Konter oder Pressing, die Fehlerursache nur bei Gegentoren. Spielstärke und Spielkontext werden ohne Klick aus den Ligadaten abgeleitet. Weil alle Profile dasselbe Vokabular nutzen, lassen sich ein im Basisprofil getaggter „Konter“ und ein im Analyseprofil getaggter „Konter mit Überzahl“ auf Ebene „Konter“ gemeinsam auswerten. Die vollständige Matrix steht in [docs/begriffe.md](docs/begriffe.md).

Grundlage für den Floorball-Teil ist die Toranalyse der WM 2016 des finnischen Forschungsinstituts KIHU (Kauppi et al., 2018), die von der IFF veröffentlicht wurde. Jeder Begriff ist, wo möglich, mit den KIHU-Kategorien verknüpft (`mappings`), sodass Daten in beide Richtungen vergleichbar bleiben. Weitere Ideen stammen aus dem Eishockey (Spielstärke, Royal Road, East-West-Bewegung, Rush/Cycle/Forecheck) und aus dem Fußball (High Turnover, Cut-back, Expected Goals).

### Sprachen

| Sprache | Status |
|---|---|
| Englisch, Deutsch | vollständig, Pflicht für jeden Begriff |
| Schwedisch, Finnisch, Tschechisch | **Entwurf**: nur Bezeichnungen, noch nicht geprüft, Definitionen auf Englisch |

Die Floorball-Fachsprache unterscheidet sich von Land zu Land, deshalb müssen die Entwürfe von Leuten geprüft werden, die in der jeweiligen Sprache spielen, trainieren oder pfeifen. Wer helfen kann, nutzt bitte die [Vorlage für Übersetzungen](../../issues/new/choose). Findet ein Tool keinen Text in einer Sprache, zeigt es den englischen. Der Status jeder Sprache steht im Vokabular (`languages`), sodass auch Tools einen Entwurfshinweis anzeigen können.

### Abgleich mit externen Schemata

Verknüpfungen zu anderen Systematiken folgen der SKOS-Logik: `exactMatch` (gleiche Bedeutung), `closeMatch` (sehr ähnlich), `broadMatch` (externer Begriff ist weiter gefasst), `narrowMatch` (externer Begriff ist enger gefasst), `relatedMatch` (verwandt, nicht übersetzbar). Die vollständige Tabelle steht am Ende von [docs/begriffe.md](docs/begriffe.md).

## Aufbau des Repos

```
vocabulary/floorball-goals.json   Das Vokabular (maßgebliche Quelle, Deutsch und Englisch)
schema/vocabulary.schema.json     JSON Schema für das Vokabular
scripts/validate.py               Prüft Schema, Konsistenz und Änderungsregeln
scripts/build_docs.py             Erzeugt docs/terms.md (en) und docs/begriffe.md (de)
docs/                             Lesbare Übersichten (automatisch erzeugt)
examples/beispiel-tor.json        So sieht ein getaggtes Tor aus
```

## Regeln für Änderungen

Damit bereits getaggte Daten gültig bleiben, gelten ein paar feste Regeln. Die GitHub Action prüft sie automatisch.

1. **IDs sind für immer.** Eine ID wie `fb:origin.transition` wird nie umbenannt, nie neu vergeben und nie gelöscht.
2. **Bezeichnungen dürfen sich ändern**, IDs nicht. Die Anzeige („Konter“) ist von der ID getrennt.
3. **Bedeutungsänderung = neue ID.** Ändert sich, *was* ein Begriff meint, wird der alte als `deprecated` markiert und ein neuer angelegt. Eine reine Präzisierung der Definition ist erlaubt.
4. **Löschen gibt es nicht.** Begriffe werden mit `status: deprecated`, `deprecatedIn` und ggf. `replacedBy` stillgelegt.
5. **Verfeinern über Unterbegriffe.** Neue Detailstufen kommen als Unterbegriff (`broader`) dazu, so bleiben alte Daten auf der höheren Ebene vergleichbar.
6. **Rohdaten vor Kategorien.** Wo möglich, werden messbare Werte erfasst (z. B. `pass_count`, `shot_location`), aus denen Kategorien berechnet werden. Schwellen können sich ändern, die Rohdaten bleiben.
7. **Deutsch und Englisch sind Pflicht** für jede Bezeichnung und Definition. Weitere Sprachen sind optional und bis zur Prüfung als Entwurf markiert.

### Versionierung

Wir nutzen [Semantic Versioning](https://semver.org/lang/de/):

- **Patch** (0.1.0 → 0.1.1): Bezeichnungen, Übersetzungen, Präzisierung von Definitionen
- **Minor** (0.1 → 0.2): neue Begriffe oder Facetten
- **Major** (1.x → 2.0): Begriffe werden deprecated, zusammengelegt oder aufgeteilt

Solange die Version mit 0 beginnt, ist das Vokabular in der Erprobung: Dann dürfen auch Minor-Versionen Begriffe deprecaten. Ab 1.0 gilt die Regel streng.

Getaggte Daten speichern immer die `vocabulary_version`, nach der getaggt wurde. So weiß jede Auswertung, welche Begriffe zum Zeitpunkt des Taggens existierten.

### „Nicht erfasst“ vs. „trifft nicht zu“

Fehlt ein Feld, wurde es **nicht erfasst**. Trifft eine Facette nicht zu, wird der passende `none`-Begriff gesetzt (z. B. `fb:setpiece.none`), bei Zusatzmerkmalen eine leere Liste. Nur so lassen sich Statistiken über Versionen hinweg korrekt berechnen.

## Mitmachen

- **Konkreter Vorschlag** für einen Begriff oder eine Änderung → [Issue anlegen](../../issues/new/choose)
- **Offene Frage oder Idee** → [Discussions](../../discussions)
- **Direkt ändern** → Pull Request auf `vocabulary/floorball-goals.json`, siehe [CONTRIBUTING.de.md](CONTRIBUTING.de.md)

Du musst kein JSON können, um mitzumachen. Ein Issue mit guter Definition und einem Videobeispiel hilft mehr als jeder Pull Request. Issues sind auf Deutsch oder Englisch willkommen.

## Lokal prüfen

```bash
pip install jsonschema
python scripts/validate.py vocabulary/floorball-goals.json
python scripts/build_docs.py vocabulary/floorball-goals.json --all
```

## Datenschutz

Dieses Repo enthält **nur das Vokabular**, keine Spiel- oder Spielerdaten. Bitte keine personenbezogenen Daten in Issues, Beispielen oder Pull Requests ablegen. Für Beispiele öffentliche Videos verlinken.

## Lizenz

Das Vokabular (`vocabulary/`, `schema/`, `docs/`, `examples/`) steht unter [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/deed.de). Es darf ohne Einschränkung genutzt werden, auch kommerziell und ohne Namensnennung. Der vollständige Text steht in [LICENSE](LICENSE). Der Code in `scripts/` und die Workflows in `.github/` stehen unter der [MIT-Lizenz](LICENSE-CODE).
