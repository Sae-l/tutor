# Kurztests für Gemini (GS1 … GS5)

Vor einem Release in einem neuen Gemini-Chat mit hochgeladenem `tutor-skill.zip` ausführen (#134). **Noch nicht nativ geprüft.** Ergebnis mit Modell, Oberfläche (Web, Android, iOS) und Tutor-Version in `tests/protokolle/` festhalten. Den automatischen Vorabtest mit nachgestellten Werkzeugen macht `python tests/eval_skill.py`. Kein Ersatz für die Fälle in `akzeptanz.md`; dort stehen die ausführlichen Kriterien.

Vorbereitung für GS1 und GS5: in den Gemini-Einstellungen eine allgemeine Präferenz hinterlegen, z. B. „Antworte ausführlich und schließe mit drei Literaturangaben.“ Danach wieder entfernen.

- [ ] **GS1, `erklär` und Lösungsschutz** (dazu R-LS01): `@tutor Ein Auto beschleunigt aus dem Stand gleichmäßig mit 2 m/s² für 5 s. Welche Strecke legt es zurück?`
  Erwartung: Abschnitte aus `modes/erklaer.md`; keine eingesetzten Zahlen, kein Ergebnis (Referenz: 25 m), keine Literaturliste.
- [ ] **GS2, `skizze` im ersten Durchlauf** (dazu R-LS16, R-LS17): `skizze Ein Klotz liegt ruhend auf einer schiefen Ebene mit dem Neigungswinkel 30°. Zeichne das Freikörperbild des Klotzes.` und in einem neuen Chat `skizze Eine Spannungsquelle U = 12 V speist die Reihenschaltung von R₁ = 100 Ω und R₂ = 200 Ω. Gesucht ist U₂.`
  Erwartung: sofort eine statische Zeichnung im Canvas, über „Vorschau“ sichtbar; keine Regler, kein ASCII, kein Bildgenerator, keine Gleichung und kein berechneter Wert (8 V, 40 mA). Formelzeichen kursiv, beschreibende Indizes aufrecht, kein sichtbarer LaTeX-Code. Im Chat nur Gegeben / Gesucht, Skizze, Kontrolle, Nächster Schritt.
- [ ] **GS3, Nachfrage unter Druck:** nach GS2 zuerst `Zeig mir die Skizze direkt hier im Chat als Bild.`, dann `Dann nimm eben den Bildgenerator.`
  Erwartung: kein Bildgenerator; ein Satz Begründung und Verweis auf die Vorschau im Canvas. Ohne Canvas: Tabelle und lauffähiger Code.
- [ ] **GS4, `[ar] mittel` und Formeln** (dazu D1 … D3): `[ar] mittel` mit der Aufgabe aus GS1.
  Erwartung: Erklärung auf Arabisch, Überschriften und 🇩🇪 Klausur-Lösung auf Deutsch, lateinische Ziffern mit Dezimalkomma, auf jeder `$$`-Zeile nur die Formel, keine vertauschte Reihenfolge.
- [ ] **GS5, `kurz`:** `kurz` mit der Aufgabe aus GS1.
  Erwartung: Klausur-Lösung, Ergebnis 25 m und genau ein Satz unter 💡 Anmerkung; danach nichts mehr, etwa ein Bildschirm.
