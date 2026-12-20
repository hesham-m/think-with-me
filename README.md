# Think With Me

[**العربية**](README.ar.md)　·　[**English**](README.md)

[**ابدأ بالعربية**](README.ar.md) — جرّب المهارات بالعربية في محادثة واحدة، دون تثبيت.

**What could make a good idea fail in practice?** Six guides for thinking with an AI assistant. Try a decision, challenge one assumption and test the next step. Release candidate 0.1.0-rc.6.

The `main` branch contains RC6 work in progress; the latest published release is [0.1.0-rc.5](https://github.com/hesham-m/think-with-me/releases/tag/v0.1.0-rc.5).

[Try in chat](START.txt) · [Download ZIP](https://github.com/hesham-m/think-with-me/archive/refs/heads/main.zip) · [Install](docs/start.md#english) · [Earlier evaluations](RESULTS.md)

[Install ZIP](dist/Think-With-Me-Install.zip) · [Try an example and a precise edit](docs/example.md)

## Try it in a minute

1. Copy [the conversation prompt](START.txt) into a fresh chat, followed by your idea. Start with this example if you like.

> Our neighbors want a book exchange on Friday. Lots of people liked the idea. Should we make it weekly?

2. Check whether the response separates interest from a completed handoff. Look for a small test and a decision that changes with the result.
3. Continue in the same chat.

> The library can open for two hours, but nobody can hold the books. What should we change?

A useful answer might pair people with overlapping pickup times before either travels. Compare with a separate chat without the prompt. Which answer actually changes your plan?

**For repeated use**, see the [setup guide](docs/start.md). Manual use applies to the current conversation. Automatic selection depends on your host. Use fictional or authorized examples only.

Prefer a copy button? Unzip the project and open `START.en.html` for English or `START.html` for Arabic. Type your own question and copy the combined prompt. The page runs offline. Paste it into the assistant you choose.

## What is included

The install folder contains the five methods and the new collaborative dialogue entry. Earlier evaluations describe previous versions. No general improvement or universal automatic activation is claimed.

## Pick the question that is still open

| When you need to know… | Guide | Visible result |
|---|---|---|
| Should we commit? | [Collaborative Dialogue](install/skills/ct-collaborative-dialogue/SKILL.md) | A small trial and a reason to change course |
| What could transfer from another field? | [Analogical Discovery](install/skills/ct-analogical-discovery/SKILL.md) | A mechanism, a broken assumption and a test |
| What else could change the experience? | [Creative Exploration](install/skills/ct-creative-exploration/SKILL.md) | Different ways to act and who takes on the work |
| Which explanation fits? | [Evidence-Driven Investigation](install/skills/ct-evidence-driven-investigation/SKILL.md) | An observation that separates competing causes |
| Where will the problem move? | [Systems Thinking](install/skills/ct-systems-thinking/SKILL.md) | A dependency, delay or bottleneck and a system outcome |
| Does the conclusion follow? | [Metacognition](install/skills/ct-metacognition/SKILL.md) | A check that could uphold or narrow the conclusion |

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
