from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class LanguageTest(unittest.TestCase):
    def test_both_pages(self):
        rule = (ROOT / 'PROJECT-RULE.txt').read_text(encoding='utf-8').strip()
        for page, other, lang, direction in [('START.html', 'START.en.html', 'ar', 'rtl'), ('START.en.html', 'START.html', 'en', 'ltr')]:
            html = (ROOT / page).read_text(encoding='utf-8')
            self.assertIn(f'lang="{lang}" dir="{direction}"', html)
            self.assertIn(f'href="{other}"', html)
            expected = (ROOT / 'PROJECT-RULE.ar.txt').read_text(encoding='utf-8').strip() if lang == 'ar' else rule
            self.assertIn(expected, html)
            self.assertNotIn('https://', html)

    def test_six_guides_in_each_language(self):
        for name in ['README.md', 'README.ar.md']:
            text = (ROOT / name).read_text(encoding='utf-8')
            for guide in (ROOT / 'install/skills').iterdir():
                self.assertIn(f'(install/skills/{guide.name}/SKILL.md)', text)
            self.assertIn('(README.ar.md)', text)
            self.assertIn('(README.md)', text)

    def test_arabic_copy(self):
        import json
        html = (ROOT / 'START.html').read_text(encoding='utf-8')
        prompt = (ROOT / 'START.ar.txt').read_text(encoding='utf-8')
        self.assertIn(json.dumps(prompt, ensure_ascii=False), html)
        self.assertNotIn('# Think together', html)
        self.assertIn('ct-collaborative-dialogue', html)
        self.assertIn('dir="rtl"', (ROOT / 'README.ar.md').read_text(encoding='utf-8'))
