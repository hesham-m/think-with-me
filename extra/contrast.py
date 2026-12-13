"""Secondary exploratory comparison. Run from the evidence package root."""
import sys
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'evals'))
import run
from inputs import ROOT
BASIC='Give a practical answer. Respect the constraints, check the key assumption, explain what might go wrong and suggest a useful way to verify the result when appropriate.'
def stimulus(case,guided):
    common = ('Use only the supplied material. Answer in the language of the request '
              'in at most 85 whitespace-separated words. Give only the answer.\n')
    if guided:
        folder = ROOT / 'skills' / case['skill']
        for name in ('SKILL.md', 'references/research.md'):
            common += '\n--- Guide / ' + name + ' ---\n'
            common += (folder / name).read_text(encoding='utf-8')
    else:
        common += '\n--- Guide ---\n'+BASIC+'\n'
    return common + '\n--- Request ---\n' + case['prompt'] + '\n'
def install():
    cases=run.read(Path(__file__).with_name('arabic.json'))
    run.INDEX={x['id']:x for x in cases}
    run.stimulus=stimulus
if __name__=='__main__':
    install()
    run.main()
