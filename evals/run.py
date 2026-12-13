"""A paired, manual-generation experiment with masked review and strict replay."""
import argparse
import hashlib
import json
from pathlib import Path
import secrets
from inputs import CASES, stimulus

INDEX = {c["id"]: c for c in CASES}
ARMS = ("direct", "guided")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(items):
    data = dict(items)
    require(len(data) == len(items), "duplicate JSON key")
    return data


def read(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def encode(data):
    return json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2) + "\n"


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def write(path, text):
    with path.open("x", encoding="utf-8", newline="\n") as file:
        file.write(text)


def plan(ids, repeats, seed, model, settings):
    require(ids and len(ids) == len(set(ids)) and set(ids) <= set(INDEX), "bad case selection")
    require(type(repeats) is int and 1 <= repeats <= 100, "repeats must be 1..100")
    require(all(isinstance(x, str) and x.strip() for x in (seed, model, settings)), "missing metadata")
    jobs = {}
    for cid in ids:
        for rep in range(1, repeats + 1):
            for arm in ARMS:
                key = digest(encode([seed, cid, rep, arm]))[:16]
                prompt = stimulus(INDEX[cid], arm == "guided")
                jobs[key] = dict(case=cid, repeat=rep, arm=arm, sha256=digest(prompt))
    require(len(jobs) == 2 * repeats * len(ids), "job collision")
    return dict(protocol=1, cases=ids, repeats=repeats, seed=seed, model=model, settings=settings,
                rubric_sha256=digest(encode([INDEX[c] for c in ids])), jobs=jobs)


def prepare(folder, manifest):
    folder.mkdir(parents=True, exist_ok=False)
    (folder / "jobs").mkdir()
    (folder / "answers").mkdir()
    write(folder / "manifest.json", encode(manifest))
    for key, job in sorted(manifest["jobs"].items()):
        write(folder / "jobs" / (key + ".txt"), stimulus(INDEX[job["case"]], job["arm"] == "guided"))


def unmask(folder):
    meta = read(folder / "manifest.json")
    expected = plan(*(meta[k] for k in ("cases", "repeats", "seed", "model", "settings")))
    require(encode(meta) == encode(expected), "manifest or source drift")
    jobs = meta["jobs"]
    for sub in ("jobs", "answers"):
        require({p.name for p in (folder / sub).iterdir()} == {k + ".txt" for k in jobs},
                sub + " incomplete or unexpected")
    pairs = {}
    for key, job in jobs.items():
        filename = key + ".txt"
        prompt = (folder / "jobs" / filename).read_text(encoding="utf-8")
        require(digest(prompt) == job["sha256"], "changed prompt")
        answer = (folder / "answers" / filename).read_text(encoding="utf-8").strip()
        require(answer, "blank response")
        pair = (job["case"], job["repeat"])
        pairs.setdefault(pair, {})[job["arm"]] = answer
    return meta, pairs


def packet(meta, pairs, reviewer):
    require(reviewer in (1, 2), "reviewer must be 1 or 2")
    records, keys = [], {}
    for (cid, rep), answers in sorted(pairs.items()):
        case = INDEX[cid]
        if "exact" in case:
            continue
        code = digest(encode(["review", meta["seed"], cid, rep]))
        order = ARMS if (int(code, 16) + reviewer) % 2 else ARMS[::-1]
        key = digest(str(reviewer) + code)[:16]
        keys[key] = (cid, rep, order)
        records.append(dict(id=key, request=case["prompt"], checks=case["checks"],
                            A=answers[order[0]], B=answers[order[1]],
                            marks_A=None, marks_B=None, prefer=None, reason=None))
    require(len(keys) == len(records), "pair collision")
    records.sort(key=lambda r: r["id"])
    return records, keys


def answer_hashes(pairs):
    return {f"{cid}-{rep}": {arm: digest(text) for arm, text in answers.items()}
            for (cid, rep), answers in pairs.items()}


def mask(folder):
    meta, pairs = unmask(folder)
    require(not any((folder / f"review-{i}.json").exists() for i in (1, 2)), "review exists")
    write(folder / "response-lock.json", encode(answer_hashes(pairs)))
    for i in (1, 2):
        records, _ = packet(meta, pairs, i)
        write(folder / f"review-{i}.json", encode(records))


def assess(folder):
    meta, pairs = unmask(folder)
    require(read(folder / "response-lock.json") == answer_hashes(pairs), "answers changed after mask")
    results = {}
    for (cid, rep), answers in pairs.items():
        row = dict(case=cid, repeat=rep, words={k: len(v.split()) for k, v in answers.items()},
                   answer_sha256={k: digest(v) for k, v in answers.items()})
        if "exact" in INDEX[cid]:
            row["exact"] = {k: v == INDEX[cid]["exact"] for k, v in answers.items()}
        else:
            row["reviews"] = []
        results[cid, rep] = row
    for i in (1, 2):
        template, keys = packet(meta, pairs, i)
        filled = read(folder / f"review-{i}.json")
        require(isinstance(filled, list) and len(filled) == len(template), "review count")
        for original, rating in zip(template, filled):
            require(isinstance(rating, dict) and set(original) == set(rating), "review fields")
            require(all(rating[k] == v for k, v in original.items() if v is not None),
                    "changed answer, order or rubric")
            cid, rep, order = keys[rating["id"]]
            marks = {}
            for label, arm in zip("AB", order):
                bits = rating["marks_" + label]
                require(isinstance(bits, list) and len(bits) == 4 and
                        all(type(x) is int and x in (0, 1) for x in bits), "expected four binary marks")
                marks[arm] = bits
            pref, reason = rating["prefer"], rating["reason"]
            require(pref in ("A", "B", "tie") and isinstance(reason, str) and reason.strip(),
                    "missing preference or reason")
            results[cid, rep]["reviews"].append(dict(reviewer=i, A=order[0], B=order[1], marks=marks,
                prefer={"A": order[0], "B": order[1], "tie": "tie"}[pref], reason=reason))
    rows = [results[k] for k in sorted(results)]
    counts = dict(direct=0, guided=0, tie=0, disagreement=0)
    for row in rows:
        if "reviews" in row:
            a, b = [r["prefer"] for r in row["reviews"]]
            counts[a if a == b else "disagreement"] += 1
    exact = [r for r in rows if "exact" in r]
    checks = [r for r in rows if "reviews" in r]
    return dict(marks_by_reviewer=[{k: sum(sum(r["reviews"][i]["marks"][k]) for r in checks)
                                    for k in ARMS} for i in range(2)],
                max_marks_per_arm_per_reviewer=4 * len(checks),
                model=meta["model"], settings=meta["settings"], by_pair=rows,
                preference=counts, control_pairs=len(exact),
                exact_passes={k: sum(r["exact"][k] for r in exact) for k in ARMS},
                over_120={k: sum(r["words"][k] > 120 for r in rows) for k in ARMS})


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest="action", required=True)
    for name in ("prepare", "mask", "score"):
        cmd = commands.add_parser(name)
        cmd.add_argument("directory", type=Path)
        if name == "prepare":
            cmd.add_argument("--cases", nargs="+", default=list(INDEX))
            cmd.add_argument("--repeats", type=int, default=1)
            cmd.add_argument("--model", required=True)
            cmd.add_argument("--settings", required=True)
            cmd.add_argument("--seed", default=secrets.token_hex(16))
    args = cli.parse_args()
    try:
        if args.action == "prepare":
            prepare(args.directory, plan(args.cases, args.repeats, args.seed, args.model, args.settings))
        elif args.action == "mask":
            mask(args.directory)
        else:
            print(encode(assess(args.directory)), end="")
    except (OSError, ValueError, KeyError, TypeError) as error:
        cli.error(str(error))


if __name__ == "__main__":
    main()
