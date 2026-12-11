# ChatGPT als Redaktionskanal – Version 0.9.0 · GitHub-only

Repository: https://github.com/whausen/arch-gdi-de-technik

Alle berechtigten Nutzer arbeiten direkt auf `entwurf/4.2.0`. ChatGPT liest `AGENTS.md`, `versions.json` und den aktuellen Stand des Entwurfsbranches, bearbeitet die Quelle `index.md` und erstellt nach Prüfung einen direkten Commit. Redaktionell verantwortlich für Aufträge von whausen: `whausen`; keine besondere KI-Kennzeichnung. Die tatsächliche authentifizierte GitHub-Identität bleibt erhalten. Vor dem Commit HEAD prüfen; keine erzwungenen Updates. Bei Konflikten neu lesen und abgleichen.

Beispiel: „Ergänze Kapitel 2 zum Thema Künstliche Intelligenz im gemeinsamen Entwurf 4.2.0 und committe die Änderung nach Prüfung.“

Keine separaten Redaktionsbranches, keine PRs für einzelne Änderungen. `main` bleibt bis zur offiziellen Verabschiedung unverändert. Nur der Versionswechsel erfolgt per Pull Request. Die CI prüft Entwurfscommits und Versions-PRs. Die Pages-Action baut die offizielle Fassung aus main und den Entwurf separat unter `/entwurf/`; der Vollständigkeitscheck für main bleibt bestehen. Für die anfängliche deutsche Vorschau ist `GDI_ALLOW_PARTIAL_PREVIEW=true` erforderlich, solange die Sprachdaten fehlen. Kostenpflichtige Generierung bleibt manuell. Kein eigener Redaktionsserver. Pages wird über Actions nach einem erfolgreichen Build aktualisiert. Der Browsereditor kann lokale Änderungen exportieren und zur GitHub-Oberfläche übergeben; ChatGPT nutzt direkt die autorisierte GitHub-Anbindung. Der erste Live-Commit steht aus.

## Versionswechsel
Nach offizieller Entscheidung: Versions-PR erstellen, Quellen und Sprachstand prüfen, Beschlussdaten und Vergleichsbasis aktualisieren, freigegebenes PDF und Seitenbilder/Referenzdaten der neuen Version erzeugen, die hardcodierten 83 Originalseitenmarker und Versionsbeschriftungen auf die neue Referenz migrieren und testen. Erst dann main mergen, Tag v4.2.0 setzen und entwurf/4.3.0 erstellen. `versions.json` und UI aktualisieren. Dieser Wechsel ist noch kein automatisierter Ein-Klick-Vorgang. Historische Tags und PDFs bleiben erhalten.
