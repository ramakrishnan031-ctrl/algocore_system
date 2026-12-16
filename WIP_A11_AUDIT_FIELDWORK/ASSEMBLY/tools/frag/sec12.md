## 12. The three items OPEN FOR RAMA and the audit work that depends on them

Made by script (ASSEMBLY/tools/sec12.py) from STUDY section 19 and two evidence files (quoted unchanged) and from the "Depends on" field of every assembled record (blocks) or the "Depends on" words of its row (MATCH table rows). P7-S129, P7-S130 and P7-S132 stay OPEN FOR RAMA: nothing here answers, relabels, narrows or closes them, names an owner topic for them or turns them into allocation notes. RESOLUTION rule 8.1: every mark is kept, and each field names what depends, either "P7-S1xx (OPEN FOR RAMA): the <clause> part" where a result turns on the open question, or "P7-S1xx (OPEN FOR RAMA): audit of facts the item names; the result does not turn on it". The script sorts each field by those words only; a field in other words is carried as written and listed apart (12.2 (b)), not sorted by the assembler.

### 12.1 P7-S129, P7-S130 and P7-S132 as STUDY section 19.1 states them

Quoted unchanged from the STUDY, section 19.1:

>
> Exactly three statements, quoted from their final text (nothing else in this STUDY is OPEN FOR RAMA):
>
> - P7-S129 OPEN QUESTION (P5 SQ-2). Facts: OP tests `is_gtt` on the first placement and the exit retry (OP L2951, L3652) but not in `_place_co_tgt_exit` (OP L3128 onward), which a new trade never reaches (P7-S004); KNOWN DEFECT conditions (a) and (c) fail (map: P5-S122 as confirmed, P5-S038). OPEN FOR RAMA: whether the plan places a check of whether any documented option can set CO_PLUS_TGT for a DELIVERY strategy.
>
> - P7-S130 OPEN QUESTION (P5 SQ-3, as corrected by the P5 check). Facts: the exit-retry queue is memory only (OP L650), so a DELIVERY trade queued at a stop is found by no A11 code (P7-S087 row 4); a GTT placed without its gtt_state row is met by CGM's adoption prepass (CGM L159-253) and logged by the orphan sweep (CGM L339-346); A12's `_check_cnc_overnight_positions` reads broker positions only (ORC L755-756). OPEN FOR RAMA: whether A12 examines the first case at the handoff or P7's record is enough.
>
> - P7-S132 OPEN QUESTION (new; facts only). - P7-SQ1: exits that A12 places (EOD square-off, MIS auto-square-off, G5b-adjacent closes) close an A11 trade only through CHECK1 as CLOSED_MANUAL (P7-S046; OP L1775-1780). OPEN FOR RAMA: whether the closure classification, costs and capital release of such trades are followed in A11 or in A12. - P7-SQ2: between `_shutdown_event.set()` (main.py L1629) and the monitor's stop (main.py L1773-1776) a first placement can be routed to the emergency exit and the hard kill by a rate-limit abort (P7-S092); the path crosses A01, A04, A10, A11 and A13. OPEN FOR RAMA: which topic examines it. - P7-SQ3: an exception escaping the exit-fill handler ends in A04's monitor loop, which does not deliver the fill again (P7-S091 row 1; MON L992-994, L1020). OPEN FOR RAMA: whether the loss of redelivery is examined at A04, A10 or A11.
>   (SQ2's facts as corrected by P7-S092 and P7-M01: on the TGT leg the abort also leaves a live SL with no row; Round 8 record, section 6; Round 8 E4 addendum Rev 1, "What stays open for Rama".)

### 12.2 Records whose result turns on one of them, by clause

(a) Fields in rule 8.1's clause form ("the <clause> part"):

| Record | Part and place | Item | "Depends on", as the record states it |
|---|---|---|---|
| GT-02 | AU5, 9.3 (block) | P7-S130 | P7-S130 (OPEN FOR RAMA): the exit-retry half part (the memory-only exit-retry queue as it affects a DELIVERY trade); the fill-path half (OP L2909-2945) stands without it. |
| GT-08 | AU5, 9.3 (block) | P7-S130 | P7-S130 (OPEN FOR RAMA): the exit-retry reach part (the reach that goes through the memory-only exit-retry queue for a DELIVERY trade); the finding (no DELIVERY test on the TGT-only route; FEE L146-150 wider than the code) and the A12 recovery reach stand without it. |
| GT-32 | AU5, 9.3 (block) | P7-S130 | P7-S130 (OPEN FOR RAMA): the exit-retry part (the memory-only exit-retry queue as it affects a DELIVERY trade); the hydration half (CG L166-187) stands without it. |

(b) Fields that name an item in other words (carried as written; the kind under rule 8.1 is not stated in its words, and RESOLUTION 9.1 lists these records without stating it for them; POINT FOR CLAUDE, section 15.4):

| Record | Part and place | Item | "Depends on", as the record states it |
|---|---|---|---|
| FP-02 | AU1, 5.3 (block) | P7-S132 | P7-S132 (OPEN FOR RAMA). |
| RQ-27 | AU2, 6.3 (block) | P7-S130 | P7-S130 (OPEN FOR RAMA), for which topic examines the DELIVERY trade queued at a stop. |
| RQ-29 | AU2, 6.3 (block) | P7-S132 | P7-S132 (OPEN FOR RAMA), for the shutdown-abort part only (SQ2: which topic examines the route). |
| XF-18 | AU4, 8.3 (block) | P7-S132 | P7-S132 (OPEN FOR RAMA): SQ3 names this route (an exception escaping the exit-fill handler ends in A04's monitor loop with no redelivery); whether the loss of redelivery is examined at A04, A10 or A11 is not decided here. |
| XF-32 | AU4, 8.3 (block) | P7-S132 | P7-S132 (OPEN FOR RAMA), for the get_trade-exception route only (SQ3, as XF-18); the other routes do not depend on it. |
| XF-48 | AU4, 8.4 (row) | P7-S132 | P7-S132 (OPEN FOR RAMA), SQ1, for the A12-placed exits only; listed in section 10 |
| GT-03 | AU5, 9.3 (block) | P7-S129 | P7-S129 (OPEN FOR RAMA). (POINT FOR CLAUDE, to be resolved at Claude's independent check, section 15.2: rule 8.1 asks the field to name whether the result turns on the open question or the record audits facts the item names; RESOLUTION 9.1 lists GT-03 under P7-S129 without saying which, and the AU5 check, section G point 2 and F.6, reads the whole record as auditing P7-S129's facts (OP L2951, L3652; no test in OP L3128-3326); the field is carried as the writer wrote it) |
| LC-03 | AU7, 11.3 (block) | P7-S130 | P7-S130 (OPEN FOR RAMA), for the GTT-route MATCH part only (the adoption prepass, CGM L159-253, is a mechanism that P7-S130's facts name); the OP-route ISSUE depends on none. |
| LC-07 | AU7, 11.3 (block) | P7-S132 | P7-S132 (OPEN FOR RAMA), SQ2: the A11-side facts stand; which topic examines the route is open. |
| LC-11 | AU7, 11.3 (block) | P7-S132 | P7-S132 (OPEN FOR RAMA), SQ1, for the A12-placed-exit part only (which topic follows the classification, costs and capital release is open); the CHECK4 part depends on none. |

### 12.3 Records that audit facts the item names, the result not turning on it

| Record | Part and place | Item | "Depends on", as the record states it |
|---|---|---|---|
| GT-04 | AU5, 9.3 (block) | P7-S130 | P7-S130 (OPEN FOR RAMA): audit of facts the item names (a GTT placed without its gtt_state row, met by CGM's adoption prepass: the insert-failure route only; the leg-update route and the `exits_verified` write stand without it); the result does not turn on it. |
| GT-06 | AU5, 9.3 (block) | P7-S130 | P7-S130 (OPEN FOR RAMA): audit of facts the item names (the adoption prepass, part (4) only; parts (1) to (3) stand without it); the result does not turn on it. |
| GT-23 | AU5, 9.3 (block) | P7-S130 | P7-S130 (OPEN FOR RAMA): audit of facts the item names (CGM's adoption prepass, part of AU5's share of P7-S130); the result does not turn on it. |
| GT-51 | AU5, 9.3 (block) | P7-S130 | P7-S130 (OPEN FOR RAMA): audit of facts the item names (a mark in the same sense as GT-23 and GT-47: the adoption prepass is AU5's share of P7-S130 under the writer's brief section 4); the result does not turn on it |
| GT-43 | AU5, 9.4 (row) | P7-S130 | P7-S130 (OPEN FOR RAMA): audit of facts the item names (the sweep's unknown-GTT branch, CGM L339-346, is one of the facts P7-S130 names: a GTT placed without its gtt_state row is logged by the orphan sweep); the result does not turn on it. |
| GT-47 | AU5, 9.4 (row) | P7-S130 | P7-S130 (OPEN FOR RAMA): audit of facts the item names (the adoption prepass, CGM L159-253, is the mechanism P7-S130's facts name for a GTT placed without its gtt_state row); the result does not turn on it. |
| LC-06 | AU7, 11.3 (block) | P7-S130 | P7-S130 (OPEN FOR RAMA), for the queued-exit-retry clause as it affects a DELIVERY trade only (the record's INTERPRETATION that an exit retry queued in the window is left to the next process, where the exit-retry queue is lost, RQ-27, is for a DELIVERY trade the first case of P7-S130, STUDY L973); the ordering ISSUE and the MATCH part depend on none; the result does not turn on the open question; nothing is answered (the rate-limit route of the same window is LC-07, which depends on P7-S132). |

Records whose field names one of the items but depends on none (the field says why; RESOLUTION 9.1: RQ-06 and XF-09 removed by the checks and upheld):

| Record | Part and place | "Depends on", as the record states it |
|---|---|---|
| FP-40 | AU1, 5.3 | none (not a shutdown route; P7-S132 does not apply). |
| RQ-06 | AU2, 6.3 | none (the shutdown-abort part is a TGT-only placement, by TRM or the exit retry's SL-exists branch, and reaches neither the emergency exit nor the hard kill, TRM L314-320, which P7-S132 SQ2 names; P7-S132 SQ2 is kept as a cross-reference to a related route, RQ-29). |
| XF-09 | AU4, 8.3 | none (the end of a structure exit is the allocation note P7-S126 / P4-S191, carried unchanged; P7-S132 SQ1 shares the receiving-side mechanism OP L1775-1780, see XF-48). |
| XF-61 | AU4, 8.3 | none (the exception does not escape the handler, so P7-S132 SQ3 does not apply). |
| LC-16 | AU7, 11.3 | none (P7-S130's facts are the memory-only exit-retry queue, the adoption prepass and A12's overnight check, STUDY 19.1; this record rests on neither; AU5's listing of GT-02 and GT-08 under P7-S130 stays AU5's). |
| LC-25 | AU7, 11.3 | none (P7-S130's facts are the memory-only queue, the adoption prepass and A12's overnight check; P7-S132 SQ1 concerns exits that A12 places). |

Comparison with RESOLUTION 9.1 (by script; AU3 and AU6: none):

| Item | RESOLUTION 9.1 | Assembled records naming it (not "none") | Difference |
|---|---|---|---|
| P7-S129 | GT-03 | GT-03 | none |
| P7-S130 | RQ-27, GT-02, GT-04, GT-06, GT-08, GT-23, GT-32, GT-43, GT-47, GT-51, LC-03, LC-06 | RQ-27, GT-02, GT-04, GT-06, GT-08, GT-23, GT-32, GT-51, GT-43, GT-47, LC-03, LC-06 | none |
| P7-S132 | XF-48, LC-11, FP-02, RQ-29, LC-07, XF-18, XF-32 | FP-02, RQ-29, XF-18, XF-32, XF-48, LC-07, LC-11 | none |

The drafts' section 10 lists (not carried as text; their content is the table above, with the checks' corrections as upheld): record IDs each draft's section 10 names:

| Part | Record IDs named in the draft's section 10 | Assembled records of the part naming an item | Not in both |
|---|---|---|---|
| AU1 | FP-02 | FP-02 | none |
| AU2 | RQ-27, RQ-29, RQ-06, RQ-25, RQ-10, RQ-40 | RQ-27, RQ-29 | RQ-06, RQ-25, RQ-10, RQ-40 |
| AU3 | SB-34, SB-43 | none | SB-34, SB-43 |
| AU4 | XF-09, XF-18, XF-32, XF-48, XF-21, XF-22 | XF-18, XF-32, XF-48 | XF-09, XF-21, XF-22 |
| AU5 | GT-03, GT-02, GT-04, GT-06, GT-08, GT-23, GT-32, GT-43, GT-47 | GT-02, GT-03, GT-04, GT-06, GT-08, GT-23, GT-32, GT-51, GT-43, GT-47 | GT-51 |
| AU6 | none | none | none |
| AU7 | LC-03, LC-07, LC-11, LC-01, LC-02, LC-04, LC-06, LC-08, LC-10, LC-12, LC-24, LC-16, GT-03, RQ-27, GT-02, GT-04, GT-06, GT-08, GT-23, GT-32, GT-43, GT-47, GT-51, XF-48, XF-09, XF-18, XF-32, FP-02, RQ-29, RQ-06 | LC-03, LC-06, LC-07, LC-11 | LC-01, LC-02, LC-04, LC-08, LC-10, LC-12, LC-24, LC-16, GT-03, RQ-27, GT-02, GT-04, GT-06, GT-08, GT-23, GT-32, GT-43, GT-47, GT-51, XF-48, XF-09, XF-18, XF-32, FP-02, RQ-29, RQ-06 |

The differences are listed, not resolved by the assembler. A draft's section 10 also names records as cross-references or as related records (for example AU7's list of other parts' records, AU3's SB-34 and SB-43); the records the checks took out of the list (RQ-06, XF-09: RESOLUTION 6 and 9.1) and the adopted GT-51 (RESOLUTION 4, 5.2) follow the RESOLUTION; the assembled "Depends on" fields above govern.

### 12.4 P7-S131 answered and the allocation notes, carried unchanged

Quoted unchanged from the STUDY, section 19.2:

>
> - P7-S131 FACT (P6 SQ-1). Facts from the index (rule 11): reports/ is A15's (index L183) and scripts/backup_restore_drill.py is A03's (Appendix A, index L290). The readers named are reports/daily_report.py and reports/daily_trade_review.py (map: P6-S142 as confirmed; P7-S106 row 14) and the drill's table list (P7-S106 row 3). None feeds a trading decision (map: P6-S088, P6-S133). Answered by the approved index (Round 6 E4 record, H5-1): the readers are A15's and the drill is A03's; no question for Rama. (label FACT and last sentence per P-6, Round 8 E4 addendum Rev 1.)

Quoted unchanged from the STUDY, section 19.3 (P7-S119 to P7-S128):

>
> - P7-S119 (P2 SQ-1, with P2-M02 and P5 SQ-1 as corrected by the P5 check; one route; label FACT; per P-7, Round 8 E4 addendum Rev 1): Allocation note (ChatGPT's Round 1 review; Round 8 E4 addendum Rev 1, P-7): the retry-side facts stay in P2, the CO and CNC protective paths in P3 and P5, and A12's recovery adoption is a pointer. The P7 check found no omitted A11-owned path (its open point 4), so the note stands; no question for Rama.
>
> - P7-S120 (P2 SQ-2; label FACT; per P-7, Round 8 E4 addendum Rev 1): Allocation note (ChatGPT's Round 1 review; Round 8 E4 addendum Rev 1, P-7): the interplay of A12's recovery SL with a queued retry is a cross-path race, consolidated in P7 (P7-S024 row 5, P7-S034); A12's recovery code stays a pointer. The P7 check found no omitted A11-owned path (its open point 4), so the note stands; no question for Rama.
>
> - P7-S121 (P3-SQ1; label FACT; per P-8, Round 8 E4 addendum Rev 1): Allocation note (Claude's Round 3 report, section 4, found consistent with D-52 in ChatGPT's Round 3 review, section 6; Round 8 E4 addendum Rev 1, P-8): the reachability is recorded first (neither BEM nor SBM is constructed); their internals stay latent observations, with no KNOWN DEFECT (condition (c) fails). The P7 check confirmed the facts and found no omitted A11-owned path; no question for Rama.
>
> - P7-S122 (P3-SQ2; label FACT; per P-8, Round 8 E4 addendum Rev 1): Allocation note (Claude's Round 3 report, section 4, found consistent with D-52 in ChatGPT's Round 3 review, section 6; Round 8 E4 addendum Rev 1, P-8): SBM is never built, so its row and A12's CHECK9 guard cannot meet on the committed wiring; an A12 pointer is enough. The P7 check confirmed the facts and found no omitted A11-owned path; no question for Rama.
>
> - P7-S123 (P3-SQ3; label FACT; per P-8, Round 8 E4 addendum Rev 1): Allocation note (Claude's Round 3 report, section 4, found consistent with D-52 in ChatGPT's Round 3 review, section 6; Round 8 E4 addendum Rev 1, P-8): A11 records the request side; the broker's treatment is A04's and H34's, and broker answers without evidence stay UNKNOWN / NOT ESTABLISHED (Document 06, section 4.2). The P7 check confirmed the facts and found no omitted A11-owned path; no question for Rama.
>
> - P7-S124 (P3-SQ4; label FACT; per P-8, Round 8 E4 addendum Rev 1): Allocation note (Claude's Round 3 report, section 4, found consistent with D-52 in ChatGPT's Round 3 review, section 6; Round 8 E4 addendum Rev 1, P-8): for L1-009, A11 records the docstring's intended route and the missing feed and designs nothing (Phase 1 is study and audit only). The P7 check confirmed the facts and found no omitted A11-owned path; no question for Rama.
>
> - P7-S125 (P3-SQ5, with P3-S113 as corrected; label FACT; per P-8, Round 8 E4 addendum Rev 1): Allocation note (Claude's Round 3 report, section 4, found consistent with D-52 in ChatGPT's Round 3 review, section 6; Round 8 E4 addendum Rev 1, P-8): the unused new_trade_id import is recorded at A11's side, as L1-009 asks. The P7 check confirmed the facts and found no omitted A11-owned path; no question for Rama.
>
> - P7-S126 (P4 SQ-1; label FACT; per P-8, Round 8 E4 addendum Rev 1): Allocation note (Claude's Round 3 report, section 4, found consistent with D-52 in ChatGPT's Round 3 review, section 6; Round 8 E4 addendum Rev 1, P-8): the end of a structure exit is left to A12 at the handoff (P4-S142; the stuck-EXITING check is A12's); P7 consolidates A11's side only. The P7 check confirmed the facts and found no omitted A11-owned path; no question for Rama.
>
> - P7-S127 (P4 SQ-2; label FACT; per P-8, Round 8 E4 addendum Rev 1): Allocation note (Claude's Round 3 report, section 4, found consistent with D-52 in ChatGPT's Round 3 review, section 6; Round 8 E4 addendum Rev 1, P-8): split by code: the exit-leg row write (FH-04's exit-leg branch) is A11's under D-52 D1 and is studied (P4-S085 to P4-S087); how the monitor fills the event's figures is A04's, cited. The P7 check confirmed the facts and found no omitted A11-owned path; no question for Rama.
>
> - P7-S128 (P4 SQ-3; label FACT; per P-8, Round 8 E4 addendum Rev 1): Allocation note (Claude's Round 3 report, section 4, found consistent with D-52 in ChatGPT's Round 3 review, section 6; Round 8 E4 addendum Rev 1, P-8): A11 stops at the recorded consequence (P4-S127 to P4-S134); the monitor's handling is A04's (L1-049, A04 MO-16, cited) and the reconciler's is A12's: pointers. The P7 check confirmed the facts and found no omitted A11-owned path; no question for Rama.

The F-17 allocation notes (accepted at the STUDY review), quoted unchanged from the evidence files:

P4-S191 (evidence/A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md, line 1967):

> - P4-S191 [FACT] SQ-1 (the end of a structure exit). The flatten order is not in the placer's fill map (SEM
>   L412-510; P4-S050), so in-process its fill reaches no close in A11's code; the trade is finished by A12's stuck-EXITING
>   check after the timeout (ORC L1500-1551, L1540-1545; P4-S139, P4-S140) or, after a restart, by the rehydrated EOD row
>   closing as EOD_SQUAREOFF (OP L773-839; P4-S175), and a resumed OPEN trade may be flattened again while the earlier
>   flatten rests (P4-S140). Allocation note (P7-S126; Round 8 E4 addendum Rev 1, P-8): the end of a structure exit (its
>   closure classification, costs and capital release) is left to A12 at the handoff recorded in P4-S142 (the
>   stuck-EXITING check is A12's); P7 consolidates A11's side only. Not a question for Rama (STUDY section 19.3).

P4-S193 (evidence/A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md, line 2008):

> - P4-S193 [FACT] SQ-3 (exit legs that nothing ends). An exit leg the broker reports EXPIRED stays watched with
>   an "unknown_status" log on every poll (MON L785-790), and one that stays PARTIAL is exempt from every monitor timeout
>   and cancel (MON L828-829, L943-944, L1085-1086); no code in A11's scope ends either (P4-S090, P4-S130).
>   Allocation note (P7-S128; Round 8 E4 addendum Rev 1, P-8): A11 stops at the consequence recorded in P4-S127 to
>   P4-S134; the leg's eventual end is the monitor's (A04; L1-049, A04 MO-16, cited) and the reconciler's (A12):
>   pointers. Not a question for Rama (STUDY section 19.3).

P5-S121 (evidence/A11_CNC_GTT_PROTECTION_2026-12-12.md, line 2060):

> - P5-S121 FACT (SQ-1, P5's side): the GTT route writes no SL orders row (P5-S041), but the exit retry's
>   diversion to the TGT retry (OP L3536-3542) is taken whenever another writer has put an SL orders row for the
>   DELIVERY trade: A12's G5b recovery SL is such a writer (ORC L3159; `insert_order` with leg "SL", ORC L3339-3342;
>   called at ORC L1003 and L3583), a trade waiting in the retry queue has no ACTIVE gtt_state row and so is not in the
>   delivery exclusion (ORC L865-870, L978-981), and OP L3532-3533's own comment names "a G5b recovery SL placed while
>   this retry waited for a tick"; whether G5b fires for such a trade is conditional and A12's (P5-S039); the TGT-only
>   route itself (FEE L213-236) has no DELIVERY gate (P2-M02), and FEE's comment calls the DELIVERY gate the single one
>   for all call sites (FEE L146-150; P5-S035). Allocation note (P7-S119; ChatGPT's Round 1 review; Round 8 E4
>   addendum Rev 1, P-7): the retry-side facts stay in P2, the CO and CNC protective paths in P3 and P5, and A12's
>   recovery adoption is a pointer; the route is consolidated in P7-S119. Not a question for Rama (STUDY section 19.3).

