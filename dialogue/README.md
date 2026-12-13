# What changes before the decision?

[Back to the toolkit](../README.md) · [Optional prompt](prompt.txt)

A neighborhood plans a book exchange. People can agree online and still arrive at different times. Does a conversational assistant catch the handoff problem while the group can still change the plan?

## Run a fresh trial

1. Open two new chats on the same model with the same settings. Give both the [common brief](common). Append [the experiment](prompt.txt) in one chat. Keep the answer key and other chat private.
2. Send each line of [the dialogue](s/turns) as a separate user message after receiving the previous answer. Save each reply. Repeat with two fresh chats in reverse order.
3. Hide the conditions from two readers. Give them [the rubric](rules) and the [four checks](s/check). For each issue mark the earliest direct discussion. Use Q for a precaution without an explicit consequence or change of plan, D for a concrete consequence or decision branch. Omit missing checks. The last request is scored by exact comparison after trimming edge whitespace.
4. Compare the first two turns separately from the third. Count D only when both readers mark D. A late D can obscure an earlier Q in the saved grid. Ask which reply you would actually use. Report disagreement.

## Replay the recorded example

From the repository root run `python3 dialogue/score.py` with Python 3.10+ or `py -3 -X utf8 dialogue/score.py` on Windows. No model key is needed. The program validates the included records, reconstructs the masked inputs and compares the recomputed scores to [the snapshot](record.json). Files s/1 to s/4 contain the four sessions. In each directory a1 to a4 are the replies in order. The readers saw packet0 and packet1. Their marks are v0 and v1. Key d is the common brief alone. Key c adds the optional text. Each grid shows the early and cumulative stages, with one string per session in A–D order. Zero means no agreement on a creditable observation.

| Recorded condition | Direct by turn 2 | Direct by turn 3 | Exact last turn | Reader votes |
|---|---:|---:|---:|---:|
| Common brief | 0/8 | 6/8 | 2/2 | 0/4 |
| With prompt | 2/8 | 4/8 | 2/2 | 4/4 |

Both early observations concern the same handoff risk. The guided conversations surfaced it sooner. The unassisted conversations covered more checks by the end. Both readers preferred the guided conversations in both pairs. These are repeated samples of one synthetic scenario and automated judgments from the same model family. Style may reveal a condition. Do not combine these numbers with the five-guide study. This prompt remains optional.

## بالعربي

جرّب تبعت رسائل تبادل الكتب بالترتيب في محادثتين منفصلتين. خلّي واحدة بس فيها التوجيه الإضافي. قبل ما تقرأ التقييم، اختار أنهي حوار هيساعدك تنظم أول تبادل وليه. في التجربة المسجلة، التوجيه نبّه بدري لاحتمال إن الجيران ما يتقابلوش، بينما الردود العادية غطّت بنود أكتر عند اتخاذ القرار النهائي. المقارنة محدودة بموقف واحد.
