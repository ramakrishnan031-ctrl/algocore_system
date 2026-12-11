## 19. Scope questions

The parts' scope questions are consolidated in EV-P7, section 15 (P7-S119 to P7-S131), with the new ones of the synthesis (P7-S132). Under the Round 8 E4 addendum (Rev 1; P-6 to P-8) three stay OPEN FOR RAMA, one is answered and ten are allocation notes. The writers' open points for Claude (P1-S164, P7-S133 and the parts' others) are not scope questions; they are listed in section 1.5.

### 19.1 OPEN FOR RAMA

Exactly three statements, quoted from their final text (nothing else in this STUDY is OPEN FOR RAMA):

- P7-S129 OPEN QUESTION (P5 SQ-2). Facts: OP tests `is_gtt` on the first placement and the exit retry (OP L2951, L3652) but not in `_place_co_tgt_exit` (OP L3128 onward), which a new trade never reaches (P7-S004); KNOWN DEFECT conditions (a) and (c) fail (map: P5-S122 as confirmed, P5-S038). OPEN FOR RAMA: whether the plan places a check of whether any documented option can set CO_PLUS_TGT for a DELIVERY strategy.

- P7-S130 OPEN QUESTION (P5 SQ-3, as corrected by the P5 check). Facts: the exit-retry queue is memory only (OP L650), so a DELIVERY trade queued at a stop is found by no A11 code (P7-S087 row 4); a GTT placed without its gtt_state row is met by CGM's adoption prepass (CGM L159-253) and logged by the orphan sweep (CGM L339-346); A12's `_check_cnc_overnight_positions` reads broker positions only (ORC L755-756). OPEN FOR RAMA: whether A12 examines the first case at the handoff or P7's record is enough.

- P7-S132 OPEN QUESTION (new; facts only). - P7-SQ1: exits that A12 places (EOD square-off, MIS auto-square-off, G5b-adjacent closes) close an A11 trade only through CHECK1 as CLOSED_MANUAL (P7-S046; OP L1775-1780). OPEN FOR RAMA: whether the closure classification, costs and capital release of such trades are followed in A11 or in A12. - P7-SQ2: between `_shutdown_event.set()` (main.py L1629) and the monitor's stop (main.py L1773-1776) a first placement can be routed to the emergency exit and the hard kill by a rate-limit abort (P7-S092); the path crosses A01, A04, A10, A11 and A13. OPEN FOR RAMA: which topic examines it. - P7-SQ3: an exception escaping the exit-fill handler ends in A04's monitor loop, which does not deliver the fill again (P7-S091 row 1; MON L992-994, L1020). OPEN FOR RAMA: whether the loss of redelivery is examined at A04, A10 or A11.
  (SQ2's facts as corrected by P7-S092 and P7-M01: on the TGT leg the abort also leaves a live SL with no row; Round 8 record, section 6; Round 8 E4 addendum Rev 1, "What stays open for Rama".)

### 19.2 Answered

- P7-S131 FACT (P6 SQ-1). Facts from the index (rule 11): reports/ is A15's (index L183) and scripts/backup_restore_drill.py is A03's (Appendix A, index L290). The readers named are reports/daily_report.py and reports/daily_trade_review.py (map: P6-S142 as confirmed; P7-S106 row 14) and the drill's table list (P7-S106 row 3). None feeds a trading decision (map: P6-S088, P6-S133). Answered by the approved index (Round 6 E4 record, H5-1): the readers are A15's and the drill is A03's; no question for Rama. (label FACT and last sentence per P-6, Round 8 E4 addendum Rev 1.)

### 19.3 Allocation notes (not questions for Rama)

- P7-S119 (P2 SQ-1, with P2-M02 and P5 SQ-1 as corrected by the P5 check; one route; label FACT; per P-7, Round 8 E4 addendum Rev 1): Allocation note (ChatGPT's Round 1 review; Round 8 E4 addendum Rev 1, P-7): the retry-side facts stay in P2, the CO and CNC protective paths in P3 and P5, and A12's recovery adoption is a pointer. The P7 check found no omitted A11-owned path (its open point 4), so the note stands; no question for Rama.

- P7-S120 (P2 SQ-2; label FACT; per P-7, Round 8 E4 addendum Rev 1): Allocation note (ChatGPT's Round 1 review; Round 8 E4 addendum Rev 1, P-7): the interplay of A12's recovery SL with a queued retry is a cross-path race, consolidated in P7 (P7-S024 row 5, P7-S034); A12's recovery code stays a pointer. The P7 check found no omitted A11-owned path (its open point 4), so the note stands; no question for Rama.

- P7-S121 (P3-SQ1; label FACT; per P-8, Round 8 E4 addendum Rev 1): Allocation note (Claude's Round 3 report, section 4, found consistent with D-52 in ChatGPT's Round 3 review, section 6; Round 8 E4 addendum Rev 1, P-8): the reachability is recorded first (neither BEM nor SBM is constructed); their internals stay latent observations, with no KNOWN DEFECT (condition (c) fails). The P7 check confirmed the facts and found no omitted A11-owned path; no question for Rama.

- P7-S122 (P3-SQ2; label FACT; per P-8, Round 8 E4 addendum Rev 1): Allocation note (Claude's Round 3 report, section 4, found consistent with D-52 in ChatGPT's Round 3 review, section 6; Round 8 E4 addendum Rev 1, P-8): SBM is never built, so its row and A12's CHECK9 guard cannot meet on the committed wiring; an A12 pointer is enough. The P7 check confirmed the facts and found no omitted A11-owned path; no question for Rama.

- P7-S123 (P3-SQ3; label FACT; per P-8, Round 8 E4 addendum Rev 1): Allocation note (Claude's Round 3 report, section 4, found consistent with D-52 in ChatGPT's Round 3 review, section 6; Round 8 E4 addendum Rev 1, P-8): A11 records the request side; the broker's treatment is A04's and H34's, and broker answers without evidence stay UNKNOWN / NOT ESTABLISHED (Document 06, section 4.2). The P7 check confirmed the facts and found no omitted A11-owned path; no question for Rama.

- P7-S124 (P3-SQ4; label FACT; per P-8, Round 8 E4 addendum Rev 1): Allocation note (Claude's Round 3 report, section 4, found consistent with D-52 in ChatGPT's Round 3 review, section 6; Round 8 E4 addendum Rev 1, P-8): for L1-009, A11 records the docstring's intended route and the missing feed and designs nothing (Phase 1 is study and audit only). The P7 check confirmed the facts and found no omitted A11-owned path; no question for Rama.

- P7-S125 (P3-SQ5, with P3-S113 as corrected; label FACT; per P-8, Round 8 E4 addendum Rev 1): Allocation note (Claude's Round 3 report, section 4, found consistent with D-52 in ChatGPT's Round 3 review, section 6; Round 8 E4 addendum Rev 1, P-8): the unused new_trade_id import is recorded at A11's side, as L1-009 asks. The P7 check confirmed the facts and found no omitted A11-owned path; no question for Rama.

- P7-S126 (P4 SQ-1; label FACT; per P-8, Round 8 E4 addendum Rev 1): Allocation note (Claude's Round 3 report, section 4, found consistent with D-52 in ChatGPT's Round 3 review, section 6; Round 8 E4 addendum Rev 1, P-8): the end of a structure exit is left to A12 at the handoff (P4-S142; the stuck-EXITING check is A12's); P7 consolidates A11's side only. The P7 check confirmed the facts and found no omitted A11-owned path; no question for Rama.

- P7-S127 (P4 SQ-2; label FACT; per P-8, Round 8 E4 addendum Rev 1): Allocation note (Claude's Round 3 report, section 4, found consistent with D-52 in ChatGPT's Round 3 review, section 6; Round 8 E4 addendum Rev 1, P-8): split by code: the exit-leg row write (FH-04's exit-leg branch) is A11's under D-52 D1 and is studied (P4-S085 to P4-S087); how the monitor fills the event's figures is A04's, cited. The P7 check confirmed the facts and found no omitted A11-owned path; no question for Rama.

- P7-S128 (P4 SQ-3; label FACT; per P-8, Round 8 E4 addendum Rev 1): Allocation note (Claude's Round 3 report, section 4, found consistent with D-52 in ChatGPT's Round 3 review, section 6; Round 8 E4 addendum Rev 1, P-8): A11 stops at the recorded consequence (P4-S127 to P4-S134); the monitor's handling is A04's (L1-049, A04 MO-16, cited) and the reconciler's is A12's: pointers. The P7 check confirmed the facts and found no omitted A11-owned path; no question for Rama.

