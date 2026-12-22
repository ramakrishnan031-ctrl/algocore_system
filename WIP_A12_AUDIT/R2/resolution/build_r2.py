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
a=D+"assembled_r2/A12_AUDIT_2026-12-21.md"; s=D+"assembled_r2/evidence/A12_AUDIT_INTENT_SOURCES_2026-12-21.md"
S8="""
8. CHATGPT'S STEP-7 REVIEW OF REVISION 1 (22-Dec-2026, NOT PASS YET): POINTS AND WHAT WAS DONE
R1 | REQUIRED | the first checker's file has no closing part | done: Claude's close-out note, clearly marked as Claude's;
   the checker's file is unchanged (ba98643c...). AUDIT section 15.2 states what is missing.
R2 | REQUIRED | the two helpers did not replace the first check | done: AUDIT sections 1.5 and 15.2, section 3 above and
   the proposed D-63 give the exact sequence.
P1 | answer | the four KNOWN DEFECTs stay given (provisional) | no change needed.
P2 | answer | the nine contested records stay contested, both readings to the issue sheet | no change needed.
P3 | answer | the 29 STUDY additions wait for D-61 M5 | recorded in AUDIT section 15.4; no STUDY file changed.
P4 | answer | the register proposal's columns are enough for now | recorded in AUDIT section 15.4.
P5 | MINOR suggestion | Q-03 to name its two cases separately | done: AUDIT sections 6.8 and 11.1.
No record, result, label or count changed in Revision 2.

END
"""
txt=f"""A12 AUDIT - RESOLUTION OF THE INDEPENDENT CHECK (REVISION 1) AND OF THE STEP-7 POINTS (REVISION 2)
Date: 22-Dec-2026, {T} IST (time from a web Date header).
Prepared by: Claude (lead). For: ChatGPT's step-7 review (Document 04, section 4; D-61, M3), then Rama.
Working record for review; not a repository file (D-17).
Replaces A12_AUDIT_R1_RESOLUTION_2026-12-22.txt (7d8826bd...): sections 2 and 3 corrected, section 8 added; of the 161
lines only C-127 changed.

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

2. OUTPUTS (SHA-256)
- Revision 1 (sent for the step-7 review, 13:21 IST):
  df9ebe24f99f9a7f13d00fbb8a6425b63c9f0467f49bc8eefd1acaf24df26dcf  A12_AUDIT_2026-12-21.md
  b540734b5c0d4396cd2ad54f5fcb97793dc38611901dac235ca82333da3f7115  evidence/A12_AUDIT_INTENT_SOURCES_2026-12-21.md
- Revision 2 (after the step-7 review):
  {h(a)}  A12_AUDIT_2026-12-21.md
  {h(s)}  evidence/A12_AUDIT_INTENT_SOURCES_2026-12-21.md (unchanged)
The file names keep the date of the first version, as the A11 AUDIT did through its revisions.

3. HOW THE CHECK RAN (corrected after ChatGPT's step-7 review, R2)
- First check: one helper, as D-61 D2 and M3 provide, on Rama's GO of 22-Dec-2026, 09:06 IST (Option A). It had written
  C-001 to C-149 when Rama stopped it at 11:40 IST because of the delay. It did not write its closing part; the close-out
  note A12_AUDIT_CHECK_CLOSE_OUT_NOTE_2026-12-22.txt lists what is missing.
- Added verification: at 11:40 IST Rama instructed: "please use 2 agents at a time instead of I was already selected 1
  agent option, getting so much delay". Two further helpers then ran at the same time (11:43 to 12:47 IST). They did not
  replace the first check and did not repeat it; they verified its 120 findings on sections 5 to 8 (A 64, B 56).
- Claude, the author of the AUDIT, re-verified the other 29 findings (C-100 to C-128) and the 12 further points.
- The added verification is an addition to D-61 M3, and the change of models a change to D-61 D2, both on Rama's
  instruction. The proposed D-63, in the same commit as the AUDIT, records both and the unfinished closing part (text in
  the review request). AUDIT section 15.2 states the same.

4. METHOD OF THE RESOLUTION
- Every finding was re-read at the baseline 970aabf3 or in the project record before it was applied.
- Edits were made by exact-match replacement scripts (each old text must occur exactly once).
- After assembly a script looked for the resolving text of each of the 161 lines below in the two output files: 161 of
  161 found, in Revision 1 and again in Revision 2.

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

6. CHECKS ON REVISION 1 (the first, third and last lines repeated on Revision 2 with the same result)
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

"""+"\n".join(rows)+f"\n\nLines: {len(rows)} ({g['REQ']} REQ and {g['MIN']} MIN of the check; {g2['REQ']} REQ and {g2['MIN']} MIN of the verifications).\n"+S8
open(O,"w").write(txt); print(len(rows),c,g,g2,len(txt))
