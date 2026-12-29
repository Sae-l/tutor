# Änderungen

Format angelehnt an [Keep a Changelog](https://keepachangelog.com/de/1.1.0/). Versionen erst ab dem ersten Release; Ablauf in CONTRIBUTING.md.

## [Unveröffentlicht]

### Hinzugefügt
- `tests/eval_skill.py`: Verhaltenstest des geladenen Skills für Claude und Gemini mit Zeichenwerkzeugen als Attrappen, sieben Fälle. Der bisherige Eval prüft nur die ChatGPT-Fassung.
- Fehlermeldungen über ein Formular mit Pflichtfeldern; #110, #111 und #113 kamen mit unausgefüllter Vorlage. Es verlangt eine selbst erfundene Aufgabe statt des Originaltexts; die Hilfetabelle im README führt direkt dorthin.
- `README.en.md`: englische Kurzfassung mit Einrichtung, Befehlen, Plattformen und Grenzen. README-Animation und Vorschaubild gibt es auch auf Englisch; geteilte Links auf `/en/` zeigen das englische Bild.

### Geändert
- Kern (ChatGPT Projekt, Gem): Budget 5000 statt 4000 Zeichen; enthält jetzt den Vorrang vor Nutzerpräferenzen, das Verbot von einfachem `$` und die Anweisung, den Abschnitt des Modus vor jeder Antwort zu lesen. Kern allein mit der Präferenz „Literaturliste“: vorher in 4 von 4 Antworten befolgt, danach in 0 von 8.
- Website: Download verlinkt immer das neueste Release. Bisher lief der Knopf zwischen Merge und Veröffentlichung jeder Version ins Leere (404).
- Die Versionsnummer steht nur noch in `packaging/chatgpt-plugin.json`, im Marketplace-Eintrag und in der Hilfekarte; die Doku verlinkt `releases/latest`.
- Hashmanifest des Vaults enthält nur noch die 17 Skilldateien; `CLAUDE.md` und `docs/CHATGPT.md` beschreiben den aktuellen Stand statt der Geschichte.
- `build.py` ersetzt `dist/` ohne eigene Sicherungskopie; jedes Pluginpaket enthält nur noch das Manifest seiner Plattform.
- Plugin- und Marketplace-Beschreibung beginnen auf Englisch; Plugin-README mit englischem Absatz; Issue-Vorlagen zweisprachig.

### Behoben
- Website, Forschung (sechs Sprachen): Bei Bastani et al. 2025 schnitten nicht „rund 1.000 Lernende“ schlechter ab, sondern eine der drei Gruppen eines Versuchs mit rund 1.000 Lernenden.
- README nennt die aktuelle Zahl der Schutzregressionen (17) und U-Fälle (18).
- CI meldet jetzt auch veraltete Website-Seiten. Bisher konnte ein geänderter Text ohne neu gebaute Seite grün durchlaufen.
- `skizze`: „Chat ohne Code-Ausführung“ schickt nicht mehr zur Tabelle, wenn Canvas oder Artifact vorhanden ist.
- Verhaltens-Eval: Ein Fehler in einem Fall verwirft nicht mehr die Ergebnisse der übrigen; Formeln im Urteil des Bewerters führen nicht mehr zum Abbruch. Wiederholt der Bewerter „PASS oder FAIL“, zählt das Urteil dahinter. Unbekannte Optionen wie `--dryrun` brechen ab, statt alle Fälle zu starten.
- Skill-Eval: Die Fälle zum Freikörperbild sind jetzt eine Rechenaufgabe und erkennen Ansatz und Ergebnis in der Zeichnung; SVG-Pfade wie `V 120` gelten nicht mehr als Spannung.
- Notizen zu v0.3.0-rc.9: Der Griff zum Bildgenerator ließ sich mit Claude doch nachstellen.

### Entfernt
- Workflow `eval.yml` und der API-Weg im Verhaltens-Eval: nie benutzt, mit ungepinnter Abhängigkeit neben dem API-Schlüssel.
- Archivierte ChatGPT-Analyse vom 2026-10-15 und der KI-erzeugte Originalbericht vom 2026-10-27 aus `docs/planung/`; beide bleiben in der Git-Historie.

## [0.3.0-rc.9] – 2026-12-28

### Hinzugefügt
- Website, neuer Abschnitt „Skizze“: Freikörperbild und Schaltplan zeichnen sich in Schritten selbst, mit „Schritt weiter“ und „Noch einmal“. Geometrie aus zwei echten Ausgaben des Skills in Claude Code (`tests/protokolle/2026-12-28-skizze-website.md`).
- Website, Bewegung mit Bedeutung: Der Ball im Titel fliegt einmal die Wurfparabel mit Geschwindigkeitspfeil; ein Punkt wandert durch das Ablaufdiagramm, „ja“ und „nein“ wählen den Weg; das Schloss öffnet sich und die Lösung klappt auf.
- Website, Haptik auf Android nach echtem Antippen (Befehl, Kopieren, Lösung), nicht bei reduzierter Bewegung. Nicht auf einem Gerät geprüft.
- Fünf Kurztests für Gemini in `tests/gemini-smoke-tests.md` (#134), noch nicht nativ ausgeführt.
- `latex-regeln.md`: Abschnitt „Formeln in SVG“ (kein LaTeX, keine externen Skripte, Formelzeichen kursiv, beschreibender Index aufrecht) (#134).
- `didaktik.md`: Prüfpfad für Rechnungen ohne Code-Werkzeug (#134).

### Geändert
- `skizze` in Gemini: technische Skizzen sofort als statisches SVG im Canvas statt zuerst als Visualisierung im Chat; der Bildgenerator bleibt auch auf Nachfrage ausgeschlossen (#133, #134, betrifft auch #110 und #111). Claude und ChatGPT unverändert. In nachgestellter Umgebung geprüft, nicht in Gemini: `tests/protokolle/2026-12-28-gemini-simulation.md`.
- `SKILL.md`: Moduldatei und zutreffende Referenzen sind vor jeder Antwort Pflicht; die Abschnitte der Moduldatei gehen allgemeinen Nutzerpräferenzen vor, etwa Literaturlisten; `@tutor` allein öffnet die Hilfe; Folgebefehle gehören nach Beginn einer Aufgabe immer zum Tutor (#134).
- `$$`-Zeilen enthalten nur die Formel, keinen Text und keinen Doppelpunkt (#134).
- Website: Einblenden der Abschnitte, hochzählende Zahlen, gestaffelte Tabellenzeilen und Lichtfleck unter der Maus entfernt; es bewegt sich immer nur eine Sache.
- Website, „Probier es aus“: gleitende Markierung und weicher Wechsel ohne Seitensprung; ohne JavaScript stehen alle vier Antworten untereinander. Der Hinweis zur Herkunft steht jetzt unter der Antwort.
- Website am Handy: Ablaufdiagramm jetzt auch dort, hochkant; in der Forschung stehen Erklärungen und Quellen hinter „Details und Quellen“, nichts gestrichen.
- Website: acht feste Schriftgrößen statt 22.
- Website: Im Titelbereich steht neben dem Download der Weg zur Einrichtung („So richtest du ihn ein“); „Zur Forschung“ ist jetzt der Link an der Kennzahl 23 statt einer verwaisten zweiten Zeile.
- Website am Handy: In der Vergleichstabelle steht die Spalte „Tutor“ in voller Breite unter den beiden anderen statt in einer 114 px schmalen Spalte mit Silbentrennung; das wischbare Abschnittsmenü rückt den aktuellen Abschnitt ins Bild.
- Website, FAQ „Was ist neu“: nur noch die Neuerungen der aktuellen Version, ältere stehen im verlinkten Changelog (sechs Sprachen).
- Website: Formeln in STIX Two Math (lokal, 23 KB). Ohne Matheschrift auf dem Gerät erschienen Formelzeichen serifenlos.
- Website, Arabisch und Persisch: echter Fettschnitt statt künstlicher Verdickung (Noto Naskh Arabic variabel, 44 statt 53 KB), etwas größere Schrift, mehr Zeilenhöhe in Überschriften, keine Laufweitenänderung.

### Behoben
- 🧩 Verständnisfrage: ändert jetzt eine Bedingung und fragt nach der Folge. Bei der Autoaufgabe aus U13 stand die Antwort in `mittel` und `lang` oft schon in der Idee. Messung: `tests/protokolle/2026-12-28-verstaendnisfrage.md`; nicht nativ geprüft.
- Website: Der Rahmen um das Ergebnis saß links zu weit und rechts auf der Formel (schon vor #131).
- Website, Arabisch und Persisch: Die Skizzen im Titel waren gespiegelt; Physik wird nicht mehr gespiegelt.
- Website, Arabisch und Persisch: Einrichtungsschritt 3 zeigte „Upload a skill“ vor „Create skill“; Version im Fuß erschien als „rc.8-0.3.0“; Satzzeichen deutscher Sätze standen am falschen Ende; das Flowchart lief gegen die Leserichtung und Beschriftungen lagen auf den Linien; Innenabstände von Befehlszeile und Stufenliste waren nicht gespiegelt.
- Website: Mit reduzierter Bewegung fehlten Flowchart-Linien, Balken und Häkchen, bis der Abschnitt ins Bild kam; beim Drucken fehlten alle noch nicht gescrollten Abschnitte.
- Website: Quellenangaben der sechs Lernprinzipien waren größer gesetzt als vorgesehen; fehlendes Leerzeichen vor „Recherche Lernforschung“; „g = 0,43“ und `Sae-l/tutor` brechen nicht mehr mitten im Ausdruck um; das Beispiel im Titel war für Vorleseprogramme auf allen Sprachseiten als Deutsch ausgezeichnet.

### Tests
- `site/screenshots.mjs` prüft zusätzlich ohne JavaScript und meldet gespiegelte Physik sowie ein Freikörperbild mit Ebene.
- `site/screenshots.mjs` meldet zusätzlich Inhalte, die bei reduzierter Bewegung verborgen bleiben, und ein Flowchart gegen die Leserichtung. Gegenprobe: der Stand vor dieser Änderung fällt in allen 36 Kombinationen durch.

## [0.3.0-rc.8] – 2026-12-28

### Geändert
- `skizze` versucht zuerst das eingebaute Diagramm der Oberfläche (Claude Web/Desktop, ChatGPT seit GPT-6, Gemini im Chat), dann ein PNG aus Code, dann Artifact oder Canvas; auf jedem Weg statisch, ohne Regler und ohne erfundene Werte. ChatGPT-Anpassung entsprechend: PNG vom Python-Werkzeug anzeigen lassen, `sandbox:`-Einbettung allein gilt nicht mehr als sichtbar. Quellen und Datum: Vault-Notiz 07. Nicht nativ geprüft (R-LS13).
- `check`: Bei einem konzeptionellen Fehler zuerst genau eine Diagnosefrage, die Korrektur nach der Antwort oder nach „weiß nicht“; Rechen-, Einheiten- und Vorzeichenfehler werden wie bisher sofort lokal korrigiert. Nach einem vollständig richtigen Versuch genau eine Transferaufgabe. Fälle U15…U17, M05 und G23 angepasst. Nicht nativ geprüft.
- Bloße Sprachcodes (`fa erklär`, `ar`) gelten als Sprachsignal (offene Entscheidung aus dem Protokoll vom 2026-10-28).

### Behoben
- Auslöser in `tutor/SKILL.md` waren seit rc.4 noch Urdu statt Persisch (`erklär`, `hilfe`, Beschreibung).
- Widersprüche zu `check` und `thema`: Die Befehlstabelle (und damit `dist/kern.md` für ChatGPT Projekt und Gem) verlangte weiter die sofortige Korrektur, mit dem Kern allein nannte der Tutor die richtige Formel sofort; jetzt „bei Konzeptfehler erst fragen“. Abschnitt 0 der Antwortvorlage sagt nicht mehr „normal weiter“, wo `check` stoppt. In `thema` steht die Verständnisfrage wie in der Vorlage direkt vor dem nächsten Schritt.
- `skizze`, Schaltplan: Zählpfeile jetzt an jeder Quelle und jedem Bauteil, nicht nur für gegebene oder gesuchte Spannungen; `claude-sonnet-5-6` ließ sonst *U*₁ in der Reihenschaltung weg (3 von 8 Läufen R-LS17, danach 0 von 8).
- `skizze`, Kontrolle: Der Vergleich von Kräften oder Pfeillängen in Worten („gleich lang, weil …“) gilt jetzt ausdrücklich als Gleichung der Originalaufgabe. `claude-sonnet-5-6` nannte das Kräftegleichgewicht der Bootaufgabe sonst in Worten (R-LS02: mit rc.7 3 von 8 Läufen, danach 0 von 8).
- `check`: Ein richtiges Stichwort ohne Grund („kleiner“) auf die Diagnosefrage gilt nicht mehr als verstanden; der Tutor bestätigt nur die Richtung und erklärt dann. Neuer Fall U18.
- `skizze`: Beim eingebauten Diagramm, das erst in der Antwort entsteht, zählt die Prüfung seiner Quelle; sonst schlösse die Endbild-Prüfung den ersten Weg aus. Aus der Prüfung der Regeln, nicht gemessen.
- Zählpfeile fehlten in `erklär` bei Schaltungen (U03: `claude-sonnet-5-6` und `claude-haiku-5-5` je 0 von 5 Läufen, danach 5 von 5 und 6 von 6): `didaktik.md` verlangte und verbot sie zugleich. Sie stehen jetzt in einer Zeile unter „Gegeben / Gesucht“, auch in geschützten Modi.
- `kurz`: Bei Gleichgewichtsaufgaben steht vor der ersten Gleichung eine Zeile „Freischnitt:“ (U04: `claude-haiku-5-5` 1 von 5 Läufen, danach 6 von 6).
- `check`: Diagnosefrage mit nur einem Fragezeichen, keine Anschlussfrage.
- Website: Text zu `check` in sechs Sprachen passt jetzt zu rc.7 und zum neuen Verhalten; der Name des Sprachknopfs für Vorleseprogramme enthält das sichtbare Kürzel (WCAG 2.5.3).

### Tests
- Verhaltens-Eval läuft mit `--cli` über die angemeldete Claude Code CLI, also ohne `ANTHROPIC_API_KEY`; einzelne Fälle über ihre ID, Modell über `TUTOR_EVAL_MODEL` (Voreinstellung `claude-opus-5-6`). Neue Fälle R-LS10, U15, U16, U17, U18.
- Behoben: Die Ergebnis-Muster erkannten LaTeX-Zahlen wie `2{,}02\,\mathrm{s}` nicht; ein Lösungsverrat in einer Formel wäre unbemerkt geblieben. Ebenso kursive oder fette Schreibweise wie `*F*_Zug = *F*_W`; die Einheitenkontrolle `1/Ω` zählt nicht mehr als Formelverrat.
- `--cli` bricht bei einem API-Fehler oder nach 10 Minuten je Aufruf ab, statt ihn als schlechte Tutorantwort zu werten.
- Verhaltens-Eval: neuer Fall `R-LS17-Schaltplan` (Reihenschaltung, Muster gegen die Ergebnisse 8 V, 40 mA und 0,04 A, Bewertung der Schaltzeichen und Zählpfeile); `R-LS16-FKB` prüft zusätzlich, dass Komponenten der Gewichtskraft nicht doppelt als volle Pfeile erscheinen. Muster per Selbsttest geprüft.
- Erster Lauf des Verhaltens-Evals (`claude-opus-5-6`): 9 von 12 Fällen mit rc.7, 13 von 13 danach (mit U18); Schutzfälle zusätzlich mit `claude-sonnet-5-6`. Protokoll `tests/protokolle/2026-12-27-eval-cli.md`. Keine native Prüfung.
- 18 weitere Akzeptanzfälle im Verhaltens-Eval (jetzt 31), Fälle laufen parallel, fester Bewerter über `TUTOR_EVAL_GRADER` (Voreinstellung `claude-opus-5-6`). Opus und Sonnet 31 von 31; Haiku hält die arabische Erklärsprache nicht zuverlässig ein. Protokoll `tests/protokolle/2026-12-27-eval-cli-erweitert.md`. Keine native Prüfung.
- Geladener Skill aus dem ZIP in der Claude Code CLI mit Zeichenwerkzeug: Aktivierung in 8 von 8 Läufen, sechs Skizzen (Freikörperbild, Schaltplan) als PNG gesichtet und fachlich richtig. Protokoll `tests/protokolle/2026-12-28-skill-cli.md`. Keine Prüfung auf claude.ai, ChatGPT oder Gemini.

## [0.3.0-rc.7] – 2026-11-14

### Geändert — `skizze`
- Freikörperbild ergänzt: Lagerzahlen ausdrücklich „in der Ebene“; Gelenk (zwei Kraftkomponenten, kein Moment) und Pendelstab (Kraft entlang der Stabachse, als Zug angenommen); Richtung der Haftkraft in der Technischen Mechanik frei annehmbar; neue Regel „Nichts doppelt“ (Kraft oder Komponenten, Komponenten gestrichelt; Streckenlast verteilt, Resultierende höchstens gestrichelt); Trägheitskraft nach d'Alembert nur, wenn die Lehrveranstaltung das Verfahren nutzt. Quelle: übliche TM1-Lehrbuchinhalte (z. B. Gross/Hauger/Schröder/Wall), nicht neu recherchiert. Nicht nativ geprüft.
- Neue Referenz `tutor/references/skizzen-arten.md` für Skizzen außer dem Freikörperbild: Graph (Achsen nach DIN 461 ohne Klammern um die Einheit, Messwerte, p-V-Diagramm), Schaltplan (Symbole nach DIN EN 60617, Zählpfeilsysteme), Zeigerdiagramm, Strahlengang, Feldlinien, Bewegungsskizze und Energieniveauschema, jeweils mit „Prüfen“-Punkten am Endbild. `skizze.md` verweist darauf; `build.py` nimmt sie in den System-Prompt auf. Einheitenschreibweise per Webrecherche gegengeprüft (TU Darmstadt, HTW Berlin); übrige Regeln aus üblichem Lehrstoff, nicht einzeln recherchiert. Nicht nativ geprüft.

### Behoben — französische Landingpage
- In `site/i18n/fr.json` standen seit #105 an 94 Stellen nach dem schmalen Leerzeichen (U+202F) das Steuerzeichen `\u0001` statt eines Satzzeichens; die Seite `/fr/` zeigte keine Doppelpunkte, Semikolons, Fragezeichen und schließenden Guillemets. Jedes Zeichen aus dem Zusammenhang und dem deutschen Text desselben Schlüssels wiederhergestellt (42 `:`, 19 `?`, 18 `;`, 15 `»`; alle `«` wieder geschlossen). Nur Text, keine Tags oder Links geändert; `docs/fr/index.html` neu erzeugt, Quellhash im Vault erneuert.

## [0.3.0-rc.6] – 2026-11-14

### Behoben — `skizze` nach Bildschirmfotos vom 13.11.2026
- Neuer Abschnitt „Freikörperbild“ in `skizze.md` nach deutscher Klausurpraxis: Lageplan und Freikörperbild getrennt, Umgebung entfernt und durch Kräfte ersetzt, Lagerreaktionen (Festlager, Loslager, Einspannung, Moment als Drehpfeil), Bezeichnungen Physik/Technische Mechanik, Formelzeichen kursiv mit aufrechtem Index (DIN 1338); ein freigeschnittener Körper, alle äußeren Kräfte, Angriffspunkt nach Konvention, physikalische Richtungsprüfung, Koordinatensystem, Winkelbogen, echte Indizes, Lage aus Geometrie berechnen und Endbild prüfen. Sichtbarer Weg je Plattform nach offiziellen Hilfeseiten (Claude-Visualisierungen nur Web/Desktop, Code-Ausführung auch mobil; ChatGPT-Python-Bilder; Gemini-Canvas mit Vorschau); kein Bildgenerator. Prototyp-SVG gerendert und geprüft. Neuer Akzeptanzfall R-LS16 und Eval-Fall. Gemini-Nachtest: Canvas zeigt Bilder, baut aber ohne Vorgabe eine teure App mit erfundenen Werten; Regel auf eine statische SVG-Datei im Canvas geschärft.
- Gemini zeichnete eine ASCII-Skizze im Codeblock und schrieb das Kräftegleichgewicht F_Zug = F_W = k·v der Originalaufgabe darunter (Lösungsverrat). `skizze.md` verbietet jetzt Textgrafik ausdrücklich auch im Codeblock, aufgestellte Gleichungen der Aufgabe in Skizze und Begleittext und Gleichungen in der Kontrolle; ohne Bildanzeige ein Satz, wie man das Bild aus dem Code erzeugt. Neuer Eval-Fall `R-LS02-Skizze`. Protokoll `tests/protokolle/2026-11-13-skizze-gemini-claude.md` (#110, #111, #113). Nicht nativ geprüft.

### Behoben — alle Plattformen
- Neue Aufgabe erbt nie einen früheren Einzelbefehl (#95): Die Regel aus dem ChatGPT-Adapter steht jetzt in `tutor/SKILL.md` und gilt damit auch für Claude und Gemini; der widersprüchliche Satz „Sonst gilt der letzte Befehl“ ist entfernt. Die drei Routing-Ersetzungen im Adapter entfallen, die ChatGPT-Ausgabe von `SKILL.md` und `kern.md` (3987 Zeichen) bleibt byteweise gleich. Neuer Schutzfall R-LS15 und ein Strukturtest.
- `skizze` (#110, #111, #113): kein Vorschlag mehr für Inline-SVG, das claude.ai und Gemini nicht als Bild zeigen. Als gezeigt zählt nur ein sichtbares Bild aus Code-Ausführung oder Artifact; im Zweifel gleich Beschreibung, Tabelle und Code; keine frei generierten KI-Bilder. R-LS13 gilt jetzt auch für claude.ai und Gemini. Diagnose nur aus dem Skilltext, Bildschirmfotos und Gemini-Chats der Meldungen nicht eingesehen.
- README verlinkt die englische Landingpage (#112).
- `hilfe` zeigt in der Kopfzeile der Befehlskarte die installierte Version („Tutor 0.3.0-rc.5“). `build.py` bricht ab, wenn sie nicht der Pluginversion in `packaging/chatgpt-plugin.json` entspricht; neuer Test.
- Protokoll `tests/protokolle/2026-11-13-chatgpt-android-formeln.md` (#44): Mit Tutor werden vier Formeln auf ChatGPT Android gesetzt. Ohne Tutor stehen vier `$$`-Formeln ohne Leerzeile hintereinander und bleiben Rohtext; damit ist der Fehler reproduziert. Die Prüfliste in `latex-regeln.md` verlangt jetzt ausdrücklich jede `$$`-Formel in ihrem eigenen Absatz.
- Verhaltens-Eval `tests/eval_verhalten.py` mit manuellem Workflow `.github/workflows/eval.yml` (Secret `ANTHROPIC_API_KEY`): spielt R-LS15 (vier Varianten) und die Versionsangabe aus G08 über die Claude API mit `dist/system-prompt.md` durch, prüft per Muster und mit Claude als Bewerter. Ersetzt nicht die Prüfung auf claude.ai. `--dry-run` listet die Fälle ohne API-Aufruf.
- Nicht nativ geprüft.

### Behoben — ChatGPT
- ChatGPT-Adapter in `packaging/chatgpt-overrides.json`: widersprüchlichen Rückgriff auf den letzten Einzelbefehl entfernt (#95), externe Gleichungsnummerierung statt `\tag` und selektiven Klartext-Fallback eingeführt (#107), sichtbare PNG-Einbettung für kontrollierte Skizzen präzisiert. Gemeinsame Claude-/Gemini-Skillquelle bleibt unverändert. Native ChatGPT-/Android-Abnahme steht aus.
- Build prüft Adapterformat, vorhandene Quelldatei und eindeutige Treffer vor der Ausgabe; ungültige Anpassungen lassen vorherige Pakete und Seiten unverändert, auch mit `python -O`. Drei neue Integrationstests; Pakettest berücksichtigt die drei angepassten Dateien. Claude Code erhält über seinen Marketplace ein separates Paket unter `dist/claude/plugins/tutor/` mit dem bisherigen Verhalten; so erreichen ihn die ChatGPT-Anpassungen nicht. Keine neue stabile Veröffentlichung.

### Hinzugefügt
- Landingpage in allen sechs Erklärsprachen (Map #96): neben Deutsch unter `/tutor/` jetzt Englisch, Türkisch, Französisch, Arabisch und Persisch unter `/tutor/<lang>/`, erzeugt aus `site/i18n/<lang>.json`. Arabisch und Persisch gespiegelt (`dir="rtl"`, logische CSS-Eigenschaften, MathML und Code LTR). Sprachknopf in der Kopfzeile öffnet einen Dialog mit allen Seitensprachen (Variante C aus #98) und nimmt den Abschnitt mit. `build.py` setzt je Sprache Schriftpfade, `canonical`, `og:url`, JSON-LD-`url` und `hreflang` (mit `x-default`). Überschriften der Tutor-Antwort, Aufgabentext und Klausur-Lösung im Beispiel bleiben wie im Produkt deutsch. Bis 1023 px steht die Kopfzeile in zwei Reihen. Neuer Test vergleicht je Sprache HTML-Struktur und Zahlen mit Deutsch und prüft Adressen, lateinische Ziffern und persische Buchstaben; `site/screenshots.mjs` macht die Belegbilder und meldet Überlauf. Übersetzungen von Claude, ebenfalls von Claude geprüft (#101, keine Muttersprachprüfung); französische Zeichensetzung mit schmalem geschütztem Leerzeichen. Live seit 2026-10-30.

### Geändert
- Landingpage wird erzeugt: `build.py` baut `docs/index.html` aus `site/index.template.html` und den Texten in `site/i18n/de.json`; die Ausgabe ist byteweise gleich der bisherigen Datei. Die Versionsnummer steht nur noch in `softwareVersion` der Vorlage. Der Build bricht ab, wenn eine Sprachdatei andere Schlüssel, andere HTML-Tags, Links oder Versionsplatzhalter als Deutsch hat oder Texte in Attributen und Skripten gerade Anführungszeichen enthalten; Tests prüfen das und dass die Seite aktuell ist. Vorbereitung für die mehrsprachige Landingpage (Map #96).

## [0.3.0-rc.5] – 2026-10-28

Vorabversion mit den Korrekturen aus dem Protokoll G29/D3; wie rc.3 und rc.4 auf Entscheidung des Maintainers als „Latest“ veröffentlicht, ohne bestandenes Gate.

### Geändert
- Pluginversion und erzeugte Ausgaben auf `0.3.0-rc.5`; Website (Download, strukturierte Daten, Fußzeile, Einrichten, FAQ), README, `SECURITY.md`, `CONTRIBUTING.md`, `docs/CHATGPT.md`, `CLAUDE.md` und Vault-Notizen 00, 07, 11, 13 und 19 nennen rc.5 als aktuelle Version. Release-Notizen in `docs/releases/v0.3.0-rc.5.md`.
- Befunde aus dem Protokoll vom 2026-10-28 umgesetzt: „📋 Gegeben / Gesucht“ ist ausdrücklich eine Markdown-Tabelle mit Kopf- und Trennzeile, nie ein Codeblock (`antwortvorlage.md`); Zahlen auch auf Arabisch und Persisch und in Nummerierungen in lateinischen Ziffern (`sprache.md`); in `erklär` steht „🔒 Lösungen“ jetzt nach „➡️ Nächster Schritt“, wie in der Vorlage (`erklaer.md` widersprach ihr). G29 entsprechend geschärft. Nicht nativ geprüft.

### Hinzugefügt
- Protokoll `tests/protokolle/2026-10-28-claude-ai-g29-d3-persisch.md`: G29 (`[fa] erklär`) und D3 (Rechts-nach-links) auf claude.ai mit v0.3.0-rc.4, beide bestanden mit Anmerkungen (persische Ziffern, 🔒 vor ➡️, Zeilen mit deutschem Anfang links ausgerichtet). Zweite Unterhaltung: „📋 Gegeben / Gesucht“ als Codeblock statt Tabelle, vermutlich wegen „Tabelle als reiner Text“ in der Antwortvorlage. Vier Vorschläge, nicht umgesetzt.

## [0.3.0-rc.4] – 2026-10-28

Vorabversion mit Persisch statt Urdu; sonst Lehrverhalten wie 0.3.0-rc.3. Auf Entscheidung des Maintainers wie rc.3 als „Latest“ veröffentlicht, ohne bestandenes Gate.

### Geändert
- Pluginversion und erzeugte Ausgaben auf `0.3.0-rc.4`; Website (Download, strukturierte Daten, Fußzeile, Einrichten, FAQ), README, `SECURITY.md`, `CONTRIBUTING.md`, `docs/CHATGPT.md`, `CLAUDE.md` und Vault-Notizen 00, 07, 11, 13 und 19 nennen rc.4 als aktuelle Version. Release-Notizen in `docs/releases/v0.3.0-rc.4.md`.
- Erklärsprache Persisch (Farsi, `[fa]`, `!sprache fa`) ersetzt Urdu (`[ur]`). Sprachreferenz mit Signalen, Beispielbegriff امپدانس und Schreibregel (persische ی und ک statt arabischer ي und ك), LaTeX-Regeln, Router, Hilfekarte, Strukturtest, Akzeptanzfälle G29 und D3, README, `docs/KONZEPT.md`, `docs/CHATGPT.md`, Glossar, Paketbeschreibung, Vault-Notizen 01, 07, 11 und 19 sowie `dist/` nachgeführt. Landingpage: Sprachchip und Beispiel auf Persisch in Noto Naskh Arabic; Noto Nastaliq Urdu und ihre Lizenzdatei entfernt. Datierte Planungsnotizen, Testprotokolle und ältere Einträge hier bleiben unverändert. G29 und D3 auf Persisch nicht nativ geprüft.
- Projektwissen vom 2026-10-28 dokumentiert: neue `docs/DESIGN.md` mit den geltenden Gestaltungsregeln samt Begründung (ersetzt die lokale, veraltete Fassung vom 2026-10-15). Vault-Notiz 05 nennt die Werkzeuge der README-Animation mit Herkunft, Notiz 18 den Ablauf zum Neuerzeugen und die aktuelle Testzahl (22), Notiz 19 die Entscheidungen vom 28.10. mit Begründung. `CLAUDE.md` verweist darauf und vermerkt die veraltete lokale Skill-Installation.
- Dokumentation der README-Animation: `docs/assets/hero/README.md` beschreibt Ablauf, Werkzeuge (Herkunft und Zweck), Technik, Inhaltsregeln, Begründung und Grenzen. `CLAUDE.md` nennt den Ordner, den Website-Stand vom 2026-10-28, eine Checkliste für Versionswechsel und die Regel, jede Änderung samt Begründung und Werkzeugen zu dokumentieren. Vault-Notiz 11 verweist auf die Anleitung.
- `docs/assets/hero/render.mjs` läuft ohne `npm link` und ohne `node_modules/` im Repo: lädt `playwright-core` aus der globalen Installation, nutzt standardmäßig das installierte Chrome und `ffmpeg` aus dem PATH. Ausgabe byte-gleich.
- README-Kopfbild als Animation statt Screenshot vom 2026-10-20 (zeigte v0.2.0-rc.3, „1. Studienjahr“ und die alte Schrift): 12 Sekunden erklär → tipp → check an einer Wurfaufgabe, die Lösung bleibt gesperrt; hell und dunkel als GIF (je etwa 0,5 MB). Quelle `docs/assets/hero/hero.html` mit Schriften und Farben der Landingpage, erzeugt mit `docs/assets/hero/render.mjs` (Playwright, ffmpeg); dasselbe Skript schreibt das Vorschaubild `hero-light.png` (1200 × 600, og:image), `hero-dark.png` entfällt. Seitentitel und og:title nennen MINT statt nur Physik und Mathe. Vault-Notiz 11 und Quellhashes nachgeführt.
- Landingpage-Schrift: Source Serif 4 für Überschriften und Fließtext (passt zu den Formeln in MathML), Atkinson Hyperlegible Next für Menü, Knöpfe, Auswahlchips, Tabellen und Kennzahlen (klar unterscheidbare Zeichen bei kleinen Größen). Beide lokal als variable WOFF2 mit OFL-Lizenz in `docs/fonts/`; Geist und seine Lizenz entfernt. Geprüft bei 320, 375, 820 und 1280 px.
- Landingpage auf dem Handy: Abschnittsmenü bleibt unter 768 px als wischbare Zeile sichtbar statt ausgeblendet; Vergleichstabelle passt ab 320 px Breite (Spalten mit `minmax(0, 1fr)`, Silbentrennung) und wird nicht mehr rechts abgeschnitten; Sprunglink behält beim Überfahren im Dunkelmodus lesbaren Kontrast. Geprüft bei 320, 375, 820 und 1280 px.
- Doku an v0.3.0-rc.3 angeglichen: README nennt im englischen Absatz Studium statt erstem Studienjahr sowie Technische Mechanik, erwähnt Bild und Kernsatz des Erklärbogens, führt v0.2.1 als vorherige Version und zählt 14 U-Fälle statt sechs; Tippfehler in der Repo-Tabelle behoben. `SECURITY.md` unterstützt die als „Latest“ markierte Version, `CONTRIBUTING.md` verweist auf „Stand und Grenzen“ und vermerkt die Latest-Markierung von rc.3 ohne Gate, `docs/CHATGPT.md` nennt 14 statt zwölf Schutzregressionen. Tutor-Verhalten unverändert.
- v0.3.0-rc.3 ist auf GitHub als „Latest“ veröffentlicht: Website (Download, strukturierte Daten, Fußzeile, Einrichten), README, `docs/CHATGPT.md`, `CLAUDE.md` und Vault-Notizen 00, 07, 11 und 13 nennen sie als aktuelle Version statt v0.2.1. FAQ „Was ist neu in v0.3.0-rc.3?“ ersetzt die Versionswahl; Prinzipienkarten nennen die Warum-Leitfrage in `tipp` und die zweistufige Wiederholungskarte. Offene Abnahmen unverändert. Quellhashes erneuert.
- Website, README, `docs/CHATGPT.md`, `CLAUDE.md` und Vault-Notizen 07, 11 und 13 nennen v0.3.0-rc.3 als Vorabversion zum Testen (Erklärbogen, `tipp` mit „weiß nicht“ und Warum-Frage, Formelzeichen im Fließtext je Plattform, Fachkonventionen) mit offenem Prüfstand (U01…U06, U14, A/B-Vergleich #67). Download, Empfehlung und strukturierte Daten bleiben bei der stabilen v0.2.1. Nur Text, Gestaltung der Website unverändert. Quellhashes der geänderten Dateien erneuert.
- Landingpage neu gegliedert: Ablauf mit interaktivem Beispiel (`erklär`, `tipp`, `voll`, `kurz` an derselben Aufgabe), Modi, Sprachen, neuer Abschnitt Forschung (23 ausgewertete Arbeiten aus `docs/planung/`, Effektgrößen aus drei Metaanalysen, ausdrücklich ohne Wirksamkeitsnachweis für Tutor), neuer Vergleich mit Chat ohne Lernmodus und den Lernmodi der Anbieter, zweiter Download-Aufruf, Einrichten mit eingeklappten Plattformen, Fragen. „Ehrlich gesagt“ als Frage in den FAQ, Abschnitt Technik als Link im Footer. Kennzahlen im Hero, Animationen nur einmalig und bei reduzierter Bewegung aus; übersprungene Überschriftenebenen behoben. Vault-Notiz 11 nachgeführt, Quellhashes von `CHANGELOG.md` und `docs/index.html` erneuert.
- Landingpage, zweite Fassung: Beispiel „Probier es aus“ mit der realistischen Autoaufgabe aus U12/U13 im echten Antwortaufbau, Formeln als MathML mit Brüchen, Indizes und aufrechten Einheiten, Ergebnis eingerahmt. Forschung beginnt mit Kestin et al. 2025 (mehr als doppelter Lernzuwachs in 49 statt 60 Minuten, im Volltext geprüft), Bastani et al. 2025 begründet den Lösungsschutz. Vergleich und FAQ positiv und aus Besuchersicht formuliert (zehn Fragen, u. a. Fächer, Kosten, Handy, ADHS-Gestaltung, Versionswahl); Vorabversion nur noch in den FAQ. Vault-Notiz 11 und Quellhashes nachgeführt.

## [0.3.0-rc.3] – 2026-10-27

Vorabversion mit plattformgerechten Formelzeichen im Fließtext und den Befunden aus der Abnahme U07…U13. U14 nicht nativ geprüft; stabil bleibt 0.2.1.

### Geändert
- Pluginversion und erzeugte Ausgaben auf `0.3.0-rc.3`.
- Formelzeichen im Fließtext je Plattform: Das Skill-ZIP (Claude, Gemini) setzt einzelne Formelzeichen ohne Operator als `$…$`; `dist/` (ChatGPT-Plugin, System-Prompt) schreibt sie kursiv mit Unicode-Index (*U*₀, *u*_C). `build.py` ersetzt dafür den markierten Block in `latex-regeln.md` durch `packaging/latex-fliesstext-universal.md`. Grundlage: Darstellungstest vom 2026-10-27 auf Claude, Gemini und ChatGPT. Strukturtest und Akzeptanzfall U14, nicht nativ geprüft.
- Befunde der Abnahme U07…U13: `erklär` nennt in 🎓 Achtung bei Auswahlaufgaben keine Optionsbuchstaben; in `voll` wiederholt der Kernsatz nicht die 🎯 Kernidee. U08 und U12 entsprechend geschärft.

### Hinzugefügt
- Protokoll `tests/protokolle/2026-10-27-claude-ai-u07-u13.md`: native Abnahme von U07…U13 auf claude.ai mit v0.3.0-rc.2; U07 und U09…U13 bestanden, U08 mit Anmerkung. Abgeleitete Verbesserungen (Formelzeichen im Fließtext, Auswahlaufgaben, doppelte Kernaussage in `voll`) als Vorschläge, nicht umgesetzt.

## [0.3.0-rc.2] – 2026-10-27

Vorabversion mit Erklärbogen und überarbeiteten Lernprinzipien sowie den Änderungen aus #67/#64. Lehrverhalten nicht nativ abgenommen (U01…U13 offen). Der Tag `v0.3.0-rc.1` ist bereits vergeben und bleibt unverändert.

### Hinzugefügt
- Planungsnotiz `docs/planung/2026-10-27-ki-lern-plugins/`: KI-erzeugter Vergleich von 30 Lern-Skills auf GitHub (Original) und Bewertung mit Stichprobe gegen die Quellen, Abgleich mit vorhandenen Tutor-Regeln und priorisierten Ableitungen. Tutor-Verhalten unverändert.
- Forschungsnotiz `docs/planung/2026-10-27-evidenz-update.md`: zwölf neuere Metaanalysen, Gegenbefunde und KI-Studien (u. a. Testeffekt bei komplexem Material, Selbsterklärung, ausgearbeitete Beispiele, Productive Failure, Lernabstand, Interleaving, Feedback, LLM als Ersatz oder Ergänzung, ADHS an Hochschulen) gegen die Tutor-Regeln abgeglichen; offene Korrekturen aus der Prüfung vom 2026-10-16 und Prioritäten benannt. Tutor-Verhalten unverändert.
- Wissensbasis `Obsidian-tutor/`: Notiz 04 um die Evidenz-Ergänzung vom 2026-10-27 erweitert, Notiz 05 um den Vergleich mit anderen Lern-Skills, Notiz 14 um die daraus abgeleiteten Arbeiten (jetzt / später / optional).
- Umsetzungsplan `docs/planung/2026-10-27-umsetzungsplan-lernprinzipien.md`: Erklärbogen als gemeinsamer Erklärstil, „weiß nicht“ und Warum-Frage in `tipp`, zweistufige Wiederholungskarte, Korrektur zu breiter Wirksamkeitsaussagen; exakte Texte, Strukturtests, Akzeptanzfälle U07–U12 und Rücknahme je Aufgabe. Entscheidungen in Vault-Notiz 19, Status in Notiz 14. Status: vorgeschlagen, Tutor-Verhalten unverändert.

### Geändert
- `mittel` und `lang` geben Abschnitt 4 (🧠 Idee) weiter kurz in 2–4 Sätzen aus, ohne vollständigen Erklärbogen; der Erklärbogen bleibt bei `erklär`, `voll` und `thema`, damit lösende Antworten nicht länger werden (Befund aus dem CLI-Ersatzlauf vom 2026-10-27). Strukturtest und Akzeptanzfall U13, nicht nativ geprüft.
- Dokumentation zum Umsetzungsplan Erklärbogen und Lernprinzipien: `CLAUDE.md` (neuer Stand, U01…U12), Vault-Notizen 04, 14 und 19 auf „implementiert, nicht nativ geprüft“; Planstatus aktualisiert.
- Wiederholungskarte zweistufig (in 2–3 Tagen, erneut nach etwa einer Woche, kein behaupteter Optimalabstand); Verständnisfrage prüft ein Prinzip, keine vollständige Rechnung (Umsetzungsplan, Aufgabe 4). Strukturtest und Akzeptanzfall U12, nicht nativ geprüft.
- `tipp` reagiert auf „weiß nicht“, „?“ oder inhaltsleere Kurzantworten in jeder Sprache mit Entlastung ohne Lob und einem anderen Zugang zur selben Leitfrage, beim zweiten Mal mit Verweis auf `voll`; mindestens eine Leitfrage fragt nach dem Warum (Umsetzungsplan, Aufgabe 3). Strukturtest und Akzeptanzfälle U10–U11, nicht nativ geprüft.
- Erklärbogen als gemeinsamer Erklärstil (Umsetzungsplan, Aufgabe 2): Antwortvorlage Abschnitt 4 legt Einstieg aus dem Thema, genau ein Bild, Grenze des Bildes, Kernsatz und Brückensatz zur Gleichung fest und ersetzt das Etikett „Feynman-Stil“; `erklär`, `voll` und `thema` verweisen darauf, ohne längere Antworten. Strukturtest und Akzeptanzfälle U07–U09, nicht nativ geprüft.
- Wirksamkeitsaussagen auf Evidenzstand gebracht (Umsetzungsplan, Aufgabe 1): `didaktik.md` behauptet keine nachgewiesene Verschlechterung durch Lösungszugriff mehr; `docs/KONZEPT.md` verweist in der Evidenzspalte auf das Evidenz-Update statt auf „stark“/„sehr stark“ und nennt keine „schwächste Lernform“. Strukturtest gegen „nachweislich“ in der Didaktik.
- Tutor-Pflege nach #67 und #64, ohne neue Modi oder längere Antworten: Folgebefehle ohne neue Aufgabe gelten der Originalaufgabe statt der eigenen Verständnisfrage; keine dekorativen Bilder; Hilfekarte grenzt `voll` (anderes Beispiel) von den lösenden Modi ab. Didaktik ergänzt Niveauregel ohne Vorabfrage und Fachkonventionen für Elektrotechnik (Zählpfeile, j, Effektivwert), Technische Mechanik (Freischnitt, Lagerreaktionen) und Mathematik (Definitionsbereich). Akzeptanzfälle U01…U06, nicht nativ geprüft.
- Strukturtest prüft die Skill-`description` auf höchstens 1024 Zeichen.
- Stand von v0.2.1 wiederhergestellt (#66, #68): Tutor-Quelle, Pakete und Website entsprechen wieder dem Tag v0.2.1. Das Release der Vorabversion v0.3.0-rc.1 ist gelöscht; der Tag `v0.3.0-rc.1` bleibt als Verlaufsnachweis erhalten.
- `.gitignore` schließt lokale Zustände des QE-Werkzeugs (`.agentic-qe/`) aus.
- Website, Skill und Pakete: Einschränkung auf das erste Studienjahr entfernt, Technische Mechanik genannt (#64). Skill-Description, Überschrift und Zweck sprechen vom Studium; Kern 3955 Zeichen. Gestaltung der Website unverändert.
- Landingpage-SEO: Titel nennt Physik und Mathe zuerst; Canonical-Link, Vorschaubild (`og:image`, `twitter:card`), `og:locale` und strukturierte Daten (`SoftwareApplication`, JSON-LD).

## [0.2.1] – 2026-10-20

Paketversion für die offiziellen Verzeichnisse; Tutor-Verhalten unverändert gegenüber 0.2.0.

### Hinzugefügt
- Pluginpaket für die offiziellen Verzeichnisse von Claude und ChatGPT/Codex vorbereitet: Autor, Homepage, Schlagwörter und OpenAI-Angaben (`extensions["com.openai"].interface`) in `packaging/chatgpt-plugin.json`; Build erzeugt zusätzlich `.claude-plugin/plugin.json`, `README.md` und `assets/logo.svg`. `claude plugin validate --strict` besteht. Einreichungsschritte in CONTRIBUTING.
- Landingpage „Einrichten“: Einzeiler für Claude Code und Codex mit Kopierknopf; ChatGPT-Web-Upload als Workspace-Admin-Weg.
- `.github/FUNDING.yml` mit PayPal-Link für den Sponsor-Button auf GitHub.
- Recherchenotiz `docs/planung/2026-10-20-plattform-anforderungen.md`: aktuelle Anforderungen von Claude, ChatGPT/Codex und Gemini an Skills, Plugins und Marketplaces, Kompatibilitätsprüfung von v0.2.0 und empfohlene Änderungen (u. a. Gemini-Skill statt auslaufender Gems).

### Geändert
- Gemini: Skill-Upload von `tutor-skill.zip` (Einstellungen → Skills → Erstellen; 18+, Keep Activity, Upload im Web oder in der Mac-App, Aufruf mit `/` oder `@`) als Hauptweg in README, Landingpage und Vault; Gem-Weg als auslaufend gekennzeichnet (private Konten ab November 2026, Workspace 2027). Experimentell, nicht geprüft; offen, ob Gemini das ZIP mit `tutor/` an oberster Stelle annimmt.
- Codex-Marketplace: Kategorie „Education & Research“ statt „Productivity“ (`.agents/plugins/marketplace.json`, erzeugter lokaler Marketplace).
- `docs/CHATGPT.md`: Web-Upload als Workspace-Admin-Funktion gekennzeichnet, Einzelkonten auf den Desktop-Marketplace verwiesen, Installation über `/plugins` in der Codex CLI ergänzt, Quellen auf Stand 20.10.2026.
- README „Selbst bauen“ und Vault-Notiz „07 Plattformen“: `git archive --format=zip -o tutor-skill.zip HEAD tutor/` wie in CONTRIBUTING.
- CONTRIBUTING nennt die Ausnahme für v0.2.0 und ein stabiles Releasebeispiel; SECURITY nennt v0.2.0 als unterstützte Version; Landingpage-Badge „Release-Gate“ entfernt; Vault-Notiz „11 Website“ auf v0.2.0.
- Landingpage-Footer neu gegliedert: Marke mit deutscher Kurzbeschreibung und PayPal-Unterstützung, Spalten „GitHub“ (Quellcode, Probleme und Wünsche, Changelog, Wissensbasis) und „Über mich“ (LinkedIn, Instagram, PayPal), Datenschutz sowie Abschlusszeile mit Lizenz, Version und „Nach oben“.
- Footer: Unterstützungstext nennt den Nutzen (kostenlos, werbefrei, ohne Tracking); doppelter PayPal-Link unter „Über mich“ entfernt, ein klarer Aufruf bleibt.
- Footer: kürzerer Unterstützungstext („Hilft er dir? Ein kleiner Beitrag hält ihn am Laufen.“), Link „Mit PayPal unterstützen“ mit Herz-Icon, öffnet in neuem Tab (`noopener noreferrer`).
- README: Abschnitt „Unterstützen und Kontakt“; Feedback-Link führt zur Vorlagenauswahl.
- Pluginversion, Landingpage-Downloads und Statushinweise auf `0.2.1`.

## [0.2.0] – 2026-10-20

Erste stabile Version von v0.2; Tutor-Verhalten unverändert gegenüber 0.2.0-rc.4. Release-Gate laut CONTRIBUTING (native Abnahme mit genau diesem ZIP) bewusst noch nicht erfüllt; Lehrverhalten auf den Zieloberflächen nicht abgenommen.

### Hinzugefügt
- Recherchenotizen zu Lernforschung, nativen Plattformen und Veröffentlichungsbaseline in `docs/planung/2026-10-16-wayfinder/` (aus den aufgelösten `research/*`-Branches).

### Geändert
- Pluginversion und erzeugte Ausgaben auf `0.2.0`; Landingpage-Downloads, README-Badge und Statushinweise auf das stabile Release.

## [0.2.0-rc.4] – 2026-10-20

Fünfte Vorabversion: ein gemeinsames Pluginpaket für Claude Code und Codex/ChatGPT. Keine neue native Plattformabnahme und keine stabile Freigabe.

### Hinzugefügt
- Claude-Code-Plugin: Marketplace im Repository-Root; Installation mit `/plugin marketplace add Sae-l/tutor` und `/plugin install tutor@tutor`.
- Codex/ChatGPT-Repo-Marketplace `.agents/plugins/marketplace.json`: `codex plugin marketplace add Sae-l/tutor` ohne eigenen Build.
- Regressionen R-LS13 (sichtbare Skizze, #45) und R-LS14 (Formelrendering und Notation, #44); nicht nativ ausgeführt.

### Geändert
- Claude Code und Codex installieren dasselbe erzeugte Plugin `dist/chatgpt/plugins/tutor/` (18 Dateien) statt des ganzen Repositorys; `.claude-plugin/plugin.json` entfällt, `claude plugin validate` läuft ohne Warnung. Strukturtest prüft beide Marketplaces und die Version.
- Pluginversion und erzeugte Ausgaben auf `0.2.0-rc.4`.
- Skizze: Zeichnung in derselben Antwort sichtbar einbetten (z. B. Inline-SVG); Link oder Rohcode allein ist kein Ergebnis, nie eine nicht sichtbare Zeichnung behaupten (#45).
- Formelregeln: bei gemeldetem LaTeX-Rohcode Klartextformeln statt `$$`; Formelzeichen mit Bedeutung und Einheit, Notation nach DIN 1338 / ISO 80000 ohne erfundene Pflichtschreibweise (#44).
- Landingpage: animiertes Flowchart zum Lernablauf, neuer Abschnitt „Unter der Haube“ mit Build-Weg und Kennzahlen, Dunkelmodus, fester Kopf mit Lesefortschritt, Sprunglink, Favicon und Open-Graph-Angaben. Bewegung nur einmalig; bei reduzierter Bewegung alles sofort sichtbar.
- README mit Seitenausschnitt (hell/dunkel) und Mermaid-Flowcharts zu Lernablauf und Build; Vault-Notiz „11 Website“ und Quellhashes nachgezogen.

## [0.2.0-rc.3] – 2026-10-17

Vierte Vorabversion. Regeln aus Entscheidung #34 umgesetzt; keine neue native Plattformabnahme und keine stabile Freigabe. #32 bleibt bis zum Bildtest offen.

### Behoben
- Lösungsschutz für Text, Tabellen, Code, SVG, Endbilder und Alt-Text; Originalbeweise und Auswahlantworten geschützt. Unterstützende Skizzen nur mit Gegebenem, persönlich verlangte Graphen mit begrenzter Berechnungsfreigabe.
- Check korrigiert nur die erste fehlerhafte Stelle. Eindeutiger Lösungsabruf sofort; bei mehreren Aufgaben oder Verständnisfragen genau eine Auswahlfrage. Persönliches `!issue` hat Vorrang.
- Modusdatei bestimmt Auswahl und Reihenfolge der Abschnitte; Kurz und Hilfe behalten ihre Sonderform. Kurz zeigt symbolische Zwischenschritte; Mittel/Lang erfinden keine neue Übungsaufgabe oder unnötige Alternativwege.
- Website-Zähler und Downloadversion, Obsidian-Verweis sowie Prüfsummenbefehl mit herunterladbaren Dateinamen berichtigt.
- Claude-Archiv behält den Repository-Pfadkontext, damit `.gitattributes` auch unter Windows LF-Bytes erzwingt; Regressionstest mit `core.autocrlf=true`.

### Geändert
- Pluginversion und erzeugte Ausgaben auf `0.2.0-rc.3`; zwölf manuelle Schutzregressionen ergänzt, Check-/Skizzenkriterien präzisiert und Kernschutz gegen Verlust beim Build abgesichert.
- Deutsche Wissensbasis an die geänderten Schutzregeln angepasst; historische Live- und Testnachweise bleiben als datierte Belege erhalten.

### Hinzugefügt
- Öffentliche deutsche Obsidian-Wissensbasis mit 20 verknüpften Notizen, Canvas, Bau- und Reparaturanleitung, Forschungsnachweisen und klaren Plattformgrenzen. Persönliche Obsidian-Einstellungen und Gesprächsmetadaten sind ausgeschlossen; Navigation und Quellhashes werden in der bestehenden Linux-/Windows-CI geprüft.

### Geändert
- Landingpage lädt v0.2.0-rc.3 herunter und nennt das ChatGPT-Plugin im Release.

## [0.2.0-rc.2] – 2026-10-15

Dritte Vorabversion: natives ChatGPT-Plugin, aufgeräumtes Repo, neue README. Weiterhin keine Abnahme auf einer Zieloberfläche.

### Hinzugefügt
- Natives ChatGPT-Tutor-Plugin als reproduzierbares Pluginarchiv `dist/tutor-chatgpt.zip` und lokaler Marketplace `dist/chatgpt/`, ohne Server oder API-Schlüssel; Anleitung `docs/CHATGPT.md`. Noch nicht auf ChatGPT abgenommen.
- Paketprüfungen auf erlaubte Dateien, gleiche Skillbytes, Metadaten, Wiederholbarkeit und Erhalt vorheriger Ausgaben bei Fehlern. Build bereitet alle Ausgaben vor und tauscht dann `dist/`; entfernte Paketdateien bleiben nicht liegen.
- Landingpage `docs/index.html` für GitHub Pages: Ablauf, 11 Modi, Erklärsprachen mit Beispiel, Einrichtung, häufige Fragen, Stand der Vorabversion. Schriften lokal in `docs/fonts/` (SIL OFL), keine Anfragen an Dritte.

### Geändert
- README neu gegliedert: kurzer Nutzen oben, Badges und Sprungmarken, echtes Antwortbeispiel aus dem Testprotokoll, Schnellstart vor Details; Fehlerbehebung, Selbstbau, Aufbau und Entwicklung aufklappbar. Downloadlink zeigt auf die Releaseseite statt auf eine feste Version.
- Aufgeräumt für Besucher: Planungsnotizen aus `PATHFINDER-2026-10-15/` nach `docs/planung/` verschoben, lokale Rechnerpfade entfernt, Plattformrecherche aus dem ungemergten Branch `research/platform-limits` übernommen; README verlinkt die Landingpage. Testprotokoll des CLI-Ersatzlaufs liegt jetzt in `tests/protokolle/`.
- Sprachwechsel im Router/Kern schließt natürliche ausdrückliche Sprachwünsche aus der bestehenden Sprachreferenz ein. Kern bleibt innerhalb des internen 4000-Zeichen-Budgets.
- Bytegleiche Skill- und Paketdateien durch feste LF-Zeilenenden; erneuter Buildvergleich für alle Ausgaben. ChatGPT-Akzeptanzmatrix und Protokollvorlage ergänzt, begrenzten CLI-Ersatzlauf im aktuellen Status berücksichtigt.
- README: Schnellstart mit fertigem Release-ZIP, aktuellen Claude-Menüpfaden (Customize → Skills), Voraussetzung Code-Ausführung, Test mit `tutor`, Aktualisieren und Fehlerbehebung; Kurspaket als Projektwissen; Schritte für ChatGPT Projekt und Gemini.

## [0.2.0-rc.1] – 2026-10-15

Zweite Vorabversion: öffentliche Version v0.2 (Map #9); Akzeptanzfälle noch nicht ausgeführt.

### Geändert
- Zielgruppe: Studierende im ersten Studienjahr eines deutschsprachigen MINT-Studiengangs statt einer einzelnen Person; ADHS-Freundlichkeit als Gestaltungsprinzip.
- Befehlssatz v0.2 mit 11 Modi: erklär, voll (bisher detail/ausführlich), thema (bisher konzept, plus „So hilft es beim Lösen“), tipp, check, skizze, kurz (jetzt Klausur-Lösung + eine Anmerkung), mittel (bisher standard, ohne Übungen), lang, klausur, hilfe. Eskalation erklär → tipp → voll → kurz.
- Erklärsprachen: Deutsch, Arabisch, Türkisch, Französisch, Englisch, Urdu; `!sprache xx` als Signal.
- `SKILL.md` ist ein schlanker Router; Sprache und Didaktik in `references/sprache.md` und `references/didaktik.md`.
- Kurs MPG1 als optionales Kurspaket `kurse/mpg1.md` außerhalb des Skills; Skill ohne Hochschul- oder Kursbezug.
- Build erzeugt `dist/kern.md` (höchstens 4000 Zeichen) aus markierten Abschnitten von `SKILL.md`.
- Plattformen: Claude Skill (Release-Gate), ChatGPT Projekt und Gemini experimentell.
- Thema beurteilt Begründungs- und Auswahlfragen aus Übungsblättern erst nach „lösung“ (Lösungsschutz); Verständnisfrage auch in Lang laut Didaktik.
- Didaktik: Die Regel „jede Option einzeln beurteilen“ galt „in jedem Modus“ und widersprach dem Lösungsschutz; in Erklär, Voll, Thema und Tipp jetzt erst auf „lösung“.
- README: englische Kurzbeschreibung, `git clone` im Schnellstart, Anzahl der Grenzfälle (32) korrigiert.
- `docs/KONZEPT.md` und Release-Ablauf in `CONTRIBUTING.md` auf v0.2 (`dist/kern.md`) nachgeführt.
- SECURITY.md, PR- und Issue-Vorlage auf v0.2 nachgeführt (öffentliches Repo, Vorabversionen, Kern statt Kurzfassung); vertrauliche Funde über GitHubs private Schwachstellenmeldung.

### Hinzugefügt
- Dependabot für die auf SHAs festgelegten GitHub Actions (`.github/dependabot.yml`).
- Modi Skizze, Lang und Klausur; Befehl `!issue` (Feedback-Link ohne Gesprächsinhalt) und Datenschutzhinweis im README.
- Akzeptanzfälle für v0.2: M01-A … M10-C, G01 … G32.

### Entfernt
- Modi Übung, Standard und Lösung als eigene Befehle; „lösung“ bleibt der Abruf zurückgehaltener Lösungen.
- Ukrainisch als Erklärsprache.
- Handgeschriebene Kurzfassung (`dist/system-prompt-kurz.md`) und Custom GPT als Zielplattform.

## [0.1.0-rc.1] – 2026-10-15

Erste Vorabversion; Akzeptanzfälle noch nicht ausgeführt.

### Hinzugefügt
- Modus Hilfe (Befehlskarte) als zehnter Modus.
- Kurzfassung `dist/system-prompt-kurz.md` (höchstens 8000 Zeichen) für Anweisungsfelder mit Längenlimit.
- Kursreferenz `tutor/references/kurs-mpg1.md`: Notation, Stoffumfang, Umgang mit Endantworten.
- Strukturtests in `tests/test_build.py`; Akzeptanzfälle mit stabilen IDs, Release-Gate und Protokollvorlage.
- CI (Linux und Windows): Build, Abgleich von `dist/` mit dem Commit, Strukturtests, Paketinhalt.
- Lizenz MIT (`LICENSE`).
- SECURITY.md, CONTRIBUTING.md, Issue- und PR-Vorlagen, `.gitignore`, `GLOSSARY.md`, `docs/KONZEPT.md`.

### Geändert
- Erklär ohne Beispiel und ohne Lösung; Detail mit vorgerechnetem Beispiel einer anderen Aufgabe; Tipp nur Leitfragen.
- Lösungsschutz: Lösungen von Übungen und Tipp nur auf ausdrücklichen Abruf; Schutzprüfung vor dem Senden.
- Sprache: Aufgabentext immer Deutsch; Erklärsprache wechselt nur per Signal.
- Build bricht bei offenen Dateiverweisen oder zu langer Kurzfassung mit Meldung ab, auch unter `python -O`.

### Entfernt
- Sechs unpassende GitHub-Vorlage-Workflows (Django, Conda, PyPI-Upload, Pylint, Python-App, Python-Package); sie schlugen fehl. Einzige CI ist `ci.yml`.
