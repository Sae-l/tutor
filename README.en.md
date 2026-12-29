# tutor

[Deutsch](README.md) · **English**

<a href="https://sae-l.github.io/tutor/en/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/hero-dark-en.gif">
    <img alt="Animation: the tutor explains a problem about a ball thrown upwards (erklär), asks guiding questions (tipp) and finds the first mistake in your own working (check); the solution stays locked until you type “lösung”" src="docs/assets/hero-light-en.gif" width="960">
  </picture>
</a>

**Understand STEM problems and solve them yourself instead of copying solutions.**
A study tutor for physics, maths, electrical engineering and engineering mechanics at German-speaking universities. It runs as a skill in Claude, and experimentally in ChatGPT and Gemini.

[Website](https://sae-l.github.io/tutor/en/) · [Setup](#setup-claude) · [Commands](#commands) · [Other platforms](#other-platforms-experimental) · [Limits](#status-and-limits)

> **Who it is for:** students who take their exams in German. Explanations are available in English, but headings, problem text and exam solutions stay German so that you learn the exam vocabulary. The command words are German too.

## What it does

- **Explains first:** the topic and the equations you need, with an intuitive picture and a comprehension question.
- **Holds back the solution:** you get it when you type `lösung`, or when you choose `kurz`, `mittel`, `lang` or `klausur`.
- **Checks your working:** it names the first mistake and helps only there.
- **Takes photos:** send a picture of the problem, with a command word if you like.
- **Explains in six languages:** German by default, or English, Arabic, Turkish, French and Persian.
- **Keeps a fixed structure:** short sections in the same order, one next step at the end. It is designed to be ADHD-friendly; that is a design goal, not a proven effect.

The tutor is a set of instructions that runs inside your chatbot. It is not a program or a service, and it stores nothing itself.

## Setup (Claude)

You need a Claude account. According to the [Claude help](https://support.claude.com/en/articles/12512180-use-skills-in-claude), skills are available on all plans, including the free one, and need code execution.

1. Download [`tutor-skill.zip`](https://github.com/Sae-l/tutor/releases/latest/download/tutor-skill.zip) from the latest release. **Do not unzip it.**
2. On [claude.ai](https://claude.ai), turn on “Code execution and file creation” under *Settings → Capabilities*. On Team and Enterprise plans, an admin does this.
3. Under *Customize → Skills*, click “+” → “Create skill” → “Upload a skill” and choose the ZIP file. The skill “tutor” must be switched on.
4. Test it: type only `tutor` in a new chat. The command card appears.
5. Type `[en]` to get explanations in English, then send your problem.

**To update,** delete the old skill under *Customize → Skills* and upload the new ZIP file.

**Claude Code** (version 2.1.275 or later):

```text
/plugin install tutor --marketplace Sae-l/tutor
```

## Commands

Put the command word at the start of your message, for example a photo plus `tipp`. Suggested order: **erklär → tipp → voll → kurz**.

| Command | What you get |
|---|---|
| (none) / `erklär` | Topic and equations, **no** example and **no** solution |
| `voll` | Intuitive and mathematical explanation with a worked example of a different problem |
| `thema` | A concept or law, and how it helps you solve problems |
| `tipp` | Guiding questions; the solution is held back |
| `check` | The first mistake in your own attempt (automatic if you send one) |
| `skizze` | Sketch, diagram or graph |
| `kurz` | Exam solution in German plus one remark |
| `mittel` | Medium-depth explanation with the full solution |
| `lang` | Full solution plus up to two other approaches |
| `klausur` | Quick solution with tips for full marks |
| `hilfe` | Command card |

- **Keep a mode on:** `!an tipp` applies to all following problems until you type `!aus`.
- **Change the language:** `[en]` English, `[ar]` Arabic, `[tr]` Turkish, `[fr]` French, `[fa]` Persian, `[de]` German. Writing in English does not switch the language; you need the signal.
- **Send feedback:** `!issue` gives you a link to GitHub. It sends no conversation content.

## Other platforms (experimental)

| Platform | Files | Status |
|---|---|---|
| ChatGPT plugin, Codex | `tutor-chatgpt.zip` | not yet accepted |
| ChatGPT project | `kern.md` as instructions, `system-prompt.md` as a file | not yet accepted |
| Gemini skill | `tutor-skill.zip` | not tested; it is open whether Gemini accepts the ZIP file |

All files are in the [latest release](https://github.com/Sae-l/tutor/releases/latest). Setup steps are on the [website](https://sae-l.github.io/tutor/en/#einrichten); the [detailed ChatGPT guide](docs/CHATGPT.md) is in German.

## Status and limits

- **This is a pre-release.** Build, structure tests and automated behaviour tests with Claude models run. The teaching behaviour has not passed the release checks: there are only partial checks on claude.ai and no acceptance in ChatGPT or Gemini.
- Compare results with your official solutions. The tutor does not know your university's marking scheme.
- Formulas display properly only where the platform renders LaTeX.
- The [learning principles](docs/KONZEPT.md) (in German) explain the design. They do not prove that this tutor works.

## Feedback and contributing

[Open an issue](https://github.com/Sae-l/tutor/issues/new/choose), in English if you like. Issues are public: do not post course problems, names or photos with personal data. Report security problems privately, see [SECURITY.md](SECURITY.md).

The documentation, tests and [knowledge base](Obsidian-tutor/00%20Startseite.md) are in German because the target audience studies in German. For pull requests, read [CONTRIBUTING.md](CONTRIBUTING.md): change behaviour only in `tutor/`, then run `python build.py` and the tests.

## Licence

[MIT](LICENSE). The tutor is free; you can support it with [PayPal](https://www.paypal.me/saaidalhallak).
