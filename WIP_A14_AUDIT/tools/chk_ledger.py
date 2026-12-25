# chk_ledger.py ALGOCORE_DIR : the hand-off ledger (PI file) against the Audit Findings Register, the Open Issues Register and the approved records
import re,sys,glob,os
N=sys.argv[1]; R=N+'/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/'; T=N+'/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/'
rd=lambda p: open(glob.glob(p)[0],encoding='utf-8').read()
H=rd(T+'A14_*/evidence/A14_PRIOR*.md'); AF=rd(R+'AUDIT_FINDINGS*.md'); OI=rd(R+'OPEN_ISSUES*.md')
cells=lambda l:[x.strip() for x in re.split(r'(?<!\\)\|',l.strip())[1:-1]]
# AFR rows
top=None; afr={}
for l in AF.split('\n'):
    m=re.match(r'^#+ .*\b(A\d\d)\b',l)
    if m: top=m.group(1)
    if l.startswith('| '):
        c=cells(l); i=re.sub(r'^A\d\d ','',c[0])
        if len(c)>=15 and re.match(r'^[A-Z]{1,3}-?\d+[a-z]?$',i): afr.setdefault(top+' '+i,[]).append(c)
norm=lambda s: re.sub(r'[^a-z0-9]','',s.lower())
def sec(a,b): i=H.index(a); return H[i:H.index(b,i)]
rows=[]
for a,b in (('### 2.1 The 104','### 2.2'),('### 2.2 The 20','## 3.'),('## 4. The 46','## 5.')):
    for l in sec(a,b).split('\n'):
        if re.match(r'\| \d+ \|',l): rows.append(cells(l))
print('LEDGER ROWS',len(rows)); seen={}; bad=0; k={'afr':0,'match':0,'merged':0}
for c in rows:
    i=c[1]; seen[i]=1; cl,_,st=c[3].partition('; ')
    if cl.startswith(('MATCH','MERGED')):
        if i in afr: print('MATCH ITEM HAS AN AFR ROW',i); bad+=1
        k['match' if cl.startswith('MATCH') else 'merged']+=1; continue
    if i not in afr: print('NO AFR ROW',i,c[3]); bad+=1; continue
    if len(afr[i])>1: print('SEVERAL AFR ROWS',i,len(afr[i]))
    a=afr[i][0]; k['afr']+=1
    f=norm(c[2].rstrip('… .')); ok=norm(re.sub(r'^UNKNOWN: ','',a[3])).startswith(f)
    if not ok: print('FINDING DIFFERS',i,'|',c[2][:70],'|',a[3][:70]); bad+=1
    if not a[10].upper().startswith(cl.split(' (')[0].upper()[:5]): print('CLASS DIFFERS',i,'|',c[3],'|',a[10][:80]); bad+=1
    s=a[-1] if len(a)==15 else a[14]
    s2=s.replace('T1 AGREED — CARRIED FORWARD TO PHASE 2','T1 AGREED, Phase 2')
    if norm(st)[:14]!=norm(s2)[:14]: print('STATUS',i,'|',st,'|',s2[:120])
print('ITEMS',len(seen),k,'BAD',bad)
# MATCH items: the result in the owner's AUDIT
for c in rows:
    if not c[3].startswith('MATCH'): continue
    t,i=c[1].split(' ',1); A=rd(T+t+'_*/'+t+'_AUDIT*.md')
    ls=[l for l in A.split('\n') if re.match(r'^\| (\*\*)?'+re.escape(i)+r'(\*\*)? \|',l) or re.match(r'^#+ (\S+ )?'+re.escape(i)+r'\b',l)]
    txt=' '.join(ls)
    if 'MATCH' not in txt:
        m=re.search(r'^#+ (?:\S+ )?'+re.escape(i)+r'\b.*?(?=^#)',A,re.S|re.M); txt=m.group(0) if m else txt
    if 'MATCH' not in txt and 'match' not in txt.lower(): print('MATCH NOT SEEN AT',c[1],len(ls),txt[:100])
# owner rows of the approved records
own={}
for c in rows[:104]: own.setdefault(c[1][:3],set()).add(c[1][4:])
for t,ids in sorted(own.items()):
    X=rd(T+t+'_*/'+t+'_RECONCILED*.md'); L=[l for l in X.split('\n') if re.match(r'^\| \**A14\b',l)]
    txt=' '.join(L); miss=[i for i in ids if not re.search(r'(?<![A-Z0-9-])'+re.escape(i)+r'(?![0-9a-z])',txt)]
    print(t,'A14 rows',len(L),'items',len(ids),'not named',miss)
# OIR
ent={m.group(1):m.group(0) for m in re.finditer(r'^### (A\d\d-\d\d) .*?(?=^#{2,3} |\Z)',OI,re.S|re.M)}
own=sorted(e for e,t in ent.items() if re.search(r'^\| Owner \|.*\bA14\b(?!:)',t,re.M))
L=[m for m in re.findall(r'^\| (A\d\d-\d\d) \|',sec('## 3. The 15','## 4.'),re.M)]
print('OIR ENTRIES',len(ent),'OWNER FIELD NAMES A14',len(own),'SAME AS THE LEDGER',own==sorted(L))
for l in sec('## 3. The 15','## 4.').split('\n'):
    c=cells(l) if l.startswith('| A') else None
    if not c: continue
    st=re.search(r'^\| Status \| (.*?) \|$',ent[c[0]],re.M); st=st.group(1) if st else ''
    a=re.sub(r'^History:? ','',st); print(' ',c[0],'|',c[2][:86],'|',st[:150])
