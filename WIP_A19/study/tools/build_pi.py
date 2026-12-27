"""build_pi.py: makes out/pi.md from asm/pi_head.md and asm/pi_rows.txt; finding text, class and status come from the Audit Findings Register."""
import re,sys,collections
sys.path.insert(0,'tools')
from afr import rows
A={(r['topic'],r['id']):r for r in rows()}
T=[l.rstrip('\n').split('|') for l in open('asm/pi_rows.txt') if l.strip() and l[0]!='#']
assert all(len(t)==3 for t in T),[t for t in T if len(t)!=3]
MAN={'A03 Y-36':'MATCH: the T2 script\'s isolation from the live analytics file','A04 TT-38':'MATCH: the token watcher\'s freshness read and its time limit','A04 CS-26':'MATCH: broker reads made again outside the adapter','A04 PR-17':'MATCH: building and handing over of the one product resolver','A04 CG-21':'MATCH: building and sharing of the one cost calculator','A07 SR-30':'MATCH: several result rows for one signal, the writer\'s side','A07 SX-29':'MATCH: `shutdown` and the stop sequence','A07 EG-27':'MATCH: the gate\'s status writes and their readers','A07 XS-24':'MATCH: further test files that name A07 data','A08 SC-17':'MATCH: the export\'s pure core','A08 XW-24':'MATCH: the tests\' stated expectations at the interface','A09 PS-18':'MATCH: the sizing modes','A16 SD-30':'MATCH: the committed crontab against the registry','A17 SG-P11':'A hand-off: no test for the security scripts','A17 HD-P01':'A pointer: the tests of the market-hours guard'}
def short(s,n=170):
    s=re.sub(r'\s+',' ',s).replace('\\|','/')
    return s if len(s)<=n else s[:n].rsplit(' ',1)[0].rstrip(',;:')+' (…)'
def cl(r):
    c=re.split(r'[;.,(]',r['cls'])[0].strip(); c={'UNKNOWN / NOT ESTABLISHED':'UNKNOWN'}.get(c,c)
    if 'KNOWN DEFECT (prov' in r['cls']: c+=', KNOWN DEFECT (provisional)'
    s=r['status']; s='no treatment' if 'no treatment' in s and s.startswith('UNKNOWN') else re.split(r' \(',s)[0]
    return c+'; '+s
L=[];n=0;by=collections.OrderedDict()
for t in T: by.setdefault(t[0].split()[0],[]).append(t)
for tp,R in by.items():
    L+=['### %s (%d)'%(tp,len(R)),'','| Ref | Item | What it is (owner\'s record) | Owner\'s class; status | What A19 can add from the tests and scripts | Place |','|---|---|---|---|---|---|']
    for k,side,pl in R:
        n+=1; tt,i=k.split(); r=A.get((tt,i))
        assert (k in MAN)!=(r is not None),k
        w,c=(short(r['finding']),cl(r)) if r else (MAN[k].split(': ',1)[1],{'MATCH':'MATCH; no register row','A hand-off':'hand-off; no register row','A pointer':'pointer; no register row'}[MAN[k].split(':')[0]])
        L.append('| PI-%03d | %s %s | %s | %s | %s | %s |'%(n,tt,i,w,c,side,pl))
    L.append('')
h=open('asm/pi_head.md').read().replace('@@N@@',str(n)).replace('@@TABLES@@','\n'.join(L))
open('out/pi.md','w').write(h); print(n,{k:len(v) for k,v in by.items()})
