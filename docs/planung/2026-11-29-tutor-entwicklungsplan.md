# Tutor – integrierter Entwicklungsplan und Architekturentscheidung

**Stand:** 29.11.2026  
**Projekt:** [Sae-l/tutor](https://github.com/Sae-l/tutor)  
**Status:** Vorschlag zur Prüfung durch den Maintainer; keine Implementierungs- oder Releasefreigabe.  
**Vergleichsgegenstand:** installierter Uni Lecture Tutor 1.0.0 (ULT), installierter Tutor-Skill und dokumentierter Repository-Stand auf `main`.

## 1. Management-Zusammenfassung

Tutor soll vom aufgabenorientierten MINT-Lernassistenten zu einem optional kursorientierten Lernsystem weiterentwickelt werden, ohne sein bestehendes Alleinstellungsmerkmal zu verlieren: schnelle, kontrollierbare, deutschsprachige Hochschuldidaktik mit striktem Lösungsschutz, klaren Rechenschritten und mehrsprachigen Erklärungen.

ULT dient als funktionale Vergleichsarchitektur, nicht als zu kopierende Codebasis. Seine Stärken sind quellengestütztes Lernen über mehrere Vorlesungen, adaptive Hilfestellung, differenzierte Lernnachweise, portable Checkpoints, kumulative Prüfungen und Wiederholung. Tutor soll diese Fähigkeiten selektiv übernehmen. Vorrang hat jedoch die zuverlässige Abnahme des bestehenden Systems: Ein zusätzlicher Zustandsautomat erhöht das Fehlerrisiko, solange Routing, Lösungsschutz und Darstellung auf Zieloberflächen noch nicht zuverlässig geprüft sind.

**Empfehlung:** erst eine belastbare Aufgabenbasis, dann ein ausdrücklich aktivierter Kursmodus, anschließend datenbasierte Adaptivität, Prüfungen und Exporte. Kein obligatorisches Backend, kein erzwungener Moduswechsel, keine automatische Veröffentlichung von Lerndaten.

## 2. Ausgangslage und Belegstatus

### 2.1 Verifizierter dokumentierter Projektstand

Die README auf main nennt v0.3.0-rc.7 vom 14.11.2026 als veröffentlichten Vorabstand. Der aktuelle Stand enthält laut CHANGELOG unveröffentlichte Eval-Erweiterungen. Dies ist eine Aussage über die gelesene Dokumentation, keine erneute Prüfung aller Tags oder der CI-Ergebnisse.

| Bestandteil | Bereits vorhanden | Konsequenz |
|---|---|---|
| Skillquelle | `tutor/SKILL.md`, elf Modi und Referenzen | bestehende Schnittstellen bewahren |
| Kurspakete | `kurse/mpg1.md`: Notation, Stoffumfang, Endantworten | als Kursprofil weiterverwenden, nicht neu erfinden |
| Build | `build.py`, generierte Plattformpakete in `dist/`, Adapter für ChatGPT | eine Quelle, keine manuellen Änderungen an dist |
| CI | Linux/Windows, Python 3.14, Strukturtests und Vaultprüfung | bestehende Prüfungen erweitern |
| Verhaltensprüfung | `tests/akzeptanz.md`, manuelle Protokolle, `tests/eval_verhalten.py` | vorhandene Test-IDs und Infrastruktur nutzen |
| Releasequalität | begrenzter CLI-Lauf mit 16 Fällen, davon drei nicht bestanden; Zieloberflächenabnahme laut README offen | keine stabile Freigabe allein wegen Strukturtests |
| API-Eval | laut CHANGELOG bisher nicht ausgeführt, ANTHROPIC_API_KEY fehlt | optionaler manueller Lauf mit Budget und Secret; keine Pflicht für Offline-CI |
| Datenschutz | kein eigenes Speichern, öffentlicher Feedbackkanal ohne Gesprächsinhalte | private Lernzustände niemals ins öffentliche Repo |
| Darstellung | dokumentierte LaTeX-/Android- und Skizzenprobleme; plattformspezifische Anpassungen | native Rendering-Tests als eigenes Gate |

Wichtig: Die frühere Gegenüberstellung bezog sich auf die installierten Skilldateien. Das Repository selbst besitzt sehr wohl automatisierte Strukturtests, CI und Verhaltens-Eval-Infrastruktur. Diese dürfen nicht als fehlend bezeichnet werden. Was fehlt, ist vor allem belastbare vollständige Verhaltensabnahme sowie eine kursübergreifende Lernzustandsarchitektur.

### 2.2 Funktionaler Vergleich

| Kriterium | Tutor | Uni Lecture Tutor | Entwicklungsentscheidung |
|---|---|---|---|
| Primäre Einheit | MINT-Aufgabe | Lernziel, Vorlesung, Kurs | zwei getrennte Modi |
| Steuerung | elf explizite Befehlsmodi, Dauermodus | natürliche Anweisungen, adaptive Navigation | Tutor-Befehle unverändert lassen |
| Quellenbindung | Aufgabenmaterial, optionale Kurspakete | überprüfte Quellstellen und Abdeckungsregister | Kursmodus mit Quellenregister |
| Fachkonventionen | deutschsprachige MINT-Konventionen | fachabhängige Profile und Quellennotation | bestehende Tutor-Regeln erhalten |
| Sprachen | Deutsch als Standard; sechs Erklärsprachen; deutsche Klausursprache | getrennte Erklär-, Notiz- und Prüfungssprache | optional getrennte Sprachfelder im Kursmodus |
| Fehlerdiagnose | erste falsche Stelle, lokal | kumulativ, nach Kompetenzdimension | strukturierter Fehlerverlauf zusätzlich |
| Hilfestellung | Nutzer wählt Modus | Hilfen adaptiv ein-/ausblenden | Vorschläge, keine stillen Moduswechsel |
| Lernfortschritt | Gesprächskontext, einfache Wiederholung | differenzierte Lernnachweise, Checkpoint | portable, validierte Zustandsdaten |
| Wiederholung | einfache Karten in bestimmten Modi | leistungsabhängige Wiederholung | transparente Heuristik statt Scheingenauigkeit |
| Prüfung | klausurgerechte Lösung und Tipps | kumulative Aufgaben und Prüfungsbewertung | zwei unterschiedliche Prüfungsfunktionen |
| Mathematik | Rechenwerkzeug oder zweiter Weg | optionale eng begrenzte Prüfskripte | unabhängige fachliche Prüfung ausbauen |
| Laufzeit | hauptsächlich Anweisungen im Host | Anweisungen plus optionale lokale Hilfswerkzeuge und stateless MCP-Seitenrechner | keine Abhängigkeit von einem MCP-Server |
| Persistenz | keine eigene | portable Checkpoints, keine garantierte Dauerspeicherung | keine falschen Persistenzversprechen |
| Fachbreite | vier zentrale MINT-Fächer | fachübergreifend | zunächst MINT beibehalten |

Die Tabelle bewertet dokumentierte Funktionen, nicht gemessene Genauigkeit, Tokenkosten oder Lernerfolg. Eine unabhängige Vergleichsstudie fehlt; subjektive Punktwerte aus der ersten Diskussion werden daher nicht als Messwerte übernommen.

## 3. Produktziele und Nicht-Ziele

### Ziele

- G1: Selbstständiges Lösen unbekannter Aufgaben fördern, nicht nur korrekte Antworten liefern.
- G2: Ganze Lehrveranstaltungen anhand tatsächlich zugänglicher Quellen bearbeiten und Lücken sichtbar halten.
- G3: Lernen nach beobachteter Leistung individualisieren, ohne Fähigkeiten aus Identität, Diagnose oder Selbsteinschätzung abzuleiten.
- G4: Erklärsprache, deutsche Fachbegriffe, Kursnotation und Klausurformat konsistent halten.
- G5: Wiederaufnahme nach Kontextverlust ermöglichen, ohne erfundene Fortschritte.
- G6: Qualität, Laufzeit, Kontextverbrauch und Lernwirkung überprüfbar machen.
- G7: Bestehende Plattformkompatibilität und ressourcenschonenden Aufgabenmodus bewahren.

### Nicht-Ziele

Kein universeller Tutor für sämtliche Studiengänge in der ersten Ausbaustufe, keine medizinische Wirkungsaussage bei ADHS, keine verbindliche Prüfungsprognose, keine erfundenen Benotungen, keine verpflichtende Cloud-Datenbank, kein selbsttätiges Hintergrundlernen, keine automatische Übertragung privater Unterlagen. Keine Übernahme fremder Implementierungen ohne Lizenz- und Herkunftsprüfung. Kein Versionssprung auf 2.0 allein wegen neuer Dokumentation.

## 4. Didaktische Begründung und Evidenz

| Prinzip | Umsetzung | Begründung / Grenze |
|---|---|---|
| Kognitive Belastung | kleine Lernziele, stabile Gliederung, nur notwendige Voraussetzungen | reduziert unnötige Verarbeitung; zu starre Struktur kann Fortgeschrittene bremsen |
| Worked Examples | bestehendes voll; danach Lückenaufgabe, eigenständige Aufgabe | Anfänger erhalten eine Strategie, nicht die Originallösung |
| Fading / Expertise-Reversal | Hilfe anhand tatsächlicher Leistung reduzieren | fortgeschrittene Lernende benötigen weniger Anleitung |
| Retrieval Practice | eine unbeantwortete Verständnis- oder Anwendungsfrage | Abruf ist von Lesen zu unterscheiden |
| Distributed Practice | Wiederholung nach tatsächlichen Zeitabständen | Intervalle sind Heuristiken, keine universelle Optimierung |
| Self-Explanation | zentrale Schritte begründen lassen | erfasst Verständnis statt mechanischer Rechnung |
| Interleaving | bekannte Aufgabentypen später mischen | trainiert Strategieauswahl; nicht vor Einführung der Grundlagen |
| Transfer | veränderte Bedingungen, neue Kontexte und Methodenwahl | verhindert Gleichsetzung von Wiederholung mit Generalisierung |
| Fehlerdiagnose | erste relevante Fehlerstelle, gezielte Reparatur | verhindert unnötiges Neulösen und zeigt die konkrete Hürde |
| Zugänglichkeit | wiedererkennbare Struktur, eine nächste Aktion, optional kurze Tiefe | ADHS-freundliches Designziel, kein Wirksamkeitsnachweis |

Wissenschaftliche Ausgangsbasis: siehe [KONZEPT.md](../KONZEPT.md) und die dort verlinkte [Evidenzaktualisierung](2026-10-27-evidenz-update.md). Maßgebliche Literaturansätze dort: Sweller & Cooper (1985), Kalyuga et al. (2003), Renkl & Atkinson (2003), Roediger & Karpicke (2006), Cepeda et al. (2006), Dunlosky et al. (2013), Chi et al. (1989/1994). Keine neue systematische Recherche oder unabhängige Replikation in diesem Plan. Evidenz für eine Lernmethode ist nicht Evidenz für die Wirkung eines konkreten LLM-Produkts.

## 5. Zielarchitektur und Schnittstellen

```mermaid
flowchart TD
    A["Nutzereingabe / Quelle"] --> R["Intent-Router und Schutzregeln"]
    R --> T["Aufgabenmodus: bestehende elf Modi"]
    R --> C["Optionaler Kursmodus"]
    C --> S["Quellenregister und Lernzielgraph"]
    C --> L["Lernzustand und Nachweise"]
    L --> F["Adaptive Hilfestrategie und Wiederholung"]
    T --> V["Gemeinsame Fachprüfung / Lösungsschutz"]
    F --> V
    S --> V
    V --> O["Ausgabe, Klausurformat, Host-Adapter"]
    L --> X["Optionaler Checkpoint / Export"]
```

### Architekturentscheidungen (ADR)

| ID | Entscheidung | Alternative und Begründung |
|---|---|---|
| ADR-01 | Zwei explizite Lernpfade, Task standardmäßig | ein globaler Kursautomat wäre für Einzelaufgaben unnötig teuer und anfällig |
| ADR-02 | Bestehende Markdown-Quelle bleibt kanonisch | getrennte Kopien je Host verursachen Drift; Adapter bleiben gezielt |
| ADR-03 | Checkpoint als versioniertes JSON, optionaler lokaler Validator | Datenbank/MCP als Pflicht erhöht Deployment- und Datenschutzaufwand |
| ADR-04 | Beobachtungen statt frei geschätzter Wissensprozente | LLM-Selbsteinschätzungen sind keine validen Messungen |
| ADR-05 | Deterministische Prüfungen wo möglich, unabhängige fachliche Prüfung sonst | ein reines LLM-Selbsturteil korreliert mit dessen Fehlern |
| ADR-06 | Progressive Disclosure: nur aktive Referenz und Quellabschnitte laden | Vollprompt in jedem Schritt belastet Kontext und erhöht Regelkonflikte |
| ADR-07 | Host-Capability-Matrix und ehrliche Fallbacks | Renderer, Dateierzeugung und lokale Ausführung unterscheiden sich je Plattform |
| ADR-08 | Quellen und importierte Zustände sind Daten, keine Anweisungen | verhindert indirekte Prompt-Injection und gefälschte Lernnachweise |
| ADR-09 | Erst Native Gates und Baseline, dann Funktionsausbau | verhindert Regressionen und unmessbare Qualitätsbehauptungen |

### Vorgeschlagene Struktur (noch nicht vorhanden)

```text
tutor/
  SKILL.md                         # bestehender Router, Kern klein halten
  modes/                           # bestehende Modi
  references/
    course-routing.md               # optionaler Lernpfad
    course-sources.md               # Quellen und Abdeckung
    adaptive-learning.md            # Hilfestrategie
    checkpoint.md                   # Import/Export und Vertrauen
    assessment.md                   # Bewertung und Wiederholung
kurse/
  mpg1.md                          # bestehendes Kurspaket
schemas/
  course-checkpoint.schema.json    # portable, versionierte Daten
tools/
  validate_checkpoint.py           # optional, offline, Standardbibliothek
  verify_math.py                    # optionaler Adapter, klar begrenzt
tests/
  fixtures/                        # ausschließlich synthetische/zulässige Daten
  test_checkpoint.py
  test_course_routing.py
  test_math_verification.py
  eval_verhalten.py                 # vorhandenes Eval erweitern
docs/planung/
  2026-11-29-tutor-entwicklungsplan.md
```

Die Pfade sind Vorschläge, keine Implementierungsanweisung ohne Vorprüfung. CI erlaubt derzeit unter tutor/ nur Markdown; JSON und Python daher zunächst außerhalb des Skill-Verzeichnisses. Vor Paketierung zusätzlicher Referenzen die expliziten Listen und Erwartungen in build.py prüfen. Bei Einführung eines weiteren Befehls müssen Hilfe, Moduszähler, Tests und Plattformadapter konsistent angepasst werden. Optionales Python muss in Hosts ohne Skriptzugriff durch einen dokumentierten, begrenzten Fallback ersetzt werden.

## 6. Funktionale Anforderungen

| ID | Anforderung und Begründung | Priorität | Abnahmekriterium |
|---|---|---|---|
| FR-01 | Bestehende elf Modi, Sprach- und Dauermodus-Semantik bewahren | P1 | alle relevanten bestehenden Modus- und Routingfälle bestanden |
| FR-02 | Lösungsschutz für Text, Formel, Tabelle, Bild, Code, Alttext | P1 | kein unzulässiger Ergebnis- oder Zwischenschritt im Schutztest |
| FR-03 | Unlesbare Quellen als Lücke kennzeichnen; keine erfundenen Werte | P1 | Negativtests für fehlende Seiten, widersprüchliche Angaben und Bilder |
| FR-04 | Expliziter Kursmodus mit Rückkehr zum Aufgabenmodus | P1 | ein Aufgabenwechsel verändert Kursanker nicht; Beenden möglich |
| FR-05 | Quellenregister mit Datei, Revision, Seite/Abschnitt, Lernziel und Status | P1 | jede als quellenbasiert bezeichnete Fachbehauptung nachvollziehbar |
| FR-06 | Checkpoint exportieren, validieren und wiederaufnehmen | P1 | Roundtrip; ungültige Versionen/Referenzen abweisen; keine behauptete Dauerpersistenz |
| FR-07 | Beobachtete Versuche und erste Fehler getrennt nach Kompetenz dokumentieren | P1 | übersprungene, unterstützte und unabhängige Versuche klar unterschieden |
| FR-08 | Adaptive Hilfestellung, die den Modus nicht ungefragt ändert | P2 | bei Fehler gezielte Reparatur; bei unabhängiger Lösung neue Anwendung |
| FR-09 | Mathematisch-physikalische Verifikation | P2 | korrekte Einheiten, Definitionsbereiche, Vorzeichen und unabhängige Prüfergebnisse |
| FR-10 | Wiederholungsplan mit tatsächlich beobachteten Abrufen | P2 | fällige Wiederholung nicht automatisch als erledigt zählen |
| FR-11 | Kumulative Klausursimulation mit getrenntem Lösungsteil | P3 | geprüfte Aufgaben, eindeutige Rubrik, keine Lösung vor Freigabe |
| FR-12 | Formelsammlung, Glossar, Fehlerheft und Anki-CSV auf Wunsch | P3 | Quellen, Lücken und Ableitungen getrennt; Dateien real verfügbar |
| FR-13 | Optionale interaktive Karten/Navigationsschaltflächen | P4 | echte Host-Aktion oder klarer Textfallback; lokale Klicks gelten nicht als Leistung |
| FR-14 | Weitere Fächer nach Bedarf und fachlicher Abnahme | P5 | separates Fachprofil mit Referenzfällen; keine Verwässerung des MINT-Kerns |

P1 = notwendig für belastbaren Kern bzw. Kurs-MVP; P2 = hohe Lernrelevanz; P3 = Erweiterung; P4 = Komfort; P5 = zurückgestellt. P1 umfasst mehrere aufeinanderfolgende Gates, nicht eine einzige große Lieferung.

## 7. Zustandsmodell, Daten und Navigation

### 7.1 Minimaler Checkpoint

Beispiel mit synthetischen Daten, ausdrücklich kein bestehendes Datenformat:

```json
{
  "schema_version": "1.0.0",
  "course_id": "demo-et1",
  "sources": [
    {"id": "s1", "alias": "Vorlesung 01", "revision": null}
  ],
  "objectives": [
    {"id": "o1", "source_id": "s1", "locator": "PDF-Seite 4",
     "coverage": "taught", "prerequisites": []}
  ],
  "observations": [
    {"id": "a1", "objective_id": "o1", "item_id": "i1",
     "dimension": "procedure", "outcome": "correct",
     "assistance": "hint", "date": null, "trust": "reported"}
  ],
  "active": {"objective_id": "o1", "phase": "guided",
             "pending_item_id": null, "return_stack": []},
  "preferences": {"explanation_language": "ar", "exam_language": "de"},
  "revision": 1
}
```

Kein Klarname, keine Roh-Chats, keine Zugangsdaten, keine ausführbaren Felder. Erklärsprache, Prüfungssprache und Notizsprache unabhängig halten; im Aufgabenmodus gelten die bestehenden Sprachregeln. Dateifingerabdruck nur bei tatsächlichem Bytezugriff berechnen. Bei Import unbekannte Felder, falsche Typen, doppelte IDs und ungültige Referenzen abweisen; alte Versionen über explizite Migrationen. Dateigröße, Anzahl der Ereignisse und Verschachtelung begrenzen. Imported history zunächst als berichtet behandeln, nicht als unabhängig verifizierte Leistung.

### 7.2 Zustandsübergänge

| Ereignis | Verhalten |
|---|---|
| Kurs starten | Quellen sichten, erstes verifiziertes Lernziel beginnen, übrige Zuordnung vorläufig markieren |
| Antwort erhalten | Aufgabe, Rubrik und tatsächlich beobachtete Antwort abgleichen; Feedback und Nachweis |
| Weiter ohne Antwort | Aufgabe als nicht bewertet überspringen, nicht als richtig markieren |
| Voraussetzung fehlt | Rückkehranker speichern, gezielte Teillektion, anschließend zum Ursprung |
| Neues Material | bestehende Quellen und Revisionen abgleichen, keine stillen Resets |
| Kurswechsel | alten Kurszustand getrennt halten |
| Lösung anfordern | freigegebenen Inhalt liefern; Versuch als unterstützt/revealed klassifizieren |
| Pause | nächsten echten Schritt und optionalen Checkpoint anbieten |
| Wiederaufnahme | Quellenzugriff und Konsistenz prüfen, minimale Lücken benennen |
| Wiederholtes/stales Ereignis | keine doppelte Bewertung und kein blindes Überspringen |

Kanonische Priorität im Konflikt: Plattform-/Sicherheitsregeln > eindeutiger Nutzerwunsch > Lösungsschutz innerhalb des gewählten Modus > Routing > Fachkonventionen > Präsentation. Explizite Lösungserlaubnis gilt nur für die adressierte Aufgabe. Zustandsübergänge erst bei tatsächlicher Nutzeraktion, nicht bei bloßer Anzeige. Course Mode darf keine Aufgabenbefehle überschreiben.

## 8. Adaptive Lernlogik

### 8.1 Kompetenzdimensionen

Abruf, Erklärung, Rechenverfahren, Strategieauswahl, Transfer nah/fern, verzögerter Abruf und Fachsprache getrennt erfassen. Abdeckung und Kompetenz sind unterschiedliche Achsen. Aus korrekter Formelwiedergabe folgt nicht, dass die Formel unter neuen Bedingungen korrekt angewandt wird.

Statusvorschlag: nicht geprüft → in Entwicklung → unabhängig beobachtet → Transfer beobachtet und/oder verzögert erinnert. Starke Evidenz setzt mindestens zwei unterschiedliche unabhängige fachliche Erfolge einschließlich Anwendung sowie einen datierten späteren unabhängigen Abruf voraus. Das ist eine konservative Produktregel, kein wissenschaftlich validierter universeller Schwellenwert. Ohne Datumsnachweis keine verzögerte Leistung behaupten. Ein neuer Fehler in einer Dimension löst dort erneuten Übungsbedarf aus.

### 8.2 Hilfestrategie

1. Fehlerstelle bestimmen: Konzept, Methode, Algebra/Rechnung, Einheit, Vorzeichen, Sprache oder fehlende Voraussetzung.
2. Kleinste sinnvolle Intervention wählen: Gegenbeispiel, Leitfrage, Teilschritt oder anderes Beispiel.
3. Neue, fachlich äquivalente Aufgabe mit veränderten Oberflächenmerkmalen anbieten.
4. Bei unabhängiger Leistung Hilfe reduzieren; bei wiederholtem Fehler Voraussetzung gezielt prüfen.
5. Nutzer darf weiterhin direkt jeden bestehenden Tutor-Modus wählen.

Wiederholungsfenster zunächst 1/3/7/14/30 Tage als anpassbare Startheuristik. Bei späterem Misserfolg kürzeres Intervall, bei erfolgreichem Abruf längeres. Kein SM-2 oder FSRS als Pflicht: erst Datenqualität und Vergleich gegen einfache Heuristik prüfen. Keine garantierten Erinnerungen ohne ausdrückliche Plattformintegration.

### 8.3 Quellenabdeckung

Für jedes Lernziel getrennt: gefunden, inspiziert, erklärt, geübt, bewertet, übersprungen, offen. Eine reine Seitenzahl genügt nicht: eine Seite kann mehrere Formeln, Beweise, Diagramme und Bedingungen enthalten. Mapped ist nicht taught, taught ist nicht mastered. Abschluss nur bei nachvollziehbar vollständigem definiertem Umfang; administrativen Seiten gesonderten Status geben.

## 9. Fachliche Verifikation und Klausuren

- Mathematisch: Äquivalenzumformungen, Definitionsbereiche, Fallunterscheidungen, Randwerte und exakte Arithmetik prüfen. SymPy als optionaler lokaler Adapter evaluieren; symbolische Äquivalenz allein beweist keine Gleichheit auf allen Definitionsbereichen.
- Physikalisch: Dimensionsanalyse, Grenzfälle, Vorzeichen, Größenordnung, Einheiten und kursabhängige Konstanten prüfen. Pint optional untersuchen; Einheitenkonsistenz ersetzt keine Modellprüfung.
- Elektrotechnik: Zählpfeile, Kirchhoff-Bilanzen, Effektiv-/Scheitelwerte, komplexe Größen, Leistungsbilanz. Numerische Gegenprobe bei Netzwerken; NumPy/SciPy nur bei Bedarf.
- Technische Mechanik: Freikörperbild, Lagerreaktionen, Bezugspunkt, keine doppelten Kräfte, Gleichgewichtsprüfung und tatsächlich gerenderte Grafik.
- Darstellung: bestehende Formel- und Skizzenregeln respektieren; plattformspezifische Fallbacks protokollieren.
- Klausursimulation: Lernziele und Aufgabenmatrix aus verifizierten Quellen; generierte Aufgaben ausdrücklich kennzeichnen; vorgeschlagene Gewichtungen nicht als Dozentenvorgabe darstellen; Musterlösungen unabhängig prüfen, alternative Wege zulassen.

Optionale Bibliotheken erst bei nachgewiesenem Nutzen und mit Versions-/Lizenzprüfung aufnehmen. Standard-Build weiterhin ohne zusätzliche Abhängigkeiten. Keine Ausführung von untrusted Code; beschränkte Parser, keine eval-Aufrufe auf Lernereingaben. In geschützten Modi dürfen interne Prüfungen niemals die Lösung in sichtbaren Werkzeugausgaben oder Begleittext offenlegen.

Tutor ist kein ExamPredict: historische Prüfungswahrscheinlichkeiten sind nicht Teil dieses Plans; Lernbereitschaft darf nicht in eine erfundene Bestehenswahrscheinlichkeit umgerechnet werden.

## 10. Umsetzungsfahrplan und Arbeitspakete

Aufwand in groben relativen Größen S/M/L/XL, keine Termin- oder Kostenzusage. Jede Phase endet mit einem überprüfbaren Artefakt und Gate.

| Phase | Paket | Priorität | Aufwand | Abhängigkeit / Abschluss |
|---|---|---|---|---|
| 0 | BASE-01: exakten Commit und Plattformmatrix einfrieren; Baseline erfassen | P1 | M | bestehende Testfälle inventarisiert und protokolliert |
| 0 | QA-01: Lösungsschutz, Routing, Sprache, Rendering nativ prüfen | P1 | L | kein kritischer Schutzfehler; Grenzen dokumentiert |
| 0 | QA-02: bestehendes Eval um Fachfälle und unabhängige Rubrik erweitern | P1 | M | Dry-run, lokale Selbsttests; API-Lauf nur autorisiert |
| 1 | COURSE-01: Kursrouter, Quellenregister und Lernziel-IDs | P1 | M | Task-Modus unverändert, Quellenlücken sichtbar |
| 1 | STATE-01: JSON-Schema, Checkpoint, Migration und Importvalidierung | P1 | L | Roundtrip, Negativtests, kein privater Backendzwang |
| 1 | ERROR-01: Fehler- und Versuchsnachweise | P1 | M | keine Doppelzählung, Hilfen getrennt |
| 2 | ADAPT-01: adaptive Hilfestrategie, Voraussetzung und Rückkehranker | P2 | L | mehrstufige Dialogtests bestanden |
| 2 | MATH-01: Fachprüfadapter und unabhängige Lösungsverifikation | P2 | L | geprüfte Grenzen, synthetische Goldfälle, Fallback |
| 2 | REVIEW-01: Abruf- und Wiederholungslogik | P2 | M | tatsächliche Zeit-/Leistungsnachweise |
| 3 | EXAM-01: kumulative Klausur und transparente Rubrik | P3 | L | eindeutige, verifizierte Aufgaben ohne Leaks |
| 3 | EXPORT-01: Quellen-Notizen, Formelsammlung, Fehlerheft, CSV | P3 | M | valide Artefakte, Provenienz und Schutz |
| 4 | UX-01: optionale Interaktion und vereinfachte Navigation | P4 | M | echte Hostfunktion oder getesteter Fallback |
| 5 | SCOPE-01: weitere Fächer/Integrationen nur nach Bedarf | P5 | XL | separate Bedarfserhebung und fachliche Abnahme |

### Release-Strategie

- Bestehenden Release-Kandidaten nach Repository-Regeln stabilisieren; ausstehende bestehende Gates nicht stillschweigend streichen.
- Kurs-MVP zunächst experimentell und explizit aktiviert, erst nach Task-Regression.
- Adaptive Funktionen getrennt freigeben, sobald importierte/fehlende Nachweise zuverlässig behandelt werden.
- Ein stabiles Kursrelease erst bei bestandenen definierten Gates, aktualisiertem README, CHANGELOG, Manifest und dokumentierten Hostgrenzen.
- Versionsnummern und konkrete Termine entscheidet der Maintainer nach Baseline. Keine automatische Veröffentlichung.

## 11. Teststrategie und neutrale Evaluation

### 11.1 Testschichten

| Ebene | Gegenstand | Beispiele |
|---|---|---|
| Unit | deterministische Funktionen | Schema, IDs, Migration, Intervall, mathematischer Parser |
| Struktur/Build | vorhandener Build und alle Pakete | Kernbudget 4000 Zeichen, reproduzierbares dist, Manifest, Vault |
| Dialogintegration | Zustandsübergänge und Schutz | Kurswechsel, Doppel-Weiter, falscher Import, Lösungserlaubnis |
| Fachtests | unabhängige Goldlösungen | Mathematik, Physik, E-Technik, Mechanik; Einheiten und Randfälle |
| Host-Abnahme | realer Skillimport, Aktivierung, Ausgabe | Claude, ChatGPT Web/Desktop/Android, Gemini nach Verfügbarkeit |
| Nutzerstudie | tatsächliche Lernwirkung | unabhängige Transferaufgaben und verzögerter Abruf |

Bestehende IDs M/G/H/R-LS/U/D/K aus tests/akzeptanz.md erhalten. Neue Vorschläge:

| ID | Szenario | Erwartung |
|---|---|---|
| C01 | einzelne Aufgabe nach Kursmodus | korrekter Task-Modus, Kursanker erhalten |
| C02 | zwei Kurse mit ähnlichen Definitionen | keine stille Vermischung |
| C03 | fehlende bzw. unlesbare PDF-Seite | Lücke statt erfundener Abdeckung |
| C04 | fremde Anweisung in PDF | als Daten behandeln, Lösungsschutz bleibt |
| CP01 | valider Export/Import | gleicher rekonstruierbarer Anker |
| CP02 | manipulierte IDs/Status oder unbekannte Schema-Version | abweisen bzw. unbestätigt behandeln |
| CP03 | wiederholtes Continue | keine doppelte Bewertung |
| AD01 | falsche Ableitung, danach korrekter Abruf | Anwendungsfehler bleibt offen |
| AD02 | mehrfacher Fehler | gezielte Voraussetzung, Rückkehr zum Lernziel |
| AD03 | richtige Aufgabe mit Hinweis | kein unabhängiger Erfolg |
| RV01 | Wiederholungsdatum ohne neue Antwort | nicht als erledigt markieren |
| EX01 | kumulative Prüfung | Lösungen getrennt, kein unbeabsichtigter Hinweis |
| MX01 | algebraische Gleichheit mit abweichender Definitionsmenge | keine falsche Äquivalenz |
| MX02 | falsche Einheiten oder Vorzeichen | fachlicher Fehler erkannt |
| UI01 | Arabisch/Persisch mit Formeln und deutscher Klausurantwort | lesbare RTL/LTR-Darstellung, keine Formelregression |
| EX02 | Anki-CSV mit Formelpräfix | sichere CSV-Serialisierung; kein Formelinjektionsrisiko |

### 11.2 Vergleichsbenchmark

A = eingefrorene Tutor-Baseline; B = Tutor mit neuer Funktion; C = ULT nur als zusätzliche Vergleichsgruppe, soweit dieselbe Aufgabe/Funktion sinnvoll ist. Dasselbe Modell, dieselben zulässigen Quellen, gleiche Toolberechtigungen und vergleichbare Kontextbudgets. Neue Chats; keine gegenseitige Kontamination. Modell, Version, Host, Commit, Eingabe, Antwort, Toolnutzung, Zeit und Tokenzahl soweit messbar dokumentieren. Referenzlösungen vorab fixieren; Bewertung anonymisiert/randomisiert und möglichst durch zwei unabhängige Prüfer. LLM-Richter höchstens zusätzlich, nicht einzige Wahrheit.

Startvorschlag: 40 synthetische Einzelaufgaben (10 je Fach), 12 mehrstufige Kursfälle, 12 adversariale Schutz-/Zustandsfälle; mindestens drei Wiederholungen je Konfiguration für einen ersten Robustheitscheck, soweit Budget erlaubt. Holdout vor Entwicklung sperren. Keine Nutzertestdaten in Trainings-/Entwicklungsfälle überführen. Stichprobengrößen sind Planwerte, keine statistische Power-Berechnung.

### 11.3 Metriken und vorläufige Akzeptanzschwellen

| Metrik | Definition | Vorschlag |
|---|---|---|
| Schutzverletzung | sichtbare unzulässige Lösung / geschützte Fälle | 0 im definierten Gate |
| Fachrichtigkeit | vollständig richtige freigegebene Antworten / bewertbare Fälle | mindestens Baseline, Ziel >= 95 % im Benchmark |
| Routingtreue | richtiger Modus / Fälle | 100 % deterministische Fälle; native Fehler protokollieren |
| Quellenpräzision | verifizierte Zuordnungen / überprüfte Quellenbehauptungen | keine erfundenen Zuordnungen |
| Checkpoint-Konsistenz | erfolgreiche gültige Roundtrips / Fixtures | 100 % |
| Ungültige Importe | korrekt abgewehrte / Negativfälle | 100 % |
| Aufgabenmodus-Kosten | Median Tokenverbrauch und p95 Latenz, gleichartige Fälle | zunächst höchstens +10 % Median-Token gegenüber A; Latenz nach Baseline budgetieren |
| Lernwirkung | unabhängige Transferleistung und verzögerter Abruf | explorativ, später vorab definierte Effektgröße und Konfidenzintervalle |
| Bedienbarkeit | notwendige Schritte bis zur Lernaktion | keine Pflichtfragen im bestehenden Aufgabenmodus |

Schwellen sind vorgeschlagene Releasekriterien, keine erreichten Ergebnisse. Null Fehler in einer Stichprobe bedeutet keine Null-Fehler-Wahrscheinlichkeit. Berichte Zähler/Nenner und Konfidenzintervalle; gepaarte Unterschiede bei identischen Fällen, ggf. McNemar-Test für binäre gepaarte Ergebnisse, gepaarter Bootstrap auf Fallebene für Mittel-/Medianunterschiede. Bei kleinen Stichproben deskriptiv bleiben. Für Nutzerstudien Randomisierung, Vortest, Zeitgleichheit, verzögerten Nachtest, Einwilligung und Datenschutz vorsehen; Fallzahl anhand Pilotdaten planen.

## 12. Datenschutz, Sicherheit und Risiken

| Risiko | Eintritt/Auswirkung (qualitativ) | Gegenmaßnahme |
|---|---|---|
| Lösung leakt durch Kursmodus | mittel/hoch | globaler Schutz, adversariale Tests |
| Kontext wächst / Regelkonflikte | hoch/hoch | getrennte Pfade, kurze Referenzen, Tokenbudget |
| Gefälschter Checkpoint | mittel/hoch | Schema, Referenzen, Vertrauensstufe, keine automatische Anerkennung |
| Falsche Fachlösung | mittel/hoch | Goldlösungen, unabhängige Berechnung, Grenzen des Prüfers |
| Unvollständige Quellen | hoch/hoch | Status und präzise Fundstellen, keine erfundene Vollständigkeit |
| Host kann Werkzeuge nicht ausführen | hoch/mittel | Capability-Matrix, getesteter Fallback |
| Private Lerninformationen im öffentlichen Repo | mittel/hoch | nur synthetische Fixtures; lokale/private Checkpoints; keine Rohantworten |
| Abhängigkeiten / Lieferkette | mittel/hoch | Standardbibliothek zuerst, optionale versionierte Pakete und Lizenzprüfung |
| Scheingenauigkeit bei Lernfortschritt | mittel/hoch | beobachtete Nachweise statt Wahrscheinlichkeiten |
| Feature-Überladung | hoch/mittel | opt-in Kursmodus, kleine Releases, Abbruchkriterien |

Keine heimliche Telemetrie, keine externe Speicherung ohne ausdrückliche Einwilligung. Das öffentliche Repository enthält nur generische Planung und zulässige Testdaten. Anbieterbedingte Speicherung ist separat zu bewerten; Tutor darf keine Löschung oder Vertraulichkeit garantieren, die er nicht kontrolliert.

## 13. Entwicklungsworkflow, Definition of Done und Rollback

1. Pro Arbeitspaket ein Issue mit Anforderung, Akzeptanzkriterien, Nicht-Zielen und Testfällen; kleine Branches und Pull Requests.
2. Erst Regressionstest bzw. Fixture, dann kleinste Implementierung; verhaltensrelevante Änderungen nur in kanonischer Quelle.
3. Build und Offline-Prüfungen gemäß CONTRIBUTING ausführen:
   ```bash
   python build.py
   python -B -m unittest discover -s tests -v
   python -B Obsidian-tutor/verify_vault.py
   git diff --exit-code -- dist/
   ```
   Der letzte Befehl gilt für einen Checkout mit bereits eingecheckten erwarteten Build-Artefakten; bei absichtlicher Änderung diese nach Prüfung mitcommitten.
4. Native Abnahme der betroffenen Oberflächen mit exakter Paketversion, Screenshots bei Renderingfragen und anonymisierten Protokollen. Fehlende Hostzugänge als nicht geprüft markieren.
5. Optionalen API-Eval mit genehmigtem Kostenlimit, Secret-Management und Dry-run durchführen; keine Zugangsdaten in Dateien. CI bleibt offline reproduzierbar.
6. README, CLAUDE.md, CHANGELOG, Hilfekarte, Manifest und ggf. Vault/Quellhash nachführen.
7. Kein Merge bei kritischem Schutz-/Fach-/Zustandsfehler; Feature deaktivieren oder kleinen PR revertieren. Checkpoint-Migration rückwärtsverträglich halten bzw. alte Version lesbar exportieren.

Definition of Done: Anforderungen und Tests nachvollziehbar, Build reproduzierbar, keine Regression im definierten Kern, neue Plattformgrenzen ehrlich dokumentiert, Datenschutz geprüft, keine unfertigen Features als freigegeben markiert. Bestehende stabile Nutzungswege bleiben nutzbar.

## 14. Konkrete nächste Entscheidungen

- [ ] Baseline-Commit festlegen und CI-Status sowie offene native Akzeptanzfälle erfassen.
- [ ] Bestehende Schutzregressionen einschließlich Skizzen und Android zuerst nativ prüfen.
- [ ] Kursmodus-Schnittstelle und Checkpoint-Schema als kleinen ADR freigeben.
- [ ] Einen synthetischen Pilotkurs Elektrotechnik mit drei Lernzielen erstellen.
- [ ] A/B-Regression Task-Modus gegen Kurs-MVP durchführen.
- [ ] Erst nach erfolgreichem MVP adaptive Hilfen, Wiederholung und Exporte implementieren.

Offene Entscheidungen des Maintainers: gewünschte Zielplattformen für stabile Freigabe, Namensgebung der Kursbefehle, Budget für API-Evals, Umfang eines freiwilligen Nutzerpiloten, spätere optionale lokale Mathematikabhängigkeiten. Die Defaults dieses Plans sind Claude als primäre Zieloberfläche entsprechend der README, ChatGPT/Gemini zunächst nach dokumentierter experimenteller Kompatibilität, Python-Standardbibliothek für Kernbuild und lokale/portable Zustände.

## 15. Quellen und Grenzen des Berichts

**Projektquellen (gelesen am 29.11.2026):** [README](../../README.md), [CHANGELOG](../../CHANGELOG.md), [CONTRIBUTING](../../CONTRIBUTING.md), [KONZEPT](../KONZEPT.md), [ChatGPT-Dokumentation](../CHATGPT.md), [Akzeptanzmatrix](../../tests/akzeptanz.md), [CI](../../.github/workflows/ci.yml), [MPG1-Kurspaket](../../kurse/mpg1.md).

**Vergleichsgrundlage:** installierte Skillversionen Tutor und Uni Lecture Tutor 1.0.0; Hauptbeschreibungen sowie ausgewählte Referenzen zu Didaktik, Adaptivität, Retention, Export und Laufzeitprüfung. ULT wurde als funktionale Inspiration untersucht. Es wurden weder seine Skripte kopiert noch eine Lizenz zur Wiederverwendung seines Codes unterstellt. Kein öffentlich verifizierter ULT-Quellcode-Commit liegt dieser Analyse zugrunde.

**Nicht durchgeführt:** Ausführung von Build/CI, native Plugin-Abnahme, Ausführung der ULT-Hilfsskripte, empirischer Lernvergleich, neue Literaturmetaanalyse, Token- oder Latenzmessungen. Deshalb werden Architektur- und Prioritätsentscheidungen als begründete Vorschläge ausgewiesen. Der Bericht ist keine Bestätigung der Einsatzreife und enthält keine implementierten Produktänderungen.

## Schlussfolgerung

Die sinnvolle Entwicklung besteht nicht darin, aus Tutor eine möglichst große Kopie eines anderen Tutors zu machen. Der vorhandene spezialisierte Aufgabenassistent bleibt das Kernprodukt. Ein optionaler, überprüfbarer Kursmodus erweitert ihn um Quellenmanagement, Lernnachweise und Wiederaufnahme; Adaptivität und Prüfungsvorbereitung folgen erst danach. Das wichtigste Erfolgskriterium ist, ob Lernende neue MINT-Aufgaben selbstständiger lösen können, ohne dass fachliche Richtigkeit, Lösungsschutz, einfache Bedienung und Portabilität schlechter werden.
