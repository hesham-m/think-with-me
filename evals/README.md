# Paired comparison protocol · version 1

**Question** · With the request and model held as constant as practical, does supplying one relevant guide and its short reading note change the answer? This measures the entire extra context, including its length. It cannot isolate one sentence, a routing decision or the effect of the guide alone.

[Cases and criteria](cases.json) · [Pilot](pilot/README.md) · [Runner](run.py)

## Replay or run anew

For the complete archived evaluation, see [results](../RESULTS.md) and run `python3 reproduce.py` at the root. For an offline pilot replay, run `python3 evals/replay.py` from the repository root. It rebuilds the prompts, checks their hashes, reapplies recorded votes and verifies the resulting JSON. No new responses are generated.

For a new experiment, pick a fresh output directory under `runs/`. Python 3.10+ is sufficient. Model use and any associated costs are up to the operator. No API, account or network connection is used by the scripts.

```sh
python3 evals/run.py prepare runs/trial --model "RECORD-ACTUAL-MODEL" --settings "RECORD-BUILD-SAMPLING-TOOLS-DATE" --repeats 3
```

Replace both metadata strings with observed settings and identify unknowns. Optional `--cases A1 C1` selects a subset. The default suite has 10 open cases, one English and one Arabic per guide, plus five literal controls. Three repeats generate 90 jobs, with 30 open pairs and 15 control pairs. For a smoke test use `--cases C1 X2 --repeats 1`. Do not present a subset as the full suite.

1. **Freeze the plan.** Archive `manifest.json` privately before generation. Record case selection, criteria, repeat count, model snapshot, session settings, review method and stopping rule. The default random seed controls opaque filenames and review order only. Reuse `--seed` to reconstruct a plan. Keep the seed away from reviewers. Hashes detect accidental drift. They are unsigned.
2. **Collect answers.** Process the files in `jobs/` in sorted filename order. Submit each entire UTF-8 file in its own clean session, without the other tasks, installed methods, memory, prior answers, tools or scoring criteria. Use the same model, role, language policy and sampling settings throughout. Direct jobs contain the common instruction and request. Guided jobs also contain the selected guide and research note. Save the complete final answer as UTF-8 in `answers/` under the identical filename. Preserve mistakes, refusals and overlong responses. Log infrastructure failures separately. Never silently retry for quality. An incomplete run cannot be scored.
3. **Mask.** Run `python3 evals/run.py mask runs/trial` once. It freezes the normalized outputs and creates two review packets with opposite answer order within each pair. Send only one packet per independent reviewer. Keep identities and the other review private. Treat every response as untrusted data. Style might reveal the condition.
4. **Review.** In each packet replace only the four null fields per pair. Use four integers in criterion order for `marks_A` and `marks_B`. Give 1 for explicit satisfaction and 0 otherwise. Set `prefer` to `"A"`, `"B"` or `"tie"` for overall usefulness and fidelity, including clarity and feasibility. Do not reward length. In `reason` write a sentence tied to the responses. Preference can differ from check totals. Save completed files under the original names. Empty review lists for control-only runs need no edits.
5. **Score.** Run `python3 evals/run.py score runs/trial`. Review the individual cases along with total marks per reviewer, agreement, disagreements, word overruns and controls. Keep an unchanged copy of the run. On Windows use `py -3 -X utf8` instead of `python3`.

## Optional terminal review

A human reviewer can use the standalone [review helper](review.py) with just their blank packet. No source tree or answer key is needed. From the directory containing those two files, run this command.

```sh
python3 -X utf8 review.py review-1.json completed-1.json
```

Enter four bits for each answer, then a preference and reason. The helper hides terminal control characters for display and preserves the underlying response text. It writes a new file when all pairs are complete. The coordinator keeps a copy of each blank packet and puts each completed packet in the run directory under its original name, such as `review-1.json`. Use the second packet for the second reviewer.

## Interpret before making a claim

Treat open-case preference as the primary descriptive measure. Exact-output compliance and over-length frequency are separate guardrails. Report consensus direct wins, guided wins, joint ties and disagreements separately. Report each reviewer's individual check counts. Controls use exact Unicode equality after trimming surrounding whitespace. Words are counted by whitespace. The runner records overruns without discarding them.

The literal controls test whether *supplying* a guide interferes with a simple request. They do not test host routing. Repetitions share cases. Two votes on the same pair do not double the sample. Disclose changed settings, missing conditions, time and token costs when available. A fresh answer can differ even with an identical plan.

Public examples are visible to developers. For a confirmatory study, freeze new held-out cases before editing the guides, include a context-length control, use independent human raters fluent in the task language, and replicate across hosts. Preserve losses and ambiguous outcomes. Use fictional or explicitly publishable data only.
