#!/usr/bin/env python3
import sys
A = '/home/claude/a10_fieldwork/AUDIT_ASSEMBLY/A10_AUDIT_2026-12-09.md'
a = open(A).read()

def between(t, start, end, new, label):
    i = t.find(start); j = t.find(end, i + 1)
    if t.count(start) != 1 or i < 0 or j < 0:
        sys.exit(f'FAIL {label}')
    return t[:i] + new + t[j:]

S14 = """## 14. Totals

Re-counted by script at assembly from the record blocks of each part's section n.3 (their result fields) and the rows of each section n.4, compared with each part's section n.6 and the allocation (section 2.1), re-counted by the assembly check with its own scripts, and re-counted after Claude's independent check (section 15.2).

| Part (section) | Items | IDs | ISSUE | UNKNOWN / NOT ESTABLISHED | MATCH | Counted | Not counted | KNOWN DEFECT given | KNOWN DEFECT considered, not given |
|---|---:|---:|---:|---:|---:|---:|---|---|---|
| AE (5) | 52 | 32 | 16 | 1 | 15 | 32 | 0 | 0 | 9: AE-02, AE-03, AE-04, AE-06, AE-07, AE-08, AE-11, AE-16 (contested reading, CD-5), AE-36 (CD-6) |
| AS (6) | 65 | 32 | 13 | 2 | 15 | 30 | 2: AS-21 (a pointer to AE-21, CD-1); AS-32 (records observation) | 0 | 9: AS-02, AS-05 (ii), AS-06 (ii), AS-07, AS-08 (i) (contested reading, CD-7), AS-09 (ii), AS-10, AS-12, AS-15 |
| AL (7) | 55 | 20 | 9 | 1 | 10 | 20 | 0 | 0 | 5: AL-01, AL-02, AL-04 (i) (CD-10), AL-06 (i), AL-08 |
| AX (8) | 32 | 10 | 2 | 1 | 7 | 10 | 0 | 0 | 2: AX-01 (CD-14), AX-02 |
| **All** | **204** | **94** | **40** | **5** | **47** | **92** | **2** | **0** | **25, of which 2 contested (range of KNOWN DEFECT given: 0 to 2)** |

- 94 IDs: 92 counted (47 MATCH, 40 ISSUE, 5 UNKNOWN / NOT ESTABLISHED) and 2 not counted (AS-21, a pointer to AE-21 since Claude's independent check, CD-1; the records observation AS-32); none withdrawn; AE-17 to AE-20 unused. AE-36 (added at check: AE-M01) is counted as ISSUE (CD-6). A04 CL-17's A10 side is inline and not counted (CD-8). As assembled, before Claude's independent check: MATCH 48, counted 93, not counted 1, KNOWN DEFECT given 1 (AL-04 (i)), considered and not given 27.
- Not counted: the pointers and inline dispositions (section 2.5) and the pointer AS-21; the records observations (section 9); the inherited items and register entries, each counted in its own topic (section 4); the questions (section 11).
- "KNOWN DEFECT considered" counts each record that tests the conditions for a mechanism; a record whose case has no mechanism says "not considered: (a) fails (no mechanism)" (section 1.6; CD-20).

**Severity words of the ISSUE records** (by script: a record carries a word where any of its fields uses it, for the whole record or for a part, its cross-references and draft wordings aside):

| Part | "minor" (whole record or a part) | "latent" (whole record or a part) | ISSUE records |
|---|---|---|---:|
| AE | 6: AE-01, AE-02, AE-09, AE-10, AE-13, AE-14 | 8: AE-04, AE-05, AE-06, AE-08, AE-11, AE-12, AE-13, AE-14 (AE-16 and AE-36 carry no severity word since Claude's independent check, CD-11) | 16 |
| AS | 6: AS-03, AS-04, AS-05, AS-08, AS-09, AS-11 | 8: AS-02, AS-05, AS-06, AS-09, AS-10, AS-11, AS-12, AS-15 | 13 |
| AL | 2: AL-04, AL-09 | 3: AL-05, AL-06, AL-08 (AL-08 for its PARTIAL-poll cause; CD-17) | 9 |
| AX | 0 | 2: AX-01, AX-02 | 2 |
| All | 14 | 21 | 40 |

"""

S152 = """### 15.2 The independent check

Claude's independent check, 09-Dec-2026, 21:00 to 21:40 IST, after the assembly check (Round 6). Method: every row of section 15.4 and every correction of the assembly check (its L-01 to L-17) decided by reference to the evidence the parts, their checks and the assembly check cite and to the baseline code, read at `970aabf` where a decision turned on it (OP L4402-L4445; OP L1898-L1912 against `alerts/telegram_notifier.py` L348-L355); the A01 AUDIT section 1.6 rule and the approved A09 AUDIT section 1.6 readings applied unchanged. Each decision is applied in place, marked "(Claude's independent check, CD-n)", with the earlier wording kept where text was replaced; the markers the assembler left read "resolved at Claude's independent check, section 15.2". Every count was re-computed by script after the edits (section 14), the identifier scan was run and no working path remains.

| Decision | Section 15.4 row or correction | Decision and evidence | Count effect |
|---|---|---|---|
| CD-1 | row 1 (AE-21, AS-21) | AS-21 lies wholly inside AE-21 (the assembly check, K row 1); a finding recorded by two items is counted once, the second being a pointer (A01 AUDIT section 1.6); AS-21 is kept, marked a pointer to AE-21, not counted; neither record disposes of an allocated item | MATCH 48 to 47; not counted 1 to 2 |
| CD-2 | row 2 (AE-32, AS-26) | the rounding clause is one clause of AE-32 and the whole of AS-26, which carries A04 OA-37 and A09 PD-13; it is counted in AS-26, and AE-32 cites AS-26 for it | none |
| CD-3 | row 3 (AL-11, AX-09) | the overlap is partial; AL-11 carries A01 M-07; AX-09 is a coverage row and cites AL-11 for the shared lock and subscription facts (P3-S007, P5-S028) | none |
| CD-4 | row 4 (AE-02 (iv), AX-01 (ii)) | OP-LM2 against the timeout route is held in AX-01 part (ii), following AS-03's routing and P2-M02 (c) to A10-AP-24; AE-02 part (iv) cites AX-01 (ii) | none |
| CD-5 | row 5 (AE-16) | a contested reading, stated both ways, none given (the A09 AUDIT's practice, its L76): (a) holds; (b) holds for the residual case only (after the 15:15 force-close soft kill, `main.py` L3009-3010 and L688-701, the A-3 re-check refuses later passes, leaving the order-token wait inside `engine.execute` after the last A-3 check); (c) holds on the reading that the "rate limiter" of FIX-073's comment and of YAML L48 ("prevents rate-limiter delays from opening positions after EOD") includes the adapter's order limiter, and is not established on the reading that it means delays before `place()` (the AE check); (d) holds on the first reading. For ChatGPT's review (section 15.3, point 1) | none (KNOWN DEFECT range) |
| CD-6 | row 6 (AE-36) | carried as a record, as the method requires for a missed issue (the assembler's brief); ISSUE: the cut-off's stated premise ("2 minutes before EOD squareoff at 15:17", `core/market_windows.py` L185) against the configured primary MIS square-off at 15:09 (YAML L49-74); KNOWN DEFECT considered: (a), (b) hold, (d) fails (YAML L46 keeps 15:15 as a separate mechanism); not given; its question Q6 is put with, and apart from, AE-16's Q5 (section 11) | ISSUE stays 40 |
| CD-7 | row 7 (AS-08 (i)) | a contested reading, stated both ways, none given: (a) holds (the step order); (b) holds on the single reading: the alert (OP L4425-4437) precedes the cancel (L4439-4445) for certain whenever the alert is sent, and the send is synchronous with a committed 8 s deadline (YAML L393-396, CL L989-992); (c) holds (a placement failure with live broker orders is a case the method's docstring says it handles, OP L4402-4408); (d) holds on the reading that the docstring's order ("Cancellation is first", OP L4406-4408) is the intended outcome, no source stating alert-first, and fails on the reading that the stated purpose ("leaving live orders at the broker is the worst outcome") is the outcome, the cancel still running on every route and the bounded wait being a runtime risk (A01 AUDIT section 1.6, last paragraph). The three AS-08 texts the check had not aligned are aligned (CD-18). For ChatGPT's review (section 15.3, point 1) | none (KNOWN DEFECT range) |
| CD-8 | row 8 (A04 CL-17) | A10's side stays an inline disposition, not counted as an A10 ISSUE: A10's annotations follow the only adapter that exists and no A10 mechanism fails; the finding (no adapter interface) is A04's CL-17, counted there; unlike AE-12, AE-13 and AE-14, which each concern an A10 mechanism | part AS ISSUE stays 13 |
| CD-9 | row 9 (A04 RD-01) | the pointer to A04 stands (A04 AUDIT L2624; map row 36); the P1 side's A10 facts (P1-S070, P1-S100) are recorded in AE-06, AE-13 and AE-16, now cross-referenced in the row; nothing is lost | none |
| CD-10 | row 10 (AL-04 (i)) | KNOWN DEFECT considered and not given: (a), (b) and (d) hold (Claude re-read OP L1898-L1912 against `alerts/telegram_notifier.py` L348-L355: `severity` is required and omitted, the `TypeError` caught at OP L1911); (c) not established: the step is reached only after a broker status "PARTIAL" (MON L86, L773-774, L896, L1033), whose return under the documented set-up A04 records as not established (A04 AUDIT L4239, P06-S276); A04 MO-02's precedent; the A09 reading of (c). The ISSUE stands. The broker's API documentation would settle (c); the status vocabulary is A04's and its record is unchanged. The writer's reading is a point for ChatGPT's review (section 15.3, point 2) | KNOWN DEFECT given 1 to 0; considered 27 to 28, before CD-20 |
| CD-11 | correction L-11 (AE-16, AE-36) | a delay is not a kind that the definition of "latent" lists (section 1.6); both records carry no severity word, their occurrence UNKNOWN / NOT ESTABLISHED | "latent" 23 to 21 |
| CD-12 | row 11 (AL-07) | the check's wording governs: A03 R-04's KNOWN DEFECT (provisional) is carried on A10's side (the writer), not as a new A10 KNOWN DEFECT (A03 AUDIT L2456, L2458; A04 MO-04's precedent, A04 AUDIT L381, L4226); part AL's "not considered" count is 4 | none |
| CD-13 | row 12 (AL-M02) | carried as the check corrected it: after `commit_to_used` pops the reservation (FM L2206), a 'PENDING' trade (OP L1061-1065) is counted by neither the state-store floors nor the reservation term; a handoff to A03 (P-07, P-17) and A09 (RE-11, RE-28), unclassified on A10's side; it bears on Open Issues Register A09-07 (OPEN), whose question put to Rama does not mention PENDING_FILL (that premise is A09 RE-28's). Whether it is raised with Rama is a point for ChatGPT's review (section 15.3, point 3) | none |
| CD-14 | row 13 (AX-01) | the check's basis governs, on the single reading of (b): (a) holds; (b) fails (A10's route works as its sources state; the reader is unwired: `main.py` L3124-3139, OR L844-845); (c) holds ((c) fails for the restart part (v)); (d) holds for the queue's stated purpose; not given; the A01 row of section 8.5 corrected; A04 CS-08's own reading unchanged | none |
| CD-15 | row 14 (A05 DC-08) | kept as a noted row in section 9, not counted; it changes no record and no A10 result (A05 AUDIT L2636, L2641; the index L102 places `signals/webhook_receiver.py` under A06; no A10 file reads or writes `triggered_at`) | none |
| CD-16 | row 15 (an instruction attributed to Rama) | no project record at `2a43913` holds it; the attribution is removed from sections 7.1, 7.3 (AL-07) and 8.1, which now state the method as the parts applied it (a difference of wording that changes no meaning and bears on no behaviour is noted inside the covering record, with its reason); each place already gave its substantive reason; no result changes | none |
| CD-17 | row 16 (extensions); correction L-17 | the three extensions leave no finding uncounted (the assembly check, K row 16); AL-08 now states the KNOWN DEFECT test for the cause added at check (AL-M01): (c) not established (a failed record write is a runtime event); not given; no severity word for that cause | none |
| CD-18 | row 17; correction L-02 | the three AS-08 texts aligned with the corrected reading (the cancel waits for the synchronous send; only the wait's length is runtime) | none |
| CD-19 | row 19; correction L-03 | AE-05 now says that AS-02 holds the class of non-`BrokerError` exits and that the ZA13 input refusal is the case recorded in AE-05 | none |
| CD-20 | row 20; correction L-10 | the AUDIT's own convention (section 1.6; the A09 AUDIT L73): a record whose case has no mechanism says "not considered: (a) fails (no mechanism)"; AE-10 (i), AE-12 and AS-01 so worded (A04 AUDIT L740 treats CL-17 the same way) | considered and not given 28 to 25 |
| CD-21 | corrections L-01, L-04 to L-09, L-12 to L-15 | applied as the assembly check gives them: the environment-variable statement of section 6.1 (L-01); the treatment words of the eight A09 rows (L-04); the AX quotation note and the AS column order (L-05, L-06); IS-212 to IS-214 added, IS-193 re-labelled, IS-208's citing parts completed in the evidence file (L-07 to L-09); the manifest wording in section 8.1 (L-12); the section reference in section 1.3 (L-13); the legacy attribution in AL-09 (L-14); "to be recorded as D-50" in sections 1.5 and 5.1, and D-48's clause on method changes recorded (L-15) | none |
| CD-22 | row 18 (note) | no action: the corrected texts came from the checks and the draft wordings are kept | none |

Results after the check: 204 items, each disposed of once; 94 IDs; ISSUE 40, UNKNOWN / NOT ESTABLISHED 5, MATCH 47, not counted 2; "minor" 14, "latent" 21; KNOWN DEFECT given 0, considered and not given 25, of which 2 contested readings (AE-16, AS-08 (i)) (section 14).

"""

S153 = """### 15.3 Points for ChatGPT's review

1. **The two contested KNOWN DEFECT readings** (none given; range 0 to 2): AE-16, the 15:15 cut-off tested once before rate-limited steps (CD-5), and AS-08 part (i), the rejection alert sent before the cancel (CD-7). Each record states both readings and the condition on which they turn.
2. **AL-04 part (i)**, the PARTIAL FILL alert that always raises `TypeError` and is never sent: its writer gave a KNOWN DEFECT; Claude's independent check, following the AL check, A04 MO-02 and the A09 reading of (c), gives none, (c) not established (CD-10). The broker's API documentation would settle (c); it is A04's subject and A04's record is unchanged.
3. **AL-M02** (CD-13): a 'PENDING' trade between the commit and the OPEN write is counted by neither the state-store floors nor the reservation term. It bears on A03 P-07 and P-17, A09 RE-11 and RE-28 and Open Issues Register A09-07 (OPEN). Should it go to Rama at step 8 with the A10 issues, as a handoff note to A03 and A09?
4. **Counting choices** that change totals: AS-21 a pointer to AE-21 (CD-1; MATCH 47); A04 CL-17's A10 side not counted as an ISSUE (CD-8; it would make part AS 14); AE-36 counted as an ISSUE (CD-6; without it, 39); the "considered" convention (CD-20; 25).
5. **A process point (D-48).** D-48 provides that a change to its method is brought to Rama and ChatGPT before it is applied. Rama decided on 09-Dec-2026 (18:24 IST, read-back confirmed) that Rounds 4 to 6 run on Opus 5.5 at max effort instead of high; the change was applied before ChatGPT had reviewed it. D-50 is to record it.
6. **The plan's allocation wording.** The approved plan said part AX holds the eleven D-49 items; the manifest gave A04 CG-02 to part AL. Claude found the discrepancy during Round 3, told Rama, and corrected the AL writer; the counts (AX 22, AL 38) were never affected (sections 1.3, 2.5, 8.1.1).
7. **STUDY corrections** for a later STUDY revision (section 13), among them P5-S088's reading of "(lock; ordered)" (AX-06) and P2-S066's unstudied ORDER PLACED body (AS-11).
8. **Questions for Rama** (section 11) are drafts, not asked; they go to Rama at step 8 after this review.

"""

a = between(a, '## 14. Totals', '## 15. Coverage gaps', S14, 'sec14')
a = between(a, '### 15.2 The independent check', '### 15.3 Points', S152, 'sec15.2')
a = between(a, "### 15.3 Points for ChatGPT's review", '### 15.4 ', S153, 'sec15.3')
o = "### 15.4 The assembler's list of conflicts and open points for Claude"
assert a.count(o) == 1
a = a.replace(o, "### 15.4 The assembler's list of conflicts and open points (each resolved in section 15.2)")
open(A, 'w').write(a)
print('PASS sections 14-15')
