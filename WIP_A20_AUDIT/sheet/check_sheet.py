"""check_sheet.py OUTDIR AUDIT [REVIEW] : consistency checks of the A20 issue sheet, written apart from build.py (imports neither it nor data.py).
With REVIEW (ChatGPT's reply) also: its recommendations and suggestions word for word."""
import re,sys,glob
O,AP=sys.argv[1:3]; RV=sys.argv[3] if len(sys.argv)>3 else None
rd=lambda p:open(p,encoding='utf-8').read(); ws=lambda s:' '.join(s.split())
P=[rd(glob.glob(f'{O}/*PART_{n}_*')[0]) for n in (1,2)]; T=rd(glob.glob(f'{O}/*TRACE*')[0]); A=rd(AP)
X=r'(?:TR|NT|CH|FX|LG)-\d\d'; bad=0; n=0
def chk(name,c,i=''):
    global bad,n; n+=1; bad+=not c; print('PASS' if c else 'FAIL',name,'' if c else i)
s13=A[A.index('\n## 13. '):A.index('\n## 14. ')]
reg={m[1]:[c.strip() for c in re.split(r'(?<!\\)\|',m[0])[1:-1]] for m in re.finditer(rf'(?m)^\| ({X}) \|.*$',s13)}
iss=[i for i in reg if reg[i][3].startswith('ISSUE')]; unk=[i for i in reg if reg[i][3].startswith('UNKNOWN')]
chk('AUDIT section 13: 22 records, 19 ISSUE, 3 UNKNOWN',(len(reg),len(iss),len(unk))==(22,19,3))
hd={m[1]:(m[2],m[3]) for m in re.finditer(rf'(?m)^##### ({X}) — (.*) \(([^()]*)\)$',A)}
chk('the 22 record headings of the AUDIT carry the same titles and results',sorted(hd)==sorted(reg) and all(hd[i]==(reg[i][2],reg[i][3]) for i in reg),[i for i in reg if hd.get(i)!=(reg[i][2],reg[i][3])])
fl=re.findall(rf'(?m)^  ({X})  \S',P[1]); chk('part 2: 19 finding lines, each ISSUE record once',sorted(fl)==sorted(iss) and len(fl)==19)
cov={m[1]:re.findall(X,m[2]) for m in re.finditer(r"Rama's treatment for (G\d) .*\n  Covers: ((?:.*\n)+?)(?=\n|END)",P[1])}
chk('6 groups of 3, 3, 4, 4, 2 and 3; "Covers" lines hold the same 19 IDs in the same order',[len(v) for v in cov.values()]==[3,3,4,4,2,3] and sum(cov.values(),[])==fl)
g1={m[1]:int(m[2]) for m in re.finditer(r'(?ms)^  (G\d)  .*?: (\d) findings',P[0])}; chk('part 1 gives the same sizes of the groups',g1=={g:len(v) for g,v in cov.items()},g1)
res=re.findall(rf'(?ms)^  ({X})  \S.*?AUDIT result: (.*?)\.\n',P[1]); e=[(i,ws(r)) for i,r in res if re.sub(r' \[KD-\d\]$','',ws(r))!=ws(reg[i][3])]
chk("each finding carries the AUDIT's own result",len(res)==19 and not e,e[:3])
chk('part 1 names the 3 UNKNOWN / NOT ESTABLISHED records; no part gives them a treatment',all(re.search(rf'(?m)^  {i}  ',P[0]) for i in unk) and not any(i in fl for i in unk))
tr=re.findall(rf'(?m)^({X}) \| (.*?) \| (.*)$',T); chk("trace table: 22 records in the AUDIT's order with group and result",[t[0] for t in tr]==list(reg) and all(ws(t[2])==ws(reg[t[0]][3]) for t in tr) and all(t[0] in cov.get(t[1],[]) for t in tr if t[0] in iss))
tb=re.split(rf'(?m)^(?={X} \| )',T)[1:]; e=[b[:5] for b in tb if ws(reg[b[:5]][2].replace('`','')) not in ws(b)]; chk('trace table: each AUDIT title in full',not e,e)
e=[]
for i in iss:
    m=re.search(rf'(?ms)^  {i}  (.*?)\n         Effect: (.*?)\n         (?:Left open|AUDIT result)',P[1]); b=next(x for x in tb if x.startswith(i))
    if f'SHEET: {ws(m[1])} // {ws(m[2])}' not in ws(b): e.append(i)
chk('trace table: each sheet line and effect equals part 2',not e,e)
s121=A[A.index('### 12.1 '):A.index('### 12.2 ')]; s123=A[A.index('### 12.3 '):A.index('### 12.4 ')]
q=[re.match(rf'- \*\*(Q-0\d) \(({X}); (IC-\d\d)\)\.\*\* (.*)$',l) for l in s121.split('\n') if l.startswith('- **Q-0')]; W1=ws(P[0]); W2=ws(P[1])
chk('3 questions word for word as the AUDIT, each with its record and in the group of that record',len(q)==3 and all(m and f'"{ws(m[4].replace("`",""))}"' in W1 and re.search(rf'{m[1]} Record: {m[2]} Group: (G\d)',W1) and m[2] in cov[re.search(rf'{m[1]} Record: {m[2]} Group: (G\d)',W1)[1]] for m in q))
kd=re.findall(rf'(?m)^  (KD-\d)  ({X}) ',P[0]); chk("1 contested reading, equal to the AUDIT's contested record, answer field blank",[k[1] for k in kd]==[i for i in iss if 'contested' in reg[i][3]] and P[0].count('(Reading 1 / Reading 2 / OPEN): ______')==1)
ic=re.findall(rf'(IC-\d\d) \(({X})\): ',P[0]); lo=re.findall(rf'(?ms)^  ({X})  (?:(?!^  {X}).)*?Left open \((IC-\d\d)\)',P[1]); au=[(m[1],m[2]) for m in re.finditer(rf'(IC-\d\d) on [^()]*\(({X})\)',s123)]
chk('5 conflicts left open: the same pairs in the AUDIT (section 12.3), part 1 and part 2',len(au)==5 and sorted(ic)==sorted(au) and sorted((b,a) for a,b in lo)==sorted(au),(ic,lo,au))
s43=A[A.index('### 4.3 '):A.index('### 4.4 ')]; op=re.findall(r'(?m)^\| (A\d\d-\d\d) \|',s43); chk('the 10 open items of earlier topics are named',len(op)==10 and all(i in P[0] for i in op))
chk('the count of matches is the AUDIT\'s',bool(re.search(r'\bThe 42 matches\b',W1)) and bool(re.search(r'MATCH[^\n]*\b42\b',A)))
bad_ids=[i for i in re.findall(X,P[0]+P[1]+T) if i not in reg]; chk('no retired or unknown record number (CH-05, FX-03) in any part',not bad_ids,bad_ids)
names=['Rama\'s treatment for G%d (T1 / T2 / T3): ______'%k for k in range(1,7)]; chk('all six treatment fields and three answer fields are blank',all(x in P[1] for x in names) and P[0].count('  Answer: ______')==3)
chk('longest line at most 112 characters',max(len(l) for s in P+[T] for l in s.split('\n'))<=112)
chk('no e-mail address, IP address, link or home path',not re.search(r'@\w+\.\w|\b\d{1,3}(?:\.\d{1,3}){3}\b|https?://|/home/|/mnt/',''.join(P)+T))
chk('no template code left',not re.search(r'\{[a-zA-Z_]+[\[\]\w]*\}|\bNone\b(?! as long)',''.join(P)+T))
if RV:
    R=rd(RV); rec={m[1]:(re.findall(X,m[2]),ws(m[3])) for m in re.finditer(r'(?ms)^(G\d) - IDs: ([^\n]+)\n\n(.*?)(?=\n\n)',R)}
    chk("6 recommendations of ChatGPT word for word under their group, IDs equal",len(rec)==6 and all(rec[g][0]==cov[g] and f"ChatGPT's recommendation (for the new system only) {rec[g][1]} CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only. Rama's treatment for {g} " in W2 for g in cov))
    sug={m[1]:ws(m[2]) for m in re.finditer(r'(?ms)^(Q-0\d) \([^\n]*\n\n(.*?)(?=\n\n)',R)}; chk('3 suggestions of ChatGPT word for word under their question',len(sug)==3 and all(f"ChatGPT's suggestion for the new system: {v} CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only." in W1 for v in sug.values()))
    chk('no placeholder left','to be added word for word' not in P[0]+P[1])
print(f'{n-bad} of {n} PASS')
