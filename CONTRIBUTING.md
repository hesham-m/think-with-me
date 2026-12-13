# Contributing

A useful contribution starts with a situation in which following a guide gave poor advice. Include a fictional prompt, what went wrong, the smallest observable correction and a nearby case where the guide should stay quiet.

1. Keep a method edit separate from a change to its scoring criteria. Include a short positive example and one boundary case.
2. Use the [evaluation protocol](evals/README.md). State the sample size, model settings, selection method, reviewer independence and any losses. Label illustrations as illustrations.
3. Run `python3 -m unittest discover -s tests -v` and `python3 evals/replay.py`. Keep personal run directories out of commits. Review the diff for identifiers and credentials.
4. If an edit changes a recorded pilot prompt, preserve the old result. Version the affected fixture with its original public input or replace it with a clearly labeled fresh experiment and explain the change. Never relabel a historical score.
5. Submit only work you may contribute under Apache-2.0. Credit sources, disclose material AI assistance and remove confidential data. Treat other contributors respectfully and focus feedback on evidence.

The source uses UTF-8, LF endings, Python’s standard library and one Markdown folder per method. Translations should preserve the decision boundary as well as the wording.

## Verify the evidence

From the repository root run the following in addition to the pilot checks.

```sh
python3 reproduce.py
python3 -m unittest discover -s workshop -v
python3 workshop/score.py
```

The release checksum file at the root covers the distributed snapshot. The separate records/SHA256SUMS is used for replay so edits to the documentation do not invalidate recorded observations. Keep original submissions and scores unchanged. For a changed method or challenge, retain a versioned copy of the old stimulus and evaluator before recording a new result. Keep raw personal experiments outside the repository.
