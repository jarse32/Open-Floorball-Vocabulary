# Wie das Vokabular funktioniert und sich ändert

🇬🇧 [English version](GOVERNANCE.md) · ← [Zurück zur README](README.de.md)

Diese Seite ist für alle, die Tools auf dem Vokabular bauen oder Änderungen vorschlagen. Wer nur Begriffe nachschlagen will, ist in der [Begriffsübersicht](https://jarse32.github.io/Open-Floorball-Vocabulary/) besser aufgehoben.

## Aufbau

Das Vokabular steht in Moduldateien in `vocabulary/` – derzeit [`floorball-goals.json`](vocabulary/floorball-goals.json) und [`floorball-shots.json`](vocabulary/floorball-shots.json) –, geprüft gegen [`schema/vocabulary.schema.json`](schema/vocabulary.schema.json).

- **Facetten** – für Nutzer *Merkmale* genannt – sind unabhängige Fragen an ein Tor (Entstehung, Schusstechnik, letzte Vorlage …). Die meisten sind eine Einfachauswahl; Zusatzmerkmale und Fehlerursache sind eine Mehrfachauswahl.
- **Begriffe** (`concepts`) gehören zu einer Facette und können einen Oberbegriff haben (`broader`). Fein getaggte Daten lassen sich immer auf der höheren Ebene auswerten.
- **Rohfelder** sind messbare Werte (`pass_count`, `shot_location`, `time_to_goal_s`, `players_involved`), aus denen Kategorien berechnet werden.
- **Profile** (`basic`, `extended`, `detailed`) legen je Facette fest, ob ein Tool sie abfragt: `off`, `top` (nur oberste Ebene) oder `all`. `askWhen` macht eine Facette bedingt, z. B. wird die Standardsituation nur nach Entstehung = Nach Standard gefragt. `perspective: against` kennzeichnet Facetten nur für Gegentore.
- **Sprachen** haben einen Status: `required` (Englisch, Deutsch), `reviewed` oder `draft`. Fehlt ein Text, zeigen Tools den englischen.
- **Mappings** verknüpfen Begriffe mit anderen Systematiken: der KIHU-Toranalyse der WM 2016 und den Schussdaten des Saisonmanagers. Siehe [docs/mappings.md](docs/mappings.md).
- **Übernahmen** (`uses`) verwenden eine Facette eines anderen Moduls per ID wieder, mit eigenen Profil-Einstellungen in diesem Modul.
- **Kennzahlen** (`metrics`) definieren Standardwerte als Formeln über Begriffe, z. B. Fangquote = `count(fb:shot_result.on_target.saved) / count(fb:shot_result.on_target)`. `count(x)` zählt Unterbegriffe mit.

## Module

Das Vokabular wächst in **Modulen**, eine Datei pro Bereich in `vocabulary/`. Heute gibt es zwei: `floorball-goals.json` und `floorball-shots.json`. Alle Module teilen sich eine Versionsnummer, die zugleich das Release-Tag ist. Ein Modul ohne inhaltliche Änderung behält seinen Inhalt und zieht nur die neue Nummer mit.

Ein neues Modul startet nur, wenn

1. es einen **echten Anwendungsfall** gibt: mindestens ein Tool oder eine Auswertung, die es braucht, und
2. mindestens eine Person es **betreut**, Vorschläge prüft und die Definitionen stimmig hält.

Ideen, die beides noch nicht erfüllen, sammeln wir in den Discussions, nicht im Repo.

Alle Module teilen sich einen Namensraum (`fb:`). **Facetten- und Begriffs-IDs sind über alle Module hinweg eindeutig**, das prüft der Validator. Ein Modul übernimmt Facetten eines anderen Moduls über `uses`, statt sie zu kopieren. So werden ein Schuss und ein Tor mit denselben Begriffen beschrieben. Rohfelder, die mehrere Module nutzen, müssen gleich definiert sein; beides prüft der Validator.

## Regeln für Änderungen

Eine GitHub Action prüft diese Regeln bei jedem Pull Request.

1. **IDs sind für immer.** Eine ID wie `fb:origin.transition` wird nie umbenannt, neu vergeben oder gelöscht.
2. **Bezeichnungen dürfen sich ändern**, IDs nicht.
3. **Bedeutungsänderung = neue ID.** Ändert sich, was ein Begriff meint, wird der alte `deprecated` und ein neuer angelegt. Eine Präzisierung der Definition ist erlaubt.
4. **Löschen gibt es nicht.** Begriffe werden mit `status: deprecated`, `deprecatedIn` und ggf. `replacedBy` stillgelegt.
5. **Verfeinern über Unterbegriffe**, damit alte Daten auf der höheren Ebene vergleichbar bleiben.
6. **Rohdaten vor Kategorien.** Wo möglich, messbare Werte erfassen und Kategorien daraus berechnen.
7. **Englisch und Deutsch sind Pflicht** für jede Bezeichnung und Definition. Weitere Sprachen sind optional und bleiben `draft`, bis Muttersprachler aus dem Floorball sie geprüft haben.
8. **Pflichtfacetten sind in keinem Profil abgeschaltet.**
9. **IDs sind über alle Module hinweg eindeutig.**

## Versionierung

[Semantic Versioning](https://semver.org/lang/de/): Patch für Bezeichnungen, Übersetzungen und Präzisierungen, Minor für neue Begriffe oder Facetten, Major für Deprecaten, Zusammenlegen oder Aufteilen. Solange die Version mit 0 beginnt, dürfen auch Minor-Versionen Begriffe deprecaten.

Getaggte Daten speichern immer die `vocabulary_version`, nach der getaggt wurde. Tools sollten ein festes Release einbinden (z. B. `v0.1.0`) und nicht den aktuellen Stand von `main`.

## „Nicht erfasst“ vs. „trifft nicht zu“

Fehlt ein Feld, wurde es **nicht erfasst**. Trifft eine Facette nicht zu, wird ihr `none`-Begriff gesetzt (z. B. `fb:setpiece.none`), bei Zusatzmerkmalen eine leere Liste. Nur so lassen sich Statistiken über Versionen und Profile hinweg korrekt berechnen.

## Das Vokabular in einem Tool nutzen

Lade die Datei eines Releases beim Bauen deines Tools herunter und liefere sie mit aus, statt sie zur Laufzeit von GitHub oder einem CDN zu laden. So funktioniert dein Tool auch offline, und die IP-Adressen deiner Nutzer gehen nicht an Dritte.

Ein getaggtes Tor sieht aus wie [`examples/beispiel-tor.json`](examples/beispiel-tor.json).
