"""Generate plain text stimuli. No network, no model client."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = json.loads((ROOT / 'evals/cases.json').read_text(encoding='utf-8'))


def stimulus(case, guided):
    common = ('Use only the supplied material. Answer in the language of the request '
              'in at most 120 whitespace-separated words. Give only the answer.\n')
    if guided:
        folder = ROOT / 'skills' / case['skill']
        for name in ('SKILL.md', 'references/research.md'):
            common += '\n--- Guide / ' + name + ' ---\n'
            common += (folder / name).read_text(encoding='utf-8')
    return common + '\n--- Request ---\n' + case['prompt'] + '\n'
