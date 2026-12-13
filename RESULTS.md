# What did the guides change?

The guide texts included here match the public RC1 texts exactly. These are archived RC1 observations. RC2 adds evidence and exercises. No new inference was performed for this table.

| Guide | Guided preferred | Direct preferred | Tie | Split | Checks, direct → guided (out of 48) |
|---|---:|---:|---:|---:|---:|
| analogical-discovery | 5 | 1 | 0 | 0 | 39 → 46 |
| creative-exploration | 4 | 2 | 0 | 0 | 42 → 48 |
| evidence-driven-investigation | 4 | 0 | 0 | 2 | 43 → 48 |
| metacognition | 0 | 0 | 2 | 4 | 48 → 48 |
| systems-thinking | 6 | 0 | 0 | 0 | 42 → 48 |

Each row covers two open prompts repeated three times. Both arms passed all 15 exact-edit controls. The guided responses averaged 87.9 words and direct responses 77.4. In a separate comparison against a short practical prompt on five new tasks, readers preferred the guides three times and the short prompt twice, while the checks were 38/40 vs 39/40. The metacognition row illustrates why check totals and preference can differ.

The [workshop](workshop/README.md), [two-case pilot](evals/pilot/README.md) and [conversation demo](docs/continue.ar.html) are separate exercises. Never pool these outcomes. The workshop used a private guide in four sessions. The public materials support scoring and replay, and every input of the main RC1 comparison is available.

## Replay


From the extracted root use `python3 reproduce.py` or `py -3 -X utf8 reproduce.py` on Windows with Python 3.10+. No external packages, model access or API keys required. This verifies the recorded results. Fresh inference will vary. Use the JSON records below for individual outputs.

- `summary.json` contains both comparisons. Read the primary and secondary results separately.
- `records/01`, `02` and `03` are independent job lists for the same 15 questions. Each has a different random identifier seed. The original two-case pilot contributes no data.
- The primary study used all cases with one direct and one guided answer per round. The secondary `records/short` used five new Arabic tasks, once per condition. There, “direct” labels a short generic prompt and “guided” labels the original selected guide and its reading. See `extra/contrast.py` for the exact replacement. Its cap is 85 words. The inherited 120-word field in each result is superseded by the limit-specific summary.
- Every folder includes frozen stimuli, model answers, normalized hashes, masked reviews with position-specific judgments, the decoding manifest and decoded results. The two reviewers see the opposite order. Identifiers and seeds are for audit only. Never show them to reviewers in a new study.
- Recreate new plans using `python3 evals/run.py prepare NEW_DIR --model MODEL --settings SETTINGS`. For the extra study use `python3 extra/contrast.py` instead of `python3 evals/run.py` for all steps. See [evals/README.md](evals/README.md) for the rating protocol. The pilot is stored separately under evals/pilot.

## Scope and limitations

The primary comparison used fresh AI sessions without the parent conversation, one assigned input file at a time. The coordinator started jobs in filename order with concurrent independent sessions. The common wrapper instructed each session to read its assigned file only and save the final text, with no other sources. Host-level instructions may remain and model version, sampling, caches and background context were not independently controllable. The comparison measures explicit text provision, not automatic activation. No repeated generation based on quality. Each round used two fresh automated review contexts from the same family. Their four checks are equally weighted. Overall preference is independent of check sums. Only matching preferences count as consensus. Votes and repetitions are correlated. There are ten distinct open prompts in the main study. There were no human raters or independent provider comparisons.

The three primary plans were fixed before scoring, with the second and third added while the first round was being collected. The follow-up was designed after seeing primary results. The follow-up and length and language breakdowns are exploratory. Criteria may favor behaviors the prompts encourage. No performance guarantee or statistical generalization is supported.

The hosted evaluation wrapper was “Parent completed governance bootstrap, reuse. Standalone synthetic task. Read only io/<job>/q via cat. Follow that file. Write only the final answer to io/<job>/a via shell redirection. No other inputs or tools. Reply saved.” The archived job file is the data inside that local wrapper. Reviewers were directed to treat outputs as data, score explicit satisfaction, prefer useful, faithful, clear and feasible answers without rewarding length, and give a brief comparison in Arabic. Reviewer A/B positions are decoded per row.
