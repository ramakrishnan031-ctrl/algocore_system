import re,hashlib,sys
D="/home/user/a12_work/audit/"; O=sys.argv[1]; T=sys.argv[2]
h=lambda p: hashlib.sha256(open(p,"rb").read()).hexdigest()
F=open(D+"r1/A12_AUDIT_CHECKER_FINDINGS_2026-12-21.txt").read()
gr=dict(re.findall(r"(?m)^(C-\d{3}) \| (REQUIRED|MINOR) \|",F)); assert len(gr)==149
ver={}
for x in "AB":
    t=open(D+f"r1/A12_AUDIT_VERIFICATION_{x}_2026-12-22.txt").read()
    for a,b in re.findall(r"(?m)^(C-\d{3}) \| (CONFIRMED WITH CORRECTION|CONFIRMED|NOT CONFIRMED)",t): ver.setdefault(a,x+("*" if "CORR" in b else ""))
    for a,b in re.findall(rf"(?m)^(C{x}-\d{{3}}) \| (REQUIRED|MINOR)",t): gr.setdefault(a,b)
rows=[]; new=set()
for f in ("res1.txt","res2.txt"):
    for l in open(D+"resolution/"+f):
        p=l.rstrip("\n").split("~")
        if len(p)!=4: continue
        i=p[0]; v=ver.get(i,"L") if i.startswith("C-") else "L"
        rows.append(f"{i} | {'REQ' if gr[i]=='REQUIRED' else 'MIN'} | {v} | {p[1]} | {p[2]}.")
from collections import Counter
c=Counter(r.split(" | ")[2] for r in rows); g=Counter(r.split(" | ")[1] for r in rows if r.startswith("C-")); g2=Counter(r.split(" | ")[1] for r in rows if not r.startswith("C-"))
assert c=={"A":44,"A*":20,"B":28,"B*":28,"L":41},c
assert g=={"REQ":98,"MIN":51},g
TF="/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A12_END_OF_DAY_SQUARE_OFF_CLOSURE_AND_RECONCILIATION/"
a=TF+"A12_AUDIT_2026-12-21.md"; s=TF+"evidence/A12_AUDIT_INTENT_SOURCES_2026-12-21.md"
txt=f"""A12 AUDIT - REVISION 1: RESOLUTION OF THE INDEPENDENT CHECK
Date: 22-Dec-2026, {T} IST (time from a web Date header).
Prepared by: Claude (lead). For: ChatGPT's step-7 review (Document 04, section 4; D-61, M3), then Rama.
Working record for review; not a repository file (D-17).

1. INPUTS (SHA-256)
- First version (as checked): A12_AUDIT_2026-12-21.md b9b34c82101b9dd14d298333ae54e503d5262645cfa64c8f32b8b591a58919f6;
  evidence/A12_AUDIT_INTENT_SOURCES_2026-12-21.md b1100826f3ac34b4c093e0b5df67dbaa795b8b99259f8398c1d21a2f5d3055df.
- Findings of the check: A12_AUDIT_CHECKER_FINDINGS_2026-12-21.txt
  {h(D+'r1/A12_AUDIT_CHECKER_FINDINGS_2026-12-21.txt')}
  (C-001 to C-149: 98 REQUIRED, 51 MINOR).
- Verification A (parts AM and EQ): A12_AUDIT_VERIFICATION_A_2026-12-22.txt
  {h(D+'r1/A12_AUDIT_VERIFICATION_A_2026-12-22.txt')}
  (64 findings: 44 confirmed, 20 confirmed with a correction, 0 refuted; CA-001 to CA-006).
- Verification B (parts AR and EJ): A12_AUDIT_VERIFICATION_B_2026-12-22.txt
  {h(D+'r1/A12_AUDIT_VERIFICATION_B_2026-12-22.txt')}
  (56 findings: 28 confirmed, 28 confirmed with a correction, 0 refuted; CB-001 to CB-006).

2. OUTPUTS: REVISION 1 (SHA-256)
- {h(a)}  A12_AUDIT_2026-12-21.md
- {h(s)}  evidence/A12_AUDIT_INTENT_SOURCES_2026-12-21.md
The file names keep the date of the first version, as the A11 AUDIT did through its revisions.

3. HOW THE CHECK RAN, AND THE DEPARTURE FROM D-61 M3
- Rama's GO of 22-Dec-2026, 09:06 IST, was for one checker (Option A), as ChatGPT's readiness review recommended.
- At 11:40 IST Rama stopped the run because of the delay and instructed: "please use 2 agents at a time instead of I was
  already selected 1 agent option, getting so much delay". The one checker had by then covered its whole list; its last
  part (C-129 to C-149) was saved by Claude from the checker's own completed text. Its closing lists were not written.
- Two helpers then verified the findings on sections 5 to 8 against the baseline (11:43 to 12:47 IST). Claude verified the
  others itself.
- This variation is Rama's instruction and will be recorded in the Decision Register (next free number, D-63) in the same
  commit as the AUDIT, as D-62 did for the STUDY. It is stated in AUDIT section 15.2.

4. METHOD OF THE RESOLUTION
- Every finding was re-read at the baseline 970aabf3 or in the project record before it was applied.
- Edits were made by exact-match replacement scripts (each old text must occur exactly once).
- After assembly a script looked for the resolving text of each of the 161 lines below in the two output files: 161 of
  161 found.

5. RESULT
- 161 points (149 + 12): 161 accepted and applied; 48 of them in the corrected form that a verification gave. None
  refuted.
- 24 new ISSUE records: AM-13 to AM-16; EQ-23 to EQ-29; AR-25 to AR-29 and AR-46 to AR-51; EJ-14, EJ-15.
- 2 MATCH rows changed to ISSUE (AR-42, AR-44); 1 MATCH row withdrawn (EQ-32, now part of EQ-13); 3 MATCH rows added
  (EQ-46, AR-52, EJ-41).
- KNOWN DEFECT (provisional): AM-02 and EQ-13 now given, with AM-06 and EQ-21 as before; EQ-02 changed from given to
  contested.

  Totals (counted by script)     First version   Revision 1
  ISSUE                               66             92
  UNKNOWN / NOT ESTABLISHED            5              5
  MATCH                               54             54
  KNOWN DEFECT (provisional) given     3              4
  KNOWN DEFECT contested               -              9
  Considered, not given               43             59
  Not considered                      20             20
  OPEN FOR RAMA (records)              4             10
  Intent-source rows                 117            183
  Conflicts between sources           13             28
  STUDY additions (section 13)         5             29
  Draft questions for Rama             4              5

6. CHECKS ON REVISION 1
- Project validator: 95 checks, PASS, 0 failed. Identifier scan of the topic folder: 8 files, 0 findings.
- Allocated items: 72 points and 25 UNKNOWN items, none missing; 148 inherited items; every STUDY statement cited.
- 97 ISSUE and UNKNOWN records, each with all eleven fields; no undefined record, IS or IC number (EQ-32 and IS-239 are
  named only as "not used").
- Intent-source rows: file and line range of each of the 183 rows exist at the baseline.
- Legacy clone: HEAD 970aabf3, status empty. algocore_system: main at b3bea6fd, only the two AUDIT files untracked.

7. LINE BY LINE
Columns: finding | grade given by the check (REQ, MIN) | verified by (A or B = the verifying helper, * = confirmed with a
correction, which was used; L = Claude) | where resolved (AUDIT record or section; IS file = the intent-sources file) |
what was done.

"""+"\n".join(rows)+f"\n\nLines: {len(rows)} ({g['REQ']} REQ and {g['MIN']} MIN of the check; {g2['REQ']} REQ and {g2['MIN']} MIN of the verifications).\n\nEND\n"
open(O,"w").write(txt); print(len(rows),c,g,g2,len(txt))
