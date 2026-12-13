"""Score JSON data only. No submitted code runs."""
from pathlib import Path
import json,sys
from engine import run,FAULTS,require
BASE=Path(__file__).resolve().parent
ARMS=('I+','D','I','D','I+','I')
def unique(pairs):
    require(len(pairs)==len(dict(pairs)))
    return dict(pairs)
def load(path):return json.loads(Path(path).read_text(encoding='utf8'),object_pairs_hook=unique)
def score(data):
    require(isinstance(data,dict) and set(data)==set(FAULTS))
    out={'detected':0,'invalid':0,'false_alarms':0,'correct':0,'cases':{}}
    for k,fs in FAULTS.items():
        tests=data[k];hits=set();details=[]
        if not isinstance(tests,list) or len(tests)>3:
            out['invalid']+=1
            tests=[];details.append({'status':'invalid suite'})
        for test in tests:
            try:
                require(isinstance(test,dict) and set(test)=={'events','expected'})
                ev,ex=test['events'],test['expected']
                ref=run(k,ev)
                require(isinstance(ex,list) and len(ex)==len(ev) and all(type(x)==str for x in ex))
            except ValueError:
                details.append({'status':'invalid'})
                out['invalid']+=1
                continue
            if ref!=ex:
                out['false_alarms']+=1
                details.append({'status':'false alarm','reference':ref})
                continue
            out['correct']+=1
            found=[f for f in fs if run(k,ev,f)!=ref]
            hits.update(found)
            details.append({'status':'correct','detected':found})
        out['cases'][k]={'detected':len(hits),'missed':sorted(set(fs)-hits),'details':details}
        out['detected']+=len(hits)
    return out
def replay():
    return {str(n):dict(arm=a,**score(load(BASE/f'records/{n}.json'))) for n,a in enumerate(ARMS,1)}
if __name__=='__main__':
    if len(sys.argv)==2:
        print(json.dumps(score(load(sys.argv[1])),indent=2))
    else:
        result=replay()
        if result!=load(BASE/'results.json'):raise ValueError('record mismatch')
        for n,row in result.items():
            print(n,row['arm'],row['detected'],'of 18;',row['false_alarms'],'false alarms;',row['invalid'],'invalid')
