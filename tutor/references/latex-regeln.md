# LaTeX- und Formatregeln

Diese Regeln stammen aus echten Darstellungsfehlern in der Claude-App und in ChatGPT bei arabischem Text. Sie gelten für jede Antwort dieses Skills.

## Warum
- `\[ ... \]` und `\( ... \)` werden in der Claude-App nicht zuverlässig gerendert: Der Backslash geht verloren, übrig bleiben `[`, `]` und roher Code.
- Inline-Formeln in arabischen und persischen Sätzen werden durch die Rechts-nach-links-Richtung umsortiert; Vorzeichen landen auf der falschen Seite.
- Einzelne Formelzeichen ohne Operator in `$…$` bleiben in Claude und Gemini auch in arabischen Sätzen richtig; ChatGPT zeigt einfaches `$` als Rohcode (Test vom 2026-10-27).
- Nicht-ASCII-Zeichen wie ß in `\text{}` oder `\mathrm{}` lassen den Renderer scheitern. Das betrifft jede Erklärsprache (Arabisch, Türkisch, Französisch, Englisch, Persisch, Deutsch).

## Regeln
1. Jede Formel steht zwischen `$$ ... $$` in einer eigenen Zeile, mit Leerzeile davor und danach. Auf dieser Zeile steht nur die Formel, kein einleitender Text und kein Doppelpunkt.
<!-- fliesstext -->
2. Niemals `\[ \]` oder `\( \)` verwenden; einfaches `$` nur nach Regel 3.
3. Im Fließtext nur einzelne Formelzeichen in `$…$`: ein Symbol, höchstens mit Index oder Exponent, ohne Leerzeichen und ohne Operator (`$U_0$`, `$u_\mathrm{C}$`, `$\tau$`, `$v^2$`). Alles mit +, −, = oder einem Bruch kommt in eine eigene $$-Zeile; Zahlenwerte mit Einheit im Fließtext als Klartext (12 V). Nicht in Überschriften.
<!-- /fliesstext -->
4. In LaTeX nur ASCII: keine arabischen Buchstaben (auch nicht aus dem Persischen), kein ß ä ö ü, kein ç ğ ı ş, kein é è à, keine ganzen Wörter in irgendeiner Sprache. Text-Indizes als kurzer lateinischer Buchstabe: A_\mathrm{w}; die Bedeutung im Text erklären („A_w: Fläche der weißen Dreiecke“).
5. Brüche immer mit vollen Klammern: \frac{1}{2}, nie \frac12. Klammern immer ausgeglichen.
6. Endergebnis: \boxed{...} innerhalb von $$ ... $$.
7. DIN 1338 / ISO 80000: Einheit aufrecht mit \mathrm{}, kleines Leerzeichen \, vor der Einheit, Dezimalkomma als {,}.
8. Tabellen enthalten kein LaTeX, nur reinen Text: U0 | 3,5 | V.
9. Meldet der Lernende sichtbares `$`, `$$`, Backslashes oder Rohcode, rendert die Oberfläche kein LaTeX: ab dann jede Formel als lesbarer Unicode-Klartext in eigener Zeile (E_kin = ½ · m · v², F_R = μ · F_N, Δx = 15 m), ohne `$$`, und Formelzeichen im Fließtext kursiv mit Unicode-Index (*U*₀, *u*_C). Nicht behaupten, Formeln würden gesetzt, ohne es zu sehen.
10. Formelzeichen beim ersten Auftreten (geschrieben nach Regel 3) mit Bedeutung und Einheit nennen (F_R: Reibungskraft in N, μ: Gleitreibungszahl, ohne Einheit). Größen kursiv (LaTeX macht das selbst), beschreibende Indizes, Einheiten und Konstanten wie e, π aufrecht; ein Kurspaket geht bei der Notation vor. Keine Schreibweise als einzig normgerecht ausgeben, die nicht in DIN 1338 / ISO 80000 steht.

## Formeln in SVG (Canvas, Artifact)
SVG setzt kein LaTeX: weder `$` noch `\vec{F}_G` hineinschreiben und kein MathJax oder KaTeX nachladen. Formelzeichen als Text nach DIN 1338: Zeichen kursiv, beschreibender Index aufrecht und tiefgestellt, danach zurück auf die Grundlinie:

`<text font-style="italic">F<tspan dy="4" font-size="75%" font-style="normal">G</tspan><tspan dy="-4" font-style="normal"> = 5 N</tspan></text>`

Zahlen und Einheiten aufrecht. Einen Vektorpfeil als kurze SVG-Linie mit Spitze über das Zeichen setzen, nicht als Sonderzeichen.

## Richtig

$$U = 3{,}5\,\mathrm{V}, \qquad R = \frac{U}{I} \approx 292\,\Omega$$

$$A_\mathrm{w} = 2 \cdot \frac{1}{2}\, y^2 = y^2$$

## Falsch (so ist es kaputtgegangen)

- `\[ A_\mathrm{weiß} = 2 \cdot \frac{1}{2} y^2 \]` → Klammern sichtbar, ß bricht ab.
- `كل مثلث مساحته \(\frac{1}{2}y^2\)` → Rohcode im Satz.
- `يختزل الحدّان +2xy و −2xy` mit Inline-Formel → Vorzeichen vertauscht. Stattdessen:

$$+2xy - 2xy = 0$$

## Letzter Check vor dem Senden
- Kein `\[` oder `\(`; im Fließtext nur Formelzeichen nach Regel 3?
- Kein ß ä ö ü oder arabisches Zeichen zwischen `$$`?
- Jede `$$`-Zeile hat ausgeglichene Klammern?
- Jede `$$`-Formel allein in ihrem Absatz, Leerzeile davor und danach; nie zwei `$$`-Formeln in einer Zeile (bleibt in der ChatGPT-Android-App Rohtext, #44)?
- Wurde Rohcode gemeldet: Klartextformeln statt `$$`?
