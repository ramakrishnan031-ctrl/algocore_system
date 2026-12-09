#!/usr/bin/env python3
"""TCR (Hundred-and-sixteenth version) and Decision Register (Thirty-second version, D-50) for the A10 AUDIT commit.
Applied in the prep copy only. Fail closed."""
import sys
R = '/home/claude/a10_prep/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/'
TCR = R + 'TOPIC_COMPLETION_REGISTER_2026-11-04.md'
DR = R + 'DECISION_REGISTER_2026-11-04.md'

def rep(t, o, n, label, c=1):
    k = t.count(o)
    if k != c:
        sys.exit(f'FAIL {label}: {k} (expected {c})')
    return t.replace(o, n)

# ------------------------------ TCR ------------------------------
t = open(TCR).read()
old_hist_end = ("A10 stays IN PROGRESS, the AUDIT stage next. No other entry or topic changed.")
t = rep(t, old_hist_end, old_hist_end +
    " Hundred-and-sixteenth version, 2026-12-09: A10's AUDIT (Revision 2) and its intent-sources evidence file committed as "
    "DRAFT; ChatGPT's step-5 review of 09-Dec-2026 passed the STUDY's Revision 3, now recorded; ChatGPT's step-7 review did "
    "not pass the AUDIT's first version (M-01 to M-03), and Revision 2 was submitted for re-review the same day; the A10 AUDIT "
    "method, with the deviation from D-48's helper effort for Rounds 4 to 6, recorded as D-50; A10 stays IN PROGRESS, the "
    "issues to be raised with Rama (step 8) next. No other entry or topic changed.", 'TCR history')

t = rep(t, "(M-07: assembly points still labelled open after the assembly had resolved them); Revision 3 was submitted for re-review the same day. No finding is classified in the STUDY;",
    "(M-07: assembly points still labelled open after the assembly had resolved them); Revision 3 was submitted for re-review the same day and ChatGPT's step-5 review passed it on 09-Dec-2026. No finding is classified in the STUDY;",
    'TCR STUDY field')

t = rep(t, "and the assembly method are recorded as D-49; the AUDIT stage (Document 04, section 4, step 6) is next. |",
    "and the assembly method are recorded as D-49; ChatGPT's step-5 review passed the STUDY's Revision 3 the same day. The "
    "AUDIT (Revision 2, with its intent-sources evidence file) was committed as DRAFT on 2026-12-09; ChatGPT's step-7 review "
    "did not pass its first version (findings M-01 to M-03), and Revision 2 was submitted for re-review the same day; the "
    "AUDIT method, with the deviation from D-48's helper effort for Rounds 4 to 6, is recorded as D-50; the issues to be "
    "raised with Rama (Document 04, section 4, step 8) are next. |", 'TCR Status')

t = rep(t, "| AUDIT | Not started (step 6). |\n| RECONCILED TOPIC RECORD | Not started (step 10). |",
    "| AUDIT | `A10_AUDIT_2026-12-09.md`, Revision 2, DRAFT, with its evidence file "
    "`evidence/A10_AUDIT_INTENT_SOURCES_2026-12-09.md`, DRAFT. Rama approved the AUDIT plan (Revision 3, 204 allocated items: "
    "40 points for the AUDIT, 24 UNKNOWN items, 140 inherited items) on 09-Dec-2026 after ChatGPT's PASS; the fieldwork was "
    "done in four parts AE, AS, AL and AX, each written by one read-only helper and checked by a second; the AUDIT was "
    "assembled by a helper, checked by a second and then independently by Claude (D-50). Rounds 1 to 3 used Claude Opus 5.5 "
    "at high effort as D-48 provides; Rounds 4 to 6 used max effort by Rama's decision of 09-Dec-2026, applied before "
    "ChatGPT's review, a deviation from D-48 recorded in D-50. Results: 204 items, each disposed of once; 94 IDs: ISSUE 40, "
    "UNKNOWN / NOT ESTABLISHED 5, MATCH 47, not counted 2; KNOWN DEFECT given 1 (provisional: AS-08 part (i)), considered and "
    "not given 24, of which one is a contested reading (AE-16). ChatGPT's step-7 review of 09-Dec-2026 did not pass the first "
    "version (M-01: AS-08 part (i)'s KNOWN DEFECT; M-02: the method deviation, for D-50; M-03: AL-M02, a handoff to A03 and "
    "A09 without change to their records); Revision 2 was submitted for re-review the same day. None of the AUDIT's questions "
    "has been raised with Rama. |\n| RECONCILED TOPIC RECORD | Not started (step 10). |", 'TCR AUDIT field')

t = rep(t, "| Publication reference | Topic folder: `doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS/` with the STUDY and its evidence. |",
    "| Publication reference | Topic folder: `doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS/` with the STUDY and its evidence, and the AUDIT with its intent-sources evidence file. |",
    'TCR publication')
open(TCR, 'w').write(t)

# ------------------------------ DR ------------------------------
d = open(DR).read()
d = rep(d, "the eleven inherited exit-code items and the STUDY assembly method), Rama's decisions of 09-Dec-2026, recorded with the commit of the A10 STUDY.",
    "the eleven inherited exit-code items and the STUDY assembly method), Rama's decisions of 09-Dec-2026, recorded with the commit of the A10 STUDY. "
    "Thirty-second version, 2026-12-09: decision D-50 (the A10 AUDIT method and the deviation from D-48's helper effort for Rounds 4 to 6), "
    "Rama's decisions of 09-Dec-2026, recorded with the commit of the A10 AUDIT.", 'DR history')

D50 = """## D-50 — A10 AUDIT method, and the deviation from D-48's helper effort for Rounds 4 to 6

| Field | Entry |
|---|---|
| Decision ID | D-50 |
| Date | 2026-12-09 |
| Subject | How the A10 AUDIT was carried out, a clarification of D-48's working method for the AUDIT stage (as D-46 was for A09), and a change to D-48's helper effort that was applied before ChatGPT had reviewed it. |
| Exact decision | (1) The A10 AUDIT follows the A10 AUDIT part plan, Revision 3: four parts following the STUDY's parts (AE: STUDY section 3, part P1; AS: section 4, P2; AL: section 5, P3 and P3A; AX: sections 6 to 8, P5), with 204 items (40 points for the AUDIT, 24 UNKNOWN items and 140 inherited items) each allocated to exactly one part before the fieldwork; ten of the eleven D-49 "A11 pointers, explained" items are disposed of in part AX and A04 CG-02 in part AL (the plan's text gave all eleven to part AX; the allocation governed and no count changed); six rounds of read-only helpers, at most two at a time (writers AE and AS; their checkers; writers AL and AX; their checkers; an assembler; an assembly checker), each checker different from the writer it checks; then Claude's independent check; intent-source completeness checked at three levels (writer, part checker, assembly checker), environment variables by name only. (2) Helper effort: Rounds 1 to 3 ran on Claude Opus 5.5 at high effort, as D-48 and D-49 provide; Rounds 4 to 6 ran on Claude Opus 5.5 at max effort, by Rama's decision of 09-Dec-2026. D-48 provides that a change to its method is brought to Rama and ChatGPT before it is applied; this change was brought to Rama and applied before ChatGPT had reviewed it. That is a deviation from D-48's sequence, not compliance with it. This entry records the method and the deviation; Rama's approval of the commit that records it is his acceptance of the completed deviation and does not satisfy D-48's "before it is applied" retroactively. |
| Rationale | (1) Claude's AUDIT part plan, Revisions 1 to 3, after ChatGPT's reviews M-01 to M-04 of 09-Dec-2026 (intent-source completeness, checker independence, environment variables by key, and the model under D-48 and D-49). (2) Rama chose max effort for the checking, assembly and assembly-check rounds; ChatGPT's step-7 review of the A10 AUDIT (09-Dec-2026, finding M-02) required the deviation to be recorded candidly and decided by Rama after its review of the exact commit diff, without re-running the work. |
| Evidence | The A10 AUDIT part plan, Revision 3, its allocation manifest, and ChatGPT's reviews of 09-Dec-2026 (not kept as files, D-17); the A10 AUDIT, its sections 1.5, 15.2 and 15.3, and its intent-sources evidence file; D-48; D-49; the Topic Completion Register, entry A10. |
| Rama approval | (1) Rama's confirmation in the Claude chat on 09-Dec-2026 of the read-back approving the AUDIT part plan, Revision 3, and its method: "Confirmed as written". (2) Rama's answer in the Claude chat on 09-Dec-2026 at the Round 4 question, "Use Opus 5.5 max", and at its read-back, "Max for Rounds 4, 5, 6"; and his acceptance of the completed deviation, given with his approval of the commit that records this entry, after ChatGPT's review of its exact diff. |
| Affected documents | The A10 AUDIT and its intent-sources evidence file; the Topic Completion Register, entry A10. D-48 and D-49 are not otherwise changed. |
| Status | APPROVED, by Rama's approval of the commit that records this entry, given after ChatGPT's review of its exact diff; for part (2), an acceptance of a deviation already completed (see the exact decision). |

"""
d = rep(d, "| Status | APPROVED. Recorded on Rama's approval of this commit after ChatGPT's review of its exact diff. |\n\n**Related documents:** 01, 02, 03, 04, 05, 06, 07, 08, 09 and 10.",
    "| Status | APPROVED. Recorded on Rama's approval of this commit after ChatGPT's review of its exact diff. |\n\n" + D50 + "**Related documents:** 01, 02, 03, 04, 05, 06, 07, 08, 09 and 10.", 'DR D-50')
open(DR, 'w').write(d)
print('PASS registers')
