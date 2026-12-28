# tutor – Projektstand

Öffentlicher Lern-Tutor für MINT-Aufgaben im Studium an deutschsprachigen Hochschulen; ADHS-freundlich gestaltet. Gemeinsame Skillquelle für Claude, Gemini-Skill (experimentell, `tutor-skill.zip`) und das erzeugte ChatGPT-Plugin; System-Prompt und Kern für ChatGPT Projekt und den auslaufenden Gemini-Gem. ChatGPT-Wege experimentell, noch nicht auf der Zieloberfläche abgenommen. Planung: Map #9 „Tutor public release v0.2“.

## Aufbau
- `tutor/SKILL.md` – Router: Zweck, Ablauf, Befehlstabelle (11 Modi), Lösungsschutz, Haltung. Abschnitte zwischen `<!-- kern -->` und `<!-- /kern -->` bilden `dist/kern.md`.
- `tutor/modes/*.md` – ein Modus pro Datei: erklaer (Voreinstellung), voll, thema, tipp, check, skizze, kurz, mittel, lang, klausur, hilfe.
- `tutor/references/` – sprache, didaktik (Aufgabentypen, Lehrhaltung, Lernprinzipien, ADHS, Genauigkeit), antwortvorlage (Abschnitte 0–19, 16 frei), latex-regeln, skizzen-arten (Skizzen außer Freikörperbild).
- `kurse/` – optionale Kurspakete (z. B. `mpg1.md`), nicht Teil des Skills.
- `build.py` → `dist/system-prompt.md`, `dist/kern.md` (intern ≤ 4000 Zeichen), `dist/chatgpt/` (lokaler Marketplace, ein Plugin/Skill) und `dist/tutor-chatgpt.zip` (Pluginarchiv). Modi aus der Befehlstabelle; Paketmetadaten in `packaging/chatgpt-plugin.json`, Installation in `docs/CHATGPT.md`.
- `docs/KONZEPT.md` – Hintergrund und Lernprinzipien; `docs/agents/` – Tracker- und Domain-Doku für Agenten; `docs/planung/` – datierte Planungsnotizen und Recherchen. `docs/index.html` – Landingpage, erzeugt von `build.py` aus `site/index.template.html` und `site/i18n/<sprache>.json` (Texte je Seitensprache, Schlüssel `<abschnitt>.<nr>`; Deutsch nach `docs/index.html`, ar/tr/fr/en/fa nach `docs/<sprache>/index.html`; Sprachknopf, RTL und Prüfskript `site/screenshots.mjs` siehe `docs/DESIGN.md`) (GitHub Pages aus `main`, Ordner `/docs`; `.nojekyll` liefert Dateien unverändert aus; Schriften in `docs/fonts/`, keine externen Quellen einbinden).
- `docs/assets/hero/` – Quelle (`hero.html`) und Skript (`render.mjs`) der README-Animation `docs/assets/hero-light.gif`/`hero-dark.gif` und des og:image `hero-light.png`. Regeln, Werkzeuge und Begründung in `docs/assets/hero/README.md`.
- `docs/DESIGN.md` – Gestaltungsregeln für Landingpage und README (Farben, Schriften, Formeln, Bausteine, Bewegung, Texte, Verbote) mit Begründung.
- `tests/` – Strukturtests, `gemini-smoke-tests.md` (GS1…GS5), `akzeptanz.md` (Release-Gate, M01-A…M10-C, G01…G33, ChatGPT H01…H05, R-LS01…R-LS17, U01…U18), `protokolle/`.
- `packaging/latex-fliesstext-universal.md` – Klartextregel für Formelzeichen, die `build.py` in alle `dist/`-Ausgaben statt des `<!-- fliesstext -->`-Blocks aus `latex-regeln.md` einsetzt (einfaches `$` rendert in ChatGPT nicht).
- `Obsidian-tutor/` – öffentliche deutsche Wissensbasis mit 20 Notizen und Canvas. `python -B Obsidian-tutor/verify_vault.py` prüft Navigation, Canvas, Modusabdeckung und normalisierte Quellhashes. Bei Quelländerungen betroffene Artikel bewerten und Hashmanifest bewusst aktualisieren; persönliche `.obsidian/`-Dateien bleiben lokal.

## Arbeitsregeln
- ChatGPT-spezifische Korrekturen nach rc.5 (#95/#107, 2026-10-30) liegen als geprüfte Ersetzungen in `packaging/chatgpt-overrides.json`. `build.py` wendet sie vor der Erzeugung von Plugin, System-Prompt und Kern an; `tutor/` für Claude/Gemini bleibt unverändert. Bei Textänderungen dort den Adapter bewusst prüfen; kein stilles Auslassen. Nachweis und noch offene native Abnahme: `tests/protokolle/2026-10-30-chatgpt-reparatur.md`. Bisheriges Release rc.5 enthält den unveröffentlichten Patch nicht.
- Seit 2026-11-13 steht die Einzelbefehl-Regel (#95) direkt in `tutor/SKILL.md` und gilt für alle Plattformen; `skizze.md` schlägt kein Inline-SVG mehr vor (#110/#111/#113). Im Adapter bleiben nur `\tag`, Klartext-Fallback und PNG-Einbettung. Neuer Schutzfall R-LS15. Nicht nativ geprüft.
- Verhaltens-Eval: `python tests/eval_verhalten.py --cli` (angemeldete Claude Code CLI, kein API-Schlüssel; einzelne Fälle per ID, Modell per `TUTOR_EVAL_MODEL`, fester Bewerter per `TUTOR_EVAL_GRADER`), ohne `--cli` mit `ANTHROPIC_API_KEY`, `--dry-run` nur Liste bzw. GitHub Actions „Verhaltens-Eval“ manuell starten (Repository-Secret `ANTHROPIC_API_KEY`; Kosten mit 31 Fällen nicht neu gemessen; mehrere volle Läufe über die CLI können das 5-Stunden-Limit des Abos aufbrauchen). Fälle stehen in `CASES` im Skript; bei neuem Fehler dort einen Fall ergänzen. Nutzt `dist/system-prompt.md`, nicht den hochgeladenen Skill.
- `skizze` nach Bildschirmfotos vom 13.11.2026 geschärft (ASCII im Codeblock und Kräftegleichgewicht als Lösungsverrat auf Gemini): Protokoll `tests/protokolle/2026-11-13-skizze-gemini-claude.md`, Eval-Fall `R-LS02-Skizze`.
- `skizze` hat seit 2026-11-13 Regeln für Freikörperbilder (ein Körper, alle äußeren Kräfte, Angriffspunkt, Richtungen, Winkel, Koordinatensystem, Rechnen statt Augenmaß) und einen Weg je Plattform (Claude: Visualisierung nur Web/Desktop, sonst PNG aus Code; ChatGPT: PNG aus Python; Gemini: SVG im Canvas mit Vorschau), seit 2026-12-27 in Claude und ChatGPT zuerst das eingebaute Diagramm der Oberfläche, in Gemini seit 2026-12-28 technische Skizzen direkt im Canvas (#133); nie Bildgenerator, auch nicht auf Nachfrage. Belege: `tests/protokolle/2026-11-13-skizze-gemini-claude.md`, Fall R-LS16.
- #44 eingegrenzt (2026-11-13): Mehrere `$$`-Formeln ohne Leerzeile in einem Absatz bleiben in der ChatGPT-Android-App Rohtext; jede Formel als eigener Absatz rendert. Prüfliste in `latex-regeln.md` ergänzt.
- Der Claude-Code-Marketplace nutzt seit diesem Arbeitsstand `dist/claude/plugins/tutor/` mit dem bisherigen Verhalten; nur ChatGPT/Codex nutzt die ChatGPT-Anpassungen. Historische Aussagen zum gemeinsamen Paket weiter unten gelten für frühere Versionen.
- Verhalten nur in `tutor/` ändern, danach `python build.py` ausführen und `dist/` mitcommitten. `dist/` wird vollständig ersetzt. Änderungen in `CHANGELOG.md` eintragen.
- Keine generierte Datei von Hand ändern, auch nicht `docs/index.html`: Texte in `site/i18n/*.json`, Aufbau in `site/index.template.html`, danach `python build.py`. Alle Sprachdateien brauchen dieselben Schlüssel; Texte in Attributen und Skripten ohne gerade Anführungszeichen; eine Übersetzung ändert nur Text, nicht HTML-Tags, Links oder `{{version}}` (sonst bricht der Build ab). Kein Hochschul- oder Kursbezug im Skill (Test prüft das).
- Neuer Modus: Datei in `tutor/modes/` + Zeile in der Befehlstabelle; Anzahl 11 in `build.py` und Tests anpassen.
- Frontmatter-`description` ohne Doppelpunkt nach Text (bricht YAML).
- Standardsprache Deutsch; ar/tr/fr/en/fa nur per Signal. Überschriften, Aufgabentext und Klausur-Lösung immer Deutsch.
- Alles dokumentieren, damit eine neue Sitzung ohne Nachsuchen weiterarbeiten kann: Änderung in `CHANGELOG.md`, neuen Stand hier in `CLAUDE.md`, neue Regeln, Abläufe, Begründungen und benutzte Werkzeuge in der passenden Doku (z. B. `docs/assets/hero/README.md`, Vault-Notiz). Danach Quellhashes erneuern und `verify_vault.py` laufen lassen.
- Neue Version als aktuell: Versionsnummer für die Website nur in `softwareVersion` in `site/index.template.html` ändern (überall sonst steht `{{version}}`), dann `python build.py`; außerdem `packaging/chatgpt-plugin.json` und die Kopfzeile in `tutor/modes/hilfe.md` („Tutor <version>“, der Build prüft die Gleichheit), README, `SECURITY.md`, `CONTRIBUTING.md`, `docs/CHATGPT.md`, Vault-Notizen 00/07/11/13 und hier nachziehen. Die README-Animation enthält absichtlich keine Versionsnummer.
- Website und README nach dem Merge prüfen: CI und „pages build and deployment“ auf `main` grün, `https://sae-l.github.io/tutor/` zeigt die Änderung.

## Stand v0.3.0-rc.9 (2026-12-28, aktuelle Version „Latest“)
- Enthält #131, #132, #135, #136: Website-Überarbeitung, Gemini-Regeln, neue Verständnisfrage. Release-Notizen `docs/releases/v0.3.0-rc.9.md`.
- Vorbereitet auf Auftrag des Maintainers vor den Kurztests GS1…GS5 in Gemini. Das GitHub-Release legt der Maintainer an (Cloud-Sitzungen: 403, siehe CONTRIBUTING, Release Schritt 5); bis dahin liefert der Downloadlink der Website 404.

## Gemini-Regeln (2026-12-28, #133/#134, seit rc.9)
- `SKILL.md`: „Pflicht vor jeder Antwort“ (Moduldatei und Referenzen lesen) und „Vorrang“ vor Nutzerpräferenzen stehen außerhalb des Kerns, weil der Kern mit 3999 von 4000 Zeichen voll ist. `skizze.md` hat einen eigenen Punkt „Sichtbares Bild in Gemini“; der ChatGPT-Adapter ersetzt ihn zusammen mit dem Claude-Weg, deshalb steht er nicht in `dist/system-prompt.md`.
- Geprüft nur nachgestellt mit Claude-Modellen und Werkzeug-Attrappen: `tests/protokolle/2026-12-28-gemini-simulation.md`, dort auch die Abweichungen vom Vorschlag in #134. Offen: GS1…GS5 in Gemini, danach Entscheidung über #110, #111, #133, #134.
- U13 behoben (2026-12-28, seit rc.9): Die 🧩 Verständnisfrage ändert eine Bedingung, statt nach dem in der Idee schon erklärten Grund zu fragen; Regel nur in `didaktik.md`, Messung in `tests/protokolle/2026-12-28-verstaendnisfrage.md`.
- Bekannt: Haiku hält Vorrang und Erklärsprache nicht zuverlässig ein.

## Website: Bewegung und Haptik (2026-12-28, Tutor-Verhalten unverändert)
- Auftrag des Maintainers: Bewegung erklärt Physik, immer nur eine Sache bewegt sich. Regeln, Dauern, Haptik und acht Schriftgrößen in `docs/DESIGN.md`; Herkunft der beiden Skizzen in `tests/protokolle/2026-12-28-skizze-website.md`. Schlüssel `skizze.01…20`, `hero.25`, `forschung.47`.
- HTML enthält immer den fertigen Zustand; `.script`/`.js` setzt eine Zeile im `<head>`. Nichts Neues einbauen, das ohne JavaScript oder bei reduzierter Bewegung verborgen bleibt (`site/screenshots.mjs` prüft das).
- Die vom Maintainer erwähnten eigenen Skizzen lagen der Sitzung nicht bei; bei Bedarf Geometrie austauschen. Nicht geprüft: Haptik auf einem Gerät, Safari, Firefox, Vorleseprogramme, Muttersprachprüfung.

## Website-Überarbeitung (2026-12-28, Tutor-Verhalten unverändert)
- Mit Design Director und `impeccable` geprüft und im Rahmen von `docs/DESIGN.md` verbessert: arabische/persische Seite (Bidi, gespiegeltes Flowchart, echter Fettschnitt), reduzierte Bewegung und Drucken, Vergleich am Handy, Einrichtungslink im Titel, STIX Two Math. Regeln und Schriftbefehle in `docs/DESIGN.md`, Prüfstand in Vault-Notiz 11.
- FAQ „Was ist neu“ (`fragen.13`) nennt nur noch die aktuelle Version; beim Release ersetzen, nicht ergänzen.
- Nicht geprüft: echte Geräte, Safari, Firefox, Muttersprachprüfung ar/fa.

## Mehrsprachige Landingpage (2026-10-30, Map #96, PR 2)
- Seiten in de, en, tr, fr, ar, fa; ar und fa gespiegelt. Sprachknopf (Variante C aus #98) öffnet einen Dialog; `hreflang` je Seite. Übersetzt und geprüft von Claude (Saeed hat die Prüfung in #101 übergeben, keine Muttersprachprüfung); live seit 2026-10-30 (#105, 1c8ee93), alle sechs URLs geprüft. Map #96 geschlossen. Beispielüberschriften, Aufgabentext und Klausur-Lösung bleiben deutsch wie im Produkt. Tests: Struktur und Zahlen je Sprache gegen Deutsch. Belegbilder mit `node site/screenshots.mjs`. README-Verweis auf die Sprachseiten und `sitemap.xml` bewusst nicht gemacht (Out of scope in #96).

## Stand v0.3.0-rc.8 (2026-12-28)
- Enthält #126, #127, #128: `check` mit Diagnosefrage und Transferaufgabe, `skizze` mit eingebautem Diagramm zuerst und ohne Kräftegleichgewicht in Worten, Zählpfeile in `erklär`, „Freischnitt:“ in `kurz`, persische Auslöser, bloße Sprachcodes, Eval über die CLI. Release-Notizen `docs/releases/v0.3.0-rc.8.md`.
- Geprüft: Eval mit Opus 5.6 31/31; geladener Skill aus dem ZIP in der CLI mit Zeichenwerkzeug (`tests/protokolle/2026-12-28-skill-cli.md`). Nicht geprüft: claude.ai, ChatGPT, Gemini (R-LS13…R-LS17, U15…U18). Der Maintainer kann den Handtest derzeit nicht ausführen; Issues #44, #95, #107, #110, #111, #113 bleiben deshalb offen und tragen Prüflisten als Kommentar. #112 ist beantwortet und geschlossen.
- GitHub-Release am 2026-12-28 vom Maintainer veröffentlicht: Tag `v0.3.0-rc.8` auf `bdce2c8` (main nach #129, CI grün), „Latest“, fünf Anhänge. Nach dem Herunterladen geprüft: `sha256sum -c` OK, Inhalt des Skill-ZIP gleich `main`, Downloadlink aller sechs Sprachseiten liefert 200. Claude-Code-Cloud-Sitzungen dürfen keine Releases anlegen (403); Ablauf dafür in CONTRIBUTING, Release Schritt 5.

## Stand v0.3.0-rc.7 (2026-11-14)
- `skizze` aus #120: Freikörperbild ergänzt (Lagerzahlen in der Ebene, Gelenk, Pendelstab, „Nichts doppelt“, Streckenlast, d'Alembert nur nach Lehrveranstaltung) und neue Referenz `tutor/references/skizzen-arten.md` (Graph, Schaltplan, Zeigerdiagramm, Strahlengang, Feldlinien, Bewegungsskizze, Energieniveauschema; in `REFS` von `build.py`, System-Prompt etwa 60 KB). Dazu französische Satzzeichen der Landingpage (#121). Akzeptanzfälle R-LS16 (erweitert) und R-LS17 nicht nativ geprüft. Release-Notizen `docs/releases/v0.3.0-rc.7.md`.
- GitHub-Release am 2026-11-14 veröffentlicht: Tag `v0.3.0-rc.7` auf `b6a60cc` (main nach #122 und dem reinen Testcommit #123, CI grün), „Latest“, fünf Anhänge nach CONTRIBUTING aus sauberem Checkout gebaut (`dist/` unverändert, 31 Tests, Vaultprüfung PASS, `sha256sum -c` vor und nach dem Herunterladen OK). Beide ZIPs geprüft: `SKILL.md`, 11 Modi, 5 Referenzen inkl. `skizzen-arten.md`, `hilfe` mit „Tutor 0.3.0-rc.7“. Downloadlink auf allen sechs Sprachseiten liefert 200. Native Prüfung (G08, R-LS16, R-LS17) und Verhaltens-Eval stehen weiter aus.

## Stand v0.3.0-rc.6 (2026-11-14)
- Korrekturen aus der Issue-Triage vom 13.11.2026: Einzelbefehl gilt nur für seine Nachricht (#95), `skizze` nur mit echten Bildern und Freikörperbild-Regeln (#110/#111/#113), `$$`-Formeln als eigene Absätze und Gleichungsnummern ohne `\tag` für ChatGPT Android (#44/#107), Version in `hilfe`. Website (Download, FAQ „Was ist neu“ in sechs Sprachen), README, `SECURITY.md`, `CONTRIBUTING.md`, `docs/CHATGPT.md`, Pluginmanifeste, `hilfe.md` und Vault-Notizen 00/07/11/13/19 nennen rc.6. Release-Notizen `docs/releases/v0.3.0-rc.6.md`. Native Prüfung R-LS13, R-LS15, R-LS16, G08 vor „Latest“ durch den Maintainer.
- Französische Satzzeichen (94 Stellen `\u0001` seit #105) nach rc.6 in `site/i18n/fr.json` wiederhergestellt; veröffentlicht in rc.7.

## Stand v0.3.0-rc.5 (2026-10-28)
- Korrekturen aus dem Protokoll G29/D3 (#93): Markdown-Tabelle in „Gegeben / Gesucht“, lateinische Ziffern auch auf Arabisch/Persisch, in `erklär` 🔒 nach ➡️. Website, README, `SECURITY.md`, `CONTRIBUTING.md`, `docs/CHATGPT.md` und Vault-Notizen 00/07/11/13/19 nennen rc.5. Ohne bestandenes Gate, wie rc.3 und rc.4 als „Latest“. Nicht nativ geprüft; offen: blanke Sprachcodes (`fa`, `ar`).

## Stand v0.3.0-rc.4 (2026-10-28)
- Persisch statt Urdu (#90); sonst Lehrverhalten wie rc.3. Website, README, `SECURITY.md`, `CONTRIBUTING.md`, `docs/CHATGPT.md` und Vault-Notizen 00/07/11/13 nennen rc.4. Release ohne bestandenes Gate, wie rc.3 als „Latest“ markiert. G29 und D3 am 2026-10-28 auf claude.ai bestanden mit Anmerkungen (`tests/protokolle/2026-10-28-claude-ai-g29-d3-persisch.md`); Vorschläge 1–3 danach umgesetzt (Markdown-Tabelle, lateinische Ziffern, 🔒 nach ➡️ in `erklaer.md`), nicht nativ geprüft, veröffentlicht in rc.5; offen bleibt die Entscheidung zu blanken Sprachcodes (`fa`, `ar`).

## Persisch statt Urdu (2026-10-28)
- Sechste Erklärsprache ist Persisch (`[fa]`) statt Urdu (`[ur]`): Skill, `dist/`, Website (Noto Naskh Arabic, Nastaliq-Schrift entfernt), Doku, Tests und Vault. Datierte Planungsnotizen, Protokolle und alte CHANGELOG-Einträge nennen weiterhin Urdu, weil sie frühere Stände beschreiben. G29 und D3 auf Persisch nicht nativ geprüft.

## Website und README (2026-10-28, #81…#89, Tutor-Verhalten unverändert)
- Landingpage neu gegliedert (Ablauf mit Beispiel, Forschung, Vergleich, FAQ), Beispiel mit MathML, Handy- und Tabletansicht repariert, Schriften Source Serif 4 und Atkinson Hyperlegible Next statt Geist. Seitentitel und og:title nennen MINT.
- README-Kopfbild ist eine 12-Sekunden-Animation (erklär → tipp → check, Lösung gesperrt) statt eines veralteten Screenshots; erzeugt mit `node docs/assets/hero/render.mjs` (globales `playwright-core`, installiertes Chrome, `ffmpeg` aus winget `Gyan.FFmpeg`).
- README-Abschnitt „So sieht das aus“ zitiert weiterhin wörtlich Fall M04-A vom 2026-10-15 (Formelzeichen dort noch im alten Klartext). Ersetzen erst, wenn ein neues Protokoll mit rc.3 vorliegt.
- Entscheidungen mit Begründung: Vault-Notiz 19 („Entscheidungen vom 28.10.2026“); Werkzeuge: Vault-Notiz 05; Gestaltungsregeln: `docs/DESIGN.md`.

## Stand v0.3.0-rc.3 (2026-10-27, seit 2026-10-28 aktuelle Version „Latest“)
- Formelzeichen im Fließtext je Plattform (#77): Skill-ZIP (Claude, Gemini) setzt einzelne Formelzeichen als `$…$`, `dist/` (ChatGPT-Plugin, System-Prompt) kursiv mit Unicode-Index über `packaging/latex-fliesstext-universal.md`. Befunde aus U07…U13 umgesetzt (keine Optionsbuchstaben in 🎓 Achtung, kein doppelter Kernsatz in `voll`). U07…U13 mit rc.2 auf claude.ai protokolliert, U14 und die Schärfungen von U08/U12 **nicht nativ geprüft**. Seit 2026-10-28 auf GitHub als „Latest“ veröffentlicht; Website (Download, strukturierte Daten), README, `docs/CHATGPT.md` und Vault-Notizen 00/07/11/13 nennen rc.3 als aktuelle Version. Offene Abnahmen (U01…U06, U14, A/B-Vergleich #67) bleiben bestehen.

## Stand v0.3.0-rc.2 (2026-10-27, Vorabversion)
- Umsetzungsplan `docs/planung/2026-10-27-umsetzungsplan-lernprinzipien.md` implementiert: Erklärbogen (Einstieg, ein Bild, Grenze, Kernsatz, Brückensatz) in `erklär`, `voll`, `thema`; `tipp` mit „weiß nicht“-Behandlung und Warum-Leitfrage; Wiederholungskarte zweistufig; zu breite Wirksamkeitsaussagen korrigiert. Kern unverändert. `mittel`/`lang` behalten eine kurze Idee ohne Erklärbogen. Akzeptanzfälle U07…U13 **nicht nativ geprüft**.

## Ebenfalls in v0.3.0-rc.2 (2026-10-26, #71)
- Folgebefehl gilt der Originalaufgabe, keine dekorativen Bilder, Hilfekarte grenzt `voll` ab (#67); Niveauregel ohne Vorabfrage (#64, empfohlene Variante); Fachkonventionen E-Technik, Technische Mechanik, Mathematik. U01…U06 nicht nativ geprüft; Stabiles Release erst nach A/B-Vergleich durch den Lernenden (#67); die Vorabversion dient diesem Vergleich. Website und README beschreiben weiterhin die stabile v0.2.1.

## Stand v0.2.1 (2026-10-20)
- Pluginpaket für die offiziellen Verzeichnisse von Claude und ChatGPT/Codex (Manifest, README, Logo); Verhalten wie v0.2.0. Einreichung in den Verzeichnissen steht aus.

## Stand v0.2.0 (2026-10-20)
- Erste stabile Version (kein Pre-Release), Verhalten wie rc.4. Native Abnahme weiterhin offen. Nur noch Branch `main`; Recherche-Branches in `docs/planung/` übernommen.

## Stand v0.2.0-rc.4 (2026-10-20)
- Ein Pluginpaket `dist/chatgpt/plugins/tutor/` für Claude Code (`.claude-plugin/marketplace.json`) und Codex/ChatGPT (`.agents/plugins/marketplace.json`). Seit 2026-10-20 erzeugt `build.py` daraus zusätzlich `.claude-plugin/plugin.json`, `README.md` und `assets/logo.svg` für die offiziellen Verzeichnisse; das OpenAI-ZIP enthält das Claude-Manifest nicht. Einreichung in CONTRIBUTING.

## Stand v0.2.0-rc.3 (2026-10-17)
- Beschlossene Schutzregeln aus #34 implementiert: alle Medien, enger Check, Graph-Ausnahme, eindeutiger Abruf und Regelhierarchie. Kurz/Hilfe, Mittel/Lang und nächste Befehle präzisiert. Native Abnahme weiterhin offen.

## Vorheriger Stand v0.2 (2026-10-15)
- Umgebaut nach den Entscheidungen in Map #9: Befehlssatz, Sprachen, Router, Kern, Kurspaket, `!issue`. Akzeptanzfälle angepasst, **auf der Zieloberfläche nicht ausgeführt**.
- Release-Gate: Claude Skill besteht alle Fälle; ChatGPT Plugin/Projekt und Gemini bleiben bis zur jeweiligen Plattformabnahme „experimentell“. Begrenzter CLI-Ersatzlauf vorhanden, kein Gate.

## Verlauf v0.1
- Fertig: 10 Modi, Ein-Wort-Befehle, Dauermodus `!an`/`!aus` mit Statuszeile, Eskalation erklär → tipp → ausführlich → lösung, 5 Sprachen, Universal-Prompt.
- Überarbeitet nach erstem Test („Tutor Test“, Claude-Chat): Erklär ohne Beispiel und ohne Lösung, nur Thema + deutsche Gleichungen; Detail = anschaulich + mathematisch + vorgerechnetes Beispiel einer ähnlichen Aufgabe (löst die Originalaufgabe nicht mehr); Kurz = kurze Erklärung + vereinfachte Lösung (ohne zweite Klausur-Lösung); Tipp = nur Leitfragen statt Hinweisleiter; Hilfe als eigener Modus mit Erklärung je Befehl; Antwort auf Deutsch auch bei arabisch geschriebener Nachricht.
- Zweite Runde nach Auswertung des geteilten Testchats (Zahlen alle richtig, Fehler nur im Verhalten): P1 harter Lösungsschutz + „Schutzprüfung vor dem Senden“ (im Test standen Lösungen sichtbar unter 🔒); P2 Mustersätze in der Erklärsprache; P3 Kurz überspringt keine Umformung; P4 wiederholtes „tipp“ gibt engere Fragen statt Meta-Antwort; P5 nichts über den Stoff hinaus; P6 „🧩 Verständnisfrage“ in Erklär, Detail, Standard, Kurz; P7 Rundungsregel und Eskalation erklär → tipp → ausführlich → lösung. Begründung: Bastani et al. (PNAS 2025, freier KI-Zugriff senkt Prüfungsleistung), Kestin et al. (Sci. Rep. 2025), Dunlosky et al. (2013).
- Geprüft: Skill-Validierung, Konsistenz Befehle ↔ Moduldateien ↔ Abschnittsnummern.
- Überarbeitet: Moduspriorität, Sprachpersistenz, deutsche Aufgabenübersetzung, Lösungsschutz auf Abruf, Mehrfachaufgaben ohne Lösungsverrat, Check ohne erfundene Fehler.
- Kurzfassung `dist/system-prompt-kurz.md` (handgeschrieben, ≤ 8000 Zeichen); in v0.2 durch den erzeugten Kern `dist/kern.md` ersetzt und entfernt.
- Build-Regressionstests: `python -B -m unittest discover -s tests -v` (auch CI auf Linux/Windows). Build-Prüfungen sind explizite Fehler statt `assert`, damit `python -O` sie nicht abschaltet.
- Manuelle Abnahme: `tests/akzeptanz.md` mit Release-Gate nach #3/#4, IDs M01-A…M09-C, G01…G27, K01…K06, D1…D4; vorbereitet, nicht ausgeführt.
- Repo-Audit vom 2026-10-14 umgesetzt, soweit im Repo möglich (README-Status, `.gitignore`, CI, SECURITY, CONTRIBUTING, CHANGELOG, Vorlagen). GitHub-Einstellungen inzwischen erledigt (Branchschutz mit CI-Pflicht, Beschreibung, Themen, Secret Scanning mit Push-Schutz, private Schwachstellenmeldung); Vorab-Release v0.1.0-rc.1 erschienen.
- **Nicht geprüft:** echte Aufgaben in den einzelnen Modi; Formeldarstellung in Gemini und Copilot.

## Offene Punkte
- Stand 2026-12-27 (veröffentlicht in rc.8): `skizze` mit eingebautem Diagramm zuerst, `check` mit Diagnosefrage und Transferaufgabe, persische Auslöser; Eval über die CLI 9/12 → 13/13, Protokoll `tests/protokolle/2026-12-27-eval-cli.md`. Danach 18 Fälle ergänzt und Zählpfeile (`erklär`), Freischnitt (`kurz`) und Diagnosefrage korrigiert: Opus und Sonnet 31/31, Haiku mit bekannten Grenzen, Protokoll `tests/protokolle/2026-12-27-eval-cli-erweitert.md`. Offene Issues tragen `ready-for-human` (nativer Test).
- Offen: Handtest auf claude.ai, ChatGPT und Gemini (R-LS13, R-LS16, R-LS17, U15…U18, in Gemini GS1…GS5), danach Entscheidung über die Issues #44, #95, #107, #110, #111, #113, #133, #134.
0. Stand 2026-11-13 abends: #114–#117 gemergt (Einzelbefehl #95, `skizze` mit Freikörperbild-Regeln und Plattformwegen, #44-Prüfliste, Version in `hilfe`, Verhaltens-Eval). Übergabe, Belege und nächste Schritte in `docs/planung/2026-11-13-issue-triage.md`; Bildschirmfotos zu #110/#111/#113 und Gemini-Canvas-Nachtest ausgewertet in `tests/protokolle/2026-11-13-skizze-gemini-claude.md`. Offen: günstigerer Skizzenweg (Einfüge-Seite oder SVG-Vorlagen), Secret `ANTHROPIC_API_KEY` für den Eval, native Prüfung R-LS13/R-LS15/R-LS16/G08 für rc.6 (Release-PR `release/v0.3.0-rc.6`, Notizen `docs/releases/v0.3.0-rc.6.md`).
1. Akzeptanzfälle auf Claude ausführen und in `tests/protokolle/` protokollieren (Release-Gate); Bilddateien für G09, G19, G20.
2. Alte Skill-Installationen (`tutor` v0.1, `physik-mathe-tutor`) beim Nutzer entfernen und das neue ZIP hochladen. Stand 2026-10-28: Die lokal installierte Skill ist älter als rc.3 (`erklaer.md`, `voll.md`, `latex-regeln.md` weichen ab); `tutor-skill.zip` von rc.9 hochladen.
3. v0.3.0-rc.9 ist die aktuelle Version („Latest“, vorher v0.3.0-rc.8); neue Schutzregressionen noch nicht nativ abgenommen. #32 bleibt offen, gemeinsame Drei-Plattform-Gates in #39 sind noch zu entscheiden.
