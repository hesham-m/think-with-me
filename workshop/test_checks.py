import unittest
from score import *
def reference(k,events):
    # Separate oracle using history, a list of successful jobs and per-slot age.
    hist=[];first={};jobs=[];result=[]
    for e in events:
        hist.append(e)
        if k=='A':
            main=[]
            for slot in ['M1','M2']:
                last=next((v for v in hist[::-1] if v.startswith(slot)),None)
                main.append(last[-1] if last and '-'+last not in hist else '.')
            result.append(''.join(main))
        elif k=='B':
            c=e[0]
            if c not in 'R!':
                key=e[-3:-1]
                q=int(e[-1])
                code='O' if first.setdefault(key,q)==q else 'C'
                if c=='~':code='L'
            else:code='R' if c=='R' else 'B'
            result.append(code+str(sum(first.values())))
        else:
            if e=='H':code='H'
            elif e=='+':
                for t in jobs:t[1]-=1
                code='.'
            elif e.startswith('F'):
                t=jobs[int(e[1:])-1]
                code='Y' if t[1]>0 else 'N'
                t[1]=0
            elif any(label==e and age>0 for label,age in jobs):code='X'
            else:
                jobs.append([e,3]);code=str(len(jobs))
            result.append(code)
    return result

class Trial(unittest.TestCase):
    def test_oracle(self):
        for f in (BASE/'records').glob('*.json'):
            for k,tests in load(f).items():
                for t in tests:
                    x=t['events']
                    self.assertEqual(run(k,x),reference(k,x))
    def test_replay(self):self.assertEqual(replay(),load(BASE/'results.json'))
    def test_witnesses(self):
        for k,fs in FAULTS.items():
            missed=set(fs)
            for f in (BASE/'records').glob('*.json'):
                missed.intersection_update(score(load(f))['cases'][k]['missed'])
            self.assertFalse(missed)
    def test_bad(self):
        for k,x in [('A',['-M1a']),('A',['P1a','P1a']),('B',['!~2a1']),('C',['G','G','F2']),('C',['H']*9)]:
            with self.assertRaises(ValueError):run(k,x)
    def test_false(self):
        s=score({'A':[dict(events=['M1a'],expected=['..'])],'B':[],'C':[]})
        self.assertEqual((s['false_alarms'],s['detected']),(1,0))
    def test_duplicate(self):
        t=dict(events=['G','H'],expected=['1','H'])
        self.assertEqual(score({'A':[],'B':[],'C':[t,t]})['detected'],1)
        self.assertEqual(score({'A':[],'B':[],'C':[t]*4})['invalid'],1)
    def test_timing(self):
        self.assertEqual(run('C',['G','+','+','G','+','G','F1','G']),['1','.','.','X','.','2','N','X'])
    def test_no_revival(self):
        self.assertEqual(run('A',['M1a','M1b','-M1b','-M1a']),['a.','b.','..','..'])
    def test_retry(self):
        self.assertEqual(run('B',['!1a1','~1a2','R','1a1','1a2']),['B0','L2','R2','C2','O2'])
