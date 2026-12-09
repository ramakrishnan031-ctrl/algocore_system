#!/usr/bin/env python3
"""Revision 3: the two MATCH 16 corrections for part AS and a Resolved note on every section 15.4 row. Fail closed."""
import sys
A = '/home/claude/a10_fieldwork/AUDIT_ASSEMBLY/A10_AUDIT_2026-12-09.md'
t = open(A).read()

def rep(o, n, label, c=1):
    global t
    k = t.count(o)
    if k != c: sys.exit(f'FAIL {label}: {k}')
    t = t.replace(o, n)

rep("| 65 | 32 IDs: ISSUE 13, UNKNOWN 2, MATCH 16, records observation 1; 26 CONFIRMED and 6 CORRECTED |",
    "| 65 | 32 IDs: ISSUE 13, UNKNOWN 2, MATCH 15 counted (16 MATCH rows, AS-21 being a pointer to AE-21 since Claude's independent check, CD-1), records observation 1; 26 CONFIRMED and 6 CORRECTED |", 'MATCH16 method table')
rep("UNKNOWN / NOT ESTABLISHED 2, MATCH 16, records observation 1.",
    "UNKNOWN / NOT ESTABLISHED 2, MATCH 15 counted (16 MATCH rows, AS-21 being a pointer to AE-21 since Claude's independent check, CD-1), records observation 1.", 'MATCH16 6.6')

rep("listed here with their places. None is resolved by the assembly.\n\n| # | Kind | Subject | Places | The two readings, in short |",
    "listed here with their places. None is resolved by the assembly. The columns before the last keep the assembler's readings as they stood before Claude's independent check, as historical evidence; the last column records each row's resolution: the decision of section 15.2 and the current disposition or wording, which govern (Revision 3).\n\n| # | Kind | Subject | Places | The two readings, in short | Resolved |",
    '15.4 head')
rep("| # | Kind | Subject | Places | The two readings, in short | Resolved |\n|---|---|---|---|---|",
    "| # | Kind | Subject | Places | The two readings, in short | Resolved |\n|---|---|---|---|---|---|", '15.4 sep')

RES = {
 1: "CD-1: AS-21 is kept as a pointer to AE-21 and not counted; AE-21 holds the finding; part AS MATCH 15, overall MATCH 47.",
 2: "CD-2: the rounding clause is counted in AS-26; AE-32 cites AS-26 for it; no count change.",
 3: "CD-3: AX-09 is a coverage row and cites AL-11 for the shared lock and subscription facts; no count change.",
 4: "CD-4: OP-LM2 against the timeout route is held in AX-01 part (ii); AE-02 part (iv) cites AX-01 (ii); no count change.",
 5: "CD-5: AE-16 is a contested reading, both readings stated, KNOWN DEFECT not given; it is the AUDIT's one contested reading; no severity word (CD-11).",
 6: "CD-6: AE-36 is a counted ISSUE; KNOWN DEFECT considered, (a) and (b) hold, (c) not established, (d) fails, not given; no severity word (CD-11); its question Q6 is put with, and apart from, Q5.",
 7: "CD-7 (revised after ChatGPT's step-7 review, M-01): part (i) is given KNOWN DEFECT (provisional), each condition stated in the record: the synchronous send precedes the cancel on every route carrying broker order IDs, so cancellation is never first, against the docstring \"Cancellation is first\"; occurrence, wait and impact UNKNOWN / NOT ESTABLISHED; parts (ii) to (iv) unchanged.",
 8: "CD-8: A04 CL-17's A10 side is an inline disposition, not counted as an A10 ISSUE; part AS ISSUE 13.",
 9: "CD-9: the pointer to A04 stands; the P1 side's A10 facts are cross-referenced to AE-06, AE-13 and AE-16; no A10 result is lost.",
 10: "CD-10: KNOWN DEFECT considered and not given, (c) not established (the broker status \"PARTIAL\" is not established, A04); the ISSUE stands.",
 11: "CD-12: the check's wording governs: A03 R-04's KNOWN DEFECT (provisional) is carried on A10's side, not as a new A10 KNOWN DEFECT; part AL's \"not considered\" count is 4.",
 12: "CD-13 (confirmed by ChatGPT's step-7 review, M-03): carried as a handoff to A03 (P-07, P-17) and A09 (RE-11, RE-28, A09-07), unclassified and not counted on A10's side, surfaced at step 8 for Rama's awareness only, earlier records unchanged, carried into the A10 RECONCILED TOPIC RECORD.",
 13: "CD-14: the check's basis governs: (b) fails on the single reading (A10's route works as its sources state; the reader is unwired); not given; the A01 row of section 8.5 corrected.",
 14: "CD-15: kept as a noted row in section 9, not counted; no record or A10 result changes.",
 15: "CD-16: the attribution to Rama is removed from sections 7.1, 7.3 (AL-07) and 8.1, which now state the method as applied; no result changes.",
 16: "CD-17: the extensions leave no finding uncounted; AL-08 states the KNOWN DEFECT test for the cause added at check ((b) not established on A10's side; not given).",
 17: "CD-18: aligned. AS-08 now says the cancel waits for the synchronous send on the relevant routes; only the wait's length, occurrence and impact are UNKNOWN / NOT ESTABLISHED (UNKNOWN parts: \"how long the alert delays the cancel\"; severity for (i): occurrence and impact not established); section 6.5's A14 row asks only how long the synchronous send delays the cancel; no question about whether the send is synchronous remains.",
 18: "CD-22: no action; the corrected texts came from the checks and the draft wordings are kept.",
 19: "CD-19: AE-05 states that AS-02 holds the class of non-`BrokerError` exits and that the ZA13 input refusal is recorded in AE-05.",
 20: "CD-20 and CD-7: AS-01's result field now reads \"KNOWN DEFECT not considered: (a) fails\" (no mechanism, the section 1.6 convention); AS-08 (i) is a KNOWN DEFECT (provisional) and is not in the considered group; section 6.6 lists eight records considered and not given; section 14 gives AS 8 and overall 24.",
}
L = t.split('\n'); h = L.index("| # | Kind | Subject | Places | The two readings, in short | Resolved |")
done = set()
for k in range(h + 2, h + 40):
    s = L[k]
    if not s.startswith('| '): break
    n = int(s.split('|')[1].strip())
    L[k] = s.rstrip() + " **Resolved:** " + RES[n] + " |"
    done.add(n)
if done != set(range(1, 21)): sys.exit(f'FAIL rows: {sorted(done)}')
t = '\n'.join(L)

rep("not counted 2; KNOWN DEFECT given 1 (AS-08 (i)), considered and not given 24, of which 1 is a contested reading (AE-16).",
    "not counted 2; KNOWN DEFECT given 1 (AS-08 (i)), considered and not given 24, of which 1 is a contested reading (AE-16). "
    "Revision 3, 2026-12-09: after ChatGPT's review of Revision 2 (NOT PASS: M-01 to M-04) and Rama's confirmation of Claude's "
    "proposed correction (23:02 IST): part AS's MATCH count corrected from 16 to 15 in section 1.5's method table and section "
    "6.6's check summary (CD-1); a \"Resolved\" column added to section 15.4, giving each row's decision and current disposition. "
    "No classification, finding, handoff or other count changed.", 'revhist')
open(A, 'w').write(t)
print('PASS rev3')
