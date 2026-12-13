# Can your tests catch the mistake?

A small offline challenge about a mixing desk, a print shop and a render queue.
Design a few examples that separate an implementation from its intended contract.
This kit uses fictional inputs, no model API, no network and no third-party packages.

## Try before opening the answers

Read only challenge.txt. Produce a JSON file outside this folder with the requested
three arrays. For a fresh model session give it that file's text alone, or put
revision.txt before it to try a self-review prompt. Do not show the implementation,
the fault names or the recorded answers. Use the same model, settings and budget
for comparisons. The revision-only variant was not a separate arm in the recorded run.
Keep unsuccessful attempts and report any changes of format.

From the workshop directory, use Python 3.12 or 3.13.

```sh
python3 score.py ../your-tests.json
python3 -m unittest -q
python3 score.py
```

The first command scores your own file. Omit it for replay only. On Windows substitute
`py -3.12 -X utf8` if installed. Windows was not tested. GNU sha256sum users can also
run `sha256sum -c SHA256SUMS` from the repository root before changing files.

Each accepted trace begins from empty state. The scorer checks its expected output
against a reference. A wrong expectation is a false alarm and receives no credit.
Invalid traces get a separate count. A malformed document or duplicate key stops
scoring. A case with over three tests is rejected. For each case the scorer runs six
intentionally flawed variants, one fault at a time. A mismatch at any position on a
correct trace detects that variant once. The model does not execute submitted code.
Use small JSON files from trusted sources. The scorer is a local teaching tool.

## What the trial showed

Two sessions per condition, all from the same GPT-6 family. D used only challenge.txt.
I added a private investigation guide and its research note. I+ also added
revision.txt. The session numbering is in score.py. Each session saw all three
tasks, with a shared instruction on delivery as JSON, without running tests.
The scoring plan and engine were fixed locally before generation. There is no
external timestamp or guarantee of isolation. Exact model build, settings and seed
are unavailable. Answers and observed results can be replayed. Fresh independent
generation of the private conditions requires the original private guide, which
is excluded. No automatic invocation test is implied.

All six suites detected 18 of 18 modeled faults with no observed false alarms.
The 54 submitted traces also agree with a second reference written after collection
in test_checks.py. This is a ceiling result. It cannot establish that the prompts
are equivalent or that any prompt improves outcomes. The exercise asks explicitly
for tests and does not measure spontaneous review. The examples describe local
state machines, not wall-clock scheduling, concurrent writes or real deployments.

The archive includes all six submissions, the full result with misses, nine unit tests,
the initial plan and the short experimental prompt. It is a standalone review draft.
