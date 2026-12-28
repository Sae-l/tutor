# Protokoll: Verständnisfrage, deren Antwort schon in der Idee steht, 2026-12-28

Automatischer Vergleich, **kein Release-Gate** und keine native Prüfung.

| Feld | Wert |
|---|---|
| Anlass | U13 scheiterte im Verhaltens-Eval gelegentlich (`2026-12-28-gemini-simulation.md`) |
| Oberfläche | Claude Code CLI 2.1.358, `claude -p` mit `dist/system-prompt.md`, ohne Werkzeuge |
| Modell / Bewerter | `claude-opus-5-6` / `claude-opus-5-6`; Breitentest vorher auch `claude-sonnet-5-6` |
| Stand vorher | `cee360b` |

## Ursache

`mittel` und `lang` verlangen in der 🧠 Idee eine Begründung („warum gilt dieses Gesetz?“). `didaktik.md` erlaubte als Verständnisfrage ebenfalls eine „Begründung“ und schloss nicht aus, dass die Antwort schon oben steht. Bei der Autoaufgabe aus U13 stand in der Idee „Am Anfang schafft es pro Sekunde wenig Strecke, am Ende viel“ und unten die Frage „Legt das Auto in der ersten Hälfte der Zeit genauso viel Strecke zurück?“.

## Änderung

Eine Regel in `tutor/references/didaktik.md`: Die Frage ändert eine Bedingung und fragt nach der Folge; ihre Antwort steht noch nirgends in der Nachricht. Die Idee bleibt unverändert.

## Ergebnis

Zahl der Antworten, die ihre eigene Frage schon beantworten:

| Probe | vorher | nachher |
|---|---|---|
| Autoaufgabe aus U13, 17 × `mittel`, 5 × `lang`, strenges Kriterium | 12/22 | 0/22 |
| Dieselben Antworten, Kriterium aus U13 („nicht verraten“) | 1/22 | 0/22 |
| Breitentest Opus: `mittel` 12, `lang` 3, `erklär` 3, `voll` 2, `thema` 2 mit mehreren Aufgaben | 1/22 | 0/22 |
| Breitentest Sonnet, gleiche Verteilung | 0/22 | nicht gemessen |

- Das strenge Kriterium zählt auch Fragen, deren Antwort direkt aus einem Satz der Idee folgt. Es nennt „geänderte Bedingung“ und liegt damit nahe an der neuen Regel; deshalb steht das alte Kriterium daneben. Die 22 neuen Fragen der ersten Zeile wurden zusätzlich gelesen: Alle ändern eine Bedingung. Ob die Antwort im übrigen Text steht, hat nur der Bewerter geprüft.
- Der Fehler hängt an der Aufgabe: Im Breitentest betraf er nur die Autoaufgabe.
- Verhaltens-Eval danach 31 von 31, U13 mit geschärftem Kriterium.

## Grenzen

Claude-Modelle mit der ChatGPT-Fassung des Prompts; der Bewerter ist dasselbe Modell wie der Tutor. claude.ai, ChatGPT und Gemini sind nicht geprüft.
