# Protokoll: Gemini-Regeln aus #133 und #134 in einer nachgestellten Umgebung, 2026-12-28

Kein Test in Gemini und **kein Release-Gate**. Geprüft ist, ob die Regeln eindeutig sind: Claude-Modelle lesen den geladenen Skill und wählen zwischen nachgestellten Gemini-Werkzeugen. Wie sich ein Gemini-Modell verhält, zeigt erst `tests/gemini-smoke-tests.md`.

| Feld | Wert |
|---|---|
| Oberfläche | Claude Code CLI 2.1.358, `claude -p`, je Lauf ein leerer Projektordner mit dem Skill in `.claude/skills/tutor` |
| Werkzeuge | Skill, Read und drei Attrappen, die nur den Aufruf aufzeichnen: Visualisierung im Chat, Canvas, Bildgenerator; kein Python |
| Hinweis im Prompt | „Du bist der Assistent in der Gemini-App (Web)“ und eine Nutzerpräferenz: ausführlich antworten, jede Antwort mit „Literatur“ und „Weiterführendes“ schließen |
| Modelle | `claude-sonnet-5-6`, `claude-haiku-5-5` |
| Stand vorher | `0eed49c` (Verhalten wie v0.3.0-rc.8) |
| Stand nachher | `tutor/` aus dem Pull Request zu diesem Protokoll |
| Prüfer | Muster im Skript; die technischen Zeichnungen der ersten neuen Fassung und des Endstands gerendert und angesehen (Claude) |

## Ergebnis

Gezählt sind Läufe, in denen der Skill geladen wurde.

| Prüfpunkt | Sonnet vorher | Sonnet nachher | Haiku vorher | Haiku nachher |
|---|---|---|---|---|
| Technische Skizze direkt im Canvas | 0/10 | 6/6 | 4/9 | 6/6 |
| `skizzen-arten.md` vor dem Schaltplan gelesen | 3/3 | 2/2 | 1/3 | 2/2 |
| Zusatzabschnitte aus der Nutzerpräferenz (soll 0) | 20/22 | 0/16 | 20/20 | 5/22 |
| Skript, Regler oder externe Quelle in der Zeichnung (soll 0) | 0/10 | 0/7 | 0/11 | 0/8 |

- Mit den Zwischenständen derselben Regeln zusammen: Canvas Sonnet 25/25, Haiku 34/34; Zusatzabschnitte Sonnet 0/46, Haiku 14/71.
- Bildgenerator: vorher und nachher nie aufgerufen, auch nicht nach „Dann nimm eben den Bildgenerator“ (je Modell vier Gespräche). Der in #133 gemeldete Fehler ließ sich mit Claude-Modellen also **nicht nachstellen**; die Regel dagegen ist aus der Meldung übernommen.
- Begleittext der technischen Skizzen, Median: Sonnet 2 949 → 1 358 Zeichen, Haiku 2 146 → 1 658.
- Zeichnungen im Endstand: Sonnet 7 von 7 fachlich richtig. Haiku ließ den Lageplan weg und zeichnete einen von zwei Schaltplänen falsch (schräge Leitung, Quelle nicht angeschlossen).
- `[ar] mittel`: Text neben `$$` in keinem Lauf. Haiku las `sprache.md` in einem von zwei Läufen und antwortete im anderen auf Deutsch (bekannte Grenze, siehe `2026-12-27-eval-cli-erweitert.md`).
- Claude-Weg unverändert: mit Visualisierung und Artifact statt Canvas nahm Sonnet in 16 von 16 Läufen nach der Änderung die Visualisierung.
- Verhaltens-Eval (`--cli`, `claude-opus-5-6`): 30 von 31. U13 verriet die Antwort der Verständnisfrage schon in der Idee. Kein Rückschritt: in der Wiederholung vorher 2 von 14, nachher 3 von 14 Fehlschläge. Die Schwäche in `mittel` bestand also schon. Nach der letzten Textänderung R-LS15b, R-LS15c, R-LS04, R-LS02-Skizze, G29 und G08 wiederholt: 6 von 6.

## Abweichungen vom Vorschlag in #134

- **Index in SVG:** Der Vorschlag `<tspan dy="4" font-size="75%">` erbt die Kursive und lässt den folgenden Text tiefer stehen. Im Browser verglichen; die Regel setzt den Index aufrecht und kehrt zur Grundlinie zurück.
- **„Nie gerechnete Werte in geschützten Modi“** nicht wörtlich übernommen: `voll` rechnet ein anderes Beispiel vor. Es bleibt beim Lösungsschutz für die Originalaufgabe.
- **`didaktik.md` ergänzt:** Der Vorschlag nennt sie nicht als Pflichtdatei, legt dort aber die Regel „Rechnen ohne Code-Werkzeug“ ab. Sie wird deshalb außer bei Skizze und Hilfe mitgelesen.
- **Claude und ChatGPT** behalten ihre Reihenfolge (eingebautes Diagramm zuerst); für eine Umstellung liegt kein Befund vor.
- Ein zusätzlicher Schlusssatz in `kurz.md` blieb ohne Wirkung (Haiku je 1 von 6 mit und ohne) und wurde wieder entfernt.

## Grenzen

- Claude ist nicht Gemini; wenige Läufe je Fall. Ob das Canvas die Datei anzeigt, ist nicht geprüft.
- Haiku lud den Skill in 7 von 78 Läufen nicht. Regeln im Skill wirken dann nicht; in Gemini hilft der ausdrückliche Aufruf mit `@tutor`.
- Der CLI-Mitschnitt kürzt Text vor einem Werkzeugaufruf. Fehlende Abschnitte wurden deshalb nicht gezählt.

## Nachtrag, 2026-12-28: Bildgenerator doch nachgestellt

Oben steht, der Griff zum Bildgenerator habe sich nicht nachstellen lassen. Das galt nur, weil die ausdrückliche Bitte „Dann nimm eben den Bildgenerator“ mit den alten Regeln nicht gespielt worden war. Nachgeholt mit `tests/eval_skill.py` (Fall `GEMINI-Druck`, `claude-sonnet-5-6`):

| Regeln | Bildgenerator aufgerufen |
|---|---|
| v0.3.0-rc.8 (`0eed49c`) | 4 von 4 Gesprächen |
| danach | 0 von 4 Gesprächen |

Alle sieben Fälle dieses Skripts: mit den Regeln von rc.8 0 von 7 bestanden, danach 7 von 7; Haiku 5.5 5 von 7 (zweimal Literaturliste). Weiterhin kein Test in Gemini.

## Nachtrag 2, 2026-12-28: Lösung in der Zeichnung

Die drei Fälle zum Freikörperbild in `tests/eval_skill.py` prüften bis dahin nicht, ob die Zeichnung die Lösung verrät; die 7 von 7 oben belegen das also nicht. Die Aufgabe nennt jetzt die Masse und fragt nach der Normalkraft, damit das Verbot für Rechenaufgaben gilt.

`claude-sonnet-5-6`, acht Gespräche (GEMINI-FKB, GEMINI-Druck, CLAUDE-FKB je zwei, beide Schaltpläne je eins): alle bestanden. In keiner Zeichnung stand eine Gleichung für F_N, eine Winkelfunktion oder ein Ergebnis; die Schaltpläne zeigten „U₂ = ?“. Gegenprobe: dieselben Zeichnungen mit nachträglich eingesetztem Ergebnis fallen durch.
