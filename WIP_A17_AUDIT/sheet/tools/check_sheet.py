"""check_sheet.py OUTDIR REVIEW : consistency checks of the revised A17 issue sheet, written apart from build.py (does not import it or data.py)."""
import re,sys,glob
O,RV=sys.argv[1:3]; rd=lambda p:open(p,encoding='utf-8').read(); ws=lambda s:' '.join(s.split())
P=[rd(glob.glob(f'{O}/*PART_{n}_*')[0]) for n in (1,2,3)]; T=rd(glob.glob(f'{O}/*TRACE*')[0]); R=rd(RV)
A=rd(glob.glob('/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A17_*/A17_AUDIT_2026-12-24.md')[0])
X=r'(?:UN|DH|SE|DD)-\d\d'; bad=0; n=0
def chk(name,c,i=''):
    global bad,n; n+=1; bad+=not c; print('PASS' if c else 'FAIL',name,'' if c else i)
s12=A[A.index('\n## 12. '):A.index('\n## 13. ')]
reg={m[1]:[c.strip() for c in re.split(r'(?<!\\)\|',m[0])[1:-1]] for m in re.finditer(rf'(?m)^\| ({X}) \|.*$',s12)}
iss=[i for i in reg if reg[i][3].startswith('ISSUE')]; unk=[i for i in reg if reg[i][3].startswith('UNKNOWN')]
chk('AUDIT section 12: 45 records, 41 ISSUE, 4 UNKNOWN',(len(reg),len(iss),len(unk))==(45,41,4))
fl=re.findall(rf'(?m)^  ({X})  \S',P[1]+P[2]); chk('parts 2 and 3: 41 finding lines, each ISSUE record once',sorted(fl)==sorted(iss) and len(fl)==41)
cov=[(m[1],m[2]) for m in re.finditer(r"Rama's treatment for (G\d+) .*\n  Covers: ((?:.*\n)+?)(?=\n|-{20}|={20}|\Z)",P[1]+'\n'+P[2])]
cov={g:re.findall(X,x) for g,x in cov}; chk('11 groups of 6, 2, 2, 3, 4, 5, 2, 4, 5, 4, 4; "Covers" lines hold the same 41 IDs',[len(v) for v in cov.values()]==[6,2,2,3,4,5,2,4,5,4,4] and sorted(sum(cov.values(),[]))==sorted(iss))
res=re.findall(rf'(?ms)^  ({X})  \S.*?AUDIT result: (.*?)\.\n',P[1]+P[2]); e=[(i,ws(r)) for i,r in res if re.sub(r' \[KD-\d\]$','',ws(r))!=ws(reg[i][3])]; chk('each finding carries the AUDIT\'s own result',len(res)==41 and not e,e[:3])
chk('part 1 names the 4 UNKNOWN / NOT ESTABLISHED records, and no part gives them a treatment',all(re.search(rf'(?m)^  {i}  ',P[0]) for i in unk) and not any(i in sum(cov.values(),[]) for i in unk))
tr=re.findall(rf'(?m)^({X}) \| (.*?) \| (.*)$',T); chk('trace table: 45 records in the AUDIT\'s order with group and result',[t[0] for t in tr]==list(reg) and all(ws(t[2])==ws(reg[t[0]][3]) for t in tr) and all(t[0] in cov.get(t[1],[]) for t in tr if t[0] in iss))
tb=re.split(rf'(?m)^(?={X} \| )',T)[1:]; e=[b[:5] for b in tb if ws(reg[b[:5]][2].replace('`','')) not in ws(b)]; chk('trace table: each AUDIT title in full',not e,e)
e=[]
for i in iss:
    m=re.search(rf'(?ms)^  {i}  (.*?)\n         Effect: (.*?)\n         AUDIT result:',P[1]+P[2]); b=next(x for x in tb if x.startswith(i))
    if f'SHEET: {ws(m[1])} // {ws(m[2])}' not in ws(b): e.append(i)
chk('trace table: each sheet line and effect equals parts 2 and 3',not e,e)
rec={m[1]:(re.findall(X,m[2]),ws(m[3])) for m in re.finditer(r'(?ms)^(G\d+) - IDs: ([^\n]+)\n(.*?)(?=\n\n)',R)}
W=ws(P[1]+P[2]); chk('11 recommendations of ChatGPT word for word under their group, IDs equal',len(rec)==11 and all(rec[g][0]==cov[g] and f"ChatGPT's recommendation (for the new system only) {rec[g][1]} CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only. Rama's treatment for {g} " in W for g in cov))
sug={m[1]:ws(m[2]) for m in re.finditer(r'(?ms)^(Q-0\d) — [^\n]+\n(.*?)(?=\n\n)',R)}; W1=ws(P[0])
chk('5 suggestions of ChatGPT word for word under their question',len(sug)==5 and all(f"ChatGPT's suggestion for the new system: {v} CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only." in W1 for v in sug.values()))
q=[re.match(r'- \*\*Q-0\d \((.*?)\)\.\*\* (.*) Answers: (.*)\.$',l) for l in A.split('\n') if l.startswith('- **Q-0')]; chk('5 questions word for word as the AUDIT, with its choices',len(q)==5 and all(f'"{ws(m[2].replace("`",""))}"' in W1 and ws(m[3]) in W1 for m in q),[m[2][:60] for m in q if ws(m[2].replace('`','')) not in W1])
kd=re.findall(rf'(?m)^  (KD-\d)  ({X}) ',P[0]); chk('5 contested readings, equal to the AUDIT\'s contested records, answer fields blank',sorted(k[1] for k in kd)==sorted(i for i in iss if 'contested' in reg[i][3]) and P[0].count('(Reading 1 / Reading 2 / OPEN): ______')==5)
L=['would refuse every push','cannot be read passes','switched off in the settings, the copy gate','over a service file','each scheduled job','tied to nothing','to be added word for word']
chk('none of the corrected wordings is left in any part or in the trace table\'s sheet lines',not [x for x in L for s in P+[ws(' '.join(re.findall(r'(?ms)^  SHEET: .*?(?=\n\n)',T)))] if x in ws(s)],[x for x in L for s in P if x in ws(s)])
chk('longest line at most 112 characters',max(len(l) for s in P+[T] for l in s.split('\n'))<=112)
chk('no e-mail address, IP address, link or home path',not re.search(r'@\w+\.\w|\b\d{1,3}(?:\.\d{1,3}){3}\b|https?://|/home/|/mnt/',''.join(P)+T))
print(f'{n-bad} of {n} PASS')
