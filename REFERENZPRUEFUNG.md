# Referenzprüfung 0.6.0 Beta 1

## Ausgangsbestand

| Typ | Anzahl |
|---|---:|
| Interne Verweise | 127 |
| Literaturverweise | 36 |
| Literaturquellen mit mindestens einem ID-basierten Verweis | 20 |
| Literaturquellen insgesamt | 32 |
| Geostandardverweise | 14 |
| Adressierbare Geostandard-Tabellenzeilen | 47 |
| Fehlende Ziele unter den expliziten ID-Verweisen | 0 |

## Redaktionell offene Zuordnungen

- „AK Architektur, 2021“: kein eindeutiger Literaturverzeichniseintrag vorhanden.
- „EU-Kommission, 2009“: mehrere mögliche Quellen, einschließlich zweier Einträge zur Verordnung Nr. 976/2009. Nicht automatisch aufgelöst.
- Mehrfach belegte Autor-Jahr-Kombinationen, insbesondere EU-Kommission 2009 und 2014, benötigen fachliche Differenzierung.
- 12 Quellen ohne ID-basierten Literaturverweis sind nicht automatisch als ungenutzt anzusehen. Auch externe Links und nicht erkannte Zitate können sie referenzieren.
- Originale Tabellenzeilen mit mehreren Geostandards wurden nicht fachlich aufgeteilt. Die Ziel-ID verweist auf die betreffende Zeile, nicht zwingend auf einen einzelnen Standard.

## Tests

- Chromium: initial 0 Änderungen; alle 127 expliziten Querverweise mit gültigen Zielen.
- Hauptkapitel nach Kapitel 1 ergänzt: 3.3 bis 3.5 → 4.3 bis 4.5; Kap. 3.2 → Kap. 4.2; IDs unverändert.
- AK Metadaten: Jahr 2025 → 2026 aktualisiert beide Zitate in Abschnitt 3.1.2.
- Neue Quelle mit URL angelegt und als Literaturverweis eingefügt, alphabetisch umsortiert und anschließend gelöscht; fehlendes Ziel wird im Prüfbericht erkannt.
- Geostandard im Querverweisdialog ausgewählt und eingefügt.
- Beide Browser-Testläufe ohne JavaScript-Fehler.
- PDF-Build: zwei deutsche Varianten, je 86 Seiten; je 105 dynamische Zielmarken geprüft, keine ungültigen PDF-Zielseiten bei den überprüften internen Links.
- Literaturverzeichnisseite 83 visuell geprüft.

Alle Teständerungen wurden ausschließlich in temporären Browsersitzungen vorgenommen, nicht im ausgelieferten Ausgangsbestand.
