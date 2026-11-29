# Offenes Floorball-Vokabular 🏑

🇬🇧 [English](README.md)

**Eine gemeinsame Sprache, um Tore im Floorball zu beschreiben** – für Videoanalyse, Statistik-Apps, Training und Forschung.

> **Entwurf zur Diskussion (v0.1).** Begriffe, Struktur und Übersetzungen sind offen für Änderungen. Feedback ist ausdrücklich erwünscht!

### 👉 [Zur Begriffsübersicht](https://jarse32.github.io/Open-Floorball-Vocabulary/?lang=de)

Alle Begriffe durchsuchen, die Sprache wechseln und sehen, was jedes Tagging-Profil abfragt.

## Die Idee

Jedes Team und jedes Tool zählt Tore anders, deshalb lassen sich Statistiken nicht vergleichen. Dieses Vokabular beschreibt jedes Tor über wenige, voneinander unabhängige Fragen, sortiert danach, wie ein Tor entsteht:

| Phase | Fragen (Facetten) |
|---|---|
| **Spielsituation** | Spielstärke · Spielkontext |
| **Wie der Angriff begann** | Entstehung · Standardsituation · Ballgewinn-Zone · Art des Ballgewinns |
| **Der Abschluss** | Letzte Vorlage · Schusstechnik · Abschlusssituation · Abschlusszone · Defensivdruck · Zusatzmerkmale |
| **Gegentore** | Fehlerursache |

Ein Tor kann gleichzeitig ein *Überzahltor* nach *Konter* sein, mit einem *Schlenzer* nach *Querpass durch den Slot*.

## So einfach oder so genau, wie du es brauchst

| Profil | Aufwand pro Tor |
|---|---|
| **Basis** | 3 Klicks: Entstehung, Schusstechnik, letzte Vorlage – für Vereine und schnelle Statistik |
| **Erweitert** | etwa 5–8 Klicks, für Training und Spielanalyse |
| **Detail** | alles, für Forschung und Scouting |

Spielstärke und Spielkontext kommen ohne Klick aus den Ligadaten. Alle Profile nutzen dasselbe Vokabular, ihre Daten passen also zusammen.

## Umfang

Das Vokabular beginnt bewusst mit **Toren**. Weitere Bereiche sind denkbar – Spielsysteme, Defensivformationen, Strafen und mehr –, kommen aber Schritt für Schritt dazu, jeweils als eigenes Modul, sobald sich das Tor-Modul bewährt hat.

**Als nächstes Modul geplant: alle Schüsse**, nicht nur Tore. Die meisten Facetten der Tore passen unverändert auf jeden Schuss, und erst mit allen Schüssen lassen sich Fragen wie *Aus welchen Situationen treffen wir am besten?* oder ein Expected-Goals-Modell beantworten. Ideen für weitere Module sammeln wir in den [Discussions](../../discussions).

## Mitmachen

- 💬 **Ideen und Fragen:** [Discussions](../../discussions)
- ✏️ **Begriff vorschlagen oder ändern:** [Issue anlegen](../../issues/new/choose)
- 🌍 **Beim Übersetzen helfen:** Schwedisch, Finnisch und Tschechisch sind Entwürfe und brauchen Prüfung durch Leute aus dem Floorball – [Übersetzungs-Issue](../../issues/new/choose)

Kein GitHub- oder JSON-Wissen nötig: Eine gute Definition und ein Videobeispiel helfen am meisten.

## Mehr

- [Wie das Vokabular funktioniert und sich ändert](GOVERNANCE.de.md) – Aufbau, Regeln, Versionierung, Nutzung in Tools
- Begriffslisten: [Deutsch](docs/begriffe.md) · [English](docs/terms.md) · [Svenska](docs/terms.sv.md) · [Suomi](docs/terms.fi.md) · [Čeština](docs/terms.cs.md)
- [Abgleich mit der KIHU-Toranalyse](docs/kihu-mapping.md) der WM 2016
- [Mitwirken](CONTRIBUTING.de.md) · [Changelog](CHANGELOG.md)

**Lizenz:** Das Vokabular steht unter [CC0 1.0](LICENSE) – frei nutzbar für alle, ohne Bedingungen. Die Skripte stehen unter [MIT](LICENSE-CODE). Das Repo enthält keine Spieler- oder Spieldaten.
