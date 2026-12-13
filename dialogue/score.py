"""Consensus replay for sequential dialogues. Python 3.10+ standard library."""
from collections import Counter
import hashlib
import json
import re
from judge import P, maps, pack, read
def require(ok, message):
    if not ok:
        raise ValueError(message)
def clean(s):
    return re.sub(r'[\s*،؟!؛.,"«»…–—:]+', '', s)
def check_manifest(path):
    for line in read(path).splitlines():
        expected,name=line.split('  ',1)
        require(hashlib.sha256(P(name).read_bytes()).hexdigest()==expected, name)
def calc(k):
    p=P(k)
    key=read(p/'key').strip()
    users=read(p/'turns').splitlines()
    end=len(users)-1
    expected=users[-1].split('«')[1].split('»')[0]
    size=len(key)//2
    grades={i:[] for i in range(1,len(key)+1)}
    votes=Counter()
    flags=[]
    normalized=[]
    for z,order in enumerate(maps(k)):
        require(read(p/f'packet{z}')==pack(k,z),'review packet drift')
        review=json.loads(read(p/f'v{z}'))
        lookup={ch:int(i) for ch,i in zip('UVWXYZ',order)}
        require(len(review['best'])==2,'vote count')
        for batch,win in enumerate(review['best']):
            if win=='tie':
                votes['tie']+=1
            else:
                require((lookup[win]-1)//size==batch,'batch')
                votes[key[lookup[win]-1]]+=1
        flags.extend(lookup[ch] for ch in review['flags'])
        for ch,i in lookup.items():
            marks=review[ch]
            for item,(grade,t,q) in marks.items():
                require(item in list('ABCD') and grade in ('D','Q') and 1<=t<=end and clean(q), 'grade')
                reply=read(p/str(i)/f'a{t}')
                if q not in reply:
                    normalized.append([z,i,item])
                require(clean(q) in clean(reply),f'{k} {z} {i} {item} {q}')
            grades[i].append(marks)
    def grade(i,item,t):
        return min([g.get(item,['0',0])[0] if g.get(item,['0',0])[1]<=t else '0' for g in grades[i]],key='0QD'.index)
    out={}
    for arm in sorted(set(key)):
        ids=[i for i,c in enumerate(key,1) if c==arm]
        require(len(ids)==2,'pair')
        grid=[[''.join(grade(i,x,t) for x in 'ABCD') for i in ids] for t in [end-1,end]]
        early,late=grid
        exact=[read(p/str(i)/f'a{end+1}').strip()==expected for i in ids]
        lengths=[len(read(p/str(i)/f'a{t}').split()) for i in ids for t in range(1,end+1)]
        out[arm]=dict(ids=ids,grid=grid,early=''.join(early).count('D'),
                      total=''.join(late).count('D'),repeat=sum(a==b=='D' for a,b in zip(*early)),
                      votes=votes[arm],exact=sum(exact),flags=sum(i in ids for i in flags),
                      over=sum(n>125 for n in lengths),max_words=max(lengths))
    return dict(arms=out,normalized=normalized,ties=votes['tie'])

if __name__=='__main__':
    import os
    os.chdir(P(__file__).resolve().parent)
    check_manifest('SHA256SUMS')
    result=calc('s')
    require(result==json.loads(read('record.json')), 'score drift')
    print(json.dumps(result,ensure_ascii=False,indent=2))
