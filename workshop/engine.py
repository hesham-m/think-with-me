"""Pure deterministic specifications and single-fault variants, Python 3.12+."""
import re
FAULTS = {
 'A': ['shared-role','stale-close','shared-performer','first-wins','ignore-close','shared-label'],
 'B': ['lost-no-commit','retry-reprint','busy-commits','forget-restart','shared-ticket','overwrite'],
 'C': ['global-lock','no-expiry','early-expiry','stale-finish','blocked-housekeeping','consume-denial']}
def require(cond):
    if not cond: raise ValueError('invalid trace')
def run(k,events,f=None):
    require(type(events)==list and 1<=len(events)<=8 and all(type(e)==str for e in events))
    require(f is None or f in FAULTS[k])
    return list(dict(A=mix,B=orders,C=jobs)[k](events,f))
def mix(events,f):
    slots={}; seen=set()
    for event in events:
        require(re.fullmatch('-?[MP][12][abc]',event))
        role,p,take=event[-3:]
        tag=(role,p,take)
        key=('M' if f=='shared-role' else role,'1' if f=='shared-performer' else p)
        if event.startswith('-'):
            if f is None: require(tag in seen)
            if f=='shared-label':
                slots={k:v for k,v in slots.items() if v!=take}
            elif f!='ignore-close' and (f=='stale-close' or slots.get(key)==take):
                slots.pop(key,None)
        else:
            require(tag not in seen)
            seen.add(tag)
            if f!='first-wins' or key not in slots:slots[key]=take
        yield ''.join(slots.get(('M',p),'.') for p in '12')
def orders(events,f):
    receipts={};total=0
    for event in events:
        if event=='R':
            if f=='forget-restart':receipts.clear()
            yield 'R'+str(total)
            continue
        require(re.fullmatch('[~!]?[12][ab][12]',event))
        user,ticket,q=event[-3:]
        ident=ticket if f=='shared-ticket' else (user,ticket)
        lost=event.startswith('~');busy=event.startswith('!')
        if busy and f!='busy-commits':
            yield 'B'+str(total)
            continue
        if lost and f=='lost-no-commit':
            yield 'L'+str(total)
            continue
        changed=ident in receipts and receipts[ident]!=q
        status='C' if changed else 'O'
        if ident not in receipts or (not changed and f=='retry-reprint') or (changed and f=='overwrite'):
            total+=int(q);receipts[ident]=q;status='O'
        yield ('L' if lost else 'B' if busy else status)+str(total)
def jobs(events,f):
    active={};owners={};seq=0;now=0
    for event in events:
        require(re.fullmatch(r'G|T|\+|H|F[1-8]',event))
        if event=='+':
            now+=1
            if f!='no-expiry':
                active={k:v for k,v in active.items() if now-v[1]<(2 if f=='early-expiry' else 3)}
            yield '.'
        elif event=='H':yield 'X' if f=='blocked-housekeeping' and active else 'H'
        elif event.startswith('F'):
            j=int(event[1:])
            if f is None:require(j in owners)
            s=owners.get(j)
            if s in active and active[s][0]==j:
                del active[s];yield 'Y'
            else:
                if f=='stale-finish':active.pop(s,None)
                yield 'N'
        elif event in active or (active and f=='global-lock'):
            if f=='consume-denial':seq+=1
            yield 'X'
        else:
            seq+=1;owners[seq]=event;active[event]=(seq,now)
            yield str(seq)
