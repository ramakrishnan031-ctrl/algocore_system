import sys,re; sys.path.insert(0,'/home/claude/a10_fieldwork/ASSEMBLY/checkwork')
from ids import *; from text import norm
W='/home/claude/a10_fieldwork/'
CK={'P1':W+'P1/A10_P1_CHECK.md','P2':W+'P2/A10_P2_CHECK.md','P3':W+'P3/A10_P3_CHECK.md','P5':W+'P5/A10_P5_CHECK.md'}
MS=re.compile(r'^\s*(?:-\s+)?(P\dA?-M\d+)\b')
def mblocks(path, ev=False):
    L=open(path).read().split('\n'); out={}; cur=None
    for l in L:
        m=MS.match(l)
        if m and not l.lstrip().startswith('>') and (ev or True):
            cur=m.group(1); out[cur]=[l]; continue
        if l.startswith('#') or (not ev and l.strip()=='' and cur and not cur.startswith('P2')) : cur=None if l.startswith('#') or not cur.startswith('P2') else cur
        if l.startswith('#'): cur=None; continue
        if cur: out[cur].append(l)
    return out
ck={}
for p,f in CK.items(): ck.update(mblocks(f))
print(len(ck), sorted(ck))
m={'P1':1,'P2':2,'P3':3,'P3A':3,'P5':4}
for sid,lines in sorted(ck.items()):
    e=mblocks(EV[m[sid.split('-')[0]]],True).get(sid)
    if e is None: print(sid,'MISSING'); continue
    a=norm(lines,False); b=norm(e,True)
    # truncate trailing junk from check side (section STATUS lines etc.)
    if a==b: continue
    if b in a or a.startswith(b): print(sid,'EV is prefix of check text; check tail:',a[len(b):len(b)+200]); continue
    i=next((j for j in range(min(len(a),len(b))) if a[j]!=b[j]),min(len(a),len(b)))
    print('==',sid,'| C:',a[max(0,i-80):i+150],'\n   | E:',b[max(0,i-80):i+150])
