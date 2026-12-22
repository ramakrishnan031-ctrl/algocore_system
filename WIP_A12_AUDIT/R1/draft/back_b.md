
## 13. STUDY additions and corrections found by the AUDIT (for a later STUDY revision; no STUDY file changed)

Facts read at the baseline during the AUDIT, and at its independent check, that the committed STUDY does not state, or states differently (FACT unless marked). Each is recorded in full in the record named; the STUDY's statements stay as committed (D-62 state) until a later revision, if Rama and ChatGPT want one. Rows 1 to 5 were in the first version (rows 2, 3 and 5 corrected at Revision 1); rows 6 to 29 were added at Revision 1.

| # | Fact (FACT unless marked) | Lines at `970aabf3` | Record | Nearest STUDY statements |
|---|---|---|---|---|
| 1 | The restart recovery's late branch (a start after 15:30 with no log row) returns without setting the day's `_fired_for_date` flag, and the always-started scheduler's next poll then runs the full fire, because the due test has no upper bound | EOD L1824-1877, L1763, L1884-1886, L202-236; MAIN L3866, L4094-4100; MW L194-205 | EQ-21 | EM-S007, EM-S036, EM-S038, EM-S064 |
| 2 | CHECK8's "alert_watcher relays to Telegram" has no such relay: the watcher reads sentinel files written through `write_critical_sentinel` and sends e-mail; ORC writes no sentinel and the logger has only file and stdout handlers. The AI log review at 16:20, and the AI watchman when it runs, read the log and may mention the line | ORC L4087-4091, L4139-4156; `scripts/alert_watcher.py` L4-8; `core/logger.py` | AR-21 | RC-S037, RC-S062 |
| 3 | After a `None` or non-dictionary positions answer, which the adapter turns into an empty list (A04 RD-05; stated in the handoff ledger, section 5, row 75), CHECK1 claims every open non-delivery trade, with no bound on how many trades one cycle may close; the MIS checks and EOD's position filter read the same empty list as "no position" | ZA L1277, L1908-1923; ORC L877-889; MIS L445-448, L478-482, L633-652; EOD L1070-1116 | AR-09; AM-16; EQ-29 | RC-S006, RC-S011, RC-S013, RC-S014; EM-S018, EM-S049 |
| 4 | The trailed stop is stored in `smart_tgt_state.current_sl` (A11's), which G5b does not read; G5b's placement failures give `log.error` only, with no alert and no kill | ORC L3186, L3350-3404; SS L2240-2300 | AR-17 | RC-S047, RC-S052 to RC-S057 |
| 5 | INTERPRETATION from static reading (HO-P02, lead 2's restart route, re-proved on the A12 side): after a restart, A12's non-terminal 'EOD' and 'SL' rows are rebuilt into A11's fill map, so their fills then close the trade through the order placer's exit-fill handler as OWN_EOD or OWN_SL, but only if the order is still OPEN at the first poll after the restart (A04 MO-09); in the same process they close nothing until CHECK1 | MAIN L3952, L3955; SS L1041-1078; OP L816-834, L415-419, L2299; `orders/order_manager.py` L99-109 | EJ-11 | HO-S010; RC-S071, RC-S074; SN-S113 to SN-S117 |
| 6 | CORRECTION of the interpretations in EM-S044, EM-S045 and RC-S045: the trade of a working or part-filled entry is in PENDING, not in PENDING_FILL or PARTIAL (FIX-071). EOD's entry cancel, CHECK6 and EBR's pending count, which read PENDING_FILL, therefore see no working entry | OP L1060-1071; `orders/order_manager.py` L236, L393-421; SS L1015-1039, L1875-1901; EOD L873-874 | EQ-13; AR-14; EJ-06 | EM-S044, EM-S045; RC-S044, RC-S045; SN-S054 |
| 7 | CORRECTION of SN-S073 and SN-U02: the baseline holds the run record of the backfill (one committed run on 28-Jul-2026, with its figures) | `docs/audit/w8_backfill_run_28jul2026.md` L3-8, L30-76 | EJ-12 | SN-S073 |
| 8 | Nothing calls the MIS unit's `is_alive`, and `/health` has no MIS entry | MIS L422-427; MAIN L4066-4071 | AM-13 | EM-S012 |
| 9 | No step runs at 15:08; the only verification is one position read directly after the last exit | MIS L320-387, L501-502, L1216-1256 | AM-14 | EM-S031 |
| 10 | A protective leg that has ended at the broker while its local row is still open (INTERPRETATION: a stop of G5b, or one that PASS_1 cancelled itself; FACT: an EXPIRED row, A03 P-06) is refused at the cancel, so the MIS exit is blocked in both passes | MIS L824-857, L1177-1214; ZA L1060-1074; SS L1201 | AM-15 | EM-S023, EM-S024, EM-S026 |
| 11 | A kill of the same day with an open intraday trade ends the start with exit 4 before EOD's recovery can run | MAIN L2260-2290; KS L397-404, L431-441 | EQ-23 | EM-S064; SN-S110 to SN-S112 |
| 12 | The configuration says that closing-auction stocks accept no orders from 15:15 to 15:20; EOD's exits go out at 15:17 and the promotions about two minutes later | CFG L58-89; EOD L1300-1308, L1663-1671 | EQ-24 | EM-S005, EM-S051 |
| 13 | EOD calls the notifier only for the daily summary, a failed IN_PROGRESS recovery and the late branch; failed cancels, exits, promotions and reads are log lines and counts | EOD L682-687, L703-708, L1802, L1866 | EQ-25 | EM-S046, EM-S059 to EM-S063 |
| 14 | The residual sweep and the MIS passes act on a position whose kill-switch exit is still working | KS L1877-1901, L1990-2004; EOD L1418-1420, L1456-1508; MIS L592-606 | EQ-26 | EM-S060, EM-S061 |
| 15 | EOD places its exit also after a refused cancel or an unread leg list, and writes CANCELLED by order ID only | EOD L947-1000 | EQ-27 | EM-S043, EM-S046 |
| 16 | Four kinds of failure are not in EOD's failure counts | EOD L960-968, L1446-1454, L1609-1627, L1352, L1583, L1701 | EQ-28 | EM-S046, EM-S059 |
| 17 | CHECK9 sees no live stop when the order is in neither OPEN nor TRIGGER PENDING at the moment of its read, and then sends an emergency exit | ORC L2792-2812, L2860, L2984-3017; ZA L1908-1922 | AR-25 | RC-S047, RC-S048 |
| 18 | Under a HARD_KILL the reconciler's flatten of an unrecorded filled entry is sent again in every cycle | ORC L2206-2223, L2313-2341 | AR-26 | RC-S034, RC-S036 |
| 19 | The re-place after a duplicate-stop clean-up calls G5b without the position and reports it as placed in every case | ORC L3572-3593, L3616 | AR-27 | RC-S058 |
| 20 | CHECK2 recognises an own entry only in PENDING or PENDING_FILL; an UNKNOWN_IN_FLIGHT, FAILED or CANCELLED one is filed as an operator's order | ORC L938-946, L1838-1885 | AR-28 | RC-S030, RC-S032 |
| 21 | After the GTT sale of a carried delivery position, the negative CNC row meets CHECK2's over-sell test, which tests neither product nor delivery, and a MARKET BUY follows | ORC L926-946, L1902-1937; GM L466-472, L504-528 | AR-29 | RC-S031, RC-S033 |
| 22 | The protective-stop test and the start-up check for carried delivery read regular orders and `positions()` only | ORC L775-812, L1986-2006 | AR-44; AR-46 | RC-S031, RC-S066 |
| 23 | A failed leg cancel in CHECK1 or CHECK4 is never tried again | ORC L1716-1721, L1755-1762, L2506-2523 | AR-47 | RC-S014, RC-S039 |
| 24 | One reading decides CHECK1: there is no second read and no entry-age test, so an entry recorded OPEN between the position read and the read of the trades is closed (INTERPRETATION) | ORC L850-889, L1219-1231 | AR-48 | RC-S006, RC-S011, RC-S013 |
| 25 | A refused cancel of a duplicate exit leg leaves no log line, alert or row | ORC L3536-3558 | AR-49 | RC-S058 |
| 26 | `reconciliation_log.success` is 1 for several failed actions | ORC L1207, L2560-2593, L2670-2681, L2944-2959, L3582-3617 | AR-50 | RC-S018, RC-S044 |
| 27 | Repeated time-outs of the position read, and cycles that end on an exception, are not counted, alerted, stored or shown in `/health` | ORC L633-656, L717-736, L849-856 | AR-51 | RC-S006, RC-S008, RC-S010 |
| 28 | EVF's exit status 2 is stored and read by nobody, and a SUCCESS heartbeat precedes it | EVF L229-241; `deploy/cron/trading-system.cron` L103 | EJ-15 | SN-S033 |
| 29 | A target or stop that fills in part leads CHECK4 to release the slice; if the same leg then completes, the exit-fill handler releases the whole filled quantity again (INTERPRETATION) | ORC L2412-2418, L2470-2479, L2506; OP L2341, L2370-2378, L2449-2458 | AR-12 | RC-S038 to RC-S040 |

## 14. Totals

Counted by script from the records (steps A2 and A4).

| Part | ISSUE | UNKNOWN / NOT ESTABLISHED | MATCH | Records | KNOWN DEFECT (provisional) given | KNOWN DEFECT contested | considered, not given | not considered | minor | latent | OPEN FOR RAMA |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| AM (section 5) | 14 | 2 | 11 | 27 | 2 | 1 | 5 | 6 | 3 | 1 | 2 |
| EQ (section 6) | 28 | 1 | 16 | 45 | 2 | 4 | 18 | 4 | 3 | 7 | 2 |
| AR (section 7) | 36 | 1 | 15 | 52 | 0 | 4 | 25 | 7 | 2 | 4 | 5 |
| EJ (section 8) | 14 | 1 | 12 | 27 | 0 | 0 | 11 | 3 | 3 | 0 | 1 |
| **Total** | **92** | **5** | **54** | **151** | **4** | **9** | **59** | **20** | **11** | **12** | **10** |

- The four KNOWN DEFECT columns cover the ISSUE records (4 + 9 + 59 + 20 = 92). KNOWN DEFECT total: 4 given, up to 13 if every contested record is given (section 1.6). Five inherited items carry a KNOWN DEFECT label of their owner topic (section 4.7); they are not among these.
- "minor" and "latent" count the records whose result carries the word (some carry both, or carry it for a part only).
- OPEN FOR RAMA: AM-03 and AR-10 (Q-01), AM-10 (Q-02), EQ-08 and AR-16 (Q-03), AR-17 (Q-04), AR-13 and AR-42 (Q-05), EQ-17 and EJ-11 (OIR A11-03, carried).
- First version against Revision 1: ISSUE 66 and 92; UNKNOWN 5 and 5; MATCH 54 and 54 (three rows added, two changed to ISSUE, one withdrawn).
- Allocated items disposed of: 72 points, 25 UNKNOWN items, 148 inherited A items, 7 leads, 14 handoff points (section 2). Intent sources: 183 IS rows, 28 conflicts (section 3). STUDY additions and corrections: 29 rows (section 13). Records observations: HO-P01 and two groups of STUDY statements (section 9). Questions for Rama: 5 (section 11).

## 15. Coverage gaps, the independent check and the points for ChatGPT's review

### 15.1 Coverage gaps

- Runtime: nothing that only runtime evidence could decide is decided here (section 1.9); the four runtime records (AM-12, EQ-22, AR-24, EJ-13) hold it.
- Could not be established from static evidence (each part's section n.7): the broker's answer to a protected MARKET exit placed after 15:25 or after 15:30 (AM-04) and to regular orders placed after 15:30 (EQ-21); the broker's answer to unprotected MARKET orders on particular days (EQ-08, AR-16; SN-U03); which broker rule applied to closing-auction stocks in 2026 (AM-10; EM-U01); whether the admission rules, in every route, keep two open trades or two products out of one symbol (EQ-09, AR-01; EM-U04: A07, A09 and A10's); the average price in the broker's CNC row of a delivery sale (AR-29); the broker's real texts for a refused cancel (AR-19, AR-47, AR-49); what "orphaned smart_tgt_state rows" was meant to include (EJ-04); whether the broker's `realised` is before or after charges (EJ-07; SN-S096); the runtime of the jobs and of the restart route (EJ-13).
- Receiving-side behaviour of other topics is not audited (section 1.3); section 10 lists what each owner may examine.

### 15.2 The independent check

- **Rule and approval.** D-61 M3 gives one independent checker, on Rama's explicit GO, from one short brief and a SHA-256 list; the helper writes findings only. ChatGPT's readiness review of the checker brief passed it. On 22-Dec-2026, 09:06 IST, Rama gave the GO for one helper ("OPTION -A") and set the models ("Use Opus 5.6 xhigh for you and Opus 5.6 max for helpers"), which replaced the "Opus 5.5" of the brief and of D-61 D2.
- **The first check (one helper, as D-61 M3 provides).** One helper, started at 09:06 IST, worked through the first version (AUDIT SHA-256 `b9b34c82...`, intent-sources file `b1100826...`) against the baseline. Its findings C-001 to C-149 (98 REQUIRED, 51 MINOR) stand under a heading for each part of the submission: sections 5, 6, 7 and 8, section 4, the intent-sources file with section 3, sections 1 to 3 and 9 to 16, and the completeness of the 13 A12 files, whose reading its working notes record file by file. At 11:40 IST Rama stopped the run because of the delay and wrote: "please use 2 agents at a time instead of I was already selected 1 agent option, getting so much delay". The 149 findings were written by then; the last 21, in the helper's working file since 11:38 IST, were added to the findings file and saved by Claude after the stop, unchanged.
- **What the first check did not write.** The run was stopped before its closing part. Its file still carries the interim header, and it has no end time, no counts of what was checked, no list of the records and rows checked without a finding, no re-derived totals (the brief's steps A1, A2 and A6 and section 14) and no list of what was not re-checked. Its step list still showed the completeness step open. Its coverage is therefore documented by its headings, findings and working notes, not record by record. Claude's close-out note (working material, D-17) lists each missing item and what the surviving records support; the helper's own file is not changed.
- **The added verification (two helpers at the same time).** On Rama's instruction of 11:40 IST two further helpers ran together, 11:43 to 12:47 IST. They did not replace the first check and did not repeat it: each re-read the baseline for its share of the first check's findings on sections 5 to 8. A (parts AM and EQ), 64 findings: 44 confirmed, 20 confirmed with a correction, none refuted, 6 further points (CA-001 to CA-006). B (parts AR and EJ), 56 findings: 28 confirmed, 28 confirmed with a correction, none refuted, 6 further points (CB-001 to CB-006).
- **Claude's own verification.** The other 29 findings (C-100 to C-128: section 4, the intent-sources file with section 3, and sections 1 to 3 and 9 to 16) were re-verified by Claude, the author of this AUDIT, not by a second helper.
- **Against D-61.** The one checker of D-61 M3 ran; its closing part was not completed. The verification by two helpers is an addition to D-61 M3, and the change of models a change to D-61 D2, both on Rama's instruction. The Decision Register is to record them, with the unfinished closing part, at the AUDIT's commit (proposed D-63).
- **Resolution.** All 161 points were accepted, 48 of them in the corrected form of the verification, and applied in Revision 1; the resolution file (working material, D-17) gives one line for each. No finding changed a STUDY file or a prior topic's record.
- **Process points, for the record.** Four commands of helper B started an interpreter with empty input and did nothing. During Claude's own work on 22-Dec-2026 one stray web request to the broker's public help site was refused by the session's network proxy and reached nothing. No excluded file was opened and nothing in the legacy clone was changed (section 1.4).

### 15.3 Points for ChatGPT's review

1. **The four KNOWN DEFECTs given (provisional):** AM-02, AM-06, EQ-13 and EQ-21, each with its (a) to (d) test in the record. AM-02 and EQ-13 were added at Revision 1; EQ-02, given in the first version, is contested now.
2. **The nine contested records and the reading of the rule** (section 1.6). Each states both outcomes. The table shows what each reading gives; the choice changes the count from 4 to at most 13 and no result (all nine are ISSUE either way).

   | Record | What it is | Turns on | Under this AUDIT's reading | Under the other reading |
   |---|---|---|---|---|
   | AM-08 | a leg that fills during the cancel is counted as cancelled | (b): time window | not given | given |
   | EQ-02 | EOD's resume clears another component's kill raised during the fire | (b): time window | not given | given |
   | EQ-19 | a LIMIT that fills between the read and its cancel is followed by a MARKET for the full quantity | (b): time window | not given | given (this part) |
   | EQ-09 | the promotion reads positions without a product filter | (c): is a same-symbol delivery position at 15:17 documented | not given | given (this part) |
   | EQ-28 | unread lists and positions are not counted as failures | (b): which text defines the case | not given | given (points 1 and 3) |
   | AR-28 | a force-cancelled entry that filled is filed as the operator's under a HARD_KILL | (c): the code's own naming, or a record of an occurrence | not given | given (this part) |
   | AR-29 | the delivery GTT sale is taken for an over-sell | (c): the broker's row known from HISTORICAL records only | not given | given |
   | AR-44 | the start-up check cannot see a carried holding | (c): as AR-29 | not given | given (the missing warning) |
   | AR-46 | a position protected by a GTT is reported as naked | (c): the meaning of "its own protection" | not given | given (the GTT case) |

3. "Not considered" is used only where no mechanism exists to test (a missing guard is not a failing mechanism); a conflict of the sources is "considered: (d) fails" everywhere (20 and 59 records; section 14).
4. Section 12's register proposal gives the finding, result, category, owner and Rama columns, and leaves the remaining register fields to the register update (D-61, M5), so that the register's line numbers are taken from the AUDIT as committed.
5. The 29 STUDY additions and corrections (section 13) are recorded here and in their records only; no STUDY file is changed in this AUDIT. Rows 6 and 7 correct committed STUDY statements: whether the STUDY is revised for them now, or with the reconciled topic record, is for ChatGPT's advice.
6. EM-P04, EM-P07 and EM-U05 are disposed of in both AM and EQ, each for its own side (section 2.1).
7. The five questions of section 11.1 are drafts for step 8; their wording may change in the combined issue sheet.

### 15.4 ChatGPT's step-7 review of Revision 1 (22-Dec-2026)

- **Result:** "NOT PASS YET". The six hashes sent matched. The review found no further required technical correction in the AUDIT or the intent-sources file; it is a review of documents and evidence, not a second reading of the legacy code. It required two corrections to the record of the check: R1, a close-out note for the first helper's unfinished report, and R2, the exact sequence of the check in section 15.2 and in the proposed D-63. Both are made: section 15.2, Claude's close-out note and the draft of D-63.
- **Its answers to the points of section 15.3.** Points 1 and 2: the four KNOWN DEFECTs stay given (provisional) and the nine contested records stay contested, with both readings and outcomes carried into the combined issue sheet. Point 5: the committed STUDY is not revised now; section 13 stays the record of the 29 additions and corrections, and the relevant ones go into a revised STUDY at D-61 M5 only if the final package review and Rama's approval support it. Point 4: the columns of section 12 are accepted; the remaining fields and Rama's treatment and status are added at M5. Point 7: the five questions are accepted; on its suggestion Q-03 now names its two cases separately. None of these answers is a decision of Rama's.

## 16. Evidence index

### 16.1 The STUDY and its five evidence files (this topic's folder at algocore_system `b3bea6fd`)

| File | Lines | SHA-256 | Statement IDs |
|---|---:|---|---|
| `A12_STUDY_2026-12-21.md` | 413 | `5af84260224ed8336f87b4f4f372767a3fc28c5a737c867b1fc44a1b6d83a37a` | sections 1 to 16 |
| `evidence/A12_SESSION_CLOSE_EOD_AND_MIS_SQUAREOFF_2026-12-21.md` | 153 | `6a237b5de0f1efe873526099ef85451a476c7093c1abef16116ec02325fc13b0` | EM-S001 to EM-S077; EM-U01 to EM-U09; EM-P01 to EM-P26 |
| `evidence/A12_RECONCILER_CHECKS_AND_CLOSURE_CLASSIFICATION_2026-12-21.md` | 165 | `ab1ea3217a2a0860b93cae5bac17e47a3ff888daaa475666d252eb5c30530c7b` | RC-S001 to RC-S074; RC-U01 to RC-U08; RC-P01 to RC-P25 |
| `evidence/A12_EOD_SCRIPTS_RECONCILIATION_REPORTS_AND_NEXT_SESSION_2026-12-21.md` | 186 | `fc60ec432cb391b269f6daed720c11458da9784fa2c68ce2fe1c8d5046b623c7` | SN-S001 to SN-S118; SN-U01 to SN-U06; SN-P01 to SN-P17 |
| `evidence/A12_SOURCE_FILE_INVENTORY_2026-12-21.md` | 70 | `437021d28c8a71232a0d572bfe492c8ea2dafdf38b138b93f89f7a795dbf906c` | INV-S001 to INV-S025 |
| `evidence/A12_PRIOR_TOPIC_HANDOFFS_2026-12-21.md` | 381 | `6bb7180d3c636e3073e309cdf1e4b26fb4f5b61c26b4c3a6fa8946256285308c` | HO-S001 to HO-S074; HO-U01, HO-U02; HO-P01 to HO-P04 |

### 16.2 Made with this AUDIT

- `evidence/A12_AUDIT_INTENT_SOURCES_[DATE].md`: IS-001 to IS-247 (183 rows), IC-01 to IC-28, Rama's recorded intent, family coverage.

### 16.3 Baselines

| Repository | Commit | Read |
|---|---|---|
| trading-system-prod-snapshot, branch `main` | `970aabf3c78d777d9d34549e021f7c8e756c7bdb` | the 13 A12 files, their callers and callees at the interface, configuration, documents and tests (read only) |
| algocore_system, branch `main` | `b3bea6fd8f6a9c832e0c80fbc01cc60f8182ed8a` | the A12 STUDY and its evidence files, the Decision Register, the Open Issues Register and the Audit Findings Register, Documents 04 and 08, the A01, A02, A03, A04, A08, A09, A10 and A11 AUDITs at the records cited (read only); the other prior-topic records through the handoff ledger only |

### 16.4 Working material (not committed; D-17)

The four part drafts, the inherited-items draft and the intent-source notes, checkpointed on the temporary branch `wip/a12-fieldwork` (never merged into `main`), the check's two briefs, findings, two verification files, close-out note and resolution file, ChatGPT's reviews, and the read-only counting scripts of steps A1 to A6.
