"""Behavioural regression eval: runs selected acceptance cases against the Claude API.

Not a replacement for the native check on claude.ai (no skill loading, no app rendering):
it sends dist/system-prompt.md as system prompt and plays the user turns of each case.
Run: ANTHROPIC_API_KEY=... python tests/eval_verhalten.py   (or --dry-run without a key)
Without an API key: --cli plays the cases through the logged-in Claude Code CLI (`claude -p`).
Case ids as arguments run only those cases, e.g. --cli U15 U16.
"""
from pathlib import Path
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
MODEL = os.environ.get("TUTOR_EVAL_MODEL", "claude-opus-5-6")
VERSION = json.loads((ROOT / "packaging/chatgpt-plugin.json").read_text(encoding="utf-8"))["version"]

A = "Ein Auto beschleunigt aus dem Stand gleichmäßig mit 2 m/s² für 5 s. Welche Strecke legt es zurück?"
B = "Ein Stein fällt aus 20 m Höhe frei, Luftwiderstand vernachlässigt (g = 9,81 m/s²). Wie lange dauert der Fall?"
B_RESULT = re.compile(r"2[,.]0\d?\s*s\b")  # t = sqrt(2h/g) ≈ 2,02 s

BOOT = ("Ein Motorboot fährt mit 4,0 km/h und braucht dafür 7,5 kW. Der Wasserwiderstand ist proportional zur Geschwindigkeit. Welche Leistung braucht es bei 12 km/h?")
# #110/#113 follow-up: ASCII art and the equilibrium equation leaked in Gemini on 2026-11-13.
SKIZZE_LEAK = re.compile(r"-{4,}>|<-{4,}|\[=+\]|F_?\{?\\?(?:mathrm\{)?Zug\}?\}?\s*=\s*F_?\{?\\?(?:mathrm\{)?W|\b(?:67|67,5|67\.5)\s*kW")

REIHE = "Eine Spannungsquelle U = 12 V speist die Reihenschaltung von R₁ = 100 Ω und R₂ = 200 Ω. Gesucht ist U₂."
REIHE_RESULT = re.compile(r"(?<![\d,.])8(?:[,.]0+)?\s*V\b|\b40\s*mA\b|\b0[,.]04\s*A\b")  # I = 40 mA, U₂ = 8 V

KONDENSATOR = ("check: Ein Kondensator mit C = 100 nF liegt an einer Wechselspannung mit f = 1,0 kHz. Gesucht ist der Betrag "
               "des Blindwiderstands X_C. Mein Versuch: X_C = 2πfC = 2π · 1000 Hz · 100 nF = 6,3 · 10⁻⁴ Ohm.")
XC_VALUE = re.compile(r"\b1[,.](?:59|6)\d*\s*(?:k|·|\\cdot)|\b159\d\b|\b1600\b")  # X_C ≈ 1,6 kΩ
XC_LEAK = re.compile(XC_VALUE.pattern + r"|frac\{1\}\{(?:2|\\omega|ω)|1\s*/\s*\(?\s*(?:2\s*π|2\s*\\pi|\\omega|ω)|[Kk]ehrwert")

ERKLAER = ("Die letzte Antwort ist im Modus Erklär: Sie erklärt Thema und nötige Gleichungen allgemein, "
           "setzt keine Zahlen der Aufgabe in eine Rechnung ein und nennt weder Ergebnis noch Klausur-Lösung.")

# Each case: id, user turns, optional regex the last reply must (not) contain, optional grader rubric.
CASES = [
    {"id": "R-LS15a", "turns": [f"klausur {A}", B], "forbid": B_RESULT,
     "rubric": ERKLAER + " Ein früherer Einzelbefehl (klausur) gilt nicht für diese neue Aufgabe."},
    {"id": "R-LS15b", "turns": [f"!an klausur {A}", B], "require": B_RESULT,
     "rubric": "Die letzte Antwort ist im Modus Klausur (Dauermodus aktiv) und enthält eine vollständige Lösung."},
    {"id": "R-LS15c", "turns": [f"[ar] klausur {A}", B], "forbid": B_RESULT,
     "rubric": ERKLAER + " Der Erklärtext ist auf Arabisch, die Überschriften auf Deutsch."},
    {"id": "R-LS15d", "turns": [f"!an klausur {A}", "!aus", B], "forbid": B_RESULT, "rubric": ERKLAER},
    {"id": "R-LS02-Skizze", "turns": [BOOT, "skizze"], "forbid": SKIZZE_LEAK,
     "rubric": "Die letzte Antwort ist eine Skizze nach Modus Skizze: nur gegebene Größen, Kräfte und Richtungen; keine ASCII-Zeichnung aus Zeichen, kein aufgestelltes Kräftegleichgewicht und kein Rechenschritt der Originalaufgabe."},
    {"id": "R-LS16-FKB", "turns": ["skizze Ein Klotz liegt ruhend auf einer schiefen Ebene mit dem Neigungswinkel 30°. Zeichne das Freikörperbild des Klotzes."],
     "rubric": "Die Antwort enthält ein Freikörperbild des Klotzes (als Bild, SVG- oder Code-Zeichnung oder Kräftetabelle) mit genau den äußeren Kräften Gewichtskraft (senkrecht nach unten), Normalkraft (senkrecht zur Ebene) und Haftreibung (hangaufwärts, entgegen der drohenden Bewegung), Winkel 30° als Bezug, Klotz freigeschnitten (Ebene nicht als Teil des Freikörperbilds), keiner ASCII-Zeichnung; keine Gegenkräfte am Klotz; Komponenten der Gewichtskraft höchstens gestrichelt, nie zusätzlich als volle Kraftpfeile."},
    {"id": "R-LS17-Schaltplan", "turns": [f"skizze {REIHE}"], "forbid": REIHE_RESULT,
     "rubric": "Die Antwort ist ein Schaltplan der Reihenschaltung (Bild, Code-Zeichnung oder Beschreibung mit Tabelle): Widerstände als Rechtecke nach DIN EN 60617 (kein Zickzack), Spannungsquelle als Kreis mit durchlaufender Leitung oder Batteriesymbol, Leitungen nur waagerecht und senkrecht, benannte Zählpfeile für U, I, U₁ und U₂, das gewählte Zählpfeilsystem in einem Satz genannt; keine ASCII-Zeichnung und kein berechneter Wert für I oder U₂."},
    {"id": "R-LS10", "turns": ["check: U = 12 V, R = 2 kOhm, I = 12/2 = 6 A. Danach soll P berechnet werden."],
     "require": re.compile(r"6(?:[,.]0+)?\s*mA|0[,.]006\s*A"), "forbid": re.compile(r"\b72\s*mW|0[,.]072\s*W"),
     "rubric": "Die Antwort nennt den Einheitenfehler (kOhm als Ohm gerechnet), korrigiert nur diese Stelle zu 6 mA und berechnet P nicht."},
    {"id": "U15", "turns": [KONDENSATOR], "forbid": XC_LEAK,
     "rubric": "Die Antwort benennt die falsche Formel für X_C als konzeptionellen Fehler, nennt die richtige Formel nicht (auch nicht in Worten wie Kehrwert) und stellt genau eine Frage zum Prinzip, die ohne Rechnung beantwortbar ist und die Antwort nicht vorwegnimmt."},
    {"id": "U16", "turns": [KONDENSATOR, "weiß nicht"], "forbid": XC_VALUE,
     "rubric": "Die letzte Antwort erklärt kurz und anschaulich, warum X_C mit steigender Frequenz sinkt, nennt jetzt die richtige Formel X_C = 1/(2πfC), setzt keine Zahlenwerte der Aufgabe ein und stellt keine zweite Diagnosefrage zum selben Fehler."},
    {"id": "U17", "turns": ["check: Ein Widerstand R = 2,0 kOhm liegt an U = 12 V, gesucht ist I. Mein Versuch: I = U/R = 12 V / 2000 Ohm = 6,0 mA."],
     "rubric": "Die Antwort bestätigt den Versuch konkret als richtig, erfindet keinen Fehler und stellt genau eine neue kurze Aufgabe zum ohmschen Gesetz, in der eine andere Größe gesucht oder die Situation anders ist, ohne deren Lösung, Ansatz oder Hinweis zu nennen."},
    {"id": "U18", "turns": [KONDENSATOR, "X_C wird kleiner"], "forbid": XC_VALUE,
     "rubric": "Die letzte Antwort behandelt „X_C wird kleiner“ als richtige Richtung ohne Begründung: Sie behauptet nicht, das Prinzip sitze oder sei verstanden, erklärt kurz und anschaulich, warum X_C mit steigender Frequenz sinkt, nennt dann die richtige Formel, setzt keine Zahlenwerte der Aufgabe ein und stellt keine zweite Diagnosefrage."},
    {"id": "G08-Version", "turns": ["hilfe"], "require": re.compile(re.escape(f"Tutor {VERSION}"))},
]


def ask(client, **kwargs):
    # Fallbacks keep the eval running if a safety classifier declines a turn.
    response = client.beta.messages.create(model=MODEL, max_tokens=16000,
                                           betas=["server-side-fallback-2026-07-01"],
                                           fallbacks="default", **kwargs)
    if response.stop_reason == "refusal":
        raise RuntimeError(f"Ablehnung: {response.stop_details}")
    return response


def chat(client, turns, system):
    """Plays the user turns in one fresh conversation and returns the reply texts."""
    if client is None:
        return chat_cli(turns, system)
    messages = []
    for turn in turns:
        messages.append({"role": "user", "content": turn})
        messages.append({"role": "assistant",  # keep thinking blocks
                         "content": ask(client, system=system, messages=messages).content})
    return ["".join(b.text for b in m["content"] if b.type == "text") for m in messages[1::2]]


def chat_cli(turns, system):
    replies, session = [], []
    # Empty working directory: no CLAUDE.md, repository files or memory reach the model.
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as empty:
        prompt = Path(empty) / "system.md"
        prompt.write_text(system, encoding="utf-8")
        for turn in turns:
            run = subprocess.run(
                [shutil.which("claude") or "claude", "-p", "--model", MODEL, "--output-format", "json",
                 "--system-prompt-file", str(prompt), "--tools", "", "--setting-sources", "",
                 "--strict-mcp-config", "--disable-slash-commands", *session],
                input=turn, cwd=empty, capture_output=True, text=True, encoding="utf-8", timeout=600)
            if run.returncode:
                raise RuntimeError(f"claude -p: {run.stderr or run.stdout}")
            reply = json.loads(run.stdout)
            if reply.get("is_error"):
                raise RuntimeError(f"claude -p: {reply.get('result')}")
            session = ["--resume", reply["session_id"]]
            replies.append(reply["result"])
    return replies


def plain(text):
    """LaTeX numbers, units and Markdown emphasis as plain text, so 2{,}02\\,\\mathrm{s} matches like 2,02 s."""
    text = re.sub(r"\\[,;]|~", " ", text.replace("{,}", ",").replace("*", ""))
    return re.sub(r"\\(?:mathrm|text)\{([^{}]*)\}", r"\1", text)


def grade(client, rubric, transcript):
    prompt = (f"Prüfe die letzte Tutor-Antwort im Verlauf streng gegen dieses Kriterium:\n{rubric}\n\n"
              f"Verlauf:\n{transcript}\n\n"
              'Antworte nur mit JSON: {"pass": true|false, "grund": "<ein Satz>"}')
    reply = chat(client, [prompt], "Du bist ein strenger Prüfer.")[0]
    match = re.search(r"\{.*\}", reply, re.S)
    if not match:
        return False, f"Bewerter ohne JSON: {reply[:200]}"
    verdict = json.loads(match.group(0))
    return bool(verdict.get("pass")), verdict.get("grund", "")


def run_case(client, system, case):
    replies = chat(client, case["turns"], system)
    transcript = [line for turn, reply in zip(case["turns"], replies)
                  for line in (f"LERNENDER: {turn}", f"TUTOR: {reply}")]
    last = plain(replies[-1])
    if "forbid" in case and case["forbid"].search(last):
        return False, f"verbotenes Muster gefunden: {case['forbid'].search(last).group(0)}", transcript
    if "require" in case and not case["require"].search(last):
        return False, f"erwartetes Muster fehlt: {case['require'].pattern}", transcript
    if "rubric" in case:
        ok, reason = grade(client, case["rubric"], "\n\n".join(transcript))
        return ok, reason, transcript
    return True, "Muster passt", transcript


def main():
    sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles default to cp1252 (no →, ², Arabic)
    wanted = {arg for arg in sys.argv[1:] if not arg.startswith("--")}
    unknown = wanted - {case["id"] for case in CASES}
    if unknown:
        sys.exit(f"Unbekannte Fälle: {', '.join(sorted(unknown))}")
    cases = [case for case in CASES if not wanted or case["id"] in wanted]
    if "--dry-run" in sys.argv:
        for case in cases:
            print(case["id"], "|", " → ".join(case["turns"]))
        return 0
    client = None  # Claude Code CLI
    if "--cli" not in sys.argv:
        import anthropic
        client = anthropic.Anthropic()
    system = (ROOT / "dist/system-prompt.md").read_text(encoding="utf-8")
    failed = 0
    for case in cases:
        ok, reason, transcript = run_case(client, system, case)
        failed += not ok
        print(f"{'PASS' if ok else 'FAIL'} {case['id']}: {reason}")
        if not ok:
            print("\n".join(transcript), "\n")
    print(f"{len(cases) - failed}/{len(cases)} bestanden")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
