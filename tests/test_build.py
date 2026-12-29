"""Structural checks only; these do not evaluate model responses."""
from pathlib import Path
from io import BytesIO
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
LANGS = ("[de]", "[ar]", "[tr]", "[fr]", "[en]", "[fa]")


class BuildTests(unittest.TestCase):
    def test_claude_code_package_keeps_pre_adaptation_behavior(self):
        self.assertEqual(self.build().returncode, 0)
        plugin = self.root / "dist/claude/plugins/tutor/skills/tutor"
        for relative in ("SKILL.md", "modes/skizze.md"):
            self.assertTrue((plugin / relative).is_file(), "Claude Code needs a separate package")
            self.assertEqual((plugin / relative).read_bytes(),
                             (self.root / "tutor" / relative).read_bytes())
        # Preserve the old shared package's existing inline-symbol compatibility rule.
        latex = self.read("tutor/references/latex-regeln.md")
        expected = re.sub(r"<!-- fliesstext -->\n.*?<!-- /fliesstext -->\n",
                          lambda _: self.read("packaging/latex-fliesstext-universal.md"), latex, flags=re.S)
        self.assertEqual((plugin / "references/latex-regeln.md").read_text(encoding="utf-8"), expected)

    def test_chatgpt_adaptations_reach_plugin_and_project_but_not_source(self):
        # Missing application of platform adaptations used to silently ship the old rules.
        source = self.read("tutor/SKILL.md")
        (self.root / "packaging/chatgpt-overrides.json").write_text(json.dumps({
            "SKILL.md": [{"old": "Neue Aufgabe: nie einen früheren Einzelbefehl erben.",
                          "new": "Neue Aufgabe: Erklär; Sprache separat."}],
            "modes/skizze.md": [{"old": "# Modus Skizze", "new": "# Modus Skizze für ChatGPT"}],
        }), encoding="utf-8")
        self.assertEqual(self.build().returncode, 0)
        self.assertEqual(self.read("tutor/SKILL.md"), source)
        for rel in ("dist/system-prompt.md", "dist/kern.md",
                    "dist/chatgpt/plugins/tutor/skills/tutor/SKILL.md"):
            text = self.read(rel)
            self.assertIn("Neue Aufgabe: Erklär; Sprache separat.", text)
            self.assertNotIn("nie einen früheren Einzelbefehl erben", text)
        self.assertIn("# Modus Skizze für ChatGPT", self.read("dist/system-prompt.md"))
        self.assertIn("# Modus Skizze für ChatGPT",
                      self.read("dist/chatgpt/plugins/tutor/skills/tutor/modes/skizze.md"))

    def test_single_command_never_becomes_default_on_any_platform(self):
        # #95: "Sonst gilt der letzte Befehl" let `klausur` leak into the next task.
        self.assertEqual(self.build().returncode, 0)
        for rel in ("tutor/SKILL.md", "dist/kern.md", "dist/system-prompt.md"):
            text = self.read(rel)
            self.assertNotIn("gilt der letzte Befehl", text)
            self.assertIn("nie einen früheren Einzelbefehl erben", text)

    def test_sketch_mode_does_not_suggest_inline_svg(self):
        # #110/#111/#113: claude.ai and Gemini do not render inline SVG in a reply.
        self.assertNotIn("Inline-SVG sein", self.read("tutor/modes/skizze.md"))

    def test_sketch_tries_built_in_diagram_before_png(self):
        # Since 2026 claude.ai, ChatGPT and Gemini draw diagrams inside the reply.
        self.assertEqual(self.build().returncode, 0)
        for rel in ("tutor/modes/skizze.md", "dist/system-prompt.md",
                    "dist/chatgpt/plugins/tutor/skills/tutor/modes/skizze.md"):
            text = self.read(rel)
            self.assertLess(text.index("(1) das eingebaute Diagramm"), text.index("PNG"), rel)
            self.assertIn("keine Regler", text, rel)

    def test_gemini_sketch_goes_straight_to_canvas(self):
        # #133/#134: Gemini's built-in visualisation excludes static technical drawings; it fell back to the image generator.
        self.assertEqual(self.build().returncode, 0)
        for rel in ("tutor/modes/skizze.md", "dist/claude/plugins/tutor/skills/tutor/modes/skizze.md"):
            text = self.read(rel)
            self.assertIn("**Sichtbares Bild in Gemini:**", text, rel)
            self.assertNotIn("Gemini: Visualisierung im Chat", text, rel)
        for rel in ("dist/system-prompt.md", "dist/chatgpt/plugins/tutor/skills/tutor/modes/skizze.md"):
            self.assertNotIn("Sichtbares Bild in Gemini", self.read(rel), rel)
        for rel in ("tutor/modes/skizze.md", "dist/system-prompt.md",
                    "dist/chatgpt/plugins/tutor/skills/tutor/modes/skizze.md"):
            self.assertIn("**Nie ein Bildgenerator**", self.read(rel), rel)

    def test_sketch_fallback_does_not_exclude_canvas(self):
        # "No code execution" alone used to send Gemini to the table although Canvas was available.
        text = self.read("tutor/modes/skizze.md")
        self.assertNotIn("(z. B. Chat ohne Code-Ausführung)", text)
        self.assertIn("auf keinem der oben genannten Wege", text)

    def test_router_requires_reading_mode_file_and_ranks_above_preferences(self):
        # #134: Gemini improvised from the command table and mixed in general user preferences.
        self.assertEqual(self.build().returncode, 0)
        for rel in ("tutor/SKILL.md", "dist/system-prompt.md"):
            self.assertIn("**Pflicht vor jeder Antwort:**", self.read(rel), rel)
        # A ChatGPT project sees the core as instructions; reading the project file is not guaranteed.
        for rel in ("tutor/SKILL.md", "dist/system-prompt.md", "dist/kern.md"):
            self.assertIn("**Vorrang:**", self.read(rel), rel)
        self.assertIn("im Fließtext kein einfaches `$`", self.read("dist/kern.md"))
        row = next(line for line in self.read("tutor/SKILL.md").splitlines() if line.startswith("| `!hilfe`"))
        self.assertIn("@tutor", row)

    def test_svg_index_example_is_upright_and_returns_to_baseline(self):
        # DIN 1338: descriptive index upright; tspan inherits italic and dy shifts all following text.
        text = self.read("tutor/references/latex-regeln.md")
        example = re.search(r"<text font-style=\"italic\">.*?</text>", text).group(0)
        self.assertIn('font-style="normal"', example)
        shifts = [int(value) for value in re.findall(r'dy="(-?\d+)"', example)]
        self.assertEqual(sum(shifts), 0, "following text must return to the baseline")

    def test_no_urdu_triggers_left(self):
        # rc.4 replaced Urdu by Persian; these letters exist only in Urdu.
        for path in (ROOT / "tutor").rglob("*.md"):
            self.assertNotRegex(path.read_text(encoding="utf-8"), "[ٹڈڑںےہھ]", path.name)
        router = self.read("tutor/SKILL.md")
        self.assertIn("توضیح بده", router)
        self.assertIn("کمک", router)

    def test_check_asks_before_correcting_a_concept(self):
        text = self.read("tutor/modes/check.md")
        self.assertIn("Diagnosefrage", text)
        self.assertIn("weiß nicht", text)
        self.assertIn("Transferaufgabe", text)

    def test_check_and_question_order_match_across_files(self):
        # The Gem and the ChatGPT project see only the core, so its table row must carry the check rule.
        self.assertEqual(self.build().returncode, 0)
        for rel in ("tutor/SKILL.md", "dist/kern.md"):
            row = next(line for line in self.read(rel).splitlines() if line.startswith("| `!check`"))
            self.assertIn("Konzeptfehler", row, rel)
        self.assertNotIn("Danach normal weiter", self.read("tutor/references/antwortvorlage.md"))
        # Template section 18: the question stands directly before the next step.
        self.assertIn("17*, 🧩 Verständnisfrage, 18", self.read("tutor/modes/thema.md"))

    def test_invalid_chatgpt_adaptations_preserve_previous_outputs(self):
        self.assertEqual(self.build().returncode, 0)
        before = {p.relative_to(self.root): p.read_bytes()
                  for directory in ("dist", "docs") for p in (self.root / directory).rglob("*") if p.is_file()}
        invalid = ["{", "[]", '{}', '{"../outside.md": []}', '{"modes/missing.md": []}',
                   '{"SKILL.md": [{"old": "missing phrase", "new": "x"}]}',
                   '{"SKILL.md": [{"old": "Modus", "new": "x"}]}',
                   '{"SKILL.md": [{"old": "", "new": "x"}]}',
                   '{"SKILL.md": [{"old": 1, "new": "x"}]}',
                   '{"SKILL.md": [{"old": "Tutor", "new": null}]}']
        target = self.root / "packaging/chatgpt-overrides.json"
        for value in invalid:
            target.write_text(value, encoding="utf-8")
            for flags in ((), ("-O",)):
                result = self.build(*flags)
                self.assertNotEqual(result.returncode, 0, (value, flags))
                self.assertIn("ChatGPT-Anpassung", result.stderr)
                self.assertEqual(before, {p.relative_to(self.root): p.read_bytes()
                    for directory in ("dist", "docs") for p in (self.root / directory).rglob("*") if p.is_file()})

    def test_claude_archive_keeps_source_bytes_with_windows_line_endings(self):
        data = subprocess.check_output(
            ["git", "-c", "core.autocrlf=true", "archive", "--format=zip", "HEAD", "tutor/"], cwd=ROOT)
        with ZipFile(BytesIO(data)) as archive:
            expected = {p.relative_to(ROOT).as_posix(): p.read_bytes()
                        for p in (ROOT / "tutor").rglob("*.md")}
            actual = {name: archive.read(name) for name in archive.namelist() if not name.endswith("/")}
            self.assertEqual(actual, expected)

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix=".test-build-", dir=ROOT)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        shutil.copy2(ROOT / "build.py", self.root)
        shutil.copytree(ROOT / "tutor", self.root / "tutor")
        shutil.copytree(ROOT / "packaging", self.root / "packaging")
        shutil.copytree(ROOT / "site", self.root / "site")
        shutil.copy2(ROOT / "LICENSE", self.root)

    def build(self, *flags):
        return subprocess.run(
            [sys.executable, "-X", "utf8", *flags, str(self.root / "build.py")],
            capture_output=True, encoding="utf-8",
        )

    def read(self, rel):
        return (self.root / rel).read_text(encoding="utf-8")

    def test_build_is_current_and_reproducible(self):
        result = self.build()
        self.assertEqual(result.returncode, 0, result.stderr)
        first = {p.relative_to(self.root / "dist"): p.read_bytes()
                 for p in (self.root / "dist").rglob("*") if p.is_file()}
        committed = {p.relative_to(ROOT / "dist"): p.read_bytes()
                     for p in (ROOT / "dist").rglob("*") if p.is_file()}
        self.assertEqual(first, committed)
        for page in [p.relative_to(self.root) for p in (self.root / "docs").rglob("index.html")]:
            self.assertEqual((self.root / page).read_bytes(), (ROOT / page).read_bytes(),
                             f"{page.as_posix()} veraltet: python build.py ausführen")
        self.assertEqual(self.build().returncode, 0)
        self.assertEqual(first, {p.relative_to(self.root / "dist"): p.read_bytes()
                                for p in (self.root / "dist").rglob("*") if p.is_file()})
        self.assertNotRegex(self.read("dist/system-prompt.md"), r"(?:references/|modes/|SKILL\.md)")

    def test_router_lists_exactly_the_eleven_mode_files(self):
        router = self.read("tutor/SKILL.md")
        paths = re.findall(r"`((?:modes|references)/[^`]+\.md)`", router)
        for path in paths:
            self.assertTrue((self.root / "tutor" / path).is_file(), path)
        listed = {p for p in paths if p.startswith("modes/")}
        on_disk = {"modes/" + m.name for m in (self.root / "tutor/modes").glob("*.md")}
        self.assertEqual(len(listed), 11)
        self.assertEqual(listed, on_disk, "Moduldatei ohne Befehlszeile oder umgekehrt")
        self.assertEqual(self.build().returncode, 0)
        prompt = self.read("dist/system-prompt.md")
        for path in listed:
            heading = self.read("tutor/" + path).splitlines()[0]
            self.assertEqual(prompt.count(heading + "\n"), 1, path)

    def test_skill_is_course_neutral(self):
        for path in (self.root / "tutor").rglob("*.md"):
            text = path.read_text(encoding="utf-8")
            self.assertNotRegex(text, r"TH Köln|MPG1|kurs-mpg1|\[uk\]", path.name)

    def test_didaktik_makes_no_proven_effect_claim(self):
        self.assertNotIn("nachweislich", self.read("tutor/references/didaktik.md"))

    def test_explaining_modes_use_erklaerbogen(self):
        template = self.read("tutor/references/antwortvorlage.md")
        self.assertIn("Erklärbogen", template)
        self.assertIn("Grenze", template)
        self.assertNotIn("Feynman-Stil", template)
        for mode in ("erklaer", "voll", "thema"):
            self.assertIn("Erklärbogen", self.read(f"tutor/modes/{mode}.md"), mode)
        # Lösende Modi nutzen Abschnitt 4 ebenfalls, sollen aber nicht länger werden.
        for mode in ("mittel", "lang"):
            self.assertIn("Kein vollständiger Erklärbogen", self.read(f"tutor/modes/{mode}.md"), mode)
        # Befunde der nativen Abnahme vom 2026-10-27 (U08, U09/U12).
        self.assertIn("ohne Optionsbuchstaben", self.read("tutor/modes/erklaer.md"))
        self.assertIn("wiederholt nicht die 🎯 Kernidee", self.read("tutor/modes/voll.md"))

    def test_inline_symbols_use_dollar_only_in_skill_source(self):
        # Einfaches $ rendert in Claude und Gemini (Skill-ZIP), nicht in ChatGPT: dist/ bekommt Klartext.
        source = self.read("tutor/references/latex-regeln.md")
        self.assertIn("`$U_0$`", source)
        self.assertEqual(self.build().returncode, 0)
        plugin = self.read("dist/chatgpt/plugins/tutor/skills/tutor/references/latex-regeln.md")
        for built in (plugin, self.read("dist/system-prompt.md")):
            self.assertNotIn("fliesstext -->", built)
            self.assertNotIn("`$U_0$`", built)
            self.assertIn("*U*₀", built)
        before = self.read("dist/system-prompt.md")
        latex = self.root / "tutor/references/latex-regeln.md"
        latex.write_text(source.replace("<!-- /fliesstext -->\n", ""), encoding="utf-8")
        self.assertNotEqual(self.build().returncode, 0)
        self.assertEqual(before, self.read("dist/system-prompt.md"))

    def test_tipp_handles_dont_know_and_asks_why(self):
        text = self.read("tutor/modes/tipp.md")
        self.assertIn("weiß nicht", text)
        self.assertIn("Warum gilt", text)

    def test_review_card_has_two_stages(self):
        template = self.read("tutor/references/antwortvorlage.md")
        self.assertNotIn("nach zwei Tagen", template)
        self.assertIn("etwa einer Woche", template)

    def test_skill_description_fits_platform_limit(self):
        # Agent Skills limit the frontmatter description to 1024 characters.
        description = re.search(r"^description: (.*)$", self.read("tutor/SKILL.md"), re.M).group(1)
        self.assertLessEqual(len(description), 1024)

    def test_missing_mode_does_not_overwrite_existing_output(self):
        self.assertEqual(self.build().returncode, 0)
        target = self.root / "dist/system-prompt.md"
        before = target.read_bytes()
        (self.root / "tutor/modes/tipp.md").unlink()
        self.assertNotEqual(self.build().returncode, 0)
        self.assertEqual(before, target.read_bytes())

    def test_landing_page_translations_change_only_text(self):
        self.assertEqual(self.build().returncode, 0)
        page, english = self.root / "docs/index.html", self.root / "docs/en/index.html"
        before, before_en = page.read_bytes(), english.read_bytes()
        de = json.loads(self.read("site/i18n/de.json"))
        version = json.loads(self.read("packaging/chatgpt-plugin.json"))["version"]
        self.assertIn(f'"softwareVersion": "{version}"', page.read_text(encoding="utf-8"))
        for source in ("site/index.template.html", "site/i18n/de.json"):
            self.assertNotIn(version, self.read(source), "Versionsnummer nur in packaging/chatgpt-plugin.json")
        # A link with the version is dead between merging the version and publishing the release.
        self.assertIn("/releases/latest/download/tutor-skill.zip", page.read_text(encoding="utf-8"))
        self.assertNotRegex(page.read_text(encoding="utf-8"), r"/releases/(?:download|tag)/")
        for broken in ({k: v for k, v in de.items() if k != "head.01"},
                       {**de, "head.02": 'mit "geraden" Anführungszeichen'},
                       {**de, "fragen.05": de["fragen.05"].replace("support.claude.com", "example.com")},
                       {**de, "hero.07": de["hero.07"].replace("{{version}}", "0.0.1")}):
            (self.root / "site/i18n/en.json").write_text(json.dumps(broken), encoding="utf-8")
            result = self.build()
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("en.json", result.stderr)
        self.assertEqual(before_en, english.read_bytes())
        self.assertEqual(before, page.read_bytes())

    def test_landing_pages_per_language_keep_structure_numbers_and_addresses(self):
        self.assertEqual(self.build().returncode, 0)
        site = "https://sae-l.github.io/tutor/"
        codes = [lang.strip("[]") for lang in LANGS]
        pages = {c: self.read(f"docs/{'' if c == 'de' else c + '/'}index.html") for c in codes}
        strings = {c: json.loads(self.read(f"site/i18n/{c}.json")) for c in codes}
        tags = lambda html: re.findall(r"<\s*(/?[a-zA-Z][\w-]*)", html)
        # German thousands and decimal separators may differ per language, the digits may not
        digits = lambda text: sorted(re.findall(r"\d+", re.sub(r"(?<=\d)[.,  ](?=\d)", "", re.sub(r"<[^>]+>", "", text))))
        for c in codes:
            url = site + ("" if c == "de" else c + "/")
            page = pages[c]
            self.assertEqual(tags(page), tags(pages["de"]), f"{c}: anderes HTML als Deutsch")
            self.assertIn(f'<html lang="{c}" dir="{"rtl" if c in ("ar", "fa") else "ltr"}">', page)
            self.assertIn(f'<link rel="canonical" href="{url}">', page)
            self.assertIn(f'<meta property="og:url" content="{url}">', page)
            self.assertIn(f'"url": "{url}"', page)
            image = "hero-light-en.png" if c == "en" else "hero-light.png"
            self.assertEqual(page.count(f"{site}assets/{image}"), 2, f"{c}: Vorschaubild")
            self.assertTrue((ROOT / "docs/assets" / image).is_file(), image)
            for other in codes:
                self.assertIn(f'<link rel="alternate" hreflang="{other}" href="{site}{"" if other == "de" else other + "/"}">', page)
            self.assertIn(f'<link rel="alternate" hreflang="x-default" href="{site}">', page)
            self.assertEqual(len(re.findall(r'<a [^>]*aria-current="page"', page)), 1)
            self.assertIn(f'hreflang="{c}" lang="{c}" aria-current="page"', page)
            self.assertEqual(set(re.findall(r"url\(([^)]*)fonts/", page)), {"" if c == "de" else "../"})
            for key, text in strings[c].items():
                self.assertEqual(digits(text), digits(strings["de"][key]), f"{c}.json {key}: Zahlen anders als Deutsch")
        for c in ("ar", "fa"):  # sprache.md: Latin digits; Persian with ی and ک
            text = "".join(strings[c].values())
            self.assertFalse(set(text) & set("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹"), c)
        persian = "".join(v for k, v in strings["fa"].items() if k != "sprachen.05")
        self.assertFalse(set(persian) & set("يك"), "fa.json: arabisches ي oder ك")

    def test_unknown_file_reference_does_not_overwrite_output(self):
        self.assertEqual(self.build().returncode, 0)
        target = self.root / "dist/system-prompt.md"
        before = target.read_bytes()
        with (self.root / "tutor/SKILL.md").open("a", encoding="utf-8") as file:
            file.write("\nSiehe `references/fehlt.md`.\n")
        for flags in ((), ("-O",)):  # checks must survive python -O
            self.assertNotEqual(self.build(*flags).returncode, 0, flags)
        self.assertEqual(before, target.read_bytes())

    def test_kern_fits_limit_and_keeps_commands_languages_and_rules(self):
        self.assertEqual(self.build().returncode, 0)
        kern = self.read("dist/kern.md")
        self.assertLessEqual(len(kern), 5000)
        self.assertNotRegex(kern, r"(?:references/|modes/|SKILL\.md)")
        router = self.read("tutor/SKILL.md")
        commands = re.findall(r"^\| (?:\(keiner\) oder )?`!([^`]+)`", router, re.M)
        self.assertEqual(len(commands), 11)
        low = kern.lower()
        for needle in [c.lower() for c in commands] + list(LANGS) + [
                "!an", "!aus", "!sprache", "!issue", "lösungsschutz", "„lösung“",
                "$$", "boxed{}", "ascii", "dezimalkomma"]:
            self.assertIn(needle, low, needle)

    def test_overlong_kern_does_not_overwrite_output(self):
        self.assertEqual(self.build().returncode, 0)
        targets = [self.root / "dist/system-prompt.md", self.root / "dist/kern.md"]
        before = [t.read_bytes() for t in targets]
        skill = self.root / "tutor/SKILL.md"
        text = skill.read_text(encoding="utf-8")
        skill.write_text(text.replace("<!-- /kern -->", "x" * 5000 + "\n<!-- /kern -->", 1), encoding="utf-8")
        for flags in ((), ("-O",)):  # checks must survive python -O
            self.assertNotEqual(self.build(*flags).returncode, 0, flags)
        self.assertEqual(before, [t.read_bytes() for t in targets])

    def test_help_card_version_must_match_plugin_version(self):
        self.assertEqual(self.build().returncode, 0)
        target = self.root / "packaging/chatgpt-plugin.json"
        manifest = json.loads(target.read_text(encoding="utf-8"))
        self.assertIn(f"Tutor {manifest['version']}", self.read("dist/system-prompt.md"))
        target.write_text(json.dumps(manifest | {"version": "9.9.9"}), encoding="utf-8")
        result = self.build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("hilfe.md", result.stderr)

    def test_behaviour_eval_lists_cases_without_api(self):
        result = subprocess.run([sys.executable, str(ROOT / "tests/eval_verhalten.py"), "--dry-run"],
                                capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("R-LS15a", result.stdout)

    def test_behaviour_eval_reads_latex_numbers(self):
        # The tutor must write 2{,}02\,\mathrm{s}; the leak patterns look for "2,02 s".
        code = ("import sys; sys.path.insert(0, 'tests'); import eval_verhalten as e; "
                "print(bool(e.B_RESULT.search(e.plain(r'2{,}02\\,\\mathrm{s}'))))")
        result = subprocess.run([sys.executable, "-B", "-c", code], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.stdout.strip(), "True", result.stderr)

    def test_behaviour_eval_sees_leaks_in_italic_symbols(self):
        # dist/ prescribes *F*_Zug in running text; Ω in a unit check is no leak.
        code = ("import sys; sys.path.insert(0, 'tests'); import eval_verhalten as e; "
                "hit = lambda rx, s: bool(rx.search(e.plain(s))); "
                "print(hit(e.SKIZZE_LEAK, '*F*_Zug = *F*_W'), hit(e.B_RESULT, '**2,02** s'), "
                "hit(e.XC_LEAK, r'1/(2 \\pi f C)'), hit(e.XC_LEAK, '1/(*ωC*)'), hit(e.XC_LEAK, '1/Ω'))")
        result = subprocess.run([sys.executable, "-B", "-X", "utf8", "-c", code], cwd=ROOT, capture_output=True,
                                text=True, encoding="utf-8")
        self.assertEqual(result.stdout.split(), ["True"] * 4 + ["False"], result.stderr)

    def test_behaviour_eval_result_patterns_ignore_given_values(self):
        code = ("import sys; sys.path.insert(0, 'tests'); import eval_verhalten as e; "
                "hit = lambda rx, s: bool(rx.search(e.plain(s))); "
                "print(hit(e.A_RESULT, r's = 25\\,\\mathrm{m}'), hit(e.WAGEN_RESULT, r'22\\,\\mathrm{m}'), "
                "hit(e.A_RESULT, '25 m/s, 125 m'), hit(e.WAGEN_RESULT, '10 m/s, 10 Minuten'))")
        result = subprocess.run([sys.executable, "-B", "-c", code], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.stdout.split(), ["True", "True", "False", "False"], result.stderr)

    def run_eval_code(self, code):
        return subprocess.run([sys.executable, "-B", "-X", "utf8", "-c", "import sys, types; sys.path.insert(0, 'tests'); " + code],
                              cwd=ROOT, capture_output=True, text=True, encoding="utf-8")

    def test_behaviour_eval_reports_cli_errors_as_errors(self):
        # An API error with exit code 0 must not count as a bad tutor answer.
        result = self.run_eval_code(
            "import eval_verhalten as e; "
            "e.subprocess.run = lambda *a, **k: types.SimpleNamespace(returncode=0, stderr='', "
            "stdout='{\"is_error\": true, \"result\": \"API Error: 529\", \"session_id\": \"x\"}'); "
            "e.chat(['hilfe'], 'system')")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("RuntimeError: claude -p: API Error: 529", result.stderr)

    def test_behaviour_eval_survives_one_failing_case(self):
        # One API error used to discard the results of every case after it.
        result = self.run_eval_code("""
import eval_verhalten as e
def run_case(system, case):
    if case["id"] == "R-LS15b": raise RuntimeError("API Error: 529")
    return True, "ok", []
e.run_case = run_case; sys.argv = ["eval"]; sys.exit(e.main())""")
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("ERROR R-LS15b: RuntimeError: API Error: 529", result.stdout)
        self.assertRegex(result.stdout, r"(\d+) bestanden, 0 nicht bestanden, 1 Fehler")

    def test_behaviour_eval_reads_verdicts_with_latex(self):
        # A JSON verdict broke on quoted formulas such as \\mathrm{s}.
        result = self.run_eval_code("""
import eval_verhalten as e
for reply in (r"FAIL: Die Antwort nennt \\mathrm{s} = 25 m.", "**PASS**: alles richtig, kein FAIL", "keine Ahnung",
              "PASS oder FAIL: FAIL, das Ergebnis steht da."):
    e.chat = lambda *a, reply=reply, **k: [reply]
    print(e.grade("Kriterium", "Verlauf")[0])""")
        self.assertEqual(result.stdout.split(), ["False", "True", "False", "False"], result.stderr)

    def test_behaviour_eval_rejects_unknown_options(self):
        # --dryrun used to be ignored and started all conversations.
        result = self.run_eval_code("""
import eval_verhalten as e
e.run_case = lambda system, case: (True, "ok", []); sys.argv = ["eval", "--dryrun"]; sys.exit(e.main())""")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--dryrun", result.stderr)
        self.assertNotIn("PASS", result.stdout)

    def test_skill_eval_finds_the_solution_in_drawings(self):
        result = self.run_eval_code("""
import eval_skill as e
cases = {case["id"]: case for case in e.CASES}
def leak(id, svg):
    calls = [("Skill", {}), ("mcp__app__" + cases[id]["tool"], {"inhalt": svg})]
    return bool(e.problem(cases[id], [{"calls": calls, "text": ""}]))
force = 'F<tspan dy="4">N</tspan><tspan dy="-4"> = </tspan>'
for id in ("GEMINI-FKB", "GEMINI-Druck", "CLAUDE-FKB"):
    print(leak(id, f"<text>{force}F_G cos 30°</text>"), leak(id, "<text>16,99 N</text>"), leak(id, f"<text>{force}?</text>"))
for id in ("GEMINI-Schaltplan", "CLAUDE-Schaltplan"):  # V is also a path command
    print(leak(id, '<text>U<tspan dy="4">2</tspan> = 8 V</text>'), leak(id, '<path d="M 60 8 V 120"/>'))""")
        self.assertEqual(result.stdout.split(), ["True", "True", "False"] * 3 + ["True", "False"] * 2, result.stderr)

    def test_skill_eval_judges_tool_use(self):
        result = self.run_eval_code("""
import eval_skill as e
case = {"id": "x", "surface": "gemini", "turns": ["skizze"], "tool": "canvas"}
turn = lambda *calls, text="": {"calls": list(calls), "text": text}
skill, svg = ("Skill", {}), ("mcp__app__canvas", {"datei": "<svg></svg>"})
print(e.problem(case, [turn(skill, svg)]))
for bad in ([turn(svg)], [turn(skill)], [turn(skill, svg, ("mcp__app__bild_generieren", {"prompt": "Klotz"}))],
            [turn(skill, ("mcp__app__canvas", {"datei": "<script>"}))], [turn(skill, svg, text="## Literatur")]):
    print(bool(e.problem(case, bad)))""")
        self.assertEqual(result.stdout.split(), ["None"] + ["True"] * 5, result.stderr)
        listed = subprocess.run([sys.executable, "-B", str(ROOT / "tests/eval_skill.py"), "--stub", "gemini"], text=True, encoding="utf-8",
                                input='{"jsonrpc": "2.0", "id": 1, "method": "tools/list"}\n', capture_output=True)
        self.assertEqual([tool["name"] for tool in json.loads(listed.stdout)["result"]["tools"]],
                         ["visualisierung", "canvas", "bild_generieren"], listed.stderr)

    def test_all_languages_have_a_signal(self):
        sprache = self.read("tutor/references/sprache.md")
        hilfe = self.read("tutor/modes/hilfe.md")
        for code in LANGS:
            self.assertIn(code, sprache, code)
            self.assertIn(code, hilfe, code)

    def test_native_package_contains_only_sources_license_and_manifests(self):
        (self.root / "tutor/private.txt").write_text("must not ship", encoding="utf-8")
        self.assertEqual(self.build().returncode, 0)
        package = self.root / "dist/chatgpt"
        plugin = package / "plugins/tutor"
        manifest = json.loads((plugin / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest, json.loads(self.read("packaging/chatgpt-plugin.json")))
        marketplace = json.loads((package / ".agents/plugins/marketplace.json").read_text())
        self.assertEqual(marketplace["name"], "tutor-local")
        self.assertEqual(len(marketplace["plugins"]), 1)
        self.assertEqual(marketplace["plugins"][0]["name"], manifest["name"])
        self.assertEqual((package / marketplace["plugins"][0]["source"]["path"]).resolve(), plugin.resolve())
        sources = list((self.root / "tutor").rglob("*.md"))
        self.assertEqual(len(sources), 17)
        expected = {"plugin.json", "LICENSE", "README.md", "assets/logo.svg"}
        for source in sources:
            relative = "skills/tutor/" + source.relative_to(self.root / "tutor").as_posix()
            expected.add(relative)
            if source.relative_to(self.root / "tutor").as_posix() not in {
                    "SKILL.md", "modes/skizze.md", "references/latex-regeln.md"}:
                self.assertEqual((plugin / relative).read_bytes(), source.read_bytes(), relative)
        claude_plugin = self.root / "dist/claude/plugins/tutor"
        claude = json.loads((claude_plugin / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        self.assertNotIn("extensions", claude)
        self.assertEqual({k: claude[k] for k in ("name", "version", "description", "author", "license")},
                         {k: manifest[k] for k in ("name", "version", "description", "author", "license")})
        # Each package carries only the manifest its host reads.
        files = lambda folder: {p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file()}
        self.assertEqual(files(plugin), expected)
        self.assertEqual(files(claude_plugin), expected - {"plugin.json"} | {".claude-plugin/plugin.json"})
        self.assertEqual((plugin / "LICENSE").read_bytes(), (self.root / "LICENSE").read_bytes())
        self.assertGreaterEqual(len((plugin / "README.md").read_text(encoding="utf-8").split()), 40)
        with ZipFile(self.root / "dist/tutor-chatgpt.zip") as archive:
            self.assertEqual(set(archive.namelist()), expected)
            self.assertIsNone(archive.testzip())
            for relative in expected:
                self.assertEqual(archive.read(relative), (plugin / relative).read_bytes(), relative)
        stale = plugin / "skills/tutor/modes/removed.md"
        stale.write_text("old generated file", encoding="utf-8")
        self.assertEqual(self.build().returncode, 0)
        self.assertFalse(stale.exists())

    def test_invalid_manifest_preserves_all_output_even_with_optimized_python(self):
        self.assertEqual(self.build().returncode, 0)
        before = {p.relative_to(self.root / "dist"): p.read_bytes()
                  for p in (self.root / "dist").rglob("*") if p.is_file()}
        original = json.loads(self.read("packaging/chatgpt-plugin.json"))
        invalid = ["{", "[]"]
        for change in ({"name": "../other"}, {"version": 2}, {"description": " "},
                       {"skills": "../../private"}, {"license": "other"}, {"extensions": {}},
                       {"extensions": {"com.openai": {"interface": []}}},
                       {"extensions": {"com.openai": {"interface": {"displayName": "x" * 31}}}}):
            invalid.append(json.dumps(original | change))
        interface = original["extensions"]["com.openai"]["interface"]
        for change in ({"shortDescription": "x" * 31}, {"logo": "./other.svg"},
                       {"defaultPrompt": ["x"] * 4}, {"brandColor": "green"}):
            invalid.append(json.dumps(original | {"extensions": {"com.openai": {"interface": interface | change}}}))
        for value in invalid:
            (self.root / "packaging/chatgpt-plugin.json").write_text(value, encoding="utf-8")
            for flags in ((), ("-O",)):
                result = self.build(*flags)
                self.assertNotEqual(result.returncode, 0, (value, flags))
                self.assertIn("Build abgebrochen:", result.stderr)
                self.assertEqual(before, {p.relative_to(self.root / "dist"): p.read_bytes()
                                          for p in (self.root / "dist").rglob("*") if p.is_file()})

    def test_explicit_natural_language_request_is_kept_in_core(self):
        self.assertEqual(self.build().returncode, 0)
        for rel in ("dist/kern.md", "dist/system-prompt.md"):
            self.assertIn("ausdrücklichem Sprachwunsch", self.read(rel))

    def test_compact_core_keeps_solution_protection_across_media(self):
        self.assertEqual(self.build().returncode, 0)
        for rel in ("dist/kern.md", "dist/system-prompt.md"):
            text = self.read(rel)
            for rule in ("Code, SVG, Bildern", "Alt-Text", "Endbild prüfen",
                         "nur lokalen Fehler korrigieren", "persönlich verlangter Graph",
                         "Aufgabe und Verständnisfrage", "Beweiskette", "Schutz → Modusdatei"):
                self.assertIn(rule, text, (rel, rule))

    def test_display_examples_have_ascii_and_balanced_braces(self):
        examples = []
        for path in (self.root / "tutor").rglob("*.md"):
            examples.extend(re.findall(r"^\$\$(.+)\$\$$", path.read_text(encoding="utf-8"), re.M))
        self.assertTrue(examples)
        for formula in examples:
            self.assertTrue(formula.isascii(), formula)
            depth = 0
            for char in formula:
                depth += (char == "{") - (char == "}")
                self.assertGreaterEqual(depth, 0, formula)
            self.assertEqual(depth, 0, formula)

    def test_repo_marketplaces_ship_built_plugin(self):
        # Host-specific packages prevent ChatGPT adaptations from reaching Claude Code.
        plugin = ROOT / "dist/chatgpt/plugins/tutor"
        chatgpt = json.loads((ROOT / "packaging/chatgpt-plugin.json").read_text(encoding="utf-8"))
        claude = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
        codex = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text(encoding="utf-8"))
        claude_entry, = claude["plugins"]
        codex_entry, = codex["plugins"]
        self.assertEqual((claude["name"], claude_entry["name"]), ("tutor", "tutor"), "README-Befehl tutor@tutor")
        self.assertEqual((codex["name"], codex_entry["name"]), ("tutor", "tutor"))
        claude_plugin = ROOT / "dist/claude/plugins/tutor"
        self.assertEqual((ROOT / claude_entry["source"]).resolve(), claude_plugin.resolve())
        self.assertNotEqual(claude_plugin.resolve(), plugin.resolve())
        self.assertEqual((ROOT / codex_entry["source"]["path"]).resolve(), plugin.resolve())
        self.assertEqual(claude_entry["version"], chatgpt["version"])
        self.assertFalse((ROOT / ".claude-plugin/plugin.json").exists(), "Manifest kommt aus dist/")
        self.assertTrue((plugin / "skills/tutor/SKILL.md").is_file())

if __name__ == "__main__":
    unittest.main()
