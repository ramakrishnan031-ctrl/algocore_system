import sys
src='draft/A10_STEP9_RECONCILIATION_RESULTS_2026-12-10.txt'
dst='claude/A10_STEP9_RECONCILIATION_RESULTS_2026-12-10.txt'
t=open(src,encoding='utf-8').read()
reps=[
("A10 — STEP 9 RECONCILIATION RESULTS (Document 04, section 4, step 9) — DRAFTING HELPER'S FIRST DRAFT",
 "A10 — STEP 9 RECONCILIATION RESULTS (Document 04, section 4, step 9) — THE DRAFTING HELPER'S RESULTS, AS CORRECTED AT CHECK"),
("every \"(AUDIT line N)\" reference (267 cells) names the line",
 "every \"(AUDIT line N)\" reference (270 cells; corrected at check, X-1) names the line"),
("- Markers (script): \"POINT FOR CLAUDE\" 40 occurrences and",
 "- Markers (script): \"POINT FOR CLAUDE\" 41 occurrences, 40 of them in parentheses (corrected at check, X-2), and"),
("each naming its decision (CD-1 to CD-22; CD-21 for the assembly\n  check's corrections).",
 "each naming its decision (CD-1 to CD-20 and CD-22; CD-21, the assembly\n  check's corrections, is named by no row: corrected at check, X-2)."),
("the condition (c)\n  readings that turn on the broker's API documentation or status vocabulary (AL-04 (i), CD-10; AS-09 (ii), AS-15), A04's subject.",
 "the condition (c)\n  reading of AL-04 (i) that turns on the broker's API documentation or status vocabulary (CD-10), A04's subject; and the condition\n  (b) of AS-09 (ii) and of AS-15, not established because the broker's behaviour is outside the repository (AUDIT lines 1298 and\n  1384; in both, (c) fails and no KNOWN DEFECT is given) (corrected at check, X-3)."),
]
for a,b in reps:
    n=t.count(a)
    assert n==1,(n,a[:60])
    t=t.replace(a,b)
t=t.rstrip('\n')+'''

CORRECTIONS AT CHECK (10-Dec-2026; the checking helper's report, point PC-1, each verified again by Claude's own script from
the committed files at 0899107; no result, classification, count in the record, treatment, status or ID changes)
- X-1 (C1): the Audit Findings Register's A10 section holds 270 "(AUDIT line N)" references, not 267.
- X-2 (C10): "POINT FOR CLAUDE" occurs 41 times in the AUDIT, 40 of them in parentheses; the "Resolved:" cells of the 20 rows of
  AUDIT 15.4 name CD-1 to CD-20 and CD-22, not CD-21.
- X-3 (R8): AS-09 (ii) and AS-15 do not turn on condition (c): in both, condition (b) is "not established" because the broker's
  behaviour is outside the repository, and condition (c) "fails" (AUDIT lines 1298 and 1384); only AL-04 (i)'s condition (c)
  turns on the broker's documentation or status vocabulary (CD-10). The record (section 22.2, last point) carries the corrected
  wording (the checking helper's correction K-09).
- The rest of this file is the drafting helper's text, unchanged.
STATUS: DONE (as corrected at check)
'''
open(dst,'w',encoding='utf-8').write(t)
print('ok',len(t.split('\n')))
