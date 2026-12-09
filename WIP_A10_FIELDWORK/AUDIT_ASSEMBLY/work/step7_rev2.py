#!/usr/bin/env python3
"""Revision 2 of the A10 AUDIT after ChatGPT's step-7 review (M-01 to M-03) and Rama's confirmation (09-Dec-2026, 22:32 IST).
Fail closed: every replacement must match the expected number of times."""
import sys, re
A = '/home/claude/a10_fieldwork/AUDIT_ASSEMBLY/A10_AUDIT_2026-12-09.md'
t = open(A).read()
R2 = "Claude's independent check, revised after ChatGPT's step-7 review"

def rep(o, n, label, c=1):
    global t
    k = t.count(o)
    if k != c:
        sys.exit(f'FAIL {label}: {k} (expected {c})')
    t = t.replace(o, n)

def rep_slice(start, end, new_fn, label):
    global t
    i = t.find(start); j = t.find(end, i + 1)
    if t.count(start) != 1 or i < 0 or j < 0:
        sys.exit(f'FAIL {label}')
    old = t[i:j]
    t = t[:i] + new_fn(old) + t[j:]

# ---- revision history ----
rep("KNOWN DEFECT given 0, considered and not given 25, of which 2 are contested readings (sections 1.6 and 14).",
    "KNOWN DEFECT given 0, considered and not given 25, of which 2 are contested readings (sections 1.6 and 14). "
    "Revision 2, 2026-12-09: after ChatGPT's step-7 review of the first version (NOT PASS: M-01 to M-03) and Rama's "
    "confirmation of Claude's proposed actions (22:32 IST): AS-08 part (i) given KNOWN DEFECT (provisional) (M-01; CD-7); "
    "the KNOWN DEFECT test of AL-08's second cause made explicit on the same footing (CD-17); the method deviation from "
    "D-48 recorded as a candidate for D-50, not as compliance (M-02); AL-M02 carried as a handoff to A03 and A09 for "
    "step 8, without change to their records (M-03; CD-13). Results: ISSUE 40, UNKNOWN / NOT ESTABLISHED 5, MATCH 47, "
    "not counted 2; KNOWN DEFECT given 1 (AS-08 (i)), considered and not given 24, of which 1 is a contested reading (AE-16).",
    'revhist')

# ---- section 1.6 KD bullet ----
lines = t.split('\n'); idx = [i for i, s in enumerate(lines) if s.startswith('- **KNOWN DEFECT given in this AUDIT: 0.**')]
if len(idx) != 1: sys.exit('FAIL 1.6')
lines[idx[0]] = ("- **KNOWN DEFECT given in this AUDIT: 1 (provisional): AS-08 part (i)**, the \"ORDER REJECTED\" alert sent "
    "synchronously before the broker cancel on every route that carries broker order IDs, against the handler's docstring "
    "\"Cancellation is first\" (M-01 of ChatGPT's step-7 review; CD-7); production occurrence, the wait's length and any "
    "impact are UNKNOWN / NOT ESTABLISHED. AL-04 part (i) (the PARTIAL FILL alert called without the notifier's required "
    "`severity`) was given by its writer and is considered and not given: (a), (b) and (d) hold; (c) is not established, the "
    "step being reached only after a broker status \"PARTIAL\" whose return under the documented set-up A04 records as not "
    "established (A04 P06-S276; A04 MO-02's precedent; the A09 reading of (c)) (CD-10). **Contested reading** (both outcomes "
    "stated; none given; the A09 AUDIT's practice, its section 1.6): AE-16 (CD-5), so the count ranges from 1 to 2. AX-01's "
    "basis follows the single reading of (b) (CD-14). AL-07 carries A03 R-04's KNOWN DEFECT (provisional) on A10's side, not "
    "as a new A10 KNOWN DEFECT (CD-12). **Considered and not given: 24** (AE 9, AS 8, AL 5, AX 2); a record whose case has "
    "no mechanism says \"not considered: (a) fails (no mechanism)\" (the convention above; AE-10 (i), AE-12 and AS-01 so "
    "worded at Claude's independent check, CD-20) (section 14).")
t = '\n'.join(lines)

# ---- AS-08 record ----
_L=t.split('\n'); _h=[k for k,x in enumerate(_L) if x.startswith('##### AS-08')]
if len(_h)!=1: sys.exit('FAIL AS-08 head')
_L[_h[0]]=_L[_h[0]]+" (KNOWN DEFECT (provisional) for part (i): " + R2 + ", CD-7)"; t='\n'.join(_L)
rep("- **Result and classification:** ISSUE, with MATCH and UNKNOWN parts. FACT; HISTORICAL; INTERPRETATION. ISSUE parts: (i) alert before cancel",
    "- **Result and classification:** ISSUE, with MATCH and UNKNOWN parts; part (i) KNOWN DEFECT (provisional) (" + R2 + ", CD-7). FACT; HISTORICAL; INTERPRETATION. ISSUE parts: (i) alert before cancel",
    'AS-08 result')
kd_new = ("KNOWN DEFECT (provisional) given for (i) (" + R2 + " (M-01), CD-7): (a) holds: the handler's step order, the "
    "`notifier.send` call (OP L4425-L4437) before the broker cancel (OP L4439-L4445); (b) holds: on every route that carries "
    "broker order IDs (the CO soft failure, OP L1517-L1519; the order-row persist failure after the broker accepted, OP "
    "L1539-L1541; the fill-map registration failure, OP L1727-L1729), none of which passes `suppress_alert=True` (only OP "
    "L1186-L1190 does), the synchronous send in the caller's thread (M-A2; YAML L393-L396, CL L989-L992) returns before the "
    "cancel can begin, so cancellation is never first; the basis is this guaranteed order, not a claim that a harmful or an "
    "8-second wait occurs on any call; (c) holds: these failure routes are cases the code says it handles (OP-BL8b/e and "
    "OP-BL8f comments; the docstring, OP L4402-L4408), and with the notifier `main.py` always wires (L2628, L3078) the order "
    "arises on each of them under the documented set-up; (d) holds: the docstring \"Cancellation is first because once we've "
    "decided to roll back, leaving live orders at the broker is the worst outcome\" (OP L4406-L4408) is the only admitted "
    "source on the order, FIX-129's paragraph is silent on it, and no admitted source states alert-first. Production "
    "occurrence, the wait's length and any impact are UNKNOWN / NOT ESTABLISHED. (ii) to (iv) not considered (texts; for "
    "(iv) no mechanism for the transition exists, (a) fails). First-version wording (writer, carried with the check's point "
    "and resolved at Claude's independent check as a contested reading): «")
def as08(old):
    return kd_new + old.replace('«', '‹').replace('»', '›') + "»"
rep_slice("KNOWN DEFECT considered for (i) and not given: (a) holds (the step order), (b) fails",
          "\n- **Severity or impact where established:** minor for (ii) and (iii)", as08, 'AS-08 KD')
rep("- **Severity or impact where established:** minor for (ii) and (iii), basis above; not established for (i) and (iv).",
    "- **Severity or impact where established:** minor for (ii) and (iii), basis above; for (i) and (iv) not established (for (i), the KNOWN DEFECT rests on the guaranteed order; occurrence and impact UNKNOWN / NOT ESTABLISHED).",
    'AS-08 severity')

# ---- AS 6.6 ----
rep("| KNOWN DEFECT given | 0 | considered and not given in nine records:",
    "| KNOWN DEFECT given | 1 (provisional): AS-08 part (i) (" + R2 + ", CD-7). Before it, 0 | considered and not given in eight records:",
    'AS 6.6 a')
rep("AS-08 part (i) ((a) holds; (b) fails (POINT FOR CLAUDE, resolved at Claude's independent check, section 15.2: AS-08 (i) condition (b), reopened by the check)); ",
    "", 'AS 6.6 b')
rep("No contested reading arises in the writer's records; the check opens one (AS-08 (i) condition (b)). |",
    "No contested reading arises in the writer's records; the check opened one (AS-08 (i) condition (b)), resolved as a KNOWN DEFECT (provisional) (CD-7). The writer's list was nine records, AS-08 part (i) among them. |",
    'AS 6.6 c')

# ---- coverage matrix and section 11 ----
rep("| A10-AP-19 | AS (6.2.1) | AS-08 (ISSUE, with MATCH and UNKNOWN parts) | ISSUE |",
    "| A10-AP-19 | AS (6.2.1) | AS-08 (ISSUE, with MATCH and UNKNOWN parts; part (i) KNOWN DEFECT (provisional), CD-7) | ISSUE |", 'cov AP-19')
rep("- **AS-08** — ISSUE, with MATCH and UNKNOWN parts. (POINT FOR CLAUDE",
    "- **AS-08** — ISSUE, with MATCH and UNKNOWN parts; part (i) KNOWN DEFECT (provisional) (CD-7). (POINT FOR CLAUDE", 'sec11 AS-08')

# ---- AL-08 second cause ----
rep("- **KNOWN DEFECT for the cause added at check (AL-M01; Claude's independent check, CD-17):** a NULL `entry_actual_price` left by a failed `record_entry_fill`, turned into 0.0 at OP:2706, reaches the same steps; (c) not established (it needs a failed record write, a runtime event); not given; no severity word for this cause (its occurrence is UNKNOWN / NOT ESTABLISHED).",
    "- **KNOWN DEFECT for the cause added at check (AL-M01; " + R2 + ", CD-17):** kept apart from the PARTIAL-poll cause. A NULL `entry_actual_price` left by a failed `record_entry_fill` (which the code logs and survives, AL-15) is turned into 0.0 at OP:2706 and passed on the target-retry route as the clamp's `entry_fill` reference (OP:2739); (a) holds (the `or 0.0` conversion and the pass-through); (b) not established on A10's side: with a non-positive entry price the code takes the stored `tgt_initial` as the target (OP:2714-2724), and what `clamp_exit_into_band` does with a 0.0 reference is A09's (D-44 P4; D-49 carve-out (ii)); (c): the route is one the code says it survives and is reachable under the documented set-up, on the same footing as AS-08 (i); the failed write's occurrence is UNKNOWN / NOT ESTABLISHED; (d) not tested; not given. No severity word for this cause. AL-08's result (ISSUE, latent for the PARTIAL-poll cause) is unchanged. First-version wording: «(c) not established (it needs a failed record write, a runtime event); not given».",
    'AL-08 cause 2')
rep("for the cause added at check, AL-M01, (c) not established: CD-17)",
    "for the cause added at check, AL-M01, (b) not established on A10's side: CD-17)", 'AL 7.6')

# ---- section 10 handoff line for AL-M02 ----
rep("AL-M02's records for A03 and A09 (P-07, P-17; RE-11, RE-28; Open Issues Register A09-07; section 7.5)",
    "AL-M02's records for A03 and A09 (P-07, P-17; RE-11, RE-28; Open Issues Register A09-07; section 7.5): unclassified and not counted on A10's side; to be surfaced at step 8 for Rama's awareness, not as a new history question and not re-asking A09-07; the owning topics examine the A10 evidence when opened under D-23, and any change to their records is theirs; their IDs, statuses, classifications and treatments are unchanged; carried into the A10 RECONCILED TOPIC RECORD (M-03; CD-13)",
    'sec10 AL-M02')

# ---- section 14 ----
rep("| AS (6) | 65 | 32 | 13 | 2 | 15 | 30 | 2: AS-21 (a pointer to AE-21, CD-1); AS-32 (records observation) | 0 | 9: AS-02, AS-05 (ii), AS-06 (ii), AS-07, AS-08 (i) (contested reading, CD-7), AS-09 (ii), AS-10, AS-12, AS-15 |",
    "| AS (6) | 65 | 32 | 13 | 2 | 15 | 30 | 2: AS-21 (a pointer to AE-21, CD-1); AS-32 (records observation) | 1: AS-08 (i) (provisional; CD-7) | 8: AS-02, AS-05 (ii), AS-06 (ii), AS-07, AS-09 (ii), AS-10, AS-12, AS-15 |",
    'sec14 AS')
rep("| **All** | **204** | **94** | **40** | **5** | **47** | **92** | **2** | **0** | **25, of which 2 contested (range of KNOWN DEFECT given: 0 to 2)** |",
    "| **All** | **204** | **94** | **40** | **5** | **47** | **92** | **2** | **1** | **24, of which 1 contested, AE-16 (range of KNOWN DEFECT given: 1 to 2)** |",
    'sec14 all')
rep("As assembled, before Claude's independent check: MATCH 48, counted 93, not counted 1, KNOWN DEFECT given 1 (AL-04 (i)), considered and not given 27.",
    "As assembled, before Claude's independent check: MATCH 48, counted 93, not counted 1, KNOWN DEFECT given 1 (AL-04 (i)), considered and not given 27. In the first version, after Claude's independent check: KNOWN DEFECT given 0, considered and not given 25, 2 contested (AE-16, AS-08 (i)); Revision 2 gives AS-08 (i) a KNOWN DEFECT (provisional) (M-01; CD-7).",
    'sec14 note')

# ---- section 15.2 rows CD-7, CD-13, CD-17 and the results line ----
def row(prefix, new, label):
    global t
    L = t.split('\n'); h = [i for i, s in enumerate(L) if s.startswith(prefix)]
    if len(h) != 1: sys.exit(f'FAIL {label}: {len(h)}')
    L[h[0]] = new; t = '\n'.join(L)
row("| CD-7 |", "| CD-7 | row 7 (AS-08 (i)); revised after ChatGPT's step-7 review, M-01 | KNOWN DEFECT (provisional) given for part (i); the four conditions are stated in the record: (a) the step order; (b) on every route carrying broker order IDs (OP L1517-1519, L1539-1541, L1727-1729; none passes `suppress_alert=True`) the synchronous send (M-A2; YAML L393-396, CL L989-992) precedes the cancel (OP L4425-4445), so cancellation is never first; the basis is the guaranteed order, not a harmful or 8-second wait; (c) the failure routes are documented as handled and arise under the documented set-up with the notifier `main.py` always wires; (d) the docstring \"Cancellation is first\" (OP L4406-4408) is the only admitted source on the order and none states alert-first. Occurrence, wait and impact UNKNOWN / NOT ESTABLISHED. Parts (ii) to (iv) unchanged. The first version carried this as a contested reading; the three AS-08 texts the check had not aligned are aligned (CD-18) | KNOWN DEFECT given 0 to 1; considered 25 to 24; contested 2 to 1 |", 'CD-7')
row("| CD-13 |", "| CD-13 | row 12 (AL-M02); confirmed by ChatGPT's step-7 review, M-03 | carried as the check corrected it: after `commit_to_used` pops the reservation (FM L2206), a 'PENDING' trade (OP L1061-1065) is counted by neither the state-store floors nor the reservation term; unclassified and not counted on A10's side; a handoff to A03 (P-07, P-17) and A09 (RE-11, RE-28, Open Issues Register A09-07, OPEN; the question put to Rama does not mention PENDING_FILL, that premise being A09 RE-28's); surfaced at step 8 for Rama's awareness, not as a new history question and not re-asking A09-07; the owners examine it when opened under D-23, and any change to their records is theirs; their IDs, statuses, classifications and treatments are unchanged; carried into the A10 RECONCILED TOPIC RECORD (section 10) | none |", 'CD-13')
row("| CD-17 |", "| CD-17 | row 16 (extensions); correction L-17; revised after ChatGPT's step-7 review | the three extensions leave no finding uncounted (the assembly check, K row 16); AL-08 states the KNOWN DEFECT test for the cause added at check (AL-M01), kept apart from the PARTIAL-poll cause: (a) holds (OP:2706, OP:2739); (b) not established on A10's side (the `tgt_initial` fallback, OP:2714-2724; the clamp's handling of a 0.0 reference is A09's, D-44 P4); (c) on the same footing as AS-08 (i), the route reachable and its occurrence UNKNOWN / NOT ESTABLISHED; (d) not tested; not given; no severity word for that cause; AL-08's result unchanged | none |", 'CD-17')
rep("Results after the check: 204 items, each disposed of once; 94 IDs; ISSUE 40, UNKNOWN / NOT ESTABLISHED 5, MATCH 47, not counted 2; \"minor\" 14, \"latent\" 21; KNOWN DEFECT given 0, considered and not given 25, of which 2 contested readings (AE-16, AS-08 (i)) (section 14).",
    "Results after the check, as revised after ChatGPT's step-7 review (Revision 2): 204 items, each disposed of once; 94 IDs; ISSUE 40, UNKNOWN / NOT ESTABLISHED 5, MATCH 47, not counted 2; \"minor\" 14, \"latent\" 21; KNOWN DEFECT given 1 (provisional: AS-08 (i)), considered and not given 24, of which 1 contested reading (AE-16) (section 14).",
    'results line')

# ---- section 15.3 ----
rep_slice("1. **The two contested KNOWN DEFECT readings**", "4. **Counting choices**", lambda old: (
    "1. **The contested KNOWN DEFECT reading** (none given; range 1 to 2): AE-16, the 15:15 cut-off tested once before rate-limited steps (CD-5); the record states both readings. AS-08 part (i), carried as contested in the first version, is a KNOWN DEFECT (provisional) since Revision 2 (ChatGPT's step-7 review, M-01; CD-7).\n"
    "2. **AL-04 part (i)**, the PARTIAL FILL alert that always raises `TypeError` and is never sent: its writer gave a KNOWN DEFECT; Claude's independent check, following the AL check, A04 MO-02 and the A09 reading of (c), gives none, (c) not established (CD-10); ChatGPT's step-7 review accepted this. The broker's API documentation would settle (c); it is A04's subject and A04's record is unchanged.\n"
    "3. **AL-M02** (CD-13): carried as a handoff to A03 and A09 for step 8 (Rama's awareness), as ChatGPT's step-7 review, M-03, set out; no earlier record changes.\n"), '15.3 1-3')
rep_slice("5. **A process point (D-48).**", "6. **The plan's allocation wording.**", lambda old: (
    "5. **A process point (D-48).** D-48 provides that a change to its method is brought to Rama and ChatGPT before it is applied. Rama decided on 09-Dec-2026 (18:24 IST, read-back confirmed) that Rounds 4 to 6 run on Opus 5.5 at max effort instead of high; the change was applied before ChatGPT had reviewed it. This is a deviation from D-48's sequence, not compliance with it. D-50 is a candidate that records the method and the deviation; on Rama's explicit approval after ChatGPT's review of the exact diff, it records his acceptance of the completed deviation, which does not satisfy D-48's \"before it is applied\" retroactively (ChatGPT's step-7 review, M-02).\n"), '15.3 5')
rep("4. **Counting choices** that change totals: AS-21 a pointer to AE-21 (CD-1; MATCH 47); A04 CL-17's A10 side not counted as an ISSUE (CD-8; it would make part AS 14); AE-36 counted as an ISSUE (CD-6; without it, 39); the \"considered\" convention (CD-20; 25).",
    "4. **Counting choices** that change totals: AS-21 a pointer to AE-21 (CD-1; MATCH 47); A04 CL-17's A10 side not counted as an ISSUE (CD-8; it would make part AS 14); AE-36 counted as an ISSUE (CD-6; without it, 39); the \"considered\" convention (CD-20; 24 since Revision 2). ChatGPT's step-7 review accepted these choices.",
    '15.3 4')
rep("Set out in section 15.3 (eight points), after Claude's independent check (section 15.2).",
    "Set out in section 15.3 (eight points), after Claude's independent check (section 15.2), as revised after ChatGPT's step-7 review (Revision 2).", '1.8')

open(A, 'w').write(t)
print('PASS rev2')
