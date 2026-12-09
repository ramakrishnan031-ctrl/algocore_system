import sys,re; sys.path.insert(0,'/home/claude/a10_fieldwork/ASSEMBLY/checkwork')
from ids import *
def blocks(path, ev=False):
    L=open(path,encoding='utf-8').read().split('\n')
    st=starts(path); idx={i-1:x for x,i in st}
    out={}
    cur=None
    for n,l in enumerate(L):
        if n in idx:
            cur=idx[n]; out.setdefault(cur,[]); 
        elif l.startswith('#'): cur=None; continue
        if cur: out[cur].append(l)
    return out
SKIP=re.compile(r'^\s*(Check \(|\(corrected at check|\(added at check|Draft wording|>|\(superseded|\(CONFLICT|STATUS:)')
def norm(lines, ev):
    keep=[]
    indraft=False
    for l in lines:
        if ev:
            if re.match(r'^\s*Draft wording',l): indraft=True; continue
            if indraft and (l.strip()=='' or l.lstrip().startswith('>')): continue
            indraft=False
            if SKIP.match(l): continue
        if re.match(r'^\s*STATUS:',l): continue
        keep.append(l)
    t=' '.join(' '.join(keep).split())
    return t
if __name__=='__main__':
    m={'P1':1,'P2':2,'P3':3,'P3A':3,'P5':4}
    corr=set(sys.argv[1:])
    bad=[]
    for p,k in m.items():
        d=blocks(DR[p]); e=blocks(EV[k],True)
        for sid,lines in d.items():
            if sid not in e: continue
            a=norm(lines,False); b=norm(e[sid],True)
            if a!=b: bad.append((sid,a,b))
    print(len(bad))
    for sid,a,b in bad:
        # find first diff
        i=next((j for j in range(min(len(a),len(b))) if a[j]!=b[j]),min(len(a),len(b)))
        print('==',sid,len(a),len(b),'| D:',a[max(0,i-60):i+100],'\n   | E:',b[max(0,i-60):i+100])
