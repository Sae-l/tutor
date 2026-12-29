---
title: Die Website erklärt
tags: [tutor, website]
updated: 2026-12-29
---

# Die Website

← [[00 Startseite]] · [[09 Besucher und Inhalte]]

Die README verweist auf die [Tutor-Website](https://sae-l.github.io/tutor/). Maßgebliche lokale Quelle ist seit 2026-10-30 `tutor/site/` (Vorlage und Texte je Seitensprache), aus der `build.py` die Datei `tutor/docs/index.html` erzeugt; nicht die separate Kopie `landing/index.html`. `CLAUDE.md` beschreibt GitHub Pages aus `main` und `/docs`. Beim erneuten HTTPS-Abruf am 2026-10-16 antwortete die Website mit **HTTP 200**; der HTML-Text entspricht nach Vereinheitlichung von CRLF/LF der lokalen Quelle. Das bestätigt den ausgelieferten Text, nicht Darstellung oder Interaktion im Browser. Die Pages-Konfigurations-API antwortete ohne Anmeldung mit 404; daraus wird kein fehlendes Deployment abgeleitet.

## Zweck und Inhalte

Die statische Seite erklärt den Tutor und bietet Downloads. Sie betreibt keinen Chat und führt Tutor nicht im Browser aus. Das Lernen findet nach der Einrichtung auf einer KI-Plattform statt.

| Abschnitt der Quelle | Nutzen für Besucher |
|---|---|
| Einstieg und Download | Zweck, Zielgruppe (Studium allgemein) und Version; neben dem Download der Sprung zur Einrichtung; Downloadlink immer auf das neueste Release; Kennzahlen 23 Arbeiten, 11 Modi, 6 Erklärsprachen, 0 € / MIT; Veröffentlichung separat prüfen. |
| Schrittweise Hilfe | Flowchart „Verstanden?“ mit den Wegen check sowie tipp → voll → kurz, darunter die vier Stufen als Liste und ein fest hinterlegtes Beispiel „Probier es aus“: die Autoaufgabe aus U12/U13 (aus der Ruhe in 8,0 s auf 24 m/s) mit `erklär`, `tipp`, `voll` (Bremsweg-Beispiel 160 m) und `kurz` (96 m), Formeln als MathML, Lösung nur unter `kurz`. |
| Skizze | Freikörperbild (Klotz auf der Ebene, 30°) und Schaltplan (12 V, 100 Ω, 200 Ω) zeichnen sich in Schritten; ohne JavaScript fertig sichtbar. |
| 11 Modi | Befehle vergleichen und auswählen. |
| Sprachbeispiel | Fest hinterlegtes Beispiel in de/ar/tr/fr/en/fa mit deutschen Fachbegriffen. |
| Forschung | 23 Arbeiten und 7 Metaanalysen aus [[13 Quellen und Nachweise]] und `docs/planung/`; Kestin et al. 2025 als Leitbefund (mehr als doppelter Lernzuwachs, 49 statt 60 Minuten; Volltext auf PMC am 2026-10-28 gelesen), Bastani et al. 2025 (Feldexperiment mit drei Gruppen) als Begründung des Lösungsschutzes, drei Effektgrößen (Wisniewski 2020, Bisra 2018, Barbieri 2023), sechs Prinzipien mit Tutor-Regel; die Seite spricht von belegten Prinzipien, nicht von einer nachgewiesenen Wirkung des Tutors. |
| Vergleich | Chat ohne Lernmodus, Lernmodi der Anbieter und Tutor in acht Zeilen; Stand Oktober 2026 nach Anbieterangaben, nicht gegen aktuelle Anbieterseiten geprüft. |
| Zweiter Aufruf | Download und Sprung zur Einrichtung nach dem Vergleich. |
| Einrichtung | Claude Skill und experimentelle ChatGPT-/Gemini-Wege, letztere eingeklappt; seit 2026-10-20 Gemini-Skill mit `tutor-skill.zip`, Gem als auslaufend gekennzeichnet. |
| Häufige Fragen | Zehn Fragen, zuerst aus Besuchersicht: Aufgaben und Fächer, Kosten, Handy, Kurspaket, ADHS-Gestaltung, Neuerungen der aktuellen Version; danach Fehlerhilfe, Formeldarstellung je Plattform und Aktualisierung. |
| Fußbereich | Marke mit PayPal-Unterstützung, GitHub (Quellcode, Probleme und Wünsche, Changelog, Bauweise statt früherem Abschnitt „Unter der Haube“, Wissensbasis), Über mich (LinkedIn, Instagram), Datenschutz; Abschlusszeile mit MIT-Lizenz und Version. |

## Gestaltung seit 2026-10-19

```mermaid
flowchart TD
    N["Fester Kopf mit Lesefortschritt und aktivem Abschnitt"] --> H["Einstieg: Ball fliegt einmal die Wurfparabel"]
    H --> A["Ablauf: Punkt wandert, ja oder nein wählt den Weg"]
    A --> K["Skizze: Freikörperbild und Schaltplan in Schritten"] --> M["11 Modi"] --> S["Sprachbeispiel"] --> R["Forschung"] --> V["Vergleich"]
    V --> C["Zweiter Download-Aufruf"] --> E["Einrichten"] --> F["Fragen mit Reifegrad"]
```

- Hell- und Dunkelmodus folgen der Systemeinstellung; Farben stehen als CSS-Variablen in `:root`, Inline-SVGs nutzen dieselben Variablen.
- Bewegung erklärt Physik oder bestätigt eine Eingabe, nur mit `transform`, `opacity` und Strichlänge; keine Endlosschleifen. `prefers-reduced-motion` und fehlendes JavaScript zeigen alles sofort und vollständig. Haptik nur auf Android nach Antippen. Regeln: `docs/DESIGN.md`.
- Neu: Sprunglink zum Inhalt, Favicon als Daten-URI, Open-Graph-Angaben. Weiterhin keine externen Schriften oder Skripte.
- Die README zeigt eine 12-Sekunden-Animation (erklär → tipp → check, `docs/assets/hero-light.gif`, `hero-dark.gif`) und zwei Mermaid-Flowcharts. Quelle `docs/assets/hero/hero.html`, erzeugt mit `docs/assets/hero/render.mjs`; dasselbe Skript schreibt das Vorschaubild `hero-light.png` (og:image) und mit dem Zusatz `en` die englischen Fassungen für `README.en.md` und `/en/`. Ablauf, Werkzeuge, Inhaltsregeln und Begründung: `docs/assets/hero/README.md`.
- Geprüft: lokale Darstellung in Chrome (hell, dunkel, reduzierte Bewegung, schmale Ansicht) und Strukturtests. Nicht geprüft: das veröffentlichte GitHub-Pages-Deployment.

## Technische Funktionsweise

- HTML, CSS und JavaScript in einer Seite; lokale WOFF2-Schriften und OFL-Lizenzen unter `docs/fonts/`.
- JavaScript wechselt vordefinierte Sprachbeispiele, setzt `lang` und für Arabisch/Persisch `dir` und erzeugt Fachbegriffstabellen mit DOM-Funktionen und `textContent`.
- Unter 768 px bleibt das Abschnittsmenü als wischbare Zeile sichtbar; die Vergleichstabelle zeigt dort Chat und Lernmodi nebeneinander und den Tutor darunter in voller Breite (seit 2026-12-28). Lokal bei 320, 375, 820 und 1280 px ohne seitlichen Überlauf geprüft (2026-10-28), nicht auf echten Geräten.
- Kopierknöpfe verwenden `navigator.clipboard` und zeigen einen Fehlerzustand an. `IntersectionObserver` startet nur Ablauf und Skizzen; ohne ihn sind sie fertig gezeichnet.
- Im geprüften Quelltext wurden keine `fetch`-Aufrufe, externen Trackingskripte oder Uploadformulare gefunden. Das ist eine Quelltextbeobachtung, kein Mitschnitt des tatsächlichen Netzwerkverkehrs. GitHub-Hosting und externe Links haben einen eigenen Datenschutzkontext.

## Dokumentierter Synchronisationsbedarf

In rc.3 nennt die Website **30 Modusfälle, 33 Grenzfälle und 12 Schutzregressionen**, verlinkt den öffentlichen Vault und bewahrt den Status „nicht abgenommen“. Die frühere Abweichung 32/33 ist damit in der Quelle korrigiert. Deployment und tatsächlich gelieferte Dateien separat prüfen; historische Live-Nachweise bleiben datiert.

## Seitensprachen (2026-10-30, Map #96)

Die Seite gibt es in de (`/tutor/`), en, tr, fr, ar und fa (`/tutor/<lang>/`), alle aus derselben Vorlage. Der Sprachknopf rechts in der Kopfzeile öffnet einen Dialog mit allen Seitensprachen und nimmt den Abschnitt mit; ar und fa sind ganz gespiegelt, MathML und Code bleiben LTR. `build.py` setzt je Sprache Schriftpfade, `canonical`, `og:url`, JSON-LD-`url` und `hreflang`. Wie im Produkt bleiben im Beispiel die Überschriften der Tutor-Antwort, der Aufgabentext und die Klausur-Lösung deutsch. Ein Test vergleicht HTML-Struktur und Zahlen jeder Sprache mit Deutsch. `node site/screenshots.mjs` fand am 2026-10-30 bei 375, 1024 und 1280 px, hell und dunkel, in keiner Sprache seitlichen Überlauf (lokale Vorschau, nicht auf Geräten). Übersetzt von Claude und von Claude geprüft (#101, keine Muttersprachprüfung); seit 2026-10-30 live, alle sechs URLs mit HTTP 200, eigenem `canonical` und `hreflang` geprüft. Regeln: `docs/DESIGN.md`, Abschnitt „Seitensprachen und Leserichtung“.

## Überarbeitung vom 2026-12-28

Prüfung und Verbesserung mit dem Skill Design Director; dessen Plan wählte den installierten Skill `impeccable`. Gestaltung nach `docs/DESIGN.md` beibehalten: Dessen Vorgaben haben Vorrang vor den Skill-Regeln gegen Kicker, Kennzahlenreihe und Karoraster.

- Behoben: arabische und persische Seite (Reihenfolge der Einrichtungsschritte, Versionsnummer, deutsche Satzzeichen, Richtung des Flowcharts, Fettschnitt), fehlende Grafikteile bei reduzierter Bewegung und beim Drucken, Größe der Quellenangaben. Einzelheiten im CHANGELOG.
- Neu: Weg zur Einrichtung im Titel, Vergleich am Handy lesbar, eigene Matheschrift, kürzere Antwort zu „Was ist neu“.
- Geprüft in Chromium, lokale Vorschau: `site/screenshots.mjs` ohne Befund in 36 Kombinationen, `axe-core` ohne Verstoß in sechs Sprachen bei 1280 px hell und 375 px dunkel, Lighthouse für `/ar/` 97/100/100/100 (vorher 98/100/100/100). Nicht geprüft: echte Geräte, Safari, Firefox, Vorleseprogramme, arabische und persische Texte durch Muttersprachler.

## Bewegung und Haptik (2026-12-28)

Auftrag des Maintainers, umgesetzt mit Design Director (nur Planung) und `impeccable` (Leitfaden für Bewegung als Checkliste, automatischer Detektor; ohne dessen unabhängige Bewegungsprüfung). Der von Design Director gewählte Spezialist „Emil Kowalski Skills“ war nicht installiert.

- Geprüft in Chromium, lokale Vorschau: `site/screenshots.mjs` ohne Befund; `axe-core` ohne Verstoß in sechs Sprachen (hell, dunkel, reduziert); bei vierfach gedrosselter CPU in de und ar kein Bild über 34 ms; Layoutsprünge (CLS) 0.
- Nicht geprüft: Haptik auf einem Android-Gerät, Safari, Firefox, Vorleseprogramme, Muttersprachprüfung der neuen Texte.

## Website später ändern

1. Texte in `site/i18n/*.json`, Aufbau in `site/index.template.html` ändern, dann `python build.py`. Eine Übersetzung ändert nur Text: `build.py` bricht ab, wenn Schlüssel, HTML-Tags, Links oder `{{version}}` von `de.json` abweichen; Deutsch als Besuchersprache und die vorhandenen Sprachbeispiele erhalten.
2. Version, Paketlinks, Moduszahl und Prüfstatus mit README und Protokollen abgleichen.
3. Mobilansicht, Tastaturbedienung, Kontrast, Kopieren, Links und RTL prüfen, am einfachsten mit `node site/screenshots.mjs`. Neue Texte in alle sechs Sprachdateien eintragen. Beim Sprachwechsel müssen deutsche Überschriften erhalten bleiben.
4. Nach dem Deployment die tatsächliche Website prüfen. Eine lokale Vorschau belegt kein erfolgreiches GitHub-Pages-Deployment.

Diese Notiz erklärt und bewertet die Quelle. Website und Deployment wurden durch die Vault-Aktualisierung nicht geändert. HTTP-Ergebnis und Vergleichshashes stehen in [[Live-Nachweise.json|Live-Nachweise.json]]; eine neue Browser-, Mobil- oder Barrierefreiheitsprüfung fand nicht statt.
