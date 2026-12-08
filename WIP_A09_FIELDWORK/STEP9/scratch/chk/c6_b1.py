import re
from src import *
ents,summ,_=oir_entries()
RL=RECT.split('\n')
def cells(l): return [x.strip().replace('\\|','|') for x in re.split(r'(?<!\\)\|',l)[1:-1]]
b1=[l for l in RL if re.match(r'\| A09-\d\d \([AB]\d+\) \|',l)]
print(len(b1))
t1=b1[:36]; t2=b1[36:]
bad=0
for l in t1:
    c=cells(l); e=c[0].split()[0]; it=c[0].split()[1].strip('()')
    v=ents[e]; title=v['title']; item,q=title.split(': ',1)
    if item!=it: bad+=1; print('ITEM',e)
    if c[1]!=summ[e][1]: bad+=1; print('REC',e)
    q2=q.replace('Your note','[Rama\'s] note').replace('your answer','[Rama\'s] answer')
    if c[2]!=q2: bad+=1; print('Q',e,c[2],'|',q)
    if 'your' in q.lower() and 'Your note' not in q and 'your answer' not in q: print('YOUR other',e,q)
    r=v['Resolution']
    m=re.search(r'\(3\)[^"]*?: "(.*?)" Accepted as an input',r)
    if not m: print('NO(3)',e,r[:300]); bad+=1; continue
    quote=m.group(1)
    t=c[4]
    if t.endswith(' (…)'):
        if not quote.replace('“','"').replace('”','"').startswith(t[:-4]): bad+=1; print('CONS prefix',e)
    else:
        qq=quote.replace('“','"').replace('”','"')
        if not qq.startswith(t): bad+=1; print('CONS',e,'\n R',t,'\n Q',qq[:300])
        # is it the first sentence?
        fs=re.match(r'(.+?\.)(\s|$)',qq).group(1)
        if fs!=t: print('NOT first sentence',e,'|',t,'|',fs)
    if c[3]!='OPEN': bad+=1
    if '(2) Rama\'s answer about the legacy system: OPEN' not in r: print('ANSWER not OPEN?',e)
print('t1 bad',bad)
bad=0
for l in t2:
    c=cells(l); e=c[0].split()[0]; v=ents[e]
    kind=v['Status'].split(':')[0]
    if c[1]!=kind: bad+=1; print('KIND',e,c[1],kind)
    if c[2]!=summ[e][1]: bad+=1; print('REC2',e)
    if c[3]!=v['Next action']: bad+=1; print('NEXT',e,c[3],'|',v['Next action'])
print('t2',len(t2),'bad',bad)
import collections
print(collections.Counter(v['Status'].split(':')[0] for k,v in ents.items() if int(k[4:])<=36))
# fields present in all 66
need=['Question or discrepancy','Evidence','Impact','Owner','Next action','Status','Raised with Rama','Resolution']
print('missing fields',[ (k,f) for k,v in ents.items() for f in need if f not in v or not v[f].strip()])
print('entries',len(ents))
imp=collections.Counter(v['Impact'] for k,v in ents.items() if int(k[4:])<=36); print(len(imp)); print(list(imp)[0])
own=collections.Counter(v['Owner'] for k,v in ents.items() if int(k[4:])<=36); print(own)
imp2=collections.Counter(v['Impact'] for k,v in ents.items() if int(k[4:])>=37); print(len(imp2)); print(list(imp2)[0])
own2=collections.Counter(v['Owner'] for k,v in ents.items() if int(k[4:])>=37); print(own2)
nx2=collections.Counter(v['Next action'] for k,v in ents.items() if int(k[4:])>=37); print(len(nx2)); print(list(nx2)[0])
st=[k for k,v in ents.items() if 'treatment not yet raised (batches 2 to 8)' in v['Status']]; print('stale status',st)
ns=collections.Counter('New-system input: AGREED in part (ChatGPT\'s future-system consideration, accepted by Rama as a Phase 2 input); OPEN QUESTION in part (its design details, left for Phase 2). Not a V2 design decision.' in v['Status'] for v in ents.values()); print('newsys std',ns)
