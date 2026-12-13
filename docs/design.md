# Design choices and related work

The unit of collaboration is an unresolved decision. Each guide names something another person can inspect in the answer. A plausible story needs a way to fail. A proposed shortcut needs an account of who does the remaining work. A confident conclusion needs evidence that matches the question.

## Neighboring projects

Reviewed 12 December 2026. These comparisons concern public documentation and scope. No competing implementation was benchmarked or bundled.

| Project | Useful precedent | Choice here |
|---|---|---|
| [anthropics/skills](https://github.com/anthropics/skills) | Standalone examples and discoverable directories | Keep each method portable, with short local references |
| [Superpowers](https://github.com/obra/superpowers) | A software workflow including brainstorming and behavior tests | Let a single discussion end at a decision without beginning implementation |
| [Fabric](https://github.com/danielmiessler/fabric) | Reusable patterns that can be read individually | Ship a plain-text export alongside the directory format |
| [Promptfoo](https://github.com/promptfoo/promptfoo) | Structured model and prompt comparisons | Offer a small, offline, manual-input protocol with counterbalanced review for people without API access |

## Why these boundaries matter

- An analogy offers a candidate explanation. Validate it with observations from the target.
- A fresh proposal can fix a pain point and still create work elsewhere. Follow one person through the change.
- A failure may have several causes. Identify a record where they predict different outcomes.
- An apparent queue improvement can be a transfer to another station. Track completion across the boundary.
- Repeating a judgment adds little when the weakness is a denominator, missing comparison or old record.

A text guide has no built-in access to sources or ability to enforce a decision. The optional readings in each folder motivate design choices. Findings from those publications do not establish any outcome for this package.

## Changes from 1.5.0

The public edition preserves the five method names and their core procedures. It rewrites scope and data boundaries, replaces contextual examples and reading notes, shortens the optional discovery material and drops account manifests and host-specific metadata. Public cases and automation have their own version history. No results from previous private iterations are attributed to this edition.

Development used AI assistance for drafting, code, example generation and automated review. Pilot ratings are model judgments. The strongest next contribution is a new held-out case that breaks an assumption, with an independent human review.
