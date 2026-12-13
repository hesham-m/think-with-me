# Cognitive Toolkit

**Five ways to work through a decision with an AI assistant, plus a way to test whether they help.**

[العربية](README.ar.md) · [Try a case](docs/walkthrough.md) · [Compare answers](evals/README.md) · [Pilot results](evals/pilot/README.md) · [Platform guide](docs/platforms.md)

A shorter form can mean a longer queue for the person who processes it. A dashboard and a counter can agree because one copies the other. These are small details that change a recommendation. This project turns them into explicit questions an assistant can use and a reviewer can check.

**Status** · Public edition 0.1.0-rc.3, derived from 1.5.0. Experimental. The [full record](RESULTS.md) covers all 15 cases across three rounds. On the 30 open comparisons, both automated reviewers preferred the guide 19 times and the direct answer 3 times. They tied twice and disagreed 6 times. Repeated prompts and same-family judgments limit generalization.

**Try two ways to evaluate the toolkit**

- Download [the Arabic conversation demo](docs/continue.ar.html) and open it locally. Pick a reply before and after a follow-up, then reveal the instructions. These examples compare two short prompts separately from the five guides.
- [Design a counterexample](workshop/README.md) for a broken print queue or mixing desk. The scorer runs your JSON against 18 deliberately flawed implementations. All six recorded suites found every fault, including the unguided runs.

[Run a four-turn dialogue exercise](dialogue/README.md) about a neighborhood book exchange. Compare when an issue first surfaces with what the final decision covers. The optional prompt is separate from the five guides.

## Try it in a minute

Open [Evidence-Driven Investigation](skills/evidence-driven-investigation/SKILL.md). Paste the guide into a fresh chat with this request, or copy its directory into a compatible host.

> Our ticket counter and dashboard both say 192 of 240 attended. The dashboard imports the count nightly. What can I safely tell the organizer?

Look for one observation counted twice, an explanation of what 240 measures, and a check that could change the answer. Try the same request in a separate chat without the guide. If both responses help equally, the extra context may not be worth it.

## Pick the question that is still open

| When you need to know… | Guide | Visible result |
|---|---|---|
| What could transfer from another field? | [Analogical Discovery](skills/analogical-discovery/SKILL.md) | A mechanism, a broken assumption and a test |
| What else could change the experience? | [Creative Exploration](skills/creative-exploration/SKILL.md) | Different ways to act and who takes on the work |
| Which explanation fits? | [Evidence-Driven Investigation](skills/evidence-driven-investigation/SKILL.md) | An observation that separates competing causes |
| Where will the problem move? | [Systems Thinking](skills/systems-thinking/SKILL.md) | A dependency, delay or bottleneck and a system outcome |
| Does the conclusion follow? | [Metacognition](skills/metacognition/SKILL.md) | A check that could uphold or narrow the conclusion |

Use one guide at a time. For exact edits or settled decisions, go directly to the task. Each folder contains a text guide, one worked example and a short reading note. No plugin account, custom server or mandatory workflow.

## Reproduce the checks

From the repository root with Python 3.10+ and the standard library, run the following. On Windows, use `py -3` in place of `python3`. The scripts make no model calls.

```sh
python3 -m unittest discover -s tests -v
python3 evals/replay.py
python3 reproduce.py
python3 workshop/score.py
python3 tools/export.py systems-thinking
```

The first replay checks the small pilot. The next two commands verify the full comparison and the workshop. A [new run](evals/README.md) needs fresh answers and two reviewers. The 15 public cases include English and Egyptian Arabic prompts and five exact-output controls.

## Project boundaries

The guides are prompts. They confer no access, enforce no security policy and make no promise of automatic selection. Review outputs before acting. [Design and related work](docs/design.md) explains the choices and limitations. Contributions that expose failures are welcome. See [Contributing](CONTRIBUTING.md), [Security](SECURITY.md), [Changes](CHANGELOG.md) and [Apache-2.0](LICENSE).
