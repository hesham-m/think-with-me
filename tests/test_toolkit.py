"""Offline checks for release structure, negative controls and paired review."""
import json
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "evals"))
from run import CASES, INDEX, assess, encode, mask, packet, plan, prepare, read, stimulus, unmask
from replay import replay


class Source(unittest.TestCase):
    def test_skill_contract(self):
        skills = list((ROOT / "skills").iterdir())
        self.assertEqual(len(skills), 5)
        for folder in skills:
            content = (folder / "SKILL.md").read_text(encoding="utf-8")
            front, body = content.removeprefix("---\n").split("\n---\n", 1)
            self.assertTrue(content.startswith("---\n"))
            self.assertRegex(folder.name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
            self.assertLessEqual(len(folder.name), 64)
            name, desc = front.splitlines()
            self.assertEqual(name, "name: " + folder.name)
            self.assertTrue(desc.startswith("description: "))
            description = json.loads(desc.removeprefix("description: "))
            self.assertTrue(isinstance(description, str) and 1 <= len(description.strip()) <= 1024)
            self.assertLess(len(body.splitlines()), 500)
            for ref in ("examples", "research"):
                rel = "references/" + ref + ".md"
                self.assertIn(rel, body)
                self.assertTrue((folder / rel).read_text(encoding="utf-8").strip())

    def test_coverage(self):
        self.assertEqual(len(INDEX), len(CASES))
        for folder in (ROOT / "skills").iterdir():
            rows = [r for r in CASES if r["skill"] == folder.name]
            open_rows = [r for r in rows if "checks" in r]
            self.assertEqual(len([r for r in rows if r.get("exact")]), 1)
            self.assertEqual({bool(re.search("[ء-ي]", r["prompt"])) for r in open_rows}, {True, False})
            for row in open_rows:
                self.assertEqual(len(set(row["checks"])), 4)
        self.assertEqual(len(CASES), 15)

    def test_stimuli(self):
        for case in CASES:
            direct = stimulus(case, False)
            guided = stimulus(case, True)
            self.assertNotIn("SKILL.md", direct)
            self.assertIn("name: " + case["skill"], guided)
            for prompt in (direct, guided):
                self.assertTrue(prompt.endswith(case["prompt"] + "\n"))
                for check in case.get("checks", []):
                    self.assertNotIn(check, prompt)

    def test_local_links(self):
        for path in ROOT.rglob("*.md"):
            for target in re.findall(r'\]\(([^)]+)\)', path.read_text(encoding="utf-8")):
                if not target.startswith(("https://", "#")):
                    self.assertTrue((path.parent / target.split("#")[0]).exists(), (path, target))

    def test_replay(self):
        result = replay()
        self.assertEqual(result["preference"], dict(direct=1, guided=1, disagreement=0, tie=0))
        self.assertEqual(result["control_pairs"], 0)

    def test_bad_plan(self):
        for ids in ([], ["Z9"], ["C1", "C1"]):
            with self.assertRaises(ValueError):
                plan(ids, 1, "secret", "model", "settings")


class Run(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "run"
        self.meta = plan(list(INDEX), 2, "fixed", "synthetic", "unit test")
        prepare(self.path, self.meta)
        for key, job in self.meta["jobs"].items():
            text = INDEX[job["case"]].get("exact", "mock " + job["arm"])
            if job["case"] == "X2" and job["arm"] == "guided":
                text += " extra"
            (self.path / "answers" / (key + ".txt")).write_text(text, encoding="utf-8")

    def test_reproducible(self):
        self.assertEqual(self.meta, plan(list(INDEX), 2, "fixed", "synthetic", "unit test"))
        self.assertEqual(len(self.meta["jobs"]), 60)

    def test_no_overwrite(self):
        with self.assertRaises(FileExistsError):
            prepare(self.path, self.meta)

    def test_changed_job(self):
        next((self.path / "jobs").iterdir()).write_text("modified")
        with self.assertRaises(ValueError):
            mask(self.path)

    def test_empty_or_missing(self):
        path = next((self.path / "answers").iterdir())
        path.write_text(" ")
        with self.assertRaises(ValueError):
            mask(self.path)
        path.unlink()
        with self.assertRaises(ValueError):
            mask(self.path)

    def test_metadata_change(self):
        self.meta["rubric_sha256"] = "stale"
        (self.path / "manifest.json").write_text(encode(self.meta), encoding="utf-8")
        with self.assertRaises(ValueError):
            unmask(self.path)

    def test_counterbalance(self):
        meta, pairs = unmask(self.path)
        maps = []
        for i in (1, 2):
            rows, keys = packet(meta, pairs, i)
            self.assertEqual(len(rows), 20)
            self.assertNotIn("seed", encode(rows))
            maps.append({(cid, rep): order for cid, rep, order in keys.values()})
        for key in maps[0]:
            self.assertEqual(maps[0][key], maps[1][key][::-1])

    def fill(self):
        mask(self.path)
        for i in (1, 2):
            path = self.path / f"review-{i}.json"
            rows = read(path)
            for row in rows:
                row.update(marks_A=[1]*4, marks_B=[0]*4, prefer="A", reason="synthetic fixture")
            path.write_text(encode(rows), encoding="utf-8")

    def test_disagreement_and_controls(self):
        self.fill()
        result = assess(self.path)
        self.assertEqual(result["preference"]["disagreement"], 20)
        self.assertEqual(result["exact_passes"], dict(direct=10, guided=8))

    def test_incomplete_review(self):
        mask(self.path)
        with self.assertRaises(ValueError):
            assess(self.path)

    def test_stale_rating(self):
        self.fill()
        next((self.path / "answers" / (k + ".txt") for k, j in self.meta["jobs"].items()
              if j["case"] == "C1")).write_text("replacement")
        with self.assertRaises(ValueError):
            assess(self.path)

    def test_invalid_reviews(self):
        self.fill()
        path = self.path / "review-1.json"
        original = read(path)
        for name, value in (("marks_A", [1, 0, True, 1]), ("marks_B", [1, 1, 2, 1]),
                            ("reason", " "), ("prefer", "both"), ("id", "duplicate")):
            bad = [dict(original[0], **{name: value})] + original[1:]
            path.write_text(encode(bad), encoding="utf-8")
            with self.assertRaises(ValueError):
                assess(self.path)

    def test_duplicate_json(self):
        f = self.path / "duplicate.json"
        f.write_text('{"a":1,"a":2}')
        with self.assertRaises(ValueError):
            read(f)

    def test_control_after_mask(self):
        self.fill()
        job = next(k for k, v in self.meta["jobs"].items() if v["case"] == "X1")
        (self.path / "answers" / (job + ".txt")).write_text("edited")
        with self.assertRaises(ValueError):
            assess(self.path)


class Export(unittest.TestCase):
    def test_copy_and_text(self):
        sys.path.insert(0, str(ROOT / "tools"))
        from export import export
        with TemporaryDirectory() as tmp:
            for folder in (ROOT / "skills").iterdir():
                output = Path(export(folder.name, Path(tmp)))
                for f in folder.rglob("*.md"):
                    self.assertEqual(f.read_bytes(), (output / f.relative_to(folder)).read_bytes())
                    self.assertIn(f.read_text(encoding="utf-8"), export(folder.name))
                with self.assertRaises(FileExistsError):
                    export(folder.name, Path(tmp))
            with self.assertRaises(ValueError):
                export("../outside", Path(tmp))


class Reviewer(unittest.TestCase):
    def test_review(self):
        import io
        from unittest.mock import patch
        from review import review, display
        self.assertNotIn("\x1b", display("\x1b[31mhello"))
        rows = [dict(request="سؤال", A="x", B="y", checks=["1", "2", "3", "4"],
                     marks_A=None, marks_B=None, prefer=None, reason=None)]
        with patch("builtins.input", side_effect=["11", "1101", "0101", "other", "tie", "reason"]), \
                patch("sys.stdout", new=io.StringIO()):
            result = review(rows)
        self.assertEqual(result[0]["marks_A"], [1, 1, 0, 1])
        self.assertEqual(result[0]["prefer"], "tie")
        with self.assertRaises(ValueError):
            review(result)
