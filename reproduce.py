"""Verify the recorded comparisons offline with Python 3.10+. No model calls."""
import sys
from pathlib import Path
from collections import Counter
import statistics
import hashlib

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root / 'evals'))
from extra import contrast
import run


def stats(rows):
    values = [r for r in rows if "reviews" in r]
    count = Counter()
    for row in values:
        a, b = [v["prefer"] for v in row["reviews"]]
        count[a if a == b else "disagreement"] += 1
    return dict(
        pairs=len(values),
        results={k: count[k] for k in ("guided", "direct", "tie", "disagreement")},
        checks={k: sum(sum(v["marks"][k]) for r in values for v in r["reviews"]) for k in run.ARMS},
        max_checks_per_arm=len(values)*8,
        mean_words={k: round(statistics.mean(r["words"][k] for r in values), 1) for k in run.ARMS},
        controls={k: sum(r["exact"][k] for r in rows if "exact" in r) for k in run.ARMS},
        control_pairs=len(rows)-len(values))


def compute(names, limit):
    rows = []
    for name in names:
        path = root / "records" / name
        result = run.assess(path)
        run.require(run.encode(result) == run.encode(run.read(path / "result.json")), "result drift")
        rows.extend(result["by_pair"])
    groups = sorted(set(v['skill'] for v in run.INDEX.values()))
    return dict(overall=stats(rows), limit=limit,
                over_limit={k: sum(r['words'][k]>limit for r in rows) for k in run.ARMS},
                per_skill={s: stats([r for r in rows if run.INDEX[r['case']]['skill']==s]) for s in groups},
                per_case={c: stats([r for r in rows if r['case']==c]) for c in run.INDEX if 'exact' not in run.INDEX[c]})


def calculate():
    primary = compute(['01','02','03'],120)
    contrast.install()
    followup = compute(['short'],85)
    return dict(primary=primary, contrast=followup)


if __name__ == '__main__':
    for line in (root/'records/SHA256SUMS').read_text(encoding='utf-8').splitlines():
        expected, name = line.split('  ', 1)
        run.require(hashlib.sha256((root/name).read_bytes()).hexdigest()==expected, name+" hash mismatch")
    summary = calculate()
    run.require(run.encode(summary)==run.encode(run.read(root/'summary.json')), "summary drift")
    for name, study in summary.items():
        print(name,run.encode(study['overall']))
    print('Verified all archived jobs, normalized answers, review packets and results.')
