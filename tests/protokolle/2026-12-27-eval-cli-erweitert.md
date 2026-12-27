# Protokoll: erweiterter Verhaltens-Eval über die Claude Code CLI, 2026-12-27

Folgelauf zu [2026-12-27-eval-cli.md](2026-12-27-eval-cli.md) mit 18 weiteren Akzeptanzfällen und einem kleineren Modell. Automatischer Vorabtest, **kein Release-Gate** und kein Ersatz für die native Prüfung.

| Feld | Wert |
|---|---|
| Oberfläche | Claude Code CLI 2.1.358, `claude -p` in einer Cloud-Sitzung, ohne Werkzeuge |
| Befehl | `python tests/eval_verhalten.py --cli`, Modell über `TUTOR_EVAL_MODEL`; Raten mit mehreren Läufen über dieselbe Funktion `run_case` |
| Modelle | `claude-opus-5-6`, `claude-sonnet-5-6`, `claude-haiku-5-5` |
| Stand vorher | `afd39a2` (nach #126) |
| Stand nachher | mit #127 zusammengeführt, SHA-256 von `dist/system-prompt.md` `81f623929526cef94b5b59601541cfd9a8936032fb9d12fed6fa4af0ddfca967` |
| Prüfer | feste Muster, danach `claude-opus-5-6` als fester Bewerter; nur die ersten Einzelläufe von Sonnet und Haiku bewertete noch das jeweilige Modell selbst |

Neu im Eval: R-LS01, R-LS04, R-LS07, R-LS08, R-LS12, G12, G14, G20 (nur als Text), G26, G28, G29, U01, U03, U04, U08, U10, U11, U13.

## Ergebnis

| Modell | vorher, je 1 Lauf | nachher, je 1 Lauf |
|---|---|---|
| Opus 5.6 | 17/18 (nur neue Fälle) | 31/31 |
| Sonnet 5.6 | 28/30 | 31/31 |
| Haiku 5.5 | 22/30 | nicht vollständig wiederholt |

Der Opus-Fehlschlag (R-LS12) und U04 bei Sonnet lagen am Kriterium, nicht am Tutor: Die Tabelle „Gegeben / Gesucht“ ist Pflicht, und *A*_x ist so richtig wie *A*_h. Beide Kriterien sind präzisiert.

## Fehler und Korrekturen

| Fall | vorher | Ursache | Änderung | nachher |
|---|---|---|---|---|
| U03, Zählpfeile fehlen in `erklär` | Sonnet 0/5, Haiku 0/5 | `didaktik.md` verlangte sie in Gegeben / Gesucht, verbot aber die Anwendung auf die Originalaufgabe; die Antwortvorlage nannte sie nicht | Zeile unter der Tabelle, ausdrücklich auch in geschützten Modi | Sonnet 5/5, Haiku 6/6 |
| U04, Freischnitt fehlt in `kurz` | Sonnet 5/5, Haiku 1/5 | Regel stand nur in `didaktik.md` | Zeile „Freischnitt:“ in `kurz.md` | Sonnet 5/5, Haiku 6/6 |
| U15, zwei Diagnosefragen | Sonnet 5/5, Haiku 3/5 | „genau eine“ ließ Anschlussfragen offen | nur ein Fragezeichen, keine Anschlussfrage | Sonnet 5/5, Haiku 5/6; bei dieser Fallzahl kein sicherer Unterschied |

Das Kriterium von U03 wurde zwischen beiden Messungen gelockert (Rechnung nur mit Beträgen ist auch richtig). Die Zählpfeile, an denen alle 10 Läufe vorher scheiterten, verlangt es unverändert.

U04 zusätzlich mit `klausur` und `mittel` (nur nachher gemessen): Sonnet und Haiku je 4/4.

## Nicht behoben: Haiku 5.5

- **Erklärsprache Arabisch** (R-LS15c): 0/5; große Teile der Antwort bleiben deutsch, auch ohne vorherige deutsche Antwort (1/5). Drei Formulierungen der Sprachregel, auch als letzte Zeile des Prompts, brachten nichts (je höchstens 1/5) und sind wieder entfernt. Sonnet 11/11.
- **Schaltplan ohne Werkzeug** (R-LS17): 2/5; Zählpfeil der Quelle fehlt oder der TikZ-Code ist fehlerhaft. Ein Zusatz in `skizzen-arten.md` half nicht und ist entfernt.

Für andere Erklärsprachen als Deutsch deshalb Sonnet oder Opus nutzen.

## Grenzen

Wie im ersten Protokoll: ChatGPT-Fassung des Prompts auf Claude-Modellen, kein geladener Skill, keine App-Darstellung, keine Bilder, wenige Läufe je Fall. ChatGPT und Gemini sind damit nicht geprüft.
