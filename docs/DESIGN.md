# Gestaltungsregeln: Landingpage und README

Stand 2026-12-28, abgeleitet aus `docs/index.html` (#81…#86; seit 2026-10-30 erzeugt aus `site/index.template.html` und `site/i18n/`) und `docs/assets/hero/hero.html` (#87). Bei Abweichung gilt der Code; diese Datei dann nachziehen. Ersetzt die lokale `DESIGN.md` vom 2026-10-15 (v0.2, KaTeX, „keine Serifenschrift“), die nicht mehr gilt.

## Grundhaltung

Ruhig, gut überfliegbar, eine Sache nach der anderen. ADHS-freundlich ist ein Gestaltungsprinzip, kein Thema und keine Wirkungsbehauptung. Die Seite zeigt den Ablauf (verstehen, selbst rechnen, prüfen lassen) und belegt Aussagen mit Quellen; keine Superlative.

## Farben

Als CSS-Variablen in `:root`; Dunkelmodus folgt `prefers-color-scheme`. Inline-SVGs und die README-Animation nutzen dieselben Werte.

| Rolle | Hell | Dunkel | Einsatz |
|---|---|---|---|
| `--paper` | `#FAFAF9` | `#161412` | Seitenhintergrund |
| `--sheet` | `#FFFFFF` | `#1E1B19` | Karten |
| `--ink` | `#1C1917` | `#F5F5F4` | Text |
| `--pencil` | `#57534E` | `#A8A29E` | Nebentext, Beschriftungen |
| `--hairline` | `#E7E5E4` | `#2E2A27` | Linien, Rahmen |
| `--accent` | `#2F6F5E` | `#6FB39F` | Links, Knöpfe, aktive Befehle, Abschnittsüberschriften in Antworten |
| `--wash` | `#E8F1EE` | `#1D2D28` | hinterlegte Flächen |
| `--amber` | `#B45309` | `#F59E0B` | nur Fehler und Warnungen (z. B. „Erster Fehler“ in `check`) |

Ein Akzent, keine farbigen Verlaufsflächen. Hintergrund mit feinem Raster (`--grid-line`) wie kariertes Papier, zum Rand hin ausgeblendet; dasselbe Raster liegt auf dem Zeichenblatt der Skizzen. Das sind die einzigen Verläufe.

## Schrift

| Variable | Schrift | Einsatz | Warum |
|---|---|---|---|
| `--serif` | Source Serif 4 | Überschriften, Fließtext | passt zu den MathML-Formeln, die in Serifen gesetzt werden |
| `--sans` | Atkinson Hyperlegible Next | Menü, Knöpfe, Chips, Tabellen, Kennzahlen | klar unterscheidbare Zeichen bei kleinen Größen |
| `--mono` | JetBrains Mono | Befehle (`erklär`, `tipp`), Dateinamen, Kicker | Befehle sind Eingaben und sollen so aussehen |

Alle Schriften lokal als WOFF2 mit OFL-Lizenz in `docs/fonts/`; keine externen Schriften oder Skripte. Arabisch und Persisch: Noto Naskh Arabic (variabel, 400–700, `size-adjust: 110%`, weil Naskh bei gleicher Größe kleiner wirkt). Fließtext höchstens 65 Zeichen breit, Zeilenhöhe 1,65.

Acht feste Größen als Variablen, keine weiteren: `--f1` 0,8125 rem (Beschriftung, Kicker, Quelle), `--f2` 0,9375 rem (Nebentext, Bedienung, Tabelle), `--f3` 1,0625 rem (Fließtext), `--f4` 1,25 rem (Zwischentitel, Vorspann), `--f5` 1,5 rem (Kartentitel, Kennzahl), `--f6` h2, `--f7` h1, `--f8` die große Zahl. Relativ bleiben nur Code (0,9375 em), Indizes und Formeln; Text in SVG misst in Zeichnungseinheiten.

## Formeln

MathML mit echten Brüchen, Indizes und aufrechten Einheiten, Ergebnis eingerahmt. Schrift STIX Two Math, lokal: Geräte ohne Matheschrift setzten Formelzeichen sonst serifenlos. Die Datei enthält nur lateinische Buchstaben, Ziffern und Rechenzeichen; für griechische Buchstaben neu erzeugen (Befehl unten). Kein KaTeX, kein Rohcode. Formelzeichen im Fließtext kursiv (Größen) und aufrecht (beschreibende Indizes, Einheiten), wie im Skill (`tutor/references/latex-regeln.md`).

Schriftdateien neu erzeugen (`pip install fonttools brotli`; Quellen npm `@fontsource/stix-two-math` und `@fontsource-variable/noto-naskh-arabic`, je 6.0.0):

```
python -m fontTools.subset stix-two-math-math-400-normal.woff2 --unicodes="U+20-7E,U+A0,U+B2,U+B3,U+B7,U+D7,U+2212,U+210E,U+1D434-1D467" --layout-features=ssty --flavor=woff2 --output-file=stix-two-math.woff2
python -m fontTools.subset noto-naskh-arabic-arabic-wght-normal.woff2 --unicodes="U+0600-06FF,U+200C-200E,U+25CC" --layout-features="*" --flavor=woff2 --output-file=noto-naskh-arabic.woff2
```

## Bausteine

- Karten: `--sheet`, 1 px `--hairline`, Radius 1,25 rem, weicher Schatten.
- Chat-Ausschnitte: Nutzerblase rechts eingerückt auf `--paper`, Antwortabschnitte mit Emoji und Akzentüberschrift wie im echten Antwortaufbau; Lösungen immer als gestrichelter, gesperrter Abruf mit gezeichnetem Schloss; Antippen öffnet Schloss und Lösung.
- Knöpfe: mindestens 48 px hoch, Menüpunkte mindestens 44 px (Touch-Ziele).
- Befehlsschalter („Probier es aus“): vier gleich breite Knöpfe, eine Markierung. Alle vier Antworten liegen in derselben Rasterzelle; die Karte ist so hoch wie die längste, deshalb springt beim Wechsel nichts. Der Leerraum unter kurzen Antworten ist der Preis dafür.
- Ablauf: zwei Zeichnungen, ab 1024 px quer, darunter hochkant. „ja“ und „nein“ sind echte Knöpfe, in Prozent der Zeichnung platziert.
- Skizzen: Geometrie aus zwei echten Ausgaben des Tutors (`tests/protokolle/2026-12-28-skizze-website.md`). Richtungen, Angriffspunkte und Längenverhältnisse der Kräfte nicht ändern: *F*_N = *F*_G · cos 30°, *F*_H = *F*_G · sin 30°, alle drei Wirkungslinien durch einen Punkt. Kräfte und Zählpfeile im Akzent, Körper und Leitung in Tinte.
- Forschung am Handy: Überschrift und „Im Tutor“ sichtbar, Erklärung und Quellen hinter „Details und Quellen“; ab 768 px und ohne JavaScript alles offen.
- Sichtbarer Fokusrahmen (`:focus-visible`, 2 px Akzent), Sprunglink zum Inhalt.
- Sprachknopf (Seitensprache): Pille wie die Chips rechts in der Kopfzeile, Globus als SVG-Strichsymbol (kein Emoji, sieht auf jedem System gleich aus), Sprachcode in `--mono`, Pfeil nach unten. Öffnet einen `<dialog>` „Seitensprache“ mit 2×3-Raster aus Sprach-Chips (Eigenname, `[code]`, aktuelle Sprache wie ein gedrückter Chip); unter 768 px als Blatt von unten. Links sind echte Seiten (`/tutor/<lang>/`) und nehmen den Abschnitt (`#…`) mit; keine Umleitung nach Browsersprache, keine gespeicherte Wahl. Entschieden in #98 (Variante C).

## Raster und Breiten

Inhalt höchstens 1200 px, seitlicher Abstand `clamp(1rem, 4vw, 3rem)`. Hero 7 : 5. Umbrüche bei 1023 px und 767 px. Bis 1023 px steht die Kopfzeile in zwei Reihen (Marke und Sprachknopf oben, Abschnittsmenü darunter), weil Menü und Sprachknopf in längeren Sprachen nicht in eine Reihe passen. Unter 768 px bleibt das Abschnittsmenü als wischbare Zeile sichtbar; das Menü rückt den aktuellen Abschnitt ins Bild. Tabellen nutzen `minmax(0, 1fr)` und Silbentrennung statt Querscrollen; im Vergleich steht die Antwort des Tutors in voller Breite unter den beiden anderen. Zweispaltige Abschnitte teilen 5 : 7 mit demselben Abstand `clamp(1.5rem, 4vw, 3rem)`, damit die rechte Spalte überall an einer Linie beginnt. Geprüft bei 320, 375, 820 und 1280 px.

## Seitensprachen und Leserichtung

Die Landingpage gibt es in den sechs Erklärsprachen (de, ar, tr, fr, en, fa); Deutsch unter `/tutor/`, die anderen unter `/tutor/<lang>/`. Eine Übersetzung ändert nur Text: gleiche Abschnitte, Karten, Zahlen (Trennzeichen je Sprache erlaubt), Links, Version und MathML wie auf Deutsch. Was im Produkt deutsch bleibt, bleibt es auch hier: Überschriften der Tutor-Antwort, Aufgabentext und Klausur-Lösung im Beispiel, mit `lang="de"`. Modusnamen (`erklär`, `tipp` …) werden nicht übersetzt. Der Abschnitt „Sprachen“ beginnt mit der Seitensprache.

Arabisch und Persisch: ganze Seite `dir="rtl"`. Abstände und Positionen nur mit logischen Eigenschaften (`inset-inline-*`, `margin-inline-*`, `padding-inline-*`, `border-inline-*`); was sich nicht logisch schreiben lässt (`transform-origin`, Ecke der Chatblase, Pfeilskizze im Titel), bekommt eine `[dir="rtl"]`-Regel. MathML, Code und `pre` bleiben LTR. Das Flowchart läuft in Leserichtung (gespiegelt mit `scale`, Beschriftungen zurückgespiegelt); Physikskizzen, Wurf und Formeln werden nie gespiegelt. Deutsche Sätze (`lang="de"`) bekommen `unicode-bidi: plaintext`, damit Satzzeichen am Ende stehen. Lateinische Menünamen hintereinander brauchen `&rlm;` nach dem schließenden Anführungszeichen, sonst kehrt sich ihre Reihenfolge um; eine nackte Versionsnummer nach arabischer Schrift braucht `&lrm;`. Keine Laufweite (`letter-spacing`) auf arabischer Schrift, Überschriften mit Zeilenhöhe 1,4. Arabische Schrift kommt per Ausweichschrift aus Noto Naskh Arabic, lateinische Zeichen behalten ihre Schriften; Ziffern immer lateinisch, Persisch mit ی und ک.

Prüfen mit `node site/screenshots.mjs`: jede Sprache bei 1280 und 375 px hell und dunkel (Ganzseite), bei 1024 px ohne Bild, dazu der offene Sprachdialog am Handy; das Skript meldet seitlichen Überlauf, bei reduzierter Bewegung oder ohne JavaScript verborgene Inhalte, gespiegelte Physik und ein Flowchart gegen die Leserichtung.

## Bewegung

Leitidee: Bewegung erklärt Physik oder bestätigt eine Eingabe, sie schmückt nicht. Es bewegt sich immer nur eine Sache. Deshalb gibt es seit 2026-12-28 kein Einblenden von Abschnitten, keine hochzählenden Zahlen, keine gestaffelten Tabellenzeilen und keinen Lichtfleck unter der Maus mehr.

| Stelle | Was sich bewegt | Dauer |
|---|---|---|
| Einstieg | Ball fliegt einmal die Wurfparabel; waagerechte Geschwindigkeit konstant, senkrechte gleichmäßig abnehmend, Pfeil oben waagerecht und am kürzesten. Bahn und Pfeil werden aus denselben Gleichungen berechnet | 1,5 s |
| Ablauf | Punkt wandert bis zur Frage und wartet; „ja“ oder „nein“ wählt den Weg | 0,4–0,6 s je Strecke |
| Skizze | Zeichnung in Schritten, eine Skizze nach der anderen; wer weiterscrollt, bekommt sie fertig | höchstens 1,5 s je Schritt |
| Befehl wählen | Markierung gleitet, Antwort wechselt nur über `opacity` | 220 ms |
| Lösung | Bügel schwingt auf, dann klappt die Lösung auf | 180 + 240 ms |
| Aufklappen | Inhalt erscheint, alles darunter gleitet von der alten an die neue Stelle (`slide()`), keine animierte Höhe | 220 ms |
| Knopf, „Kopieren“ | gibt beim Drücken nach (`scale: .96`); Text wird zum gezeichneten Haken | 120 / 220 ms |

- Animiert werden nur `transform` (auch `scale`), `opacity` und Strichlänge. Keine Endlosschleife, kein Blinken, kein Parallax, kein Eingriff ins Scrollen, kein Ton, keine Bibliothek.
- Die Klassen `.script` (Skript läuft) und `.js` (dazu Bewegung erlaubt) setzt eine Zeile im `<head>` vor dem ersten Bild. Das HTML enthält immer den fertigen Zustand: ohne JavaScript, bei `prefers-reduced-motion` und beim Drucken ist alles sofort da. Im fertigen Freikörperbild ist die Ebene entfernt; der Lageplan steht dann als eigene kleine Zeichnung darüber.
- Jede Bewegung ist unterbrechbar: neue Eingabe beendet die alte. Alles geht per Tastatur.
- Ausnahme README-Animation: Schleife von 12 s, weil ein GIF nichts anderes kann; ruhige Überblendungen, kein Blinken. Regeln in `docs/assets/hero/README.md`.

## Haptik

- `navigator.vibrate` nur nach echtem Antippen (`pointerType === 'touch'`), nie beim Scrollen, Laden oder per Tastatur: Befehl wählen 8 ms, Kopieren 12 ms, Lösung öffnen zwei Impulse (`[14, 70, 14]`; auch beim Befehl `kurz`, weil er die Lösung öffnet). Sonst nirgends.
- Safari auf dem iPhone kennt die Schnittstelle nicht. Haptik ist deshalb nie die einzige Rückmeldung; jede hat eine sichtbare Entsprechung.
- Bei reduzierter Bewegung keine Haptik.
- Prüfen lässt sie sich nur auf einem echten Android-Gerät.

## Texte

Deutsch als Ausgangssprache, kurz, aus Sicht der Besucher und positiv formuliert. Version nur dort, wo sie gebraucht wird (Download, Einrichten, FAQ, strukturierte Daten), nicht in Bildern. Fächer immer vollständig: Physik, Mathe, E-Technik, Technische Mechanik. Studienbezug „Studium“, nicht „erstes Studienjahr“.

## Nicht verwenden

Externe CDNs und Tracking, farbige Verlaufsflächen, mehr als ein Akzentton, dekorative Stockbilder, Rohcode-Formeln, Wirksamkeitsversprechen, Versionsnummern in Bildern.
