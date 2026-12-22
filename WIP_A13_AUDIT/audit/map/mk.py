"""mk.py AUDIT ISFILE CHECK_A CHECK_B [OUT] : findings map of the A13 AUDIT, Revision 1. Every quoted word is looked up at the named place of the final text."""
import re,sys,os
au,isf,ca,cb=sys.argv[1:5]
T=open(au,encoding='utf8').read().split('\n'); U=open(isf,encoding='utf8').read().split('\n')
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'done.py'),encoding='utf8').read())
def sec(L,n):
    if n=='0':
        i=next(k for k,l in enumerate(L) if l.startswith('## ')); return '\n'.join(L[:i])
    r=[];on=False
    for l in L:
        h=re.match(r'^#+ (\d+(?:\.\d+)?)\.? ',l)
        if h: on=(h[1]==n) or ('.' not in n and h[1].startswith(n+'.'))
        if on: r.append(l)
    return '\n'.join(r)
def rec(i):
    for k,l in enumerate(T):
        if l.startswith(f'##### {i} '):
            j=k+1
            while j<len(T) and not T[j].startswith('#'): j+=1
            return '\n'.join(T[k:j])
    s=[l for l in T if l.startswith(f'| {i} |')]
    return s[0] if s else ''
def place(p):
    if p.startswith('AUDIT '): return sec(T,p[6:])
    if p.startswith('IS file '): return sec(U,p[8:])
    if p.startswith('ROW '):
        x=sec(T,'11').split('\n'); return '\n'.join(l for l in x if l.startswith(f'| {p[4:]} |'))
    if re.match(r'I[SC]-\d+$',p): return '\n'.join(l for l in U if l.startswith(f'| {p} |'))
    return rec(p)
def name(p): return {'AUDIT 0':'AUDIT, head','IS file 0':'intent-sources file, head'}.get(p, ('section 11, row '+p[4:]) if p.startswith('ROW ') else p.replace('AUDIT ','section ').replace('IS file ','intent-sources file, section '))
bad=0
def chk(i,l):
    global bad
    for p,w in l:
        b=place(p)
        if not b: print('NO PLACE',i,p); bad+=1
        elif w not in b: print('NOT THERE',i,p,repr(w)); bad+=1
R=[];K={}
for f in (ca,cb):
    for l in open(f,encoding='utf8'):
        m=re.match(r'^([AB]-\d{3}) \| (FULL|PART|MISSING) \| ([^|]*) \|',l)
        if m: R.append((m[1],m[2],m[3].strip()))
        m=re.match(r'^(R-[AB]\d{2}) \| (REQUIRED|MINOR)',l)
        if m: K[m[1]]=m[2]
assert len(R)==140 and len({r[0] for r in R})==140, len(R)
P=[r[0] for r in R if r[1]!='FULL']; assert sorted(P)==sorted(DONE),(P,)
assert sorted(K)==sorted(r[0] for r in REM) and len(REM)==44
for i in DONE: chk(i,DONE[i])
for i,_,l in REM: chk(i,l)
gone=set()
for i,s,p in R:
    for x in re.findall(r'\b((?:KE|BK|RV)-\d\d|I[SC]-\d+)\b',p):
        if not place(x): gone.add((i,x))
print('IDS NAMED BUT NOT THERE',sorted(gone)); print('BAD',bad)
if len(sys.argv)>5 and not bad:
    # line numbers of the compared version are taken out of the places: they no longer hold after the last edits
    def clean(p):
        p=p.replace('his two requests',"Rama's two requests")
        p=re.sub(r' ?\((?:IS file )?L\d+[^()]*\)','',p); p=re.sub(r'IS file','intent-sources file',p); return re.sub(r'\s+',' ',p).strip()
    g=lambda l:'; '.join(f'{name(p)}: "{w}"' for p,w in l)
    n={'FULL':0,'PART':0,'MISSING':0}
    for r in R: n[r[1]]+=1
    o=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'head.txt'),encoding='utf8').read().rstrip('\n').split('\n')
    o+=['','PART 1: THE 140 FINDINGS OF THE CHECK','Fields: finding | result of the full comparison | where the content stands (the helper\'s own words; line numbers of the compared version left out) | completed afterwards at (words that now stand there)']
    o+=[f'{i} | {"in full" if s=="FULL" else ("in part" if s=="PART" else "missing")+", now completed"} | {clean(p)} | {g(DONE[i]) if i in DONE else "-"}' for i,s,p in R]
    o+=['','PART 2: THE 44 REMARKS OF THE COMPARISON (all applied)','Fields: remark | weight given by the helper | subject | where it stands (words that now stand there)']
    o+=[f'{i} | {K[i]} | {t} | {g(l)}' for i,t,l in REM]
    o+=['',f'COUNTS: 140 findings = {n["FULL"]} in full, {n["PART"]} in part, {n["MISSING"]} missing at the comparison; the last {n["PART"]+n["MISSING"]} completed afterwards. 44 remarks = {sum(v=="REQUIRED" for v in K.values())} REQUIRED, {sum(v=="MINOR" for v in K.values())} MINOR; all applied.','END']
    open(sys.argv[5],'w',encoding='utf8').write('\n'.join(o)+'\n'); print('WRITTEN',len(o))
