import sys,re,json,subprocess
sys.path.insert(0,"/home/claude/a10_fieldwork/STEP9/draft/work")
from lib import *
oir=json.load(open("oir_entries.json")); amap=json.load(open("afr_map.json"))
O=lines("OIR"); summ={c[0]:c for ln,c in table_rows(O,5913,5956)[1:]}
R=audit_records()
out=["## Part D — Unresolved OPEN items",""]
# 19
qents=["A10-01","A10-02","A10-03","A10-04","A10-06","A10-07","A10-17","A10-23","A10-27","A10-28","A10-32","A10-33","A10-34","A10-41"]
out+=["## 19. Intent questions and KNOWN DEFECT readings OPEN",""]
out.append("OPEN QUESTION. Rama answered OPEN to each of the AUDIT's twelve intent questions, kept AE-16's contested KNOWN DEFECT reading OPEN and kept AS-08 part (i)'s provisional KNOWN DEFECT OPEN, on 10-Dec-2026, and each read-back was confirmed the same day; no historical intent or reading is inferred, and the legacy facts stay as the AUDIT records them (sections 10, 14, 17). They are held in 14 Open Issues Register entries (counted by script for this record from each entry's Status): twelve questions in 13 entries (A10-33 and A10-34 hold the one question Q2, asked once for AL-02 and AL-03; A10-04 and A10-07 hold two answer fields each), AE-16's reading in A10-01 with its question Q5, and AS-08 (i)'s provisional KNOWN DEFECT in A10-28. Each is recorded with its question, evidence, impact, owner and next action (Document 05, sections 8 and 11.2) and stays OPEN QUESTION until Rama decides it (Document 05, section 11.1). The owner field of every A10 entry reads \"Rama answers and decides; Claude records. Topic: A10.\" (verified by script: 41 of 41).")
out.append("")
out.append("| Entry | Records (the summary row's AUDIT IDs cell) | Status, history and reading part (as recorded) | Next action (as recorded) |")
out.append("|---|---|---|---|")
for e in qents:
    st=oir[e]["Status"][1].split(" Treatment:")[0]
    out.append(f"| {e} | {summ[e][1]} | {st} | {oir[e]['Next action'][1]} |")
out.append("")
out.append("- **The register's question wording** in A10-03, A10-04, A10-06 and A10-07 differs from the AUDIT's (section 14; step-9 DISCREPANCY D1; point P3 below); the answers are not affected.")
out.append("- **A10-01's Next action** says that \"The KNOWN DEFECT reading is taken up again in the RECONCILED TOPIC RECORD (step 10).\" This record takes it up as OPEN, selecting no reading (section 10; point P2 below).")
out.append("")
# 20
out+=["## 20. Treatments OPEN (40 entries; all 40 ISSUE findings)",""]
out.append("- **Every treatment is OPEN.** Rama chose T3 for each of the 40 ISSUE findings, so each treatment stays OPEN, with no exception; none was agreed as T1 or T2 (Audit Findings Register, A10 treatment decisions, batches 1 to 8; section 18.2). Each is kept traceable in its Open Issues Register entry, with its question, evidence, impact, owner and next action. The next action of the 40 reads, in one of three forms, that the OPEN treatment (with the OPEN history where a question was asked, and with the provisional KNOWN DEFECT for A10-28) is or are \"carried into the RECONCILED TOPIC RECORD (step 10) as unresolved (Document 05, sections 8, 11.2 and 11.3)\" and changes only by Rama's later decision, recorded in the Decision Register (D-13) (Open Issues Register A10-01 to A10-40; verified by script).")
out.append("")
out.append("| Entry | Batch, item | Finding | Treatment, as the entry's Status records it |")
out.append("|---|---|---|---|")
inv={v[2]:k for k,v in amap.items() if v}
n=0
for i in range(1,41):
    e=f"A10-{i:02d}"; rid=inv[e]; b,it,_=amap[rid]
    m=re.search(r"Treatment: (OPEN QUESTION \(Rama chose T3 on 10-Dec-2026\))\.", oir[e]["Status"][1])
    assert m, e
    n+=1
    out.append(f"| {e} | {b}, {it} | {rid} | {m.group(1)} |")
assert n==40
out.append("")
out.append("- Each Status also records \"Phase 2 consideration: carried forward, not approved. Not a V2 design decision.\" (41 of 41; A10-41: \"Treatment: none (AX-06 is a MATCH).\"). The considerations' design details stay OPEN for Phase 2 (section 18).")
out.append("")
# 21
out+=["## 21. UNKNOWN / NOT ESTABLISHED items carried forward",""]
out.append("The five records of section 12 are carried forward, each with what its record says could settle it (section 8; AUDIT 5.7, 6.7, 7.7, 8.7). None has a treatment: each register row's Status reads \"UNKNOWN / NOT ESTABLISHED (no treatment)\" (Audit Findings Register, A10 section; verified by script: 5 rows, the same five IDs as the AUDIT's UNKNOWN records). None was raised in the issue discussion; the questions that bear on their points were answered OPEN (section 12).")
out.append("")
out.append("- **AE-15** (A10-U-02 to A10-U-05, A10-U-15): the runtime of the pre-submission range.")
out.append("- **AS-13** (with a MATCH part; A10-U-07 also in AS-14 point 3): whether the FIX-072 16388 branch can run at all.")
out.append("- **AS-14** (A10-U-06 to A10-U-14): the runtime of the protocols, the submission loop, persistence and the failure handler.")
out.append("- **AL-10** (A10-U-16, A10-U-18, A10-U-19, A10-U-21): the runtime of the fill lifecycle.")
out.append("- **AX-03** (A10-U-01, A10-U-17, A10-U-20, A10-U-22, A10-U-23, A10-U-24; the A10 sides of A05 IN-06, IR-01 and DC-09): production configuration and wiring, thread interleavings, restarts, instruments traded and the duration of synchronous protective work.")
out.append("")
out.append("**ISSUEs with UNKNOWN parts:** AS-08 is \"ISSUE, with MATCH and UNKNOWN parts\" (how long the alert delays the cancel, A10-U-13), and the runtime side of every ISSUE record is UNKNOWN / NOT ESTABLISHED (AUDIT 1.9); a treatment applies only to ISSUE components, so the T3 choices settle none of them. The STUDY's 24 UNKNOWN items are each carried by an AUDIT record and none is settled (section 8). Whether any behaviour recorded in this topic occurred in production is UNKNOWN / NOT ESTABLISHED (AUDIT 1.9).")
out.append("")
open("sec_D1.md","w").write("\n".join(out))
print("ok")
