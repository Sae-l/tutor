# Tutor

Lern-Tutor für MINT-Aufgaben im Studium an deutschsprachigen Hochschulen: Physik, Mathematik, Elektrotechnik und Technische Mechanik. Der Tutor erklärt das Thema, stellt Leitfragen, prüft eigene Rechenwege und hält die vollständige Lösung zurück, bis du sie ausdrücklich verlangst. So übst du selbst, statt abzuschreiben.

**In English:** A study tutor for university problems in physics, maths, electrical engineering and engineering mechanics. It explains the topic, asks guiding questions, checks your own working and holds back the full solution until you ask for it. Answers are in German by default; `[en]` switches the explanations to English, while headings, problem text and exam solutions stay German. English guide: https://github.com/Sae-l/tutor/blob/main/README.en.md

## Installation

- Claude Code: `/plugin install tutor --marketplace Sae-l/tutor`
- Codex: `codex plugin marketplace add Sae-l/tutor`, danach in Codex `/plugins` öffnen und Tutor installieren.
- claude.ai, ChatGPT und Gemini: Anleitung auf https://sae-l.github.io/tutor/#einrichten

## Benutzung

Schreib eine Aufgabe und davor einen der elf Befehle, zum Beispiel `erklär`, `tipp`, `check`, `voll` oder `klausur`. `hilfe` zeigt alle Befehle mit kurzer Erklärung. Ohne Befehl erklärt der Tutor zuerst das Thema.

Erklärsprache ist Deutsch. Auf Wunsch erklärt er auf Arabisch, Türkisch, Französisch, Englisch oder Persisch; Überschriften, Aufgabentext und Fachbegriffe bleiben Deutsch.

## Was das Plugin tut

Das Plugin enthält nur einen Skill aus Markdown-Dateien. Es führt keine Programme aus, ruft keine Server auf und speichert nichts. Gespräche bleiben beim jeweiligen Anbieter. Der Befehl `!issue` erzeugt nur einen Link zu GitHub-Issues; Gesprächsinhalte werden nicht gesendet.

## Mehr

- Website und Anleitung: https://sae-l.github.io/tutor/
- Quellcode, Fragen und Fehlermeldungen: https://github.com/Sae-l/tutor
- Lizenz: MIT
