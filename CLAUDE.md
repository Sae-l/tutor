# tutor – Projektstand

Öffentlicher Lern-Tutor für MINT-Aufgaben im Studium an deutschsprachigen Hochschulen; ADHS-freundlich gestaltet. Eine Skillquelle für Claude und Gemini (`tutor-skill.zip`), daraus erzeugt das ChatGPT-Plugin sowie System-Prompt und Kern für ChatGPT-Projekte und den auslaufenden Gemini-Gem. ChatGPT und Gemini experimentell. Diese Datei beschreibt nur den aktuellen Stand; Geschichte steht in `CHANGELOG.md`, `docs/releases/`, `tests/protokolle/` und Vault-Notiz 19.

## Aufbau
- `tutor/SKILL.md` – Router: Zweck, Ablauf, Befehlstabelle (11 Modi), Lösungsschutz, Haltung. Abschnitte zwischen `<!-- kern -->` und `<!-- /kern -->` bilden `dist/kern.md` (internes Budget 5000 Zeichen).
- `tutor/modes/*.md` – ein Modus pro Datei: erklaer (Voreinstellung), voll, thema, tipp, check, skizze, kurz, mittel, lang, klausur, hilfe.
- `tutor/references/` – sprache, didaktik, antwortvorlage (Abschnitte 0–19, 16 frei), latex-regeln, skizzen-arten (Skizzen außer Freikörperbild).
- `kurse/` – optionale Kurspakete, nicht Teil des Skills.
- `build.py` erzeugt `dist/` (System-Prompt, Kern, je ein Plugin für ChatGPT/Codex und Claude Code, ChatGPT-ZIP) und die Website-Seiten. `packaging/chatgpt-plugin.json` ist die Quelle für Version und Paketangaben.
- `packaging/chatgpt-overrides.json` – Ersetzungen nur für ChatGPT-Plugin, System-Prompt und Kern: kein `\tag`, kein einfaches `$`, Klartext-Fallback, eigener Skizzenweg. `packaging/latex-fliesstext-universal.md` ersetzt den `<!-- fliesstext -->`-Block in allen `dist/`-Ausgaben. Bei Textänderungen an diesen Stellen den Adapter mitprüfen.
- `site/` – Vorlage und Texte der Website (`i18n/<sprache>.json`; de, en, tr, fr, ar, fa); Ausgabe `docs/index.html` und `docs/<sprache>/`, GitHub Pages aus `main`. Regeln in `docs/DESIGN.md`, Prüfskript `site/screenshots.mjs`. README-Animation (deutsch und englisch): `docs/assets/hero/README.md`. `README.en.md` ist die englische Kurzfassung.
- `tests/` – `test_build.py` (Struktur), `eval_verhalten.py` und `eval_skill.py` (Verhalten), `akzeptanz.md` (Release-Gate), `gemini-smoke-tests.md` (GS1…GS5), `protokolle/`.
- `docs/` – `KONZEPT.md`, `CHATGPT.md`, `agents/` (Tracker- und Domain-Doku), `planung/` (datierte Notizen).
- `Obsidian-tutor/` – öffentliche deutsche Wissensbasis mit 20 Notizen und Canvas.

## Arbeitsregeln
- Verhalten nur in `tutor/` ändern, danach `python build.py` und `dist/` mitcommitten. Keine erzeugte Datei von Hand ändern, auch nicht `docs/index.html`.
- Tests: `python -B -m unittest discover -s tests` und `python -B Obsidian-tutor/verify_vault.py`; beide laufen auch in der CI (Linux und Windows).
- Verhalten messen, vorher und nachher: `python tests/eval_verhalten.py` (31 Fälle, ChatGPT-Fassung) und `python tests/eval_skill.py` (geladener Skill für Claude und Gemini mit Werkzeug-Attrappen). Beide über die angemeldete Claude Code CLI; Fälle per ID, Modell per `TUTOR_EVAL_MODEL`, Bewerter per `TUTOR_EVAL_GRADER`. Mehrere volle Läufe können das 5-Stunden-Limit des Abos aufbrauchen. Neuer Fehler: dort einen Fall ergänzen. Kein Ersatz für die native Prüfung.
- Eine Änderung an `tutor/` macht den Hash in `Obsidian-tutor/Quellen.sha256.json` ungültig: betroffene Notizen bewerten, dann Hash erneuern (SHA-256 über UTF-8 mit LF).
- Neuer Modus: Datei in `tutor/modes/` + Zeile in der Befehlstabelle; Anzahl 11 in `build.py` und Tests anpassen. Frontmatter-`description` ohne Doppelpunkt nach Text (bricht YAML). Kein Hochschul- oder Kursbezug im Skill.
- Standardsprache Deutsch; ar/tr/fr/en/fa nur per Signal. Überschriften, Aufgabentext und Klausur-Lösung immer Deutsch.
- Website: Übersetzungen ändern nur Text, nicht HTML, Links oder `{{version}}`; Texte in Attributen und Skripten ohne gerade Anführungszeichen; keine externen Quellen; nichts einbauen, das ohne JavaScript oder bei reduzierter Bewegung verborgen bleibt. Nach dem Merge prüfen, ob CI und „pages build and deployment“ auf `main` grün sind und die Seite die Änderung zeigt.
- Doku im selben PR: `CHANGELOG.md`, hier den Stand, Einzelheiten einmal in der passenden Datei. Keine aktuelle Versionsnummer in Texte schreiben, sondern `releases/latest` verlinken.
- Release: Ablauf in `CONTRIBUTING.md`. Cloud-Sitzungen dürfen keine Releases anlegen (403).

## Stand
- Neuestes Release v0.3.0-rc.9 (`f589ae1`, 2026-12-28, vom Maintainer veröffentlicht). Danach geprüft: Prüfsummen, Inhalt des Skill-ZIP gleich `main`, Downloadlink aller sechs Seiten. Der sechste Anhang ist nur die Notizdatei.
- Danach auf `main`, noch nicht veröffentlicht: siehe `CHANGELOG.md`, Abschnitt „Unveröffentlicht“ (Befunde des Audits vom 2026-12-28).
- Gemini zeichnet technische Skizzen direkt als statisches SVG im Canvas, nie mit dem Bildgenerator (#133, #134). Belegt nur nachgestellt: `tests/protokolle/2026-12-28-gemini-simulation.md`.
- Bekannte Grenze: Haiku hält Vorrang vor Präferenzen und Erklärsprache nicht zuverlässig ein und zeichnet Schaltpläne manchmal falsch.

## Offene Punkte
- Handtest: GS1…GS5 in Gemini; R-LS13…R-LS17, U14…U18 auf claude.ai und ChatGPT. Danach Entscheidung über #44, #95, #107, #110, #111, #113, #133, #134.
- Release-Gate auf Claude ausführen und protokollieren (#32); Bilddateien für G09, G19, G20. Gemeinsames Gate für drei Plattformen (#39) und A/B-Vergleich mit v0.2.1 (#67) sind offen. Stabile Version erst danach.
- Einreichung in den Verzeichnissen von Claude und OpenAI (CONTRIBUTING, „Offizielle Verzeichnisse“).
- Website: nicht geprüft auf echten Geräten, in Safari und Firefox, mit Vorleseprogrammen und durch Muttersprachler (ar, fa). Der Maintainer hat eigene Skizzen erwähnt; sie lagen nicht bei.
- README „So sieht das aus“ zitiert Fall M04-A vom 2026-10-15; ersetzen erst mit einem neuen Protokoll.
