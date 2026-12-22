import re,glob,os,sys
B="/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
cov={"A01":"C3 C4 C5 C7b S-05 C17 C22 C23 C27 C29 C30 C41 B-05 B-19 B-28 B-03 B-40 M-12 M-28 M-30 IS-9.14","A02":"K-06 K-14","A03":"N-08 Q-03","A04":"AU-09 AU-10 AU-11 AU-13 TT-14 TT-15 TT-17 TT-19 TT-24 TT-39 OA-16 RD-01 RD-05 RD-07 CS-01 CS-03 CS-10 RL-01 RL-02 RL-03 MO-07 MO-13 MO-17 MO-19 PR-07 PR-09 PR-10 PR-11 PR-13 CG-15","A05":"LF-06 LF-07 XC-04 XC-06","A06":"WI-04 WI-25 PQ-12 EV-04 EV-05 ET-03","A07":"RP-01 RP-11","A08":"RT-31","A09":"PD-01 PD-20 PS-08 RE-09 RE-18 FL-01 FL-06 FL-07 FL-10 LR-02 LR-04 LR-08 LR-11 LR-14 LR-15 GA-02","A10":"AS-02 AS-23 AL-02 AL-03 AL-15 AX-06"}
cov={k:set(v.split()) for k,v in cov.items()}
files=sorted(f for f in glob.glob(B+"A*/A*_AUDIT_2*.md"))
tot=0;res={}
for f in files:
    t=os.path.basename(f)[:3]; head=""; hid=""
    raw=open(f,encoding="utf-8").read().split("\n"); J=[]
    for n,l in enumerate(raw,1):
        if J and re.match(r"^\s+\S",l) and not re.match(r"^\s*([-*|#]|\d+\.) ",l) and J[-1][2]: J[-1][1]+=" "+l.strip()
        else: J.append([n,l,bool(re.match(r"^\s*(?:[-*] )?(?:\*\*)?Owner[^:|]{0,60}:",l))])
    for n,l,_ in J:
        m=re.match(r"^#{2,6} (.*)",l)
        if m: head=m.group(1); h=re.match(r"\**([A-Z]{1,2}\d?-?\d+[a-z]?(?:\.\d+)?|IS-[\d.]+)\b",head); hid=h.group(1) if h else ""
        if (re.match(r"^\s*(?:[-*] )?(?:\*\*)?Owner[^:|]{0,60}:",l) or re.match(r"^\| *\**Owner[^|]*\|",l)) and re.search(r"\bA13\b(?!-)",l):
            tot+=1; res.setdefault(t,[]).append((n,hid or head[:40],l.strip()))
print("AUDITS",len(files),"OWNER LINES NAMING A13",tot)
nc=0
for t,v in res.items():
    c=[x for x in v if x[1] in cov.get(t,())]; u=[x for x in v if x[1] not in cov.get(t,())]
    nc+=len(u); print("#",t,"lines",len(v),"covered",len(c),"not",len(u))
    for n,h,l in u: print("  ",t,h,"L%d"%n,l[:330])
print("NOT COVERED",nc)
