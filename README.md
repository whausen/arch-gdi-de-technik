# Version 0.9.0 – GitHub-only

Version 0.9.0 übernimmt den Funktionsstand von 0.8.0 Beta 6 Fix 2 unverändert. Die Kopfzeile enthält keine technische Versionsangabe; die Benutzerfunktionen bleiben rechtsbündig.

Kein eigener Server, keine eigene Login-Infrastruktur. `main` = verabschiedete Version 4.1.0; `entwurf/4.2.0` = gemeinsamer Arbeitsstand. GitHub übernimmt Anmeldung, Rechte, Commits und Versionsfreigabe; GitHub Pages und Actions übernehmen Website, PDF-Erzeugung und optional KI-Generierung. Die statische Oberfläche unterstützt lokale Bearbeitung und Export, nicht unmittelbare authentifizierte Schreibzugriffe. Der neue Dialog „Nach GitHub übernehmen“ prüft den öffentlichen Branchstand und öffnet die native GitHub-Oberfläche für die tatsächliche Übernahme. ChatGPT kann unabhängig davon direkt im gemeinsamen Entwurfsbranch committen.

**Aktuelle Einrichtung:** [REDAKTION-START.md](REDAKTION-START.md). [AGENTS.md](AGENTS.md) und [CHATGPT-REDAKTION.md](CHATGPT-REDAKTION.md) enthalten die Bearbeitungsregeln. Vor Aktualisierungen lokale Entwürfe exportieren. Der bisherige Python-Redaktionsdienst, die GitHub App und der lokale PDF-HTTP-Dienst sind nicht mehr Bestandteil des Betriebskonzepts. Keine Änderungen am realen Repository vorgenommen.

---

## Historische Versionshinweise

Die folgenden Hinweise dokumentieren frühere Entwicklungsstände. Frühere Anweisungen zur Installation von Redaktions- oder lokalen PDF-Diensten gelten nicht für Version 0.9.0.

## 0.7.0 Beta 1 – Mehrsprachige Abbildungen

- 22 deutsche Originalgrafiken unverändert, je 22 englische und französische SVG-Entwürfe mit 213 editierbaren Beschriftungsbereichen pro Sprache.
- Die SVGs enthalten die originale Rastergrafik (bei schrägen Beschriftungen lokal bereinigt) und neue, editierbare Vektortexte. Sie sind keine vollständige Vektorisierung. Offizielle Produktnamen, Abkürzungen und Karten-/App-Screenshots bleiben erhalten.
- `KI & Wörterbuch` → `Abbildungen übersetzen / bearbeiten` oder `Bearbeiten` → `Abbildungssprachen`: Original und Übersetzung vergleichen, Beschriftungen ändern, Alternativtext und Bildunterschrift bearbeiten, Bild ersetzen, Entwurf als geprüft markieren.
- Der Sprachwechsel zeigt die passende Grafik. Bei fehlendem übersetztem Seitentext wird ausdrücklich nur die Abbildungsvorschau gezeigt. Fremdsprachige Gesamt-PDFs bleiben bis zur vollständigen Textübersetzung gesperrt.
- Lokale Sprachänderungen zusätzlich als `figure-overrides.json` exportieren. Diese Datei kann im Repository neben `index.md` abgelegt und mit `build.py` eingebunden werden. Historisch übernahm der lokale PDF-Dienst Sprachänderungen aus dem Browser; in Beta 6 werden die zentral gespeicherten Sprachänderungen beim Actions-Build übernommen. Das deutsche Original und die deutsche Markdown-Quelle bleiben unverändert. Browser-Speichergrenzen beachten.
- Die 44 ausgelieferten Varianten sind redaktionell ungeprüfte Entwürfe. Abbildungsquellen: `translations/figure_labels.py`, `translations/build_figures.py`, `figure-translations.json`. Neuaufbau der SVGs benötigt Python, Pillow, numpy, opencv-python und fontconfig. Keine API-Aufrufe für die Grafiken nötig. Die neu angelegten eigenen Abbildungen benötigen weiterhin separate Sprachvarianten; die Verwaltung ist auf die 22 bestehenden Originalgrafiken beschränkt.
- Die vollständige Übersetzung und Audioerzeugung der 83 Dokumentseiten bleibt beim vorhandenen ausdrücklich zu startenden KI-Generator (`ai_generate.py`). Kein API-Schlüssel im Browser. Das deutsche Original ist maßgeblich; fachliche Prüfung der Grafikübersetzungen vor Veröffentlichung erforderlich.

## Beta 13 – Absatzstruktur in Kästen

Hinweisblöcke mit eigenem Absatz und Zeilenumbruch, Klassifikationsüberschriften und Repository-Links korrigiert.

## Beta 12 – Kästen und Klassifikationsblöcke

- 34 umrahmte Bereiche auf 23 Originalseiten, einschließlich Fortsetzungen, anhand der PDF-Vektorgeometrie rekonstruiert.
- Markdown-Markierungen `<!-- gdi-box-start -->` / `<!-- gdi-box-end -->` mit optionalen JSON-Gestaltungseigenschaften.
- Kasteneditor mit Inhalt, Breite, Rahmen, Linienfarbe, Linienstärke, Hintergrund und Titelstil; Kasten auflösen behält den Inhalt.
- Originale Klassifikationsüberschriften in Rot (12 pt), Absatzstruktur und Listen wiederhergestellt; zwei fragmentierte Repository-URLs auf Originalseite 53 zusammengeführt.
- Chromium-Tests: Kasten einfügen, bearbeiten und auflösen, Speichern in Markdown, Druckaufbereitung. Beide PDF-Varianten: 84 Seiten, 34 Rahmen, 105 geprüfte Seitenverweisziele.
- Die Rekonstruktion ist dokumentbezogen; keine allgemeine Erkennung beliebiger PDF-Kästen bei künftigen PDF-Importen. Frühere Markdown-Exporte enthalten noch keine Kastenmarkierungen. Vor dem Versionswechsel eigene Änderungen sichern und bei Bedarf in die neue Quelle übernehmen.

## Beta 8 – Sichtbare Rahmenzustände
- Grafische Rahmenvorschau und direkte Ein/Aus-Schalter für die Auswahl.
- Dunkle Dokumentrahmen und helle gestrichelte Orientierungslinien im Tabelleneditor.
- Gemischte Zustände bei Zellbereichen; gemeinsame Kanten werden auch an Nachbarzellen aktualisiert.
- Chromium-Test: Auswahl, Umschalten, Rahmenvorgaben, Markdown-Speicherung und Druckaufbereitung. Kein vollständiger PDF-Exporttest.



## 0.6.0 Beta 5 – Zeilenumbrüche Geostandards

Getrennte Standards und Klassifikationen innerhalb der Tabellenzellen, Zusammenführung fragmentierter Links und dreier über mehrere Zeilen verteilter Themenbezeichnungen. IDs und individuelle Spaltenbreiten bleiben erhalten.

## 0.6.0 Beta 4 – Spaltenbreiten Geostandards

Originalproportionen für die Standardtabellen (23,88 / 59,20 / 16,92 %) und Klassifikationstabellen (21,86 / 78,14 %), Standardbreite 167,8 mm. Individuelle Tabellenmetadaten haben Vorrang.

## 0.6.0 Beta 3 – Impressum

Originalgetreue Kontaktblöcke mit festen Markdown-Zeilenumbrüchen, fett gesetzten Zwischenüberschriften und eigener Typografie. Rechts- und Kontaktdaten unverändert; Wiki und BKG als explizite Links. Vergleichsbasis synchronisiert.

## 0.6.0 Beta 2 – Literaturverzeichnis

Originaltypografie für Literaturquellen: 11,52 pt, Zeilenhöhe 15,12 pt, 15 mm hängender Einzug, 7,56 pt Absatzabstand, Text #172b4d und Links #007f7f. Stabile IDs bleiben an den Absätzen erhalten. Quelleninhalt und Referenzbasis unverändert. Browser-Druck ohne verlässliche Seitenzahlen; exakte Seitenzahlen über `python generate_pdfs.py --markdown index.md --out pdf`.

## 0.6.0 Beta 1 – Referenz- und Literaturverwaltung (11.12.2026)

- 127 explizite interne Querverweise in der deutschen Ausgangsquelle: 54 Gliederungsverweise, 22 Abbildungs-/Tabellenverweise, 36 Literaturverweise, 14 Geostandardverweise und ein Seitenverweis. 32 Literaturquellen und 47 vorhandene Tabellenzeilen des Geostandardverzeichnisses besitzen stabile IDs. Mehrere Standards in einer Zeile teilen derzeit das Zeilenziel.
- Im Bearbeitungsmodus: **Literaturverwaltung** für neue Quellen, Autor, Datum, vollständige Markdown-Quellenangabe, optional URL, Ausgabe und DOI. Quellen können alphabetisch sortiert, geprüft und gelöscht werden. Beim Löschen bleiben verwaiste Verweise sichtbar. Die ursprüngliche Reihenfolge bleibt bis zum expliziten Sortieren erhalten. Die Angaben sind Bestandteil der führenden `index.md` und werden nicht separat gespeichert.
- **Querverweis einfügen / bearbeiten** bietet Kapitel, Abbildung, Tabelle, Fußnote, Literatur, Geostandard und Seite. Für Geostandards ist eine eigene Kurzbezeichnung möglich. Autor-Jahr-Verweise und Gliederungsnummern werden anhand der Ziel-ID aktualisiert.
- 24 zuvor aufgeteilte URL-Linkgruppen im Literaturverzeichnis wurden zusammengeführt, ihre Zieladressen wurden nicht verändert. Einige eindeutige Worttrennungen und Absatzumbrüche wurden korrigiert. Der initiale Änderungszähler bleibt bei null, da diese Importkorrekturen in der Vergleichsbasis ebenfalls enthalten sind.
- Nicht automatisch zugeordnet: unter anderem „AK Architektur, 2021“ (kein eindeutiger Eintrag) und „EU-Kommission, 2009“ (mehrere mögliche Einträge). Externe Links, historische Angaben und mehrdeutige Standardbezeichnungen werden nicht automatisch umgedeutet. Ein nicht ID-verknüpfter Eintrag ist nicht zwingend unzitiert. Doppelte Autor-Jahr-Kombinationen sind nicht zwingend Dubletten. Weitere Angaben siehe `REFERENZPRUEFUNG.md`.
- Beide deutschen PDFs wurden im zweistufigen Chromium-Build erzeugt (je 86 Seiten, 105 Zielmarken des Inhaltsverzeichnisses und Seitenverweises). Der normale Browser-Druckdialog liefert keine verlässliche endgültige Paginierung an die Anwendung zurück. Die englische/französische Ausgabe und die Audios sind weiterhin nicht vollständig generiert. Keine Veröffentlichung vorgenommen.
- Noch offen: individuelle IDs für sämtliche Einzelstandards in gruppierten Tabellenzeilen, vollständige fachliche Quellenzuordnung, automatische Mehrdeutigkeitsauflösung, separate strukturierte Felder für alle vorhandenen bibliografischen Angaben, automatische Sortierung beim Speichern (derzeit explizit per Schaltfläche), vollständige visuelle Regression aller Seiten und PDF/UA-Nachweis. Vor Versionswechsel eigene Entwürfe exportieren; ältere Markdown-Exporte enthalten noch keine neuen Anker.

**Nicht vollständig generierter Release Candidate.** Das deutsche Originaldokument (83 Seiten), der Markdown-Editor, der Änderungsvergleich, die lokale Kommentierung und der PDF-Export sind aus v0.2 übernommen. EN/FR enthalten weiterhin nur je zwei alte, nicht freigegebene Beispiele. Keine MP3-Dateien vorhanden; Browser-TTS bleibt entfernt. Die Publikationssperre verhindert eine als vollständig ausgegebene Teilfassung.

## Vollständige Generierung

Ein API-Zugang ist notwendig. Keine Schlüssel ins Repository oder in die HTML-Datei schreiben. Der Generator sendet den Dokumenttext an OpenAI; vorher organisatorische Freigabe und Kostenrahmen klären. Die Nutzung der API kann Kosten verursachen.

1. Repository erstellen und dieses Paket entpackt hochladen. Settings → Pages → Source: GitHub Actions.
2. Settings → Secrets and variables → Actions → New repository secret: `OPENAI_API_KEY`.
3. Actions → GDI-DE – vollständige dreisprachige Ausgabe → Run workflow → generate_ai aktivieren. Der Workflow übersetzt alle 83 Abschnitte nach EN und FR, erzeugt 249 KI-MP3s, validiert die Abdeckung und erzeugt vier PDF-Dateien (DE rein, DE Änderungen, EN, FR). Erst dann erfolgt Deployment. Ein normaler Push erzeugt keine kostenpflichtigen KI-Ausgaben; bei veralteten Ergebnissen scheitert der Build, bis der Workflow bewusst gestartet wird.
4. Lokal alternativ Python 3, ffmpeg und Playwright/Chromium installieren; API-Schlüssel sicher als Umgebungsvariable setzen. `python ai_generate.py --pages all --languages de,en,fr --audio`; `python check_release.py --require-complete --probe`; `python build.py --output index.html`; `python generate_pdfs.py --out site`. Für eine selbständige Testdatei `python build.py --standalone --output test.html` (mit sämtlichen Audios sehr groß).

Die Ergebnisse werden seitenweise gespeichert; Hashes berücksichtigen Quelle, Wörterbuch und Modell. Der Cache ist nicht dauerhaft garantiert; vollständigen `generated/`-Ordner separat archivieren. Übersetzungen bleiben bis zur fachlichen Prüfung unverbindlich. Änderungen am Wörterbuch erfordern Neugenerierung. KI-Audio ist als solches in der Oberfläche gekennzeichnet. Die Sprachausgabe läuft über MP3s und nicht über Browser-TTS.

## Einschränkungen

- API-Aufrufe und vollständige Ausgabe konnten ohne API-Schlüssel nicht getestet werden. Die Vollständigkeitsprüfung überprüft technische Abdeckung und MP3-Format, nicht fachliche Qualität oder Vollständigkeit einzelner KI-Übersetzungen.
- Originaldokument pixelgetreu; dynamische Fassungen nur angenähert. Deutsche Abbildungstexte innerhalb von Bildern bleiben unverändert; echte mehrsprachige Grafiken erfordern gesonderte Bearbeitung. Bedienoberfläche überwiegend deutsch.
- PDF/UA, BITV und inhaltliche 1:1-Konvertierung noch nicht nachgewiesen. Die PDF-Ausgabe verwendet Chromium-Tags und Lesezeichen. Übersetzte PDF-Änderungsfassungen sind noch nicht implementiert.
- Einzige führende Quelle `index.md`; 83 Originalseitenmarker bleiben erhalten. Lokale Entwürfe müssen exportiert und via GitHub übernommen werden. Keine direkte GitHub-Schreibanbindung, kein Mehrbenutzerbetrieb.

RC2: getrennte PDF-Sprachauswahl (Deutsch voreingestellt), Änderungs-PDF stets deutsch, KI-Fortschritt im KI-Menü; Titelbild-Alternativtext an Referenz angeglichen.

Dokumentinformationen: erste Tabellenspalte auf 30 % verbreitert (Entwurf, Editor, PDF). Original-PDF unverändert.

RC8: Inline-Änderungen in Review und PDF als Standard; optionale Listenansicht, bestehende Annehmen/Ablehnen-Funktion im aufklappbaren Änderungsprotokoll. Formatierungsänderungen ohne sichtbare Textdifferenz bleiben in der Liste nachvollziehbar.


RC8: Die 16 Beteiligten auf Originalseite 2 stehen jeweils in einer eigenen Zeile innerhalb der Tabellenzelle. Die Referenz wurde identisch formatiert, damit keine redaktionelle Änderung vorgetäuscht wird.

### RC8 – Drucklayout
Die Druckskalierung wurde anhand der Original-PDF-Maße korrigiert (26/20/12 pt Titelseite, 14 pt Kapitel, 11 pt Fließtext und Abkürzungen). Der rote Balken ist randlos. Abkürzungsverzeichnis ohne Linien; Tabellen können über mehrere Seiten laufen. Der Testexport umfasst 90 Seiten, keine pixelidentische Reproduktion. Unter Linux werden bei fehlenden Originalschriftarten Carlito/Caladea als Ersatz verwendet. Für Chrome-Druck: Skalierung 100 %, keine zusätzlichen Browser-Kopf-/Fußzeilen, Hintergrundgrafiken aktivieren. PDF/UA, KI-Inhalte und abschließender Review noch offen.

### RC8
Horizontale Zeilentrenner der Dokumentinformationen in HTML und PDF wiederhergestellt. Beteiligte bleiben in einer Zelle mit einzelnen Zeilen; Abkürzungsverzeichnis bleibt ohne Linien.

### RC8 – Layoutkorrektur
- Wiederkehrende Kopfzeilen als benannte CSS-Druckseiten mit Original-Kapitelbezeichnung, Entwurfskennzeichnung, Logo als Bildinhalt und durchgehender Linie. Die Titelseite bleibt ausgenommen.
- Dokumentinformationen: Spaltenaufteilung 21:79 und Trennlinien je beteiligter Person innerhalb der rechten Spalte. Markdown bleibt unverändert.
- Chromium-Test: kompletter deutscher PDF-Entwurf mit deaktiviertem Hintergrunddruck; Layout/PDF-UA des gesamten Dokuments noch nicht abschließend geprüft.

## 0.4.0 Beta 4 – Struktur-Editor
Im Markdown-Editor Cursor an eine geeignete Blockgrenze (z. B. leere Zeile zwischen Absätzen) setzen. Kapitel, Tabellen und Abbildungen lassen sich über Dialoge einfügen. Die Nummerierung wird dabei aktualisiert; bei manuellen Strukturänderungen die Schaltfläche „Nummerierung aktualisieren“ benutzen. Bilder werden als eingebettete Daten in index.md gespeichert (maximal 2 MB je Bild, lokaler Browserspeicher begrenzt; regelmäßig Markdown exportieren). Die 83 Originalseitenmarker bleiben als interne Abschnitte bestehen, deren Inhalt beliebig erweitert werden kann. Die Druckseitenzahl ist unabhängig davon. Das Inhaltsverzeichnis zeigt weiterhin Originalseitenbezüge, keine neu berechneten PDF-Seiten. Mehrdeutige Altverweise müssen manuell geprüft werden; insbesondere doppelte Tabelle 9 im Original. Tabellen können als Markdown weiterbearbeitet werden; Zusammenführen von Zellen, visuelle Bearbeitung bestehender Tabellen, Fußnotennummerierung und vollständige stabile Querverweise sind noch nicht implementiert. Keine Änderung an der Original-PDF-Datei oder Druck-CSS aus RC8, außer zusätzlichem Dialog-CSS. KI-Ausgaben weiterhin nicht generiert. Beta: vor produktiver Nutzung prüfen.

### Beta 2
Fehler im Kapitel-Dialog behoben: Das schreibgeschützte select.type wird nicht mehr gesetzt. Chromium-Integrationstest: Tabelle einfügen, Unterkapitel 1.1 einfügen, Nummerierung und Druckaufbereitung erfolgreich.

### Beta 3
Gliederungsdialog mit vier nummerierten Ebenen und unnummerierter Zwischenüberschrift, Nummerierungsvorschau, optionalem Inhaltsverzeichniseintrag und Umstufung am Cursor. Originalseitenmarker bleiben erhalten. Kapitelübergreifendes Verschieben und vollständige Querverweisprüfung sind offen.

### Beta 4
Explizite Seitenumbrüche beim Einfügen von Gliederungen; Entwurfsblätter zusätzlich zu den unveränderten Originalseitenmarkern.

### Beta 5
Der Editor öffnet nur die aktive Entwurfsseite. Neue Hauptkapitel mit Seitenumbruch werden separat bearbeitet; die zentrale index.md bleibt erhalten.

### Beta 6
- 13 eingebettete Quadrat-Bullets in semantische Markdown-Listen umgewandelt; verschachtelte Listen und abgetrennte Folgezeilen korrigiert. Normalisierte Referenz-Markdown ebenfalls korrigiert (keine fachliche Änderung am Original-PDF).
- Inhaltsverzeichnis: Fortsetzungsseiten rendern jeden Eintrag separat mit Einzug.
- Eigene lokale Entwürfe bitte vor dem Versionswechsel exportieren; alte Markdown-Exporte enthalten ggf. noch die Importfehler.

### Beta 7
Originalabmessungen und horizontale Position aller 22 Fachabbildungen aus dem Original-PDF (`figure-layout.json`). Breite und Ausrichtung in den Abbildungseigenschaften ändern; individuelle Einstellungen werden im Markdown gespeichert. Die Textbreite begrenzt die maximale Breite auf 170 mm; die Druckhöhe ist auf 239 mm begrenzt, um Überläufe zu vermeiden.

## 0.5.0 Beta 2 – Objekteditor
Abbildungen und Tabellen in der Vorschau des Bearbeitungsmodus anklicken oder die Werkzeugleiste oberhalb benutzen. Breiten lassen sich eingeben oder mit „Größe ziehen“ vorwählen und anschließend bestätigen. Tabellen werden bei Bearbeitung als HTML-Tabellen innerhalb der zentralen Markdown-Quelle gespeichert; Layoutdaten in `title` werden beim Rendern ausgewertet. Vorhandene unveränderte Zellen behalten ihre Inline-Formatierung. Geänderte Zelltexte sind Klartext. Horizontale Zellverbindungen und Auflösen sind verfügbar; Zeilen-/Spaltenänderungen bei verbundenen Zellen erst nach Auflösen. Vertikale Zellverbindungen, vollständige visuelle Änderungsmarkierung von reinen Layoutänderungen, exakte Originalbreiten aller Tabellen und vollständiger Querverweis-/PDF/UA-Test sind noch offen. Originalformatierung bei Tabellen bedeutet Rückkehr zum bisherigen Standardlayout, nicht Vermessung der Original-PDF-Tabelle. Bilder behalten das Seitenverhältnis. Original-PDF und index.md der Auslieferung bleiben unverändert. Vor Versionswechsel eigene Entwürfe exportieren.

### Beta 2 – Spaltengrenzen
Im Bearbeitungsmodus erscheinen oberhalb jeder mehrspaltigen Tabelle Ziehgriffe. Beim Ziehen ändern sich die beiden benachbarten Spalten; die Tabellenbreite bleibt dabei erhalten. Der Eigenschaftendialog übernimmt die vorgeschlagenen relativen Breiten zur Bestätigung. Tastaturbedienung: Griff fokussieren und Enter drücken, anschließend relative Breiten eingeben. Die Werte werden im bestehenden Markdown-Tabellenmetadatenformat gespeichert und beim PDF-Druck angewendet. Getestet: Mausziehen, Bestätigung, Vorschau und Druck-DOM einer vierspaltigen Tabelle. Kein vollständiger PDF-Exporttest.

### 0.5.0 Beta 3 – Fußnoten und Dokumentlayout
- Sieben Originalfußnoten mit stabilen Markdown-IDs, fortlaufender Nummerierung und getrenntem Fußnotenbereich; Tabelle 1 besitzt die vermessenen Originalspaltenproportionen als Standard.
- Fußnoten per Werkzeugleiste oder über den Zelleneditor einfügen, vorhandene Verweise anklicken und bearbeiten oder löschen. Kopf-/Fußzeileneinstellungen mit Vorschau werden als Markdown-Metadaten gespeichert.
- Browser- und vollständiger deutscher PDF-Test: Originalfußnoten auf Seiten 21, 53 und 56. Neue Fußnoten werden dem logischen Entwurfsblatt zugeordnet. Bei überlangen oder automatisch umbrochenen Blättern ist die Zuordnung zur physischen PDF-Seite noch nicht allgemein garantiert. Kapitel-/Dokumentendnoten, Deckblatt-Fußzeilenoption und vollständige Änderungsverfolgung für Layout sind offen.
- Vor dem Versionswechsel eigene Entwürfe exportieren. Alte Markdown-Exporte enthalten ggf. noch unstrukturierte Originalfußnoten. Keine Veröffentlichung auf GitHub.

### 0.5.0 Beta 4 – Importbereinigung
442 Ersetzungen anhand von PDF-Zeilenenden und redaktionellen Korrekturen. Markdown und Vergleichsbasis sind synchronisiert. Siehe IMPORT-KORREKTUREN.md. Eigene Entwürfe vor dem Wechsel exportieren; alte Quellen werden nicht automatisch migriert.

### 0.5.0 Beta 5 – Dynamisches Inhaltsverzeichnis

Das Inhaltsverzeichnis wird aus den aktuellen Überschriften erzeugt (104 im Ausgangsdokument). Die Platzhalter auf Originalseiten 4–6 ersetzen die früheren statischen Listen. In der Buchansicht werden die aktuellen Entwurfsseiten verwendet. Das Original-PDF bleibt unverändert. Die Nummernspalte beträgt 15 mm, die Zeilenhöhe mindestens 19,5 pt und die Schriftgröße 11,04 pt.

Der PDF-Build erzeugt zunächst ein PDF mit internen Sprungzielen, liest deren tatsächliche Seiten mit PyMuPDF und erzeugt das PDF erneut. Der Build prüft, ob alle Ziele aufgelöst wurden und die Seitenzahlen stabil sind. Der native Browser-Druckdialog bietet keinen Zugriff auf die endgültigen Druckseiten; dort bleiben die Seitenzahlen im Inhaltsverzeichnis bewusst offen. Für exakte Zahlen die automatisch generierten GitHub-PDFs verwenden oder den lokalen Markdown-Entwurf exportieren und folgenden Build ausführen:

```sh
python -m pip install playwright pymupdf
python -m playwright install chromium
python generate_pdfs.py --markdown /pfad/zur/index.md --out pdf-export
```

Ohne `--markdown` wird die eingecheckte Quelldatei verwendet. Der Build erzeugt die deutsche Rein- und Änderungsfassung; die Übersetzungen erst bei vollständiger Abdeckung. Lokale Kommentare werden beim reinen Markdown-Export nicht übernommen. Die Browser-Buchansicht behält drei Inhaltsverzeichnisbereiche; bei sehr vielen neuen Überschriften kann der letzte Bereich länger werden, im PDF wird er automatisch umgebrochen. Die PDFs sind getaggt, jedoch nicht PDF/UA-zertifiziert.

Tests: Chromium, jeweils 104/104 Seitenzahlen und PDF-Linkziele in Rein- und Änderungsfassung (86 Seiten); mit zusätzlichem Testabschnitt jeweils 105/105 (87 Seiten). Die Übersetzungen waren nicht vollständig verfügbar und wurden daher nicht als PDF getestet.

## Beta 6
Vertikale Zellverbindungen im Geostandardverzeichnis, Zellrahmen und Bereichsrahmen im Tabelleneditor. Rahmen werden als validierte Zellmetadaten gespeichert.

## Beta 7
Kompaktes Rahmenmenü mit Vorlagen, Zellbereichsauswahl per Umschalt+Klick und optionalen erweiterten Linieneinstellungen. Zellfarbe und Fußnote in der Werkzeugleiste. Bestehende Dokumentquelle unverändert.

## 0.6.0 Beta 9
Kompakter Kopf ohne Untertitel; neutraler lokaler Speicherbutton mit sichtbarer Erfolgsmeldung bzw. Fehlermeldung. Lokale Speicherung bleibt browsergebunden, kein GitHub-Upload.

## 0.6.0 Beta 10
Menüpunkt Vorlesen hinter KI & Wörterbuch verschoben. Keine funktionalen Änderungen.

## 0.6.0 Beta 11 – PDF-Export
- Kürzere Beschreibungen im Menü PDF & Dateien.
- Unveränderter deutscher Entwurf: direkte PDF-Downloads mit geprüften Seitenzahlen (in der Einzel-HTML eingebettet, im ZIP unter `pdf/`).
- Eigene Änderungen: ZIP entpacken und unter Windows `Start-PDF-Export.cmd` starten (Python 3 erforderlich, beim ersten Start Internetzugang für die Installation von Playwright/Chromium). Alternativ `python -m pip install playwright pymupdf`, `python -m playwright install chromium`, `python local_export.py`. Die Anwendung öffnet sich im Browser; PDF-Export erfolgt direkt aus dem Menü. Der Dienst läuft ausschließlich auf 127.0.0.1:8769 und verarbeitet den aktuellen Entwurf lokal. Beenden mit Strg+C. Bestehende Änderungen aus einer zuvor lokal geöffneten HTML-Datei zunächst als Markdown exportieren und in die lokale Anwendung importieren.
- Die rein statische HTML-/GitHub-Pages-Fassung kann geänderte Dokumente ohne lokalen Dienst nur per Browser-Druckdialog mit ausdrücklich als Entwurfsseiten gekennzeichneten Seitenzahlen exportieren; diese sind nicht zwingend die tatsächlichen PDF-Seiten. Der zweistufige Build bleibt für exakte PDF-Seitenzahlen verfügbar.
- Beide deutschen Standard-PDFs neu erzeugt: 84 Seiten, jeweils 105 geprüfte Verweisziele. Lokaler HTTP-Export mit einer zusätzlichen Entwurfsseite geprüft: 85 Seiten und 106 geprüfte Ziele. Der Browser-Aufruf des lokalen Dienstes war in der Testumgebung gesperrt; Windows-Startdatei nicht auf Windows getestet.

## 0.8.0 Beta 2 – Lokal testen (historisch)
Über „Lokal testen“ werden die Editoren ohne GitHub-Anmeldung freigeschaltet. Testdaten werden separat im localStorage gespeichert; ein erneuter Klick lädt den gespeicherten Teststand. „Testmodus beenden“ kehrt zum unveränderten zentralen Stand zurück. Es gibt keine simulierte GitHub-Identität und keine zentrale Schreibaktion. Markdown und ergänzende Sprachdaten können exportiert werden. Die serverseitige Autorisierung bleibt unverändert.
