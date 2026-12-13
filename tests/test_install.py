"""Check the shipped conversation and the two ways to start. No network."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
INSTALL = ROOT / 'install'
GUIDES = INSTALL / 'skills'
ENTRY = 'ct-collaborative-dialogue'


def read(path):
    return path.read_text(encoding='utf-8')


class ReleaseTest(unittest.TestCase):
    def test_identifiers(self):
        self.assertEqual(json.loads(read(INSTALL / 'plugin.json'))['version'], '0.1.0-rc.5')
        names = {'ct-' + p.name for p in (ROOT / 'skills').iterdir() if p.is_dir()}
        self.assertEqual({p.name for p in GUIDES.iterdir() if p.is_dir()}, names | {ENTRY})
        self.assertEqual(len(names), 5)

    def test_implicit_allowed(self):
        for p in GUIDES.glob('*/SKILL.md'):
            config = json.loads(read(p.parent / 'agents/openai.yaml'))
            self.assertIs(config['policy']['allow_implicit_invocation'], True)
            self.assertIn('name: ' + p.parent.name + '\n', read(p))

    def test_prompt(self):
        body = read(GUIDES / ENTRY / 'SKILL.md').split('---', 2)[2].strip()
        self.assertEqual(read(ROOT / 'START.txt').strip(), body)

    def test_project_rule(self):
        rule = read(ROOT / 'PROJECT-RULE.txt').strip()
        self.assertIn(ENTRY, rule)
        self.assertIn(rule, read(ROOT / 'START.en.html'))
        self.assertIn('Skip literal requests', rule)

    def test_stable_names(self):
        manifest = json.loads(read(INSTALL / 'plugin.json'))
        self.assertEqual(manifest['extensions']['com.openai']['interface']['displayName'], 'Cognitive Toolkit')
        for folder in GUIDES.iterdir():
            self.assertRegex(folder.name, r'^ct-[a-z]+(-[a-z]+)*$')
            self.assertTrue((folder / 'SKILL.md').is_file())
