"""check_sheet.py OUTDIR AUDIT [REVIEW] : consistency checks of the A14 issue sheet, written apart from build.py (imports neither it nor data.py).
With REVIEW (ChatGPT's reply) also: its recommendations and suggestions word for word."""
import re,sys,glob
O,AP=sys.argv[1:3]; RV=sys.argv[3] if len(sys.argv)>3 else None
rd=lambda p:open(p,encoding='utf-8').read(); ws=lambda s:' '.join(s.split())
P=[rd(glob.glob(f'{O}/*PART_{n}_*')[0]) for n in (1,2,3)]; T=rd(glob.glob(f'{O}/*TRACE*')[0]); A=rd(AP)
P23=P[1]+P[2]; X=r'(?:SV|DV|WT|OW|NC|JN|TE)-\d\d'; bad=0; n=0
def chk(name,c,i=''):
    global bad,n; n+=1; bad+=not c; print('PASS' if c else 'FAIL',name,'' if c else i)
s13=A[A.index('\n## 15. '):A.index('\n## 16. ')]
reg={m[1]:[c.strip() for c in re.split(r'(?<!\\)\|',m[0])[1:-1]] for m in re.finditer(rf'(?m)^\| ({X}) \|.*$',s13)}
iss=[i for i in reg if reg[i][3].startswith('ISSUE')]; unk=[i for i in reg if reg[i][3].startswith('UNKNOWN')]
chk('AUDIT section 15: 47 records, 42 ISSUE, 5 UNKNOWN',(len(reg),len(iss),len(unk))==(47,42,5))
hd={m[1]:(m[2],m[3]) for m in re.finditer(rf'(?m)^##### ({X}) — (.*) \(((?:[^()]|\([^()]*\))*)\)$',A)}
chk('the 47 record headings of the AUDIT carry the same titles and results',sorted(hd)==sorted(reg) and all(hd[i]==(reg[i][2],reg[i][3]) for i in reg),[i for i in reg if hd.get(i)!=(reg[i][2],reg[i][3])])
fl=re.findall(rf'(?m)^  ({X})  \S',P23); chk('parts 2 and 3: 42 finding lines, each ISSUE record once',sorted(fl)==sorted(iss) and len(fl)==42)
cov={m[1]:re.findall(X,m[2]) for m in re.finditer(r"Rama's treatment for (G\d) .*\n  Covers: ((?:.*\n)+?)(?=\n|END)",P23)}
chk('8 groups of 7, 2, 9, 7, 5, 5, 4 and 3; "Covers" lines hold the same 42 IDs in the same order',[len(v) for v in cov.values()]==[7,2,9,7,5,5,4,3] and sum(cov.values(),[])==fl)
g1={m[1]:int(m[2]) for m in re.finditer(r'(?ms)^  (G\d)  .*?: (\d) findings',P[0])}; chk('part 1 gives the same sizes of the groups',g1=={g:len(v) for g,v in cov.items()},g1)
res=re.findall(rf'(?ms)^  ({X})  \S.*?AUDIT result: (.*?)\.\n',P23); e=[(i,ws(r)) for i,r in res if re.sub(r' \[KD-\d\]$','',ws(r))!=ws(reg[i][3])]
chk("each finding carries the AUDIT's own result",len(res)==42 and not e,e[:3])
chk('part 1 names the 5 UNKNOWN / NOT ESTABLISHED records; no part gives them a treatment',all(re.search(rf'(?m)^  {i}  ',P[0]) for i in unk) and not any(i in fl for i in unk))
tr=re.findall(rf'(?m)^({X}) \| (.*?) \| (.*)$',T); chk("trace table: 47 records in the AUDIT's order with group and result",[t[0] for t in tr]==list(reg) and all(ws(t[2])==ws(reg[t[0]][3]) for t in tr) and all(t[0] in cov.get(t[1],[]) for t in tr if t[0] in iss))
tb=re.split(rf'(?m)^(?={X} \| )',T)[1:]; e=[b[:5] for b in tb if ws(reg[b[:5]][2].replace('`','')) not in ws(b)]; chk('trace table: each AUDIT title in full',not e,e)
e=[]
for i in iss:
    m=re.search(rf'(?ms)^  {i}  (.*?)\n         Effect: (.*?)\n         (?:Left open|AUDIT result)',P23); b=next(x for x in tb if x.startswith(i))
    if f'SHEET: {ws(m[1])} // {ws(m[2])}' not in ws(b): e.append(i)
chk('trace table: each sheet line and effect equals parts 2 and 3',not e,e)
s121=A[A.index('### 14.1 '):A.index('### 14.2 ')]; s123=A[A.index('### 14.3 '):A.index('### 14.4 ')]
q=[re.match(rf'- \*\*(Q-0\d) \(((?:{X}(?:, )?)+); (IC-\d\d)\)\.\*\* (.*)$',l) for l in s121.split('\n') if l.startswith('- **Q-0')]; W1=ws(P[0]); W2=ws(P23)
chk('2 questions word for word as the AUDIT, each with its records and in the group of these records',len(q)==2 and all(m and f'"{ws(m[4].replace("`",""))}"' in W1 and (z:=re.search(rf'{m[1]} Record: {m[2]} Group: (G\d)',W1)) and all(i in cov[z[1]] for i in re.findall(X,m[2])) for m in q))
kd=re.findall(rf'(?m)^  (KD-\d)  ({X}) ',P[0]); chk("2 contested readings, equal to the AUDIT's contested records, answer fields blank",[k[1] for k in kd]==[i for i in iss if 'contested' in reg[i][3]] and P[0].count('(Reading 1 / Reading 2 / OPEN): ______')==2)
chk('the four provisional labels are named in part 1','('+', '.join(i for i in iss if 'KNOWN DEFECT (provisional)' in reg[i][3])+')' in W1)
ic=re.findall(rf'(IC-\d\d) \(({X})\): ',P[0]); lo=[]
for b in re.split(rf'(?m)^(?=  {X}  \S)',P23)[1:]: lo+=[(c,b[2:7]) for c in re.findall(r'Left open \((IC-\d\d)\)',b)]
z=s123[s123.index('The other eleven'):].split('\n')[0]; au=[(c,m[2]) for m in re.finditer(rf'((?:IC-\d\d)(?: and IC-\d\d)?) \(({X})\)',z) for c in re.findall(r'IC-\d\d',m[1])]
chk('11 conflicts left open: the same pairs in the AUDIT (section 14.3), part 1 and parts 2 and 3',len(au)==11 and sorted(ic)==sorted(au)==sorted(lo),(ic,lo,au))
s43=A[A.index('### 4.3 '):A.index('### 4.4 ')]; op=re.findall(r'(?m)^\| (A\d\d-\d\d) \|',s43); chk('the 15 open items of earlier topics are named',len(op)==15 and all(i in P[0] for i in op))
chk('the count of matches is the AUDIT\'s',bool(re.search(r'\bThe 50 matches\b',W1)) and bool(re.search(r'MATCH[^\n]*\b50\b',A)))
bad_ids=[i for i in re.findall(X,''.join(P)+T) if i not in reg]; chk('no unknown record number in any part',not bad_ids,bad_ids)
names=['Rama\'s treatment for G%d (T1 / T2 / T3): ______'%k for k in range(1,9)]; chk('all eight treatment fields and the four answer fields (Q-01, Q-02, R-1, R-2) are blank',all(x in P23 for x in names) and P[0].count('  Answer: ______')==4)
chk('longest line at most 112 characters',max(len(l) for s in P+[T] for l in s.split('\n'))<=112)
chk('no e-mail address, IP address, link or home path',not re.search(r'@\w+\.\w|\b\d{1,3}(?:\.\d{1,3}){3}\b|https?://|/home/|/mnt/',''.join(P)+T))
chk('no template code left',not re.search(r'\{[a-zA-Z_]+[\[\]\w]*\}|\bNone\b(?!\s+(?:with|known|in\s+the|is\s+lost)\b)',''.join(P)+T))
if RV:
    R=rd(RV); rec={m[1]:(re.findall(X,m[2]),ws(m[3])) for m in re.finditer(r'(?ms)^(G\d) - IDs: ([^\n]+)\n\n(.*?)(?=\n\n)',R)}
    chk("8 recommendations of ChatGPT word for word under their group, IDs equal",len(rec)==8 and all(rec[g][0]==cov[g] and f"ChatGPT's recommendation (for the new system only) {rec[g][1]} CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only. Rama's treatment for {g} " in W2 for g in cov))
    PC=R[R.index('PART D'):R.index('PART F')]; CFX='CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only.'
    sug={}
    for q0 in ('Q-01','Q-02'): b=PC[PC.index(f'\n{q0} ('):]; b=b[b.index('suggestion for the new system:\n')+31:]; sug[q0]=ws(b[:b.index('\n\n')])
    chk('2 suggestions of ChatGPT word for word under their question',all(re.search(rf"{q0} Record: (?:(?!Record: ).)*?ChatGPT's suggestion for the new system: {re.escape(v)} {re.escape(CFX)}",W1) for q0,v in sug.items()))
    a1=ws(PC[PC.index('\nR-1 (conflicts)\n')+17:PC.index('\nR-2 (A06 note)\n')]); a2=ws(PC[PC.index('\nR-2 (A06 note)\n')+16:PC.index('\n=====',PC.index('\nR-2 (A06 note)\n'))])
    chk('2 pieces of advice of ChatGPT word for word under R-1 and R-2',f"ChatGPT's advice: {a1} R-2 " in W1 and f"ChatGPT's advice: {a2} =====" in W1,(a1[:60],a2[-60:]))
    V1=[rd(f) for f in sorted(glob.glob(f'{sys.argv[4]}/*PART_*'))]; cut=lambda t:[l for l in t.split('\n')]
    rm=lambda t:ws(re.sub(r"Date: [^\n]*\n|Prepared by: .*?(?=\n(?:Source|The recommendations|\n))",'',t,flags=re.S))
    def strip(t):
        for v in [x[1] for x in rec.values()]: t=t.replace(v+' '+CFX,'@')
        for v in sug.values(): t=t.replace(v+' '+CFX,'@')
        for v in (a1,a2): t=t.replace(v,'@')
        return t.replace("[to be added word for word after ChatGPT's review]",'@')
    d=[k for k in range(3) if strip(rm(P[k]))!=strip(rm(V1[k]))]; chk('apart from the inserted texts, the date and the state line, the three parts are the reviewed first version',not d,d)
    chk('no placeholder left','to be added word for word' not in ''.join(P))
print(f'{n-bad} of {n} PASS')
