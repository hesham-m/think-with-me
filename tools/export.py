"""Print one self-contained text guide or copy one skill to a NEW local folder."""
import argparse
from pathlib import Path
import shutil

SKILLS = Path(__file__).resolve().parents[1] / "skills"
FILES = ("SKILL.md", "references/research.md", "references/examples.md")


def export(name, parent=None):
    if name not in {d.name for d in SKILLS.iterdir() if d.is_dir()}:
        raise ValueError("unknown skill")
    folder = SKILLS / name
    if folder.is_symlink() or any((folder / rel).resolve() != folder / rel for rel in FILES):
        raise ValueError("unexpected link in source")
    data = [(rel, (folder / rel).read_text(encoding="utf-8")) for rel in FILES]
    if parent is None:
        return "\n".join("## File " + key + "\n\n" + body for key, body in data)
    target = parent / name
    target.mkdir(exist_ok=False, parents=True)
    (target / "references").mkdir()
    for rel, _ in data:
        shutil.copyfile(folder / rel, target / rel)
    return str(target)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("name")
    cli.add_argument("--into", type=Path, help="Destination parent directory")
    args = cli.parse_args()
    try:
        print(export(args.name, args.into))
    except (ValueError, OSError) as exc:
        cli.error(str(exc))
