"""Rebuild every public pilot prompt and both review packets from source."""
from tempfile import TemporaryDirectory
from inputs import ROOT
from run import assess, encode, mask, prepare, read, require, write
from pathlib import Path

PILOT = ROOT / "evals/pilot"


def replay():
    data = read(PILOT / "inputs.json")
    manifest = data["manifest"]
    with TemporaryDirectory() as temp:
        root = Path(temp) / "experiment"
        prepare(root, manifest)
        for key, job in manifest["jobs"].items():
            answer = data["answers"][job["case"]][job["arm"]]
            write(root / "answers" / (key + ".txt"), answer)
        mask(root)
        require(len(data["reviews"]) == 2, "expected two reviewers")
        for i, votes in enumerate(data["reviews"], 1):
            path = root / f"review-{i}.json"
            packet = read(path)
            for pair, vote in zip(packet, votes, strict=True):
                require(pair["id"] == vote["id"], "review identity mismatch")
                pair.update(vote)
            path.write_text(encode(packet), encoding="utf-8")
        result = assess(root)
        require(encode(result) == encode(read(PILOT / "result.json")), "result drift")
        return result


if __name__ == "__main__":
    print(encode(replay()), end="")
