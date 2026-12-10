# Checker's attribution check: each quoted span must occur in a source that its own line cites; quotes followed by
# "(AUDIT line N)" / "(line N)" / "(lines N, M)" must occur on that AUDIT line (or one of them).
import sys, re, json, subprocess
sys.path.insert(0,'/home/claude/a10_fieldwork/STEP9/check/work'); import lib
target = sys.argv[1] if len(sys.argv)>1 else lib.REC
docs = subprocess.run(['git','-C',lib.REPO,'ls-tree','-r','--name-only',lib.C,'--',lib.F],capture_output=True,text=True).stdout.split()
DOC = {int(d.split('/')[-1][:2]): d for d in docs if d.split('/')[-1][:2].isdigit()}
S = {k: lib.src(k) for k in lib.P}
for n,d in DOC.items(): S['DOC%02d'%n]=lib.src(d)
AL = lib.lines('AUDIT')
def cited(l):
    c=set()
    if re.search(r'\bAUDIT\b|\bCD-\d|\b(?:AE|AS|AL|AX)-\d', l): c.add('AUDIT')
    if 'STUDY' in l or re.search(r'\bA10-(?:U|AP)-\d', l): c.add('STUDY')
    if re.search(r'\bP1-[SM]\d', l): c.add('P1')
    if re.search(r'\bP2-[SM]\d', l): c.add('P2')
    if re.search(r'\bP3A?-[SM]\d', l): c.add('P3')
    if re.search(r'\bP5-[SM]\d', l): c|={'P5B','P5H'}
    if 'INV-' in l or 'inventory' in l.lower(): c.add('INV')
    if 'Open Issues Register' in l or re.search(r'\bA10-\d\d\b', l): c.add('OIR')
    if 'Audit Findings Register' in l: c.add('AFR')
    if 'Topic Completion Register' in l: c.add('TCR')
    if 'Decision Register' in l or re.search(r'\bD-\d\d\b', l): c.add('DR')
    if re.search(r'intent-sources|\bI[SC]-\d|\bRS-\d', l): c.add('IS')
    if 'A09 RECONCILED' in l or 'A09 record' in l: c.add('A09')
    for m in re.finditer(r'Document (\d\d)', l): c.add('DOC'+m.group(1))
    return c
L = open(target,encoding='utf-8').read().split('\n')
flags=[]; nq=0; nl=0; linechk=0
for i,l in enumerate(L,1):
    parts=l.split('"'); pos=0; offs=[]
    for j,p in enumerate(parts): offs.append(pos); pos+=len(p)+1
    c=cited(l)
    for j in range(1,len(parts),2):
        q=parts[j]
        if not q.strip(): continue
        nq+=1
        pieces=[p.strip() for p in re.split(r'\.\.\.|…',q) if p.strip()] or [q]
        hit=[k for k in S if all(p in S[k] for p in pieces)]
        ok=[k for k in hit if k in c]
        if not ok: flags.append((i,'NOT-IN-CITED',q[:160],sorted(c),hit[:4]))
        # line attribution
        after=l[offs[j]+len(q)+1: offs[j]+len(q)+1+60]
        m=re.match(r'\s*\((?:[^()]*?, )?(?:AUDIT )?lines? ([\d, and]+)\)', after)
        if m and ('AUDIT' in c) and not re.search(r'register|Register|STUDY line', after[:m.end()]):
            ns=[int(x) for x in re.findall(r'\d+', m.group(1))]
            if 'AUDIT' in after[:m.end()] or 'AUDIT' in l[:offs[j]]:
                linechk+=1
                if not any(all(p in AL[n-1] for p in pieces) for n in ns if 0<n<=len(AL)):
                    flags.append((i,'NOT-ON-LINE',q[:160],ns,[k for k in hit][:3]))
print('quotes',nq,'line-attributed',linechk,'flags',len(flags))
for f in flags: print(f)
