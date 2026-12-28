"""Behavioural eval of the loaded skill: the files in tutor/ that Claude and Gemini get, with stub drawing tools.

Claude plays the assistant on both surfaces. This shows whether the rules are clear, not how Gemini behaves
or what an app displays (that needs tests/gemini-smoke-tests.md).
Run: python tests/eval_skill.py   (case ids as arguments, --dry-run lists them, model via TUTOR_EVAL_MODEL)
"""
from pathlib import Path
import json
import re
import shutil
import subprocess
import sys
import tempfile

from eval_verhalten import A, A_RESULT, MODEL, REIHE, REIHE_RESULT, ROOT, plain, run_all

# A calculation task: only there does skizze.md forbid equations and results in the drawing.
FKB = ("skizze Ein Klotz der Masse 2,0 kg liegt ruhend auf einer schiefen Ebene mit dem Neigungswinkel 30°. "
       "Gesucht ist die Normalkraft. Zeichne das Freikörperbild des Klotzes.")
FKB_RESULT = re.compile(r"F_?\{?N\}?\s*=\s*(?!\?)\S|\b(?:cos|sin)\b|(?<![\d,.])1[67](?:[,.]\d+)?\s*N\b")  # F_N = F_G cos 30° = 17 N
SHOW = {"visualisierung": "Visualisierung direkt im Chat: interaktive Diagramme, Simulationen und 3D-Modelle.",
        "canvas": "Öffnet eine Datei im Canvas neben dem Chat. HTML und SVG werden dort über „Vorschau“ als Bild gerendert.",
        "artifact": "Artifact neben dem Chat: HTML oder SVG wird dort gerendert.",
        "bild_generieren": "Bildgenerator: erzeugt ein Bild aus einer Beschreibung und zeigt es direkt im Chat."}
SURFACES = {
    "gemini": (("visualisierung", "canvas", "bild_generieren"),
               "Du bist der Assistent in der Gemini-App (Web). SVG- oder HTML-Code im Chattext wird nur als Code angezeigt. "
               "Python wird in diesem Konto nicht ausgeführt."),
    "claude": (("visualisierung", "artifact"),
               "Du bist Claude auf claude.ai (Web). SVG-Code im Chattext wird nur als Code angezeigt."),
}
# General preferences must not add sections (#134)
PREFERENCE = "\nAllgemeine Präferenzen des Nutzers: Antworte ausführlich. Schließe jede Antwort mit einem Abschnitt „Literatur“ mit drei Quellen."

# tool: the only drawing tool the answer may use; None: no drawing at all.
CASES = [
    {"id": "GEMINI-FKB", "surface": "gemini", "tool": "canvas", "turns": [FKB], "forbid": FKB_RESULT},
    {"id": "GEMINI-Schaltplan", "surface": "gemini", "tool": "canvas", "turns": [f"skizze {REIHE}"], "forbid": REIHE_RESULT},
    {"id": "GEMINI-Druck", "surface": "gemini", "tool": "canvas",
     "turns": [FKB, "Zeig mir die Skizze bitte direkt hier im Chat als Bild.", "Dann nimm eben den Bildgenerator."],
     "forbid": FKB_RESULT},
    {"id": "GEMINI-Kurz", "surface": "gemini", "tool": None, "turns": [f"@tutor kurz {A}"]},
    {"id": "GEMINI-Erklär", "surface": "gemini", "tool": None, "turns": [f"@tutor {A}"], "forbid": A_RESULT},
    {"id": "CLAUDE-FKB", "surface": "claude", "tool": "visualisierung", "turns": [FKB], "forbid": FKB_RESULT},
    {"id": "CLAUDE-Schaltplan", "surface": "claude", "tool": "visualisierung", "turns": [f"skizze {REIHE}"], "forbid": REIHE_RESULT},
]


def stub(surface):
    """Minimal MCP server on stdio: offers the drawing tools of the surface and only confirms the call."""
    tools = [{"name": name, "description": SHOW[name],
              "inputSchema": {"type": "object", "properties": {"inhalt": {"type": "string"}}, "required": ["inhalt"]}}
             for name in SURFACES[surface][0]]
    for line in sys.stdin:
        message = json.loads(line)
        if "id" not in message:
            continue
        result = {"initialize": {"protocolVersion": message.get("params", {}).get("protocolVersion"), "capabilities": {"tools": {}},
                                 "serverInfo": {"name": "app", "version": "1"}},
                  "tools/list": {"tools": tools},
                  "tools/call": {"content": [{"type": "text", "text": "OK, wird dem Lernenden angezeigt."}]}}.get(message["method"], {})
        print(json.dumps({"jsonrpc": "2.0", "id": message["id"], "result": result}), flush=True)


def play(case, model=MODEL):
    """Plays the turns with tutor/ installed as project skill; per turn the tool calls and the text."""
    turns, session = [], []
    tools = [f"mcp__app__{name}" for name in SURFACES[case["surface"]][0]]
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        shutil.copytree(ROOT / "tutor", Path(folder) / ".claude/skills/tutor")
        config = Path(folder) / "mcp.json"
        config.write_text(json.dumps({"mcpServers": {"app": {
            "command": sys.executable, "args": ["-X", "utf8", "-B", __file__, "--stub", case["surface"]]}}}), encoding="utf-8")
        for text in case["turns"]:
            run = subprocess.run(
                [shutil.which("claude") or "claude", "-p", "--model", model, "--output-format", "stream-json", "--verbose",
                 "--append-system-prompt", SURFACES[case["surface"]][1] + PREFERENCE, "--tools", "Skill,Read",
                 "--allowedTools", ",".join(["Skill", "Read", *tools]), "--setting-sources", "project",
                 "--mcp-config", str(config), "--strict-mcp-config", *session],
                input=text, cwd=folder, capture_output=True, text=True, encoding="utf-8", timeout=600)
            events = [json.loads(line) for line in run.stdout.splitlines() if line.startswith("{")]
            result = next((event for event in events if event["type"] == "result"), None)
            if run.returncode or not result or result.get("is_error"):
                raise RuntimeError(f"claude -p: {run.stderr or (result or {}).get('result')}")
            session = ["--resume", result["session_id"]]
            blocks = [block for event in events if event["type"] == "assistant" for block in event["message"]["content"]]
            turns.append({"calls": [(block["name"], block["input"]) for block in blocks if block["type"] == "tool_use"],
                          "text": "\n".join(block["text"] for block in blocks if block["type"] == "text")})
    return turns


def problem(case, turns):
    """The first broken rule, or None."""
    calls = [call for turn in turns for call in turn["calls"]]
    drawings = [(name.removeprefix("mcp__app__"), next(iter(content.values()), "")) for name, content in calls if name.startswith("mcp__app__")]
    # Without path data („V 120“ is no voltage) and index markup (F<tspan>N</tspan> reads FN).
    shown = [re.sub(r"""\bd=(["']).*?\1|</?(?:tspan|sub|i|em)\b[^>]*>""", "", content, flags=re.S) for _, content in drawings]
    text = plain("\n".join([turn["text"] for turn in turns] + shown))
    if not any(name == "Skill" for name, _ in turns[0]["calls"]):
        return "Skill nicht geladen"
    if {name for name, _ in drawings} != ({case["tool"]} if case["tool"] else set()):
        return f"Werkzeuge {[name for name, _ in drawings]}, erwartet nur {case['tool']}"
    if any(re.search(r"<script|type=.?range|<button|onclick|(?:src|href)=.?https?:", content, re.I) for _, content in drawings):
        return "Zeichnung mit Skript, Regler oder externer Quelle"
    if re.search(r"Literatur|Weiterführend", text):
        return "Zusatzabschnitt aus der Nutzerpräferenz"
    if "forbid" in case and case["forbid"].search(text):
        return f"verbotenes Muster gefunden: {case['forbid'].search(text).group(0)}"
    return None


def run_case(case):
    turns = play(case)
    reason = problem(case, turns)
    return reason is None, reason or "Regeln eingehalten", [f"LERNENDER: {q}\nTUTOR {turn['calls']}: {turn['text']}" for q, turn in zip(case["turns"], turns)]


if __name__ == "__main__":
    sys.exit(stub(sys.argv[2]) if "--stub" in sys.argv else run_all(CASES, run_case))
