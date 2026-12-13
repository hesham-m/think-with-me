# Two-case pilot · 12 December 2026

[Source prompts and checks](../cases.json) · [Saved answers and votes](inputs.json) · [Decoded result](result.json)

One case per language, one response per condition, two masked model reviewers. No literal controls or other guides were run on a model in this pilot. Unit test fixtures are excluded.

| Case | Reviewer 1 · direct / guided | Reviewer 2 · direct / guided | Both preferred |
|---|---|---|---|
| C1 · workshop ledger | 4 / 4 | 4 / 3 | Direct |
| E1 · attendance | 4 / 4 | 3 / 4 | Guided |

**C1** · Both answers suggested carbon copies. The guided answer’s second option moved numbering earlier and still required the name twice. The direct option could save writing for returning trainees. That advantage depends on trainees returning, which the prompt leaves open.

**E1** · The guided answer accounted for repeat entries and undelivered tickets. One reviewer treated the direct answer’s wording about the copied count as insufficiently explicit. A further caveat is that the volunteer reported a missing counter. That does not establish traffic during the gap. Footage might be unavailable or inappropriate to access. An independent count would need a permitted source.

The two reviewers agreed on preferences and differed on two binary judgments. Each condition earned 8/8 from one and 7/8 from the other. The guided responses were longer in both pairs. These observations support no superiority or equivalence claim.

## How the record was made

The requests, criteria and four input files were prepared before response collection. Four fresh AI contexts each read one file. Each received a short file-reading wrapper. Both Arabic contexts also requested confirmation that the work was authorized, and received brief coordination replies. The wording differed slightly. No reviewer received the condition key. Two separate AI contexts in the same model family saw the pairs with opposite A/B order. These are correlated automated judgments, without human or cross-provider validation.

The saved record was assembled from the final messages. Job identifiers and packets were assigned after collection. The stored seed reconstructs IDs and review order, not model randomness or generation order. Model build, sampling and all background settings were not observable. Pilot guide selection was explicit. The reviewer scale was fixed for review, without formal preregistration. Both cases were selected deliberately. No statistical inference is warranted.

Run `python3 evals/replay.py`. Each review in the result lists which arm was A and B so its original explanation stays interpretable. The review packets and normalized hashes can be reconstructed offline.
