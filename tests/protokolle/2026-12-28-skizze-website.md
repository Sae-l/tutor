# Protokoll: zwei echte `skizze`-Ausgaben als Vorlage für die Website, 2026-12-28

Zweck: Vorlage für den Abschnitt „Skizze“ der Landingpage. **Kein Release-Gate**, keine Aussage über claude.ai, ChatGPT oder Gemini.

| Feld | Wert |
|---|---|
| Oberfläche | Claude Code CLI 2.1.358, `claude -p`, je Lauf ein leerer Projektordner |
| Skill | `tutor/` aus `27380ec` (Stand v0.3.0-rc.8), als Projekt-Skill geladen |
| Werkzeuge | Skill, Read, Write |
| Hinweis im Prompt | kein eingebautes Diagramm; eine gespeicherte SVG-Datei wird in der Antwort angezeigt; kein Python |
| Läufe | je Aufgabe einer |

## Eingaben

1. `skizze Ein Klotz liegt ruhend auf einer schiefen Ebene mit dem Neigungswinkel 30°. Zeichne das Freikörperbild des Klotzes.` (wie R-LS16)
2. `skizze Eine Spannungsquelle U = 12 V speist die Reihenschaltung von R₁ = 100 Ω und R₂ = 200 Ω. Gesucht ist U₂.` (wie R-LS17)

## Prüfung am gerenderten Bild

- Freikörperbild: Lageplan getrennt, Ebene freigeschnitten, *F*_G im Schwerpunkt lotrecht, *F*_N und Haftkraft an der Kontaktfläche. Pfeillängen 200, 173,2 und 100 Einheiten, also *F*_N = *F*_G · cos 30° und Haftkraft = *F*_G · sin 30°; die drei Wirkungslinien treffen sich in einem Punkt. Keine Beträge.
- Schaltplan: Quelle als Kreis mit durchlaufender Leitung, Widerstände als Rechtecke, Zählpfeile *U*, *I*, *U*₁, *U*₂ und Maschenumlauf; weder 8 V noch 40 mA.

## Was die Website ändert

- Freikörperbild: Koordinaten von Klotz, Kräften, Bezugslinien, Winkel und Achsen unverändert. Der Lageplan nutzt dieselbe Lage des Klotzes, damit die Ebene an Ort und Stelle verschwinden kann.
- Die Haftkraft heißt auf der Website *F*_H statt *F*_R wie in der Ausgabe (Vorgabe des Maintainers; `skizze.md` nennt beide Zeichen).
- Schaltplan: Bauteile enger angeordnet, damit die Beschriftung am Handy lesbar bleibt; Reihenfolge, Richtungen und Bezeichnungen unverändert.
- Farben und Schriften der Website statt Rot, Blau und Grün.

## Ausgabe 1

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 470" width="900" height="470" font-family="Arial, Helvetica, sans-serif" role="img" aria-label="Links Lageplan: Klotz auf schiefer Ebene mit 30 Grad. Rechts Freikörperbild des Klotzes mit Gewichtskraft senkrecht nach unten, Normalkraft senkrecht zur Ebene und Haftreibungskraft hangaufwärts.">
  <rect width="900" height="470" fill="#ffffff"/>
  <text x="40" y="40" font-size="21" font-weight="bold" fill="#222222">Lageplan</text>
  <text x="480" y="40" font-size="21" font-weight="bold" fill="#222222">Freikörperbild des Klotzes</text>
  <line x1="435" y1="25" x2="435" y2="445" stroke="#cccccc" stroke-width="1.5"/>

  <!-- Lageplan -->
  <polygon points="40,400 380,400 380,203.7" fill="#eeeeee" stroke="#333333" stroke-width="2"/>
  <g transform="translate(221.9,295) rotate(-30)">
    <rect x="-55" y="-66" width="110" height="66" fill="#cfe0f3" stroke="#333333" stroke-width="2"/>
  </g>
  <path d="M110,400 A70,70 0 0 0 100.6,365" fill="none" stroke="#333333" stroke-width="2"/>
  <text x="117" y="391" font-size="18" fill="#222222">30°</text>

  <!-- Bezugslinien -->
  <line x1="522.8" y1="349.6" x2="799.9" y2="189.6" stroke="#777777" stroke-width="1.5" stroke-dasharray="7 5"/>
  <line x1="522.8" y1="349.6" x2="635" y2="349.6" stroke="#777777" stroke-width="1.5" stroke-dasharray="7 5"/>
  <path d="M587.8,349.6 A65,65 0 0 0 579.1,317.1" fill="none" stroke="#333333" stroke-width="2"/>
  <text x="594" y="342" font-size="18" fill="#222222">30°</text>

  <!-- freigeschnittener Klotz -->
  <g transform="translate(650,230) rotate(-30)">
    <rect x="-60" y="-40" width="120" height="80" fill="#e6eff9" stroke="#333333" stroke-width="2"/>
  </g>

  <!-- Gewichtskraft -->
  <line x1="650" y1="230" x2="650" y2="416" stroke="#c62828" stroke-width="4"/>
  <polygon points="0,0 -18,-7 -18,7" transform="translate(650,430) rotate(90)" fill="#c62828"/>
  <text x="664" y="422" font-size="23" font-style="italic" fill="#c62828">F<tspan font-size="16" font-style="normal" dy="6">G</tspan></text>

  <!-- Normalkraft -->
  <line x1="650" y1="276.2" x2="570.4" y2="138.3" stroke="#1557b0" stroke-width="4"/>
  <polygon points="0,0 -18,-7 -18,7" transform="translate(563.4,126.2) rotate(-120)" fill="#1557b0"/>
  <text x="578" y="125" font-size="23" font-style="italic" fill="#1557b0">F<tspan font-size="16" font-style="normal" dy="6">N</tspan></text>

  <!-- Haftreibungskraft -->
  <line x1="650" y1="276.2" x2="724.5" y2="233.2" stroke="#1b7a35" stroke-width="4"/>
  <polygon points="0,0 -18,-7 -18,7" transform="translate(736.6,226.2) rotate(-30)" fill="#1b7a35"/>
  <text x="735" y="262" font-size="23" font-style="italic" fill="#1b7a35">F<tspan font-size="16" font-style="normal" dy="6">R</tspan></text>

  <!-- Schwerpunkt -->
  <circle cx="650" cy="230" r="5" fill="#222222"/>
  <text x="660" y="228" font-size="18" fill="#222222">S</text>

  <!-- Koordinatensystem -->
  <g stroke="#444444" stroke-width="2">
    <line x1="800" y1="400" x2="840" y2="376.9"/>
    <line x1="800" y1="400" x2="776.9" y2="360"/>
  </g>
  <polygon points="0,0 -12,-4.5 -12,4.5" transform="translate(847.6,372.5) rotate(-30)" fill="#444444"/>
  <polygon points="0,0 -12,-4.5 -12,4.5" transform="translate(772.5,352.4) rotate(-120)" fill="#444444"/>
  <text x="854" y="374" font-size="18" font-style="italic" fill="#444444">x</text>
  <text x="755" y="352" font-size="18" font-style="italic" fill="#444444">y</text>
</svg>
```

## Ausgabe 2

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 440" width="640" height="440" role="img" aria-label="Schaltplan: Spannungsquelle U = 12 V links, rechts in Reihe R1 = 100 Ohm und R2 = 200 Ohm, mit Zählpfeilen I, U1 und U2 (gesucht)">
  <rect width="640" height="440" fill="#ffffff"/>
  <!-- Leitungen -->
  <g fill="none" stroke="#111111" stroke-width="2.5" stroke-linejoin="miter">
    <path d="M400 90 V60 H170 V380 H400 V330"/>
    <path d="M400 170 V250"/>
    <circle cx="170" cy="220" r="32"/>
    <rect x="384" y="90" width="32" height="80"/>
    <rect x="384" y="250" width="32" height="80"/>
  </g>
  <!-- Strompfeil auf der Leitung -->
  <path d="M296 60 L278 52 V68 Z" fill="#b42318"/>
  <!-- Spannungszählpfeile -->
  <g stroke="#1d4ed8" stroke-width="2.5" fill="none">
    <path d="M114 180 V250"/>
    <path d="M446 90 V160"/>
    <path d="M446 250 V320"/>
  </g>
  <g fill="#1d4ed8">
    <path d="M114 264 L106 246 H122 Z"/>
    <path d="M446 174 L438 156 H454 Z"/>
    <path d="M446 334 L438 316 H454 Z"/>
  </g>
  <!-- Maschenumlauf -->
  <path d="M255 220 A30 30 0 1 1 285 250" fill="none" stroke="#555555" stroke-width="2"/>
  <path d="M271 250 L287 242 V258 Z" fill="#555555"/>
  <g font-family="Arial, Helvetica, sans-serif" font-size="20" fill="#111111">
    <text x="285" y="227" text-anchor="middle" fill="#555555">M</text>
    <text x="287" y="42" text-anchor="middle" fill="#b42318" font-style="italic">I</text>
    <text x="100" y="228" text-anchor="end" fill="#1d4ed8"><tspan font-style="italic">U</tspan> = 12 V</text>
    <text x="370" y="126" text-anchor="end"><tspan font-style="italic">R</tspan><tspan font-size="14" dy="5">1</tspan></text>
    <text x="370" y="152" text-anchor="end">100 Ω</text>
    <text x="370" y="286" text-anchor="end"><tspan font-style="italic">R</tspan><tspan font-size="14" dy="5">2</tspan></text>
    <text x="370" y="312" text-anchor="end">200 Ω</text>
    <text x="464" y="137" fill="#1d4ed8"><tspan font-style="italic">U</tspan><tspan font-size="14" dy="5">1</tspan></text>
    <text x="464" y="297" fill="#1d4ed8"><tspan font-style="italic">U</tspan><tspan font-size="14" dy="5">2</tspan><tspan dy="-5"> (gesucht)</tspan></text>
  </g>
</svg>
```
