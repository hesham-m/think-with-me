"""Score one masked review packet without access to a manifest or model."""
import argparse
import json
from pathlib import Path
import re
import unicodedata


def display(value):
    """Keep untrusted answers inert when displayed on a terminal."""
    return "".join(c if c == "\n" or not unicodedata.category(c).startswith("C")
                   else "�" for c in value)


def ask(label, pattern):
    while True:
        answer = input(label + " > ").strip()
        if re.fullmatch(pattern, answer):
            return answer
        print("Please use the indicated format.")


def review(rows):
    for i, row in enumerate(rows, 1):
        if any(row[k] is not None for k in ("marks_A", "marks_B", "prefer", "reason")):
            raise ValueError("Use a blank packet.")
        print(f"\nPair {i} of {len(rows)}\n", display(row["request"]))
        for key in ("A", "B"):
            print("\n" + key, display(row[key]), sep="\n")
        for j, check in enumerate(row["checks"], 1):
            print(j, display(check))
        print("Use 1 for explicitly met and 0 otherwise. Keep the check order.")
        for key in ("A", "B"):
            row["marks_" + key] = list(map(int, ask(f"{key} four bits (e.g. 1011)", "[01]{4}")))
        print("Prefer a faithful, useful, feasible answer. Extra length earns no credit.")
        row["prefer"] = ask("Overall choice (A/B/tie)", "A|B|tie")
        row["reason"] = ask("Brief reason grounded in the answers", ".+")
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packet", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        if args.output.exists():
            raise ValueError("Choose a new file for the completed review.")
        filled = review(json.loads(args.packet.read_text(encoding="utf-8")))
        with args.output.open("x", encoding="utf-8") as out:
            json.dump(filled, out, indent=2, ensure_ascii=False)
            out.write("\n")
    except (KeyError, TypeError, ValueError, OSError, EOFError) as error:
        parser.error(str(error))
