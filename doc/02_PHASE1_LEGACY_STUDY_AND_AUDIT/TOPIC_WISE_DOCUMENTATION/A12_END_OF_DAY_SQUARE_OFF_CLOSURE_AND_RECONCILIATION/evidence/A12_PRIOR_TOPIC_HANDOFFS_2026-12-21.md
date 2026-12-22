# A12 evidence: prior-topic handoffs ledger

**Status:** APPROVED — evidence for the A12 STUDY, approved by Rama on 2026-12-22 with the A12 topic package (Decision Register, D-64). Checked by an independent helper (helper B; D-62); passed by ChatGPT's step-5 review (21-Dec-2026).
**Date:** 2026-12-21
**Revision history:** First version, 2026-12-21: written by Claude from the approved project records and the A12 evidence files (D-61 D1 and D4, method M2). Revision 1, 2026-12-21: corrected after the independent check (helper B, findings B-012, B-025 and B-028 to B-035 as they concern this file; helper A, findings A-032, A-038 and A-039 for the lead rows); each finding was re-verified before it was applied; rows 68 (section 5) and 38 (section 6) changed disposition, and the disposition counts were recounted by a read-only script (HO-S002, HO-S004); the commit IDs are written with 8 characters. At the commit, 2026-12-21: the Status line brought up to date for ChatGPT's step-5 review, which passed Revision 1 with no further change to its content, and for D-62; no statement changed. Approved by Rama on 2026-12-22 with the A12 topic package (Decision Register, D-64): status marked APPROVED; content unchanged.
**Purpose and scope:** The inherited-items ledger of D-61 D4: (a) the 156 entries of the A12 owner rows of the approved A01 to A10 records and the 7 rows under "Owner topic A12" in the A11 AUDIT's section 13.1, with the seven A11 leads of the direction (section 4) and the fourteen handoff points that the seventh row names; (b) the 34 Open Issues Register entries whose Owner field names A12, with the entries that name A12 only in other fields listed as context; (c) the AUDIT records of A01 to A11 whose Owner text names A12 with no owner-row handoff. For each item the ledger gives the A12 statement that reads its A12 side and a disposition. Each item keeps its original owner, ID, classification, status and treatment; A12 records its own side only, and nothing here changes, closes or re-classifies an item. Statement IDs HO-S001 onward.
**Source:** algocore_system `main` at `0d819dcec6f03fea1e6adb5a56dc632675e055bb` (written `0d819dce`): the topic records, AUDITs and STUDY evidence of A01 to A11, the Audit Findings Register, the Open Issues Register and the Decision Register, read only on 21-Dec-2026; the A12 evidence files (EM, RC, SN, INV) for the pointers; for the seven leads, trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (written `970aabf3`), read from the local read-only clone as stated in those files. Counts are the output of read-only counting scripts run on 21-Dec-2026 (lesson L-04); each count names its step.
**Related documents:** the A12 STUDY (`A12_STUDY_2026-12-21.md`); the other A12 evidence files; the Decision Register, D-13, D-61; the Open Issues Register; the Audit Findings Register; the A01 to A10 RECONCILED TOPIC RECORDS (A12 owner rows); the A11 AUDIT, section 13.1, and the A11 RECONCILED TOPIC RECORD, section 15.3; the A11 STUDY evidence `A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md` (P7-S044); the investigation direction for A12, section 4.

## 0. Conventions

- Labels and boundaries as in `A12_SESSION_CLOSE_EOD_AND_MIS_SQUAREOFF_2026-12-21.md`, section 0. A12 statements are cited by ID: EM (in-process close), RC (reconciler and closure classification), SN (scripts, report chain, force close, next session), INV (inventory).
- Disposition of an item on the A12 side: **R** — the cited A12 statements re-read the same mechanism on the A12 side at `970aabf3`; **A** — the A12 side is examined in the AUDIT (the pointer names the nearest A12 statement; "—" where no STUDY statement covers it yet); **C** — context only: no code in the 13 A12 files carries the item's mechanism. A disposition is A12's working note only; the item's original classification, status and treatment stand as recorded.
- "Original classification; status" is copied from the Audit Findings Register row of the item where one exists, otherwise from the topic AUDIT's table row, marked "(AUDIT row; no AFR finding)"; both are shortened to their first clause. A09 LR-20 is a pointer to FL-10 and has no classification of its own.
- Short texts in the tables are first clauses of the recorded wording, cut at a word boundary and marked "…"; the record named in the row is the authority.

## 1. Counts

- HO-S001 FACT (count step C3, owner rows): a read-only script read the row whose first cell is "A12" in the owner-row table of each approved A01 to A10 RECONCILED TOPIC RECORD, split it into item IDs (expanding "X-nn to X-mm" ranges and keeping A01's C23 whole and its parts (e) and (g) as two entries), and looked up each item in the Audit Findings Register. Output: "ITEMS 156; FOUND IN AFR 135; NOT FOUND 21"; per topic A01 20, A02 11, A03 34, A04 39, A05 2, A06 4, A07 6, A08 7, A09 25, A10 8. The totals agree with D-61 D4 (a). For the 21 items with no Audit Findings Register row the classification and finding were taken from the topic AUDIT's table row.
- HO-S002 FACT (count step C3b): the table of section 5 was generated from that output and Claude's mapping of each item to A12 statements; the generator reported "ROWS 156; MISSING MAP 0; R 70 A 79 C 7". Revision 1: row 68 (A04 CL-29) moved from C to A after the independent check (B-029); a read-only recount of the table (count step C3d, Revision 1) gives "SECTION 5 ROWS 156; R 70 A 80 C 6; OTHER 0".
- HO-S003 FACT (count step C3c): the A11 AUDIT's section 13.1, sub-heading "Owner topic A12", holds 7 table rows whose first cell begins "A12" (count of such rows between that sub-heading and the next); they are the 7 rows of D-61 D4 (a) and are tabled in section 4.
- HO-S004 FACT (count step C4, Owner text): a read-only script read every line of the eleven A01 to A11 AUDITs that is a bullet or bold "Owner…:" line containing the token "A12", attributed it to the record ID of the nearest preceding heading, and marked it covered when that ID is in the topic's A12 owner row (A01 to A10) or is cited in the A11 rows of HO-S003. Output: "OWNER LINES NAMING A12 214; COVERED BY OWNER ROW / 13.1 161; NOT COVERED 53 (53 distinct topic+ID)". The 53 are 51 records and 2 section-level lines (A01 "12. Coverage gaps"; A09 "8.1 Scope and method"). Per topic: A01 1, A02 3, A03 22, A04 7, A05 0, A06 0, A07 1, A08 1, A09 5, A10 0, A11 13. These are the records of D-61 D4 (c), tabled in section 6; the generator reported "OWNER-TEXT ROWS 53; MISSING MAP 0; R 17 A 33 C 3". Revision 1: row 38 (A09 "8.1 Scope and method") moved from C to R after the independent check (B-033); a read-only recount of the table (count step C4b, Revision 1) gives "SECTION 6 ROWS 53; R 18 A 33 C 2; OTHER 0".
- HO-S005 FACT (count step C5, Open Issues Register): a read-only script split the register at its "### <ID> — " headings (an entry ends at the next "## " or "### " heading) and classed an entry OWNER when its "Owner" row contains the token "A12", MENTION when another line or the title does. Output: "ENTRIES 491; OWNER 34; MENTION 19"; of the 19, "MENTION TOPIC 18; MENTION LABEL-ONLY 1: A09-11" (A09-11 uses "A12" only as the label of item A12 of A09's batch 1: its title "A12: A delivery position sold before startup (LR-17)" and "item A12" in its Resolution). The 34 owner entries are those of D-61 D4 (b) by ID; the generator of section 7 reported "OIR OWNER ROWS 34; MENTION ROWS 19; MISSING MAP 0; R 2 A 29 C 3".
- HO-S006 FACT (records observation): D-61 D4 (b) says "the 20 entries that mention A12 only in other fields". Count step C5 gives 19 such entries, 18 of which name topic A12. The opening's count of 20 included A08-36: that entry names no A12 (its Owner row reads "Rama answers; Claude records. Topic: A08 (records); D-21 and D-12 unchanged."); the A12 matches counted with it lie after the entry's end, in the "## A09" section's introduction and summary table. OPEN FOR RAMA (records): HO-P01. No register is changed by this file.
- HO-S007 FACT: items in the ledger: 156 owner-row entries, 7 A11 section 13.1 rows, 7 leads, 53 Owner-text records (51 records and 2 section-level lines) and 34 Open Issues Register owner entries; the 19 mention entries are context. The fourteen handoff points (section 3) are the content of the seventh A11 row and are not counted again.

## 2. The seven A11 leads (direction, section 4)

Marks as the direction asks: re-proved, not found, not reachable or unresolved. The A12 path, conditions and effects are those of the cited statements at `970aabf3`.

| # | Lead (direction wording, shortened) | Mark | A12 path and conditions | Effect | Depends on | Label | Statements |
|---|---|---|---|---|---|---|---|
| 1 | A11 XF-09: an A11 flatten fill may leave a trade EXITING until A12's stuck-EXITING check | re-proved | `_check_stuck_exiting` (ORC L1500-1551), run only when positions were read; trades EXITING whose `updated_at` is at or before now minus the configured timeout (30 minutes); symbol absent or quantity 0 at the broker → CHECK1; held → reverted to OPEN | the trade is finalised as CLOSED_MANUAL no earlier than 30 minutes after its last update, and only while the broker shows the symbol flat | A11 (the EXITING write), A03 (the selection), A04 (the position read) | INTERPRETATION on FACTs | RC-S026, RC-S027, RC-S028 |
| 2 | A11 LC-11: exits placed by A12 may not close the A11-side trade until CHECK1 marks it CLOSED_MANUAL | re-proved (same process) | EOD PASS 2, promotion and residual exits are tracked with leg 'EOD', the first two with an 'EOD' row (EM-S056, EM-S060, EM-S061); MIS exits and the reconciler's own exits are untracked (EM-S029, RC-S074); the local trade stays OPEN or PARTIAL until CHECK1 finds the broker symbol gone | close as CLOSED_MANUAL with `exit_reason` MANUAL; `closure_source` OWN_EOD only for a COMPLETE or broker-named 'EOD' row with evidence that is not contradictory or ambiguous, otherwise EXTERNAL_UNATTRIBUTED; OWN_EOD covers every 'EOD' row alike (EOD's exits, the reconciler's emergency close, A11's emergency exit) | A10 and A11 (the fill handler), A04 (the order monitor), A03 | INTERPRETATION on FACTs | RC-S011, RC-S013, RC-S020, RC-S022, RC-S023, RC-S071, RC-S074 |
| 3 | A11 LC-11: CHECK4's partial close may leave the trade with a stop-loss only | re-proved | CHECK4 (ORC L2351-2541) on broker quantity below local: compare-and-set of `qty_filled`, then always the SL and TGT cancel; no TGT flag; G5b places an SL only, later in the same cycle on a fresh read unless one of its skips applies (RC-S053), otherwise in a later cycle | at most an SL after a partial close; neither leg between the cancel and G5b's re-placement | A11 (the target side), A03 | INTERPRETATION on FACTs | RC-S038, RC-S039, RC-S040, RC-S053, RC-S057 |
| 4 | A11 LC-09: CHECK9's cascade guard may count only MARKET 'EOD' rows | re-proved | CHECK9 (ORC L2774-2961): after a naked confirmation, no new exit when an 'EOD' MARKET row is PENDING, SUBMITTED or OPEN (FIX-155, L2884-2898) or the trade is on the CHECK9 block list (L2899-2913); the soft kill follows on every detection | an 'EOD' row stored as LIMIT (EOD's 15:17 first phase; A11's emergency exit with an LTP) does not stop a second exit; the reconciler's own emergency-close row stays PENDING (no `track` call), so it stops every later emergency exit for its trade (RC-S074) | A11 (the emergency-exit row), A13 (the soft kill) | INTERPRETATION on FACTs | RC-S047, RC-S048, RC-S049, RC-S074, EM-S051 |
| 5 | A delivery or CNC trade may reach target-only placement through A12's writers | (a) not reachable; (b) re-proved as a path | (a) the in-flight recovery's `mark_needs_tgt_retry` (ORC L4461) runs only when `order_placer` is set, which the committed wiring never does; (b) G5b writes an SL `orders` row, when its skips do not apply and the placement succeeds (RC-S053), for any OPEN or PARTIAL trade with no ACTIVE `gtt_state` row, a delivery trade included | (b) gives such a trade the SL row that A11's target-only route needs for its Guard 1 (OP L2687-2695); the row alone places no target: the route is reached through the `needs_tgt_retry` flag (OP L2620 at the committed wiring) or OP's exit-retry diversion (OP L3532-3542) | A11 (GTT state, the target retry), A01 (the wiring), A10 (A10 STUDY 6.2) | INTERPRETATION on FACTs; occurrence UNKNOWN / NOT ESTABLISHED (RC-U03) | RC-S052, RC-S053, RC-S055, RC-S064, RC-S065 |
| 6 | OIR A11-03: who follows exits placed by A12 remains OPEN FOR RAMA and is carried forward | unresolved (carried) | the facts of lead 2 only | none decided | — | OPEN FOR RAMA (OIR A11-03, carried unchanged; not resolved by inference) | RC-S071, EM-S029, RC-S023 |
| 7 | A11-U-05: which A12 handoffs actually occurred remains UNKNOWN / NOT ESTABLISHED | unresolved | no live runtime record (database, log or report) survives in the baseline; paper-mode crash-test reports are HISTORICAL (INV-S015, SN-S085) | none established | — | UNKNOWN / NOT ESTABLISHED (stays) | EM-U05, RC-U01 to RC-U05, SN-U01 |

- HO-S010 FACT: lead 2 is re-proved for exits and closes within one process. OIR A11-64 (context, section 7) records that after a restart A12's still-working 'EOD' rows and G5b's 'SL' row are rebuilt into OP's fill map and their fill closes the trade through OP's exit-fill handler (A11 AUDIT 13.2, AU7 check I-05); the A12 STUDY does not re-prove that restart route (HO-P02).
- HO-S011 FACT: OIR A11-02 (context, section 7) records OPEN FOR RAMA whether A12 examines, at the handoff, a delivery trade lost from A11's memory-only exit-retry queue. A12's side read here: `_check_cnc_overnight_positions` runs once at start and reads broker CNC positions only (RC-S066). The question stays as recorded.

## 3. The fourteen handoff points (A11 STUDY P7-S044, the seventh A11 row)

| # | P7-S044 row (shortened) | A12 statements | A12 side |
|---|---|---|---|
| 1 | ORC calls A11's GTT monitor: at start, the adoption prepass each cycle, in hours from the poll | RC-S004, RC-S006, RC-S066 | re-read |
| 2 | ORC's delivery exclusion by ACTIVE `gtt_state` rows (checks 1, 3, 4, 5, CHECK9, G5b, duplicates; CHECK2 by symbol) | RC-S027, RC-S029, RC-S030, RC-S052, RC-S065 | re-read |
| 3 | CHECK1: the claim to CLOSED_MANUAL, the leg cancels, the financials | RC-S011 to RC-S020 | re-read |
| 4 | Stuck-EXITING check | RC-S026 to RC-S028 | re-read |
| 5 | CHECK4 partial close | RC-S038 to RC-S040 | re-read |
| 6 | G5b crash-recovery SL | RC-S052 to RC-S057 | re-read |
| 7 | Duplicate-exit invariant | RC-S058 | re-read |
| 8 | CHECK9 missing exits | RC-S047 to RC-S049 | re-read |
| 9 | CHECK8 CO SL drift (alert only) | RC-S062 | re-read |
| 10 | In-flight entry recovery, adoption and the target-retry flag | RC-S064, RC-S065 | re-read (not reached at the committed wiring) |
| 11 | EOD square-off (`_fire`; `fire_now` from the daily-loss callback) | EM-S039, EM-S041, EM-S046, EM-S048, EM-S056 | re-read |
| 12 | MIS auto-square-off: leg cancels and exits per symbol | EM-S018, EM-S023, EM-S024, EM-S027, EM-S029 | re-read |
| 13 | Stale-order sweep (at start and at EOD) | RC-S067, RC-S068, EM-S041 | re-read |
| 14 | Closure classification: OrderManager's `close_trade` (`orders/order_manager.py`) and CHECK1 | RC-S017, RC-S021 to RC-S024, INV-S022 | re-read |

## 4. The seven rows under "Owner topic A12" (A11 AUDIT 13.1; A11 record 15.3)

| # | Part, place | A12 side named in the row (shortened) | A12 statements | Disp. |
|---|---|---|---|---|
| 1 | AU1, 5.5 | the reconciler named as backstop in OP comments; the post-restart fill with no rebuilt fill-map entry (A12's adoption); a comment mirroring the reconciler's terminal statuses | RC-S050, RC-S064, RC-S067, RC-S071 | A |
| 2 | AU2, 6.5 | the recovery adoption's `needs_tgt_retry` flag; G5b's SL against a queued exit retry; broker orders with no local row; closure classification of an emergency fill stored as EOD_SQUAREOFF; stuck EXITING | RC-S017, RC-S023, RC-S026 to RC-S028, RC-S052 to RC-S057, RC-S064, RC-S065 | A |
| 3 | AU3, 7.5 | U-06's EOD rule; checks 8 and 9; `eod_cleanup` step 3 and the `smart_tgt_state` rows | SN-S022, RC-S047 to RC-S049, RC-S050, RC-S062 | A |
| 4 | AU4, 8.5 | stuck-EXITING resolution of a flatten whose fill closes no trade (XF-09); the remainder after a partial exit fill (XF-27); the reverse position after the close (XF-30); closure classification (XF-31, XF-58, IS-465); the backstop for routes that leave a trade open (XF-18, XF-19, XF-32); the EOD square-off (XF-08, XF-48), its restart split included; SEM reading no square-off state (XF-03); the re-protection and capital backstops (XF-60, XF-61) | RC-S017, RC-S023, RC-S028, RC-S033, RC-S038 to RC-S040, EM-S041, INV-S022 | A |
| 5 | AU5, 9.5 | the GTT monitor's call sites and cadence in ORC; the delivery exclusion and its "spurious" SL comment; G5b and CHECK9 consequences | RC-S004, RC-S006, RC-S065, RC-S066 | A |
| 6 | AU6, 10.5 | the reconciler's publishes after a failed financials write; the EOD module's write-ahead row, step-6 publish and recovery fire | RC-S018, EM-S041, EM-S064 | A |
| 7 | AU7, 11.5 | the fourteen handoff points (P7-S044) and P7-S132 SQ1; CHECK9's guard (LC-09), the adoption flag (LC-10), CHECK4 and CHECK1 on A11 trades (LC-11) | section 3; RC-S028, RC-S040, RC-S049, RC-S065, RC-S071 | R |

## 5. The 156 entries of the A01 to A10 owner rows

- HO-S040 FACT: the table lists the 156 entries in owner-row order, with the original classification and status, the finding's first clause, the A12 statements and the disposition (count step C3b).

| # | Topic | Item | Original classification; status | Finding (short) | A12 side | Disp. |
|---|---|---|---|---|---|---|
| 1 | A01 | C11 | ISSUE; AGREED in part | Market-open, holiday, time, token and path rules are repeated with different rules. | EM-S001, SN-S058 | A |
| 2 | A01 | C13 | ISSUE; AGREED | Workers start before the last checks and the reconciliation. | RC-S003, EM-S065 | A |
| 3 | A01 | C14 | ISSUE; AGREED | The stop-signal handlers are set only after 7 to 12 threads have started; no failed start runs … | EM-S012, EM-S036, RC-S003 | A |
| 4 | A01 | C15 | ISSUE; AGREED | The late start-up steps are unguarded; a failure there leaves the workers and the webhook … | RC-S003, EM-S065 | A |
| 5 | A01 | C16 | ISSUE (with a MATCH part); AGREED | The "boot order" flag is set even when the reconciliation failed. | RC-S003, RC-S005 | A |
| 6 | A01 | C19 | ISSUE; AGREED | Several workers have no stop method; servers and pools are never stopped; no thread is waited … | EM-S012, EM-S036, RC-S003 | A |
| 7 | A01 | C23 | ISSUE; AGREED | Fixed 14:45 and 09:15 times; the warning lists delivery positions and omits part-filled trades. | EM-S045, EM-S048 | A |
| 8 | A01 | C23 (e) and (g) | ISSUE; AGREED | Fixed 14:45 and 09:15 times; the warning lists delivery positions and omits part-filled trades. | EM-S045, EM-S048 | A |
| 9 | A01 | C35 | ISSUE; AGREED in part | Special sessions: not traded on weekends or evenings; also, a malformed special-session entry … | EM-S038 | A |
| 10 | A01 | C41 | ISSUE; AGREED | No kill check after the second reconciliation. | RC-S003 | A |
| 11 | A01 | B-36 | ISSUE; AGREED | The market-calendar search is capped at 30 days, against its specification's 10. | EM-S038 | A |
| 12 | A01 | W-15 | MATCH; FACT (AUDIT row; no AFR finding) | 10 EOD / The EOD scheduler thread against MAIN14 | EM-S036, EM-S038 | R |
| 13 | A01 | M-11 | ISSUE; AGREED | One event type carries four different meanings (its handler's part is A09's). | RC-S043 | R |
| 14 | A01 | M-12 | ISSUE; AGREED | Several event descriptions do not match the code that sends them. | RC-S043, EM-S041 | A |
| 15 | A01 | M-16 | ISSUE; AGREED | Conflicting statements on the broker's order-tag length; recovery relies on a 16-character tag. | RC-S050, RC-S064 | A |
| 16 | A01 | M-19 | ISSUE; AGREED | Thirteen error types are defined outside the central error module. | EM-S008 | A |
| 17 | A01 | M-20 | ISSUE; AGREED | Several error types are never raised. | — | A |
| 18 | A01 | M-24 | ISSUE; AGREED | Two specific errors (a database migration error and an MIS square-off configuration error) … | EM-S008, EM-S010 | R |
| 19 | A01 | M-28 | ISSUE; AGREED | Unknown product types fall back to "INTRADAY", "" or nothing, depending on the place. | RC-S015, RC-S019, RC-S050 | R |
| 20 | A01 | M-39 | ISSUE; AGREED | Different programs read and choose accounts differently (latent). | SN-S010, SN-S052 | R |
| 21 | A02 | L-02 | ISSUE; AGREED | The MIS timing check at load uses the literal poll interval 5 | EM-S008, EM-S010 | R |
| 22 | A02 | L-06 | ISSUE; AGREED | The MIS timing defaults are the values the 03-Sep change replaced | EM-S001, EM-S008 | A |
| 23 | A02 | V-09 | ISSUE; AGREED | G1 measures the entry window against the end-of-day backstop, not the primary MIS square-off | EM-S004 | R |
| 24 | A02 | T-05 | ISSUE; AGREED | S9 "Strategies loaded ONCE at startup" against repeated loads | — | C |
| 25 | A02 | F-11 | ISSUE; AGREED | `main.py --config` overrides the configuration directory only for some readers | SN-S011, SN-S051 | A |
| 26 | A02 | F-14 | ISSUE; AGREED | `.env.example`, the template for `.env`, omits 20 names that the code reads, among them names … | SN-S002, SN-S010, SN-S040 | A |
| 27 | A02 | K-06 | ISSUE; AGREED | Broker product codes compared as literals beside `product_map` | EM-S018, EM-S048, RC-S015 | R |
| 28 | A02 | K-07 | ISSUE; AGREED in part | `emergency_exit_buffer_pct` and `sl_limit_offset_pct` bypassed by constants | EM-S061, RC-S055 | R |
| 29 | A02 | K-12 | ISSUE; AGREED | Consumer-side floors and fallbacks replace values that the loader accepts | — | A |
| 30 | A02 | K-14 | ISSUE; AGREED | `eod_squareoff.auto_resume_kill_switch` has no consumer | EM-S047 | R |
| 31 | A02 | K-21 | ISSUE; AGREED | The `_pct` suffix means a fraction in some keys and a percentage in others | EM-S002, SN-S090 | R |
| 32 | A03 | D-09 | ISSUE; AGREED | A script run with `--db` records its heartbeat to the default relative path, not to that … | SN-S004 | A |
| 33 | A03 | D-14 | ISSUE; AGREED | The EOD TRUNCATE checkpoint: the FIX-088 guard cannot activate, a block can hold its thread … | EM-S041 | A |
| 34 | A03 | H-06 | ISSUE; AGREED | `eod_verification.status`: PENDING is written, the schema comment and a later store docstring … | SN-S032 | R |
| 35 | A03 | H-07 | ISSUE; AGREED | `pnl_reconciliation.status`: VARIANCE is written outside the comment-listed set | SN-S056 | R |
| 36 | A03 | H-10 | ISSUE; AGREED | Comments, banners and defaults that differ from the DDL or from what the writers do | SN-S015, SN-S032, SN-S056 | A |
| 37 | A03 | H-13 | ISSUE; AGREED | `position_reconciliation` has no uniqueness per date and symbol; re-runs append, and two … | SN-S016 | R |
| 38 | A03 | H-17 | ISSUE; AGREED | Tables written but never read in non-test code | SN-S100 | A |
| 39 | A03 | P-01 | ISSUE; AGREED | `update_eod_squareoff_log_complete` does not signal a missing row, so the documented fallback … | EM-S041 | A |
| 40 | A03 | P-05 | ISSUE; AGREED | The TGT-retry flag writes have no status predicate and move `updated_at`, which the … | RC-S026 to RC-S028 | R |
| 41 | A03 | P-06 | ISSUE; AGREED | Order terminal and open sets differ from the order state machine's | RC-S067, SN-S021, SN-S030 | A |
| 42 | A03 | P-08 | UNKNOWN / NOT ESTABLISHED; UNKNOWN / NOT ESTABLISHED (no treatment) | UNKNOWN: `fail_recovery_trade` excludes PENDING_FILL while the recovery states and the other … | RC-S064 | A |
| 43 | A03 | P-11 | ISSUE; AGREED | Callers combine separately committed range calls; a stop between them leaves partial state, in … | RC-S011 to RC-S020 | A |
| 44 | A03 | P-28 | MATCH; FACT; HISTORICAL (AUDIT row; no AFR finding) | Reservation lookup / EOD11 (`docs/locked_decisions.yaml` L1530 to L1543, 2026-04-17): "the … | RC-S019 | A |
| 45 | A03 | P-39 | MATCH; FACT (AUDIT row; no AFR finding) | Orphan read for CHECK6 (FIX-B) / `reservation_id` added for the orphan auto-close release … | RC-S044 to RC-S046 | R |
| 46 | A03 | Q-05 | ISSUE; AGREED | `pnl_reconciliation` has two writers with different vocabularies; the later write replaces the … | SN-S042, SN-S056 | R |
| 47 | A03 | Q-14 | ISSUE; AGREED | Date filters and time stamps: eight `DATE()` filters against the store's own M-K1 rule, … | SN-S013, SN-S030 | A |
| 48 | A03 | Q-48 | MATCH; FACT (AUDIT row; no AFR finding) | SL reconciliation stamp / FIX-129 Item 26: stamp OK when the SL is live, SL_MISSING before … | RC-S048 | R |
| 49 | A03 | Q-49 | MATCH; FACT (AUDIT row; no AFR finding) | Closed P&L for a date / M-K1: CLOSED and CLOSED_MANUAL; date of `COALESCE(exit_time, … | SN-S041 | R |
| 50 | A03 | Q-50 | MATCH; FACT, INTERPRETATION (AUDIT row; no AFR finding) | EOD verdict upsert and status read / "INSERT OR REPLACE so a same-day re-run overwrites ... … | SN-S056, SN-S059 | R |
| 51 | A03 | R-02 | ISSUE; AGREED | Raw `trades` status writes without a from-state predicate: the trigger stops only terminal … | RC-S045 | A |
| 52 | A03 | R-03 | ISSUE; AGREED | `orders` CANCELLED writes without a terminal guard, beside guarded writes for the same … | SN-S021, RC-S067 | R |
| 53 | A03 | R-05 | ISSUE; AGREED | EOD broker-first sequences record a database failure after a successful broker action in three … | EM-S056, EM-S062 | R |
| 54 | A03 | R-06 | ISSUE; AGREED | The EOD CO-cancel marker row: a synthetic `order_id`, and status OPEN that nothing but the … | EM-S053, EM-S054 | R |
| 55 | A03 | R-07 | ISSUE; AGREED | Reconciler check 6 marks a trade FAILED without a from-state predicate and releases its … | RC-S045, RC-S046 | R |
| 56 | A03 | R-09 | ISSUE; AGREED | Order and trade status sets are copied as literals in the runtime raw SQL and differ between … | RC-S067, SN-S021, SN-S030, SN-S053 | A |
| 57 | A03 | U-01 | ISSUE; AGREED | `check_vm_state.py`: "read-only diagnostics only", but two modes mass-update `trades` and … | — | C |
| 58 | A03 | U-05 | ISSUE; AGREED | Order and trade status sets in this part's scripts differ from each other and from the … | SN-S013, SN-S021, SN-S030 | R |
| 59 | A03 | U-06 | ISSUE; AGREED | `eod_cleanup.py` step 3 deletes `smart_tgt_state` rows of trades that are not terminal | SN-S022 | R |
| 60 | A03 | U-20 | ISSUE; AGREED | W8 backfill: the undo receipt is written only after all per-row commits | SN-S071 | R |
| 61 | A03 | U-21 | ISSUE; AGREED | W8 backfill: `--revert-file` writes without `--commit` | SN-S071 | R |
| 62 | A03 | U-22 | ISSUE; AGREED | `eod_broker_reconcile.py`: two upserts in separate transactions; `persist` and `close` … | SN-S056, SN-S062 | A |
| 63 | A03 | U-23 | ISSUE; AGREED | `reconcile_positions.py`: a broker-fetch failure is not persisted although the schema provides … | SN-S015, SN-S016 | R |
| 64 | A03 | E-09 | ISSUE; AGREED | The MIS blocklist counts a learned block as persisted even when the persist failed | EM-S072 | R |
| 65 | A03 | J-30 | MATCH; FACT (AUDIT row; no AFR finding) | Backup retention categories and counts / keep 20 `pre_*`, 14 daily main, 14 daily analytics, … | SN-S071 | R |
| 66 | A04 | CL-12 | ISSUE; AGREED | The eleven script clients choose the account and its credentials by at least eight different … | SN-S010, SN-S040, SN-S052 | R |
| 67 | A04 | CL-17 | ISSUE; AGREED | No broker-adapter interface: the design's abstract `BrokerBase` was never built, and the … | SN-S012, SN-S053 | R |
| 68 | A04 | CL-29 | MATCH; FACT; INTERPRETATION (AUDIT row; no AFR finding) | The paper or live path, and so whether a client is built, in the three reconcile scripts … | SN-S010, SN-S040, SN-S052 | A |
| 69 | A04 | AU-01 | ISSUE; AGREED | `load_token` and `is_token_valid` against their contract: a non-UTF-8 file raises, non-object … | SN-S010 | A |
| 70 | A04 | OA-08 | ISSUE; AGREED | `place_order` marks the internal order FAILED on every SDK exception, timeouts included, while … | EM-S056, RC-S050 | A |
| 71 | A04 | OA-14 | ISSUE; AGREED | Tags at the chokepoint: the adapter's comment gives a 20-character limit and says matching is … | EM-S027, RC-S050 | A |
| 72 | A04 | OA-16 | ISSUE; AGREED | The protection band is opt-in at the chokepoint: only the MIS auto-square-off sends one, and … | SN-S090 | R |
| 73 | A04 | OA-20 | ISSUE; AGREED | `cancel_order` and `modify_order` report a refusal, a timeout, a lost connection, a rejected … | EM-S059, RC-S014 | R |
| 74 | A04 | RD-04 | ISSUE; AGREED | Response parsing outside any `try`: raw Python exceptions, neither translated nor logged by … | RC-S008 | A |
| 75 | A04 | RD-05 | ISSUE; AGREED | `get_positions` turns a `None` or unexpected response, and five other list reads a `None` one, … | EM-S049, EM-S060 | A |
| 76 | A04 | RD-06 | ISSUE; AGREED | `get_margins` turns an unexpected response, or an absent field, into 0.0 with no marker | RC-S059 | A |
| 77 | A04 | RD-07 | ISSUE; AGREED | `get_open_orders` keeps `OPEN` and `TRIGGER PENDING` only, while its own docstring and its … | RC-S044 | R |
| 78 | A04 | RD-08 | UNKNOWN / NOT ESTABLISHED; UNKNOWN / NOT ESTABLISHED (no treatment) | UNKNOWN: the order of the broker's order-history and trades lists, on which "the last element … | RC-S016 | R |
| 79 | A04 | RD-09 | ISSUE; AGREED | A field present with the value `None`: three conventions across the reads (the string "None", … | — | A |
| 80 | A04 | RD-12 | ISSUE; AGREED | `get_quote`: an absent price becomes 0.0 while absent optional fields become `None`, and some … | EM-S051, RC-S055 | A |
| 81 | A04 | RD-22 | MATCH; FACT; HISTORICAL (AUDIT row; no AFR finding) | `get_holdings`: translation and the carried-holdings design / docstring L968 to L971 … | SN-S095 | R |
| 82 | A04 | RD-31 | MATCH; FACT; UNKNOWN / NOT ESTABLISHED (AUDIT row; no AFR finding) | `get_all_orders`: translation of the whole book with the tag / docstring L1926 to L1939 … | RC-S064 | R |
| 83 | A04 | CS-02 | ISSUE; AGREED | A reconcile cycle ends at the positions, check-6 or G3 margins read on any failure other than … | RC-S008 | R |
| 84 | A04 | CS-04 | ISSUE; AGREED | Two callers decide an order's state from substrings of the cancel or modify `reason` text, … | RC-S014, RC-S050 | R |
| 85 | A04 | CS-08 | ISSUE; AGREED | `main.py` builds the reconciler without the order placer, so the in-flight recovery (the only … | RC-S064 | R |
| 86 | A04 | CS-10 | ISSUE; AGREED | The marketable-exit price is built in two ways for one gesture: the kill switch leaves the … | EM-S061, RC-S036 | R |
| 87 | A04 | CS-26 | MATCH (the A04 side); FACT (AUDIT row; no AFR finding) | Broker reads re-implemented outside the adapter (RD's handoff: the scripts and the pre-flight … | SN-S012, SN-S041, SN-S053 | R |
| 88 | A04 | RL-05 | ISSUE; AGREED | The historical closure: the `historical` bucket is the only one with no 429 freeze path, and … | — | C |
| 89 | A04 | RL-06 | ISSUE; AGREED | No request limit is shared across processes: nine script clients use no limiter, three scripts … | SN-S053 | A |
| 90 | A04 | MO-09 | ISSUE; AGREED | Rehydration's one-step bring-forward cannot reach OPEN, PARTIAL or TRIGGER_PENDING from … | RC-S071 | A |
| 91 | A04 | MO-11 | UNKNOWN / NOT ESTABLISHED; UNKNOWN / NOT ESTABLISHED (no treatment) | UNKNOWN: rehydration reloads rows of earlier days and synthetic rows (the EOD CO-cancel … | EM-S054, SN-S117 | R |
| 92 | A04 | MO-13 | ISSUE; AGREED | A failed or timed-out cancel is handled six different ways; on the two PARTIAL paths the order … | EM-S059, RC-S014 | A |
| 93 | A04 | MO-23 | ISSUE; AGREED | The state machine's texts: "Single source of truth" for a machine no component reads, "8" … | — | A |
| 94 | A04 | MO-25 | ISSUE; AGREED | Status vocabularies and sets across files: three vocabularies, four "broker open" sets with … | SN-S053, RC-S067 | R |
| 95 | A04 | PR-07 | ISSUE; AGREED | While `force_intraday_only` is on, `place_order` coerces every intent other than the exact … | EM-S056, RC-S050 | A |
| 96 | A04 | PR-09 | ISSUE; AGREED | Variety and product are never checked against each other: a Cover Order entry is resolved to … | EM-S052, EM-S056 | R |
| 97 | A04 | PR-12 | ISSUE; AGREED | `cancel_co_bracket`'s docstring says a raising `cancel_order` reaches end of day's generic … | EM-S053 | R |
| 98 | A04 | PR-13 | ISSUE; AGREED | A symbol's broker position is derived by at least four rules: the helper sums every row, end … | RC-S007, EM-S049, SN-S012 | R |
| 99 | A04 | CG-05 | ISSUE; AGREED | Every round trip is costed as a BUY at the entry and a SELL at the exit, so for a SHORT trade … | RC-S018, RC-S038 | A |
| 100 | A04 | CG-06 | ISSUE; AGREED | One calculator, three sources for its `product`: the normal exit path derives it from the … | RC-S015, RC-S018 | A |
| 101 | A04 | CG-07 | ISSUE; AGREED | The fail-open zero: a costing failure books `charges = 0.0` and a gross `pnl_delta`, as E4's … | — | A |
| 102 | A04 | CG-08 | ISSUE; AGREED | CHECK4 costs each partly closed slice as a full round trip, so the entry order's leg and its … | RC-S038, RC-S039 | A |
| 103 | A04 | CG-12 | ISSUE; AGREED | Tick rounding exists twice (the slippage module's helpers and … | EM-S061 | A |
| 104 | A04 | CG-15 | UNKNOWN / NOT ESTABLISHED; UNKNOWN / NOT ESTABLISHED (no treatment) | UNKNOWN: in Live every stored charge is an estimate from configured rates (on CHECK1, CHECK4 … | RC-S016 | A |
| 105 | A05 | DC-09 | UNKNOWN / NOT ESTABLISHED; UNKNOWN / NOT ESTABLISHED (no treatment) | UNKNOWN: whether the daily fetch was meant to cover symbols whose signals ended in another … | — | C |
| 106 | A05 | XC-04 | ISSUE; AGREED | Symbol text, `NSE:<symbol>` quote keys and the 0.05 tick fallback are each handled separately … | EM-S051, EM-S061 | A |
| 107 | A06 | EV-04 | ISSUE; AGREED | Placement timeout: a failing kill-switch call or `TIMEOUT` write sends the reservation to the … | RC-S064 | A |
| 108 | A06 | EV-08 | ISSUE; AGREED | A stop leaves rows `PROCESSING`, `PASSED`, `RESERVED` or parked; only earlier-day `PROCESSING` … | SN-S020 | R |
| 109 | A06 | EV-21 | MATCH (AUDIT row; no AFR finding) | Placement timeout, normal path (A04 CS-08's A06 side) / A-2 comment L1465 to L1477 (A-2 of … | RC-S064 | R |
| 110 | A06 | XA-01 | ISSUE (minor); AGREED | Which refusals leave a `signals` row, and the status names readers expect: the receiver's … | SN-S023 | A |
| 111 | A07 | SL-25 | ISSUE (latent, minor); Covered by A02 F-11's agreed treatment (no … | The officer mixes a state path anchored to the repository with strategy files and a seed read … | — | C |
| 112 | A07 | SR-06 | ISSUE, with a MATCH part; Covered by A06 EV-02's agreed treatment (no … | A failed store write is logged and swallowed, as SS5 and SS10 state; after a reject or skip … | SN-S020 | R |
| 113 | A07 | SR-20 | MATCH (AUDIT row; no AFR finding) | R1, the MIS learned-blocklist pre-drop (INH A04 PR-23) / the comments L74 to L77, L111 to … | EM-S073 | R |
| 114 | A07 | EG-02 | ISSUE; AGREED | The end-of-day clear (FIX-046) is not wired: `main.py` builds the end-of-day object without … | EM-S036, EM-S041 | R |
| 115 | A07 | RP-17 | MATCH (A07 side); FACT; INTERPRETATION (AUDIT row; no AFR finding) | Three deciders of the intraday product; the blocklist shared by the placer and the screener … | EM-S073 | R |
| 116 | A07 | XS-20 | MATCH (AUDIT row; no AFR finding) | How configuration reaches A07 code (Q9): the routes, the read times and the absence of other … | — | C |
| 117 | A08 | FC-03 | ISSUE (minor); AGREED | Nothing is ever removed from either cache: the fetcher's `_mem` and the zone cache's `_store` … | — | A |
| 118 | A08 | VO-34 | MATCH (A08 side) (AUDIT row; no AFR finding) | The table's readers: the prune (A03 U-10's A08 side), no A07 reader (A07 XS-12), and what the … | SN-S023 | R |
| 119 | A08 | RT-07 | ISSUE (latent); AGREED | Rehydration restores every row whatever its date or its signal's status: when no end-of-day … | EM-S041 | R |
| 120 | A08 | RT-08 | ISSUE (latent); AGREED | The end-of-day clear writes no status: the cleared signals keep `RETEST_WAITING` with no final … | EM-S041 | A |
| 121 | A08 | RT-09 | ISSUE (minor, latent), with a MATCH part; AGREED | The divert's and the monitor's bookkeeping: three separate writes after the memory insert, … | — | A |
| 122 | A08 | RT-14 | ISSUE (minor, latent); AGREED | The monitor writes its final rejections and its confirmation in the `RETEST_*` family, which … | SN-S023 | A |
| 123 | A08 | RT-33 | MATCH (AUDIT row; no AFR finding) | The end-of-day clear's wiring and reach, and the restart-recovery fire (A07 EG-02's A08 side) … | EM-S041, EM-S064 | R |
| 124 | A09 | PD-02 | ISSUE (minor), with MATCH parts; OPEN QUESTION | `DEFAULT_TICK`'s comment confines the constant to the case where "a caller has no cache wired … | EM-S061 | R |
| 125 | A09 | PD-05 | ISSUE (minor, latent); OPEN QUESTION | `marketable_limit_price`'s "Raises" omits the negative-buffer error, and its result is not … | EM-S061, RC-S036 | A |
| 126 | A09 | PD-14 | ISSUE (latent), with MATCH parts; OPEN QUESTION | Non-finite inputs: no A09-side function refuses a NaN or infinite price; `_derive_prices` … | — | A |
| 127 | A09 | PD-20 | MATCH (A09 side) (AUDIT row; no AFR finding) | The two default constants: `EMERGENCY_EXIT_BUFFER_PCT` and `DEFAULT_SL_LIMIT_OFFSET_PCT` … | EM-S061, RC-S055 | R |
| 128 | A09 | RE-22 | MATCH (AUDIT row; no AFR finding) | Check 7 (DAILY_LOSS): the net realized figure, the per-book percentage, a non-positive total, … | EM-S039, EM-S041 | R |
| 129 | A09 | FL-06 | ISSUE, with MATCH parts; OPEN QUESTION | `commit_to_used` is single-shot per reservation and treats a commit for an absent record as … | RC-S064 | A |
| 130 | A09 | FL-08 | ISSUE (minor at the baseline), with MATCH …; OPEN QUESTION | The three adopted-entry methods are unreached under the `main.py` wiring (the reconciler's … | RC-S064 | R |
| 131 | A09 | FL-09 | ISSUE, with MATCH parts and latent parts; OPEN QUESTION | `release_used` frees the committed margin of the caller's bucket and quantity, with no check … | RC-S019, RC-S046 | A |
| 132 | A09 | FL-10 | ISSUE, with MATCH parts; OPEN QUESTION | The post-trade daily-loss check runs its callback inside the capital lock: FIX-128's sequence … | EM-S039, EM-S040 | R |
| 133 | A09 | FL-12 | ISSUE, with a MATCH part; OPEN QUESTION | Reservations can stay held with no holder: after a violation in `reserve`, a failing status … | EM-S044 | A |
| 134 | A09 | FL-13 | ISSUE (latent); OPEN QUESTION | The unrealized MTM carries one freshness stamp for the whole map: a refresh that updates one … | RC-S063 | A |
| 135 | A09 | FL-16 | ISSUE; OPEN QUESTION | A03 P-11's A09 side: (1) after a stop or failure between CHECK1's claim and `release_used`, … | RC-S011 to RC-S020 | A |
| 136 | A09 | FL-19 | ISSUE (latent), with MATCH parts; OPEN QUESTION | Numeric inputs that the lifecycle does not validate: a NaN top-up would pass the `<= 0` test … | — | A |
| 137 | A09 | FL-29 | MATCH (A09 side) (AUDIT row; no AFR finding) | The ledger's balance columns on the lifecycle rows; the A09 side of A09-AP-58 / the schema … | SN-S057 | R |
| 138 | A09 | LR-01 | ISSUE, with MATCH parts; OPEN QUESTION | The live seed rests on M-C1's reading that broker `net` already contains today's realized P&L, … | RC-S059 | R |
| 139 | A09 | LR-04 | ISSUE, with a MATCH part; OPEN QUESTION | The intraday bucket at a mid-day restart: the carry is forced to 0.0, so under the premise … | RC-S060 | R |
| 140 | A09 | LR-05 | ISSUE; OPEN QUESTION | A replayed RESERVE-only record (an OPEN or PARTIAL trade whose chain has a RESERVE row and no … | — | A |
| 141 | A09 | LR-06 | ISSUE; OPEN QUESTION | Partial closes are invisible to the replay: an OPEN or PARTIAL trade's chain never shows its … | RC-S038 | A |
| 142 | A09 | LR-07 | ISSUE; OPEN QUESTION | The replay trusts the open-trade read: a trade returned twice (two ENTRY order rows, with no … | SN-S054 | A |
| 143 | A09 | LR-08 | ISSUE; OPEN QUESTION | A trade that the replay skips (no signal ID, no RESERVE row, no chain rows, or no product and … | RC-S026 | A |
| 144 | A09 | LR-09 | ISSUE (minor), with MATCH parts; OPEN QUESTION | What the ledger records against what the boot rebuilds: the replay's scope follows the later … | — | A |
| 145 | A09 | LR-14 | ISSUE, with a latent part; OPEN QUESTION | The DH4 counter counts LOG_ONLY events, not cycles, across three sources: three drifting … | RC-S043, RC-S061 | R |
| 146 | A09 | LR-17 | ISSUE; OPEN QUESTION | The carry fields are set only by the rehydrate and never reduced when a carried position … | RC-S066 | A |
| 147 | A09 | LR-20 | pointer to FL-10 (A09 AUDIT 9.3); no classification of its own; no AFR finding | a pointer to FL-10 (A09 AUDIT 9.3) | EM-S039 | R |
| 148 | A09 | GA-02 | UNKNOWN / NOT ESTABLISHED; no treatment | UNKNOWN: the governor's measure of a strategy's day (today's gross P&L of the trades whose … | — | A |
| 149 | A10 | AE-36 | ISSUE; OPEN QUESTION | The FIX-073 cut-off (15:15) now lies after the primary MIS square-off (15:09): its stated … | EM-S001, EM-S004 | R |
| 150 | A10 | AS-02 | ISSUE; OPEN QUESTION | Exceptions that are not `BrokerError` subclasses (an unknown protocol's `ValueError`, the … | — | A |
| 151 | A10 | AS-07 | ISSUE, with MATCH parts; OPEN QUESTION | The only durable record before submission is the trades row: the entry `orders` row is written … | RC-S064 | A |
| 152 | A10 | AS-08 | ISSUE, with MATCH and UNKNOWN parts; OPEN QUESTION | `_handle_placement_failure`: the "ORDER REJECTED" alert runs before the broker cancel, against … | — | A |
| 153 | A10 | AL-01 | ISSUE, with a MATCH part; OPEN QUESTION | Events that find no fill-map entry are dropped by all three handlers with no log, alert or … | RC-S071 | A |
| 154 | A10 | AL-02 | ISSUE; OPEN QUESTION | A failed fill-timeout cancel (route R5) reaches A10 as a zero-fill FAILED: A10 releases the … | RC-S045 | A |
| 155 | A10 | AL-03 | ISSUE; OPEN QUESTION | A failed first-PARTIAL or stuck-partial cancel (routes R3 and R4) publishes nothing: A10 keeps … | EM-S045 | A |
| 156 | A10 | AX-01 | ISSUE, with MATCH parts; OPEN QUESTION | The placement-timeout route: no retry and the kept reservation follow the later A2 design … | RC-S064 | R |

## 6. AUDIT records whose Owner text names A12 with no owner-row handoff (D-61 D4 (c))

- HO-S050 FACT: the table lists the 53 lines of count step C4 (51 records and 2 section-level lines), with the record's heading, what the Owner text names A12 for, the A12 statements and the disposition. These records were not handed to A12 in an owner row; the Owner text names A12 as a consumer, caller or co-owner. They keep their topic's classification and status.

| # | Topic | Record | Heading (short) | A12 named for | A12 side | Disp. |
|---|---|---|---|---|---|---|
| 1 | A01 | (no ID) | 12. Coverage gaps | section 12: the MIS and EOD pollers; what the second reconcile can change | EM-S013, EM-S038, RC-S003, RC-S006 | R |
| 2 | A02 | L-18 | UNKNOWN: whether `5f75c9b` and the 03-Sep MIS values were ever in … | the consumers of the MIS values | EM-S001, EM-S008, EM-S009 | R |
| 3 | A02 | K-15 | 33 notifier call sites ignore the YAML alert settings | a caller of the notifier | EM-S032, EM-S033, SN-S033, SN-S051 | A |
| 4 | A02 | K-32 | `broker_limits.yaml`: the 429 sequence and the connect timeout are … | a script owner | SN-S010, SN-S040, SN-S052 | A |
| 5 | A03 | H-04 | "Immutable" and "Append-only" tables are updated and deleted by their … | the end-of-day clean-up | SN-S022, SN-S023 | A |
| 6 | A03 | H-09 | The terminal-state trigger covers status UPDATEs only, while its … | the transitions | RC-S013, RC-S038 | A |
| 7 | A03 | H-11 | Time stamps are stored in five forms against the header's single … | a reader and writer of time stamps | SN-S013, SN-S024 | A |
| 8 | A03 | P-03 | `set_trade_closure_axes`: a row guard is described, a per-column … | CHECK1 and the backfill script | RC-S017, SN-S070 | R |
| 9 | A03 | P-04 | UNKNOWN: `record_manual_close_financials` stamps `updated_at` with a … | CHECK1 | RC-S018 | R |
| 10 | A03 | P-09 | ENTRY-leg multiplicity: the sources disagree and the methods resolve … | a consumer of the ENTRY join | RC-S015, RC-S019 | A |
| 11 | A03 | P-10 | Docstrings and comments of the range that differ from the code | the CHECK1 log text | RC-S013 | A |
| 12 | A03 | Q-03 | `system_events` vocabulary: two required types are never written, two … | recovery (event types) | EM-S064 | A |
| 13 | A03 | Q-09 | Status setters without a from-state predicate or a match check (GTT, … | the order reconciliation status (CHECK9) | RC-S047, RC-S048 | A |
| 14 | A03 | Q-22 | Eight methods without a non-test caller, two of them with docstrings … | the reconciliation readers | SN-S056, SN-S059 | A |
| 15 | A03 | R-01 | OrderManager is documented as the owner of all `trades` and `orders` … | its raw writers | RC-S013, RC-S038, EM-S062, SN-S021 | A |
| 16 | A03 | R-12 | `DATE()` on IST-offset text in the runtime raw SQL yields the UTC date | owner (EOD `_human_order_symbols_for_date`) | EM-S063 | A |
| 17 | A03 | U-04 | `eod_cleanup.py` step 2: the dry-run count uses a wider predicate … | owner of the script | SN-S021 | R |
| 18 | A03 | U-07 | `eod_cleanup.py` step 2 stamps `orders.updated_at` with host-local … | owner of the script | SN-S024 | R |
| 19 | A03 | U-08 | `eod_cleanup.py` step 4: the capital-safety guard covers `trades` only | the prune rule | SN-S023 | R |
| 20 | A03 | U-09 | `eod_cleanup.py`: retention and date inputs are not validated before … | owner | SN-S023 | A |
| 21 | A03 | U-10 | `eod_cleanup.py`: the docstring and a comment describe a 7-day prune … | owner | SN-S023 | R |
| 22 | A03 | U-17 | Dry runs documented as writing nothing to the database record a … | a script owner | SN-S004 | A |
| 23 | A03 | U-18 | Other dry runs also record heartbeats | a script owner | SN-S004 | A |
| 24 | A03 | G-12 | Other final files written in place: candle CSV, W8 receipt, cron job … | the W8 receipt | SN-S071 | R |
| 25 | A03 | G-23 | Host-clock dates in file names and marker checks, against the single … | a writer of dated file names | SN-S071 | A |
| 26 | A03 | G-29 | UNKNOWN: retention of `data_store/` script families with no clean-up | a script family with no clean-up | SN-S071 | A |
| 27 | A04 | AU-05 | Eight scripts read the token file themselves, outside `load_token` … | a script owner; none of the eight scripts is A12's | SN-S010 | C |
| 28 | A04 | RD-35 | The `get_open_orders` docstring states CHECK 6's purpose as the … | CHECK 6 | RC-S044 | R |
| 29 | A04 | CS-03 | The callers answer the same adapter exception classes in different … | its exception handlers | RC-S005, RC-S008, RC-S010, EM-S017 | A |
| 30 | A04 | MO-24 | EXPIRED: OM1 says the monitor handles it, and the state machine and … | its set of final statuses | RC-S014, RC-S067 | R |
| 31 | A04 | PR-05 | The resolver's reverse lookup (PR5, "used by order_reconciler") has … | the reconciler's use | RC-S015 | R |
| 32 | A04 | PR-08 | One order, two resolutions: the adapter resolves the coerced intent … | the reconciler's exit rows | RC-S036, RC-S050 | A |
| 33 | A04 | PR-14 | UNKNOWN: what a successful CO bracket cancel establishes about the … | a caller of the CO cancel | EM-S053, EM-S054 | A |
| 34 | A07 | EG-05 | Rehydration restores every `gate_state` row whatever its signal's … | the unwired clear (EG-02) | EM-S036, EM-S041 | R |
| 35 | A08 | RT-21 | Runtime facts of the V2 retest path that do not survive: whether the … | point (8): the EOD fire and parked candidates (runtime) | EM-S041 | A |
| 36 | A09 | PD-04 | `calc_sl_limit_price`'s "Always > 0 for a positive trigger" fails for … | a caller of the helpers | RC-S055 | A |
| 37 | A09 | RE-11 | The "active" set's exclusions at the A09 checks (A03 P-07's and … | routes that leave PENDING and UNKNOWN_IN_FLIGHT trades | RC-S044, RC-S064 | A |
| 38 | A09 | (no ID) | 8.1 Scope and method | section 8.1: A12 code read at the interface; the recovery wiring | RC-S064 | R |
| 39 | A09 | LR-02 | The seed and the 09:15 sync accept any broker figure: no guard for a … | G3's zero guard | RC-S059 | A |
| 40 | A09 | LR-15 | The event's payload and the handler's use of it: the three escalating … | the reconciler's publishers | RC-S043 | R |
| 41 | A11 | RQ-04 | The TGT-retry flag writes have no status predicate and move … | the stuck-EXITING reader | RC-S026 to RC-S028 | R |
| 42 | A11 | RQ-50 | After an accepted emergency order, a failure in the persist, … | stuck-EXITING recovery and CHECK1 | RC-S011, RC-S026 | A |
| 43 | A11 | XF-38 | Runtime facts of the structure-exit and exit-fill paths that static … | runtime facts on its side | — | A |
| 44 | A11 | GT-06 | No lock is shared by the fill path, the exit retry, the monitor and … | the reconciler's thread and lock | RC-S005, RC-S070 | A |
| 45 | A11 | GT-14 | The GTT close's exit price is the last same-symbol, same-side fill of … | CHECK1's exit-price resolution | RC-S016 | R |
| 46 | A11 | GT-17 | The GTT route writes neither closure axis although the closure … | closure classification, the contract's writer | RC-S017, RC-S024, INV-S022 | A |
| 47 | A11 | GT-23 | Adoption binds a broker GTT to a trade by symbol, as designed, but … | the prepass's call site | RC-S006 | R |
| 48 | A11 | GT-25 | An exception inside a monitor pass abandons the remaining rows and … | the callers' handling | RC-S006, RC-S008 | A |
| 49 | A11 | SH-05 | A failed close keeps the inning "for reconciler recovery", which no … | the reconciler named in a text; no innings code | — | C |
| 50 | A11 | LC-02 | No per-trade lock or in-flight exit marker is shared by the A11 exit … | G5b and the reconciler | RC-S052 to RC-S056, RC-S070 | A |
| 51 | A11 | LC-03 | On every A11 placement the broker call precedes the local record, so … | the reconciler's orphan handling | RC-S030 to RC-S034 | A |
| 52 | A11 | LC-06 | The shutdown routine stops the A11 managers and the reconciler before … | its workers at shutdown | — | A |
| 53 | A11 | LC-08 | The final handlers of the A11 escaping-exception routes write log … | ORC's comment on relayed CRITICAL lines | — | A |

## 7. Open Issues Register entries that name A12

- HO-S060 FACT: the first table lists the 34 entries whose Owner field names A12 (count step C5), with the AUDIT item, the question's first clause, the recorded status and treatment, the A12 statements and the disposition. Each entry stays as recorded: an OPEN QUESTION of history is not answered by the A12 STUDY, and an agreed treatment is not reopened. The second table lists the 19 entries that name A12 in other fields, as context, with the nearest A12 statement.

| # | Entry | AUDIT item | Question (short) | Status | A12 side | Disp. |
|---|---|---|---|---|---|---|
| 1 | A01-13 | C23 (R17, remaining part) | Were the helper threads meant to follow special sessions (13a), and was the … | history OPEN QUESTION; treatment AGREED | EM-S007, EM-S045, EM-S048 | A |
| 2 | A01-18 | C35 (R11) | How were weekend or evening special sessions (for example Muhurat trading) … | history OPEN QUESTION; treatment AGREED | EM-S007, EM-S038 | A |
| 3 | A01-19 | C41 (R24) | Was the kill check meant to cover the second synchronous reconcile? | history OPEN QUESTION; treatment AGREED | RC-S003 | A |
| 4 | A02-11 | K-07 (the SL-offset part) | Was the crash-recovery path's fixed stop-loss limit offset (the constant … | history OPEN QUESTION; treatment AGREED in part | RC-S055 | A |
| 5 | A03-06 | P-04 | Was "last updated" (`updated_at`) of a manually closed trade's exit figures … | history OPEN QUESTION; treatment AGREED in part | RC-S018 | A |
| 6 | A03-10 | D-09 | where were heartbeats of a `--db` run meant to be written? A: To the live … | history OPEN QUESTION; treatment AGREED in part | SN-S004 | A |
| 7 | A03-12 | U-01 | were `--cleanup-pending` and `--cleanup-orders` meant to stay as operator … | history OPEN QUESTION; treatment AGREED in part | — | C |
| 8 | A03-16 | H-04 | were these statements meant to be enforced by the database (no update or delete … | history OPEN QUESTION; treatment AGREED in part | SN-S022, SN-S023 | A |
| 9 | A03-17 | H-06, H-07, H-08, H-10 | were the comment-listed status values meant to be enforced by the database (a … | history OPEN QUESTION; treatment AGREED in part | SN-S014, SN-S032, SN-S042, SN-S056 | A |
| 10 | A03-20 | H-13 | was there meant to be one position/reconciliation result per date and symbol, … | history OPEN QUESTION; treatment AGREED in part | SN-S016 | R |
| 11 | A03-21 | H-33 | was the `DEFAULT 'COMPLETE'` intended? A: Yes (for example, for single-shot … | history OPEN QUESTION; treatment AGREED in part | EM-S041, EM-S064 | A |
| 12 | A03-22 | P-01 | was the completion update meant to signal a missing row so that the fallback … | history OPEN QUESTION; treatment AGREED in part | EM-S041 | A |
| 13 | A03-28 | P-03 | which guard was intended? A: The row guard, as the docstring says (write only … | history OPEN QUESTION; treatment AGREED in part | RC-S017 | A |
| 14 | A03-29 | P-03 (a part derived from that AUDIT … | was this write meant to stamp `updated_at`? A: Yes, like the other writes. B: … | history OPEN QUESTION; treatment AGREED in part | RC-S017 | A |
| 15 | A03-30 | R-02 | were these unchecked writes meant to differ from the checked ones? A: No; every … | history OPEN QUESTION; treatment AGREED in part | RC-S045, EM-S062 | A |
| 16 | A03-31 | R-03 | were the end-of-day CANCELLED writes meant to be guarded in the same way? A: … | history OPEN QUESTION; treatment AGREED in part | SN-S021, RC-S067 | A |
| 17 | A03-34 | P-06, R-09, P-36 | were these different lists meant to differ? A: No; all were meant to follow the … | history OPEN QUESTION; treatment AGREED in part | RC-S014, RC-S067, SN-S021, SN-S030 | A |
| 18 | A03-35 | P-08 | was PENDING_FILL meant to be left out of `fail_recovery_trade`? A: Yes (left to … | history OPEN QUESTION; treatment AGREED in part | RC-S064 | A |
| 19 | A03-36 | H-16, Q-22 | was this meant to be wired later, or dropped? A: Kept, to be wired later. B: … | history OPEN QUESTION; treatment AGREED in part | — | C |
| 20 | A03-37 | Q-22, P-21 | were these methods kept as planned interface, or left over? For (a): A: Kept, … | history OPEN QUESTION; treatment AGREED in part | SN-S056 | A |
| 21 | A03-39 | H-07, Q-05 | which values were intended? A: The current writer's (OK, VARIANCE). B: The … | history OPEN QUESTION; treatment not asked | SN-S042, SN-S056 | A |
| 22 | A03-40 | H-06 | was PENDING meant to be one of the values? A: Yes (three values). B: No (two … | history OPEN QUESTION; treatment AGREED in part | SN-S032 | R |
| 23 | A03-44 | D-14 | was the end-of-day caller meant to pass the live feed, so that the FIX-088 … | history OPEN QUESTION; treatment AGREED in part | EM-S041 | A |
| 24 | A03-46 | G-29 | what retention was intended for (a) the evidence backup copies (one copy of … | history OPEN QUESTION; treatment not asked | SN-S071 | A |
| 25 | A04-16 | OA-08 | When a placement timed out, so that it was not known whether the broker had … | history OPEN QUESTION; treatment AGREED in part | RC-S050, RC-S064 | A |
| 26 | A04-17 | OA-16, OA-15 related | Was the protected-MARKET band (commit `8f9afe0`, 10-Sep-2026) meant to stay … | history OPEN QUESTION; treatment AGREED in part | EM-S027, EM-S056, SN-S090, SN-S091 | A |
| 27 | A04-19 | RD-07 | Were broker statuses that are not final, other than "OPEN" and "TRIGGER … | history OPEN QUESTION; treatment AGREED in part | RC-S044, SN-S053 | A |
| 28 | A04-20 | RD-05, RD-06 | When the broker returned a response of an unexpected shape, was the adapter … | history OPEN QUESTION; treatment AGREED in part | EM-S049, RC-S059 | A |
| 29 | A04-25 | MO-13 | When a cancel failed because the broker call timed out (not because the broker … | history OPEN QUESTION; treatment AGREED in part | EM-S024, RC-S014 | A |
| 30 | A04-28 | RL-06 | Were the scripts that call the broker with the same account outside the trading … | history OPEN QUESTION; treatment AGREED in part | SN-S012, SN-S041, SN-S053 | A |
| 31 | A04-34 | CG-05 | Was the calculator's convention (a BUY at the entry price and a SELL at the … | history OPEN QUESTION; treatment AGREED in part | RC-S018 | A |
| 32 | A04-36 | CG-08 | CHECK4 charges each partly closed slice a full round trip, entry leg included. … | history OPEN QUESTION; treatment AGREED in part | RC-S038 | A |
| 33 | A04-37 | PR-05 | Was `ProductResolver.intent_for` meant to replace the literal … | history OPEN QUESTION; treatment AGREED in part | RC-S015 | A |
| 34 | A05-07 | DC-09, part a | Was the daily stock-candle fetch meant to include symbols whose signals ended … | history OPEN QUESTION; treatment AGREED in part | — | C |

Entries that name A12 outside the Owner field (context only):

| # | Entry | Title (short) | Status | Nearest A12 statement |
|---|---|---|---|---|
| 1 | A01-14 | C25, W-04 (R13, narrowed) | history OPEN QUESTION; treatment AGREED in part | SN-S113 |
| 2 | A09-11 | A12: A delivery position sold before startup (LR-17) | KNOWN DEFECT reading OPEN QUESTION | RC-S066 (label only) |
| 3 | A10-02 | Batch 1, item 2: the 15:15 cut-off after the 15:09 MIS … | history OPEN QUESTION; treatment OPEN QUESTION | EM-S001, EM-S004, SN-S080 |
| 4 | A10-24 | Batch 5, item 2: what the entry's order record stores … | history not asked; treatment OPEN QUESTION | — |
| 5 | A10-27 | Batch 5, item 5: an order whose sending timed out is never … | history OPEN QUESTION; treatment OPEN QUESTION | RC-S064 |
| 6 | A10-34 | Batch 7, item 3: a refused cancel of a partly filled entry … | history OPEN QUESTION; treatment OPEN QUESTION | EM-S045 |
| 7 | A11-02 | Batch B00, item 2: a delivery trade lost from the … | OPEN FOR RAMA | RC-S066 |
| 8 | A11-03 | Batch B00, item 3: exits that A12 places, and who follows … | OPEN FOR RAMA | RC-S071 |
| 9 | A11-19 | Batch B04, D-05: whether the exit retry queue was meant to … | history OPEN QUESTION | RC-S052 |
| 10 | A11-31 | Batch B09, AU4-Q1: whether the structure exit's flatten was … | history OPEN QUESTION | RC-S028 |
| 11 | A11-53 | Batch B20, AU7-Q1: whether the "exiting" mark was meant to … | history OPEN QUESTION | RC-S026 to RC-S028 |
| 12 | A11-54 | Batch B20, AU7-Q2: whether the exit paths were meant to … | history OPEN QUESTION | RC-S070 |
| 13 | A11-56 | Batch B20, AU7-Q4: whether an entry that fills after a … | history OPEN QUESTION | RC-S052, RC-S064 |
| 14 | A11-58 | Batch B20, AU7-Q5: whether failures written only to the log … | history OPEN QUESTION | — |
| 15 | A11-59 | Batch B21, AU7-Q6: whether a target retry that finds no … | history OPEN QUESTION | RC-S065 |
| 16 | A11-60 | Batch B21, AU7-Q7: which quantity an exit or a new stop was … | history OPEN QUESTION | RC-S038, RC-S053 |
| 17 | A11-61 | Batch B21, AU7-Q8: whether a delivery trade closed by a … | history OPEN QUESTION | — |
| 18 | A11-64 | Batch B22, item A3: The wording of an item Rama answered … | OPEN (records; no R1 or R2 decision) | RC-S071 |
| 19 | A11-68 | Batch B22, item A7: Legacy texts with stale or wrong … | OPEN (records; no R1 or R2 decision) | INV-S022 |

## 8. Notes on particular items

- HO-S070 FACT: several A03 and A04 records already raised mechanisms that the SN and RC files re-read at `970aabf3` (A03 H-06, H-07, H-13, Q-05, U-04, U-06, U-07, U-10, U-20, U-21, U-23; A04 OA-16, RD-07, RD-35); they are marked R with the re-reading statements and keep their original classification.
- HO-S071 FACT: A04 CG-08 and OIR A04-36 (CHECK4 charges each closed slice a full round trip, entry leg included) agree with RC-S038 as read at `970aabf3` (`round_trip_costs_or_zero` for the slice, L2457-2467); CHECK4 writes no financials on the `trades` row.
- HO-S072 FACT: A09 LR-20's owner-row entry is a pointer to FL-10 (A09 AUDIT 9.3); A09 GA-02's classification is written from its Audit Findings Register row ("UNKNOWN / NOT ESTABLISHED; no treatment"), whose escaped pipes shift the row's columns for a script.
- HO-S073 FACT: A04 AU-05 names A12 among the owners of eight scripts that read the token file themselves; none of the eight is an A12 script (C). A12's own script reads of the credentials are A04 AU-01's subject (SN-S010, SN-S040, SN-S052).
- HO-S074 FACT: A11 SH-05 names the reconciler in a text; ORC has no innings code (C).

## 9. UNKNOWN / NOT ESTABLISHED

- HO-U01: which inherited mechanisms acted on which days: no live runtime evidence survives in the baseline; the paper-mode crash-test reports are HISTORICAL (INV-S015, SN-S085); every runtime part of an inherited item stays as its owner recorded it (A11-U-05 included).
- HO-U02: whether the restart route of HO-S010 occurred (OIR A11-64; EM-U05).

## 10. Points for the AUDIT and for Rama

- HO-P01 OPEN FOR RAMA (records; HO-S006): D-61 D4 (b) gives 20 entries that mention A12 only in other fields; the count is 19 (18 naming the topic, 1 label-only), the opening having included A08-36. Choice for Rama at the STUDY commit: a records note in the Decision Register correcting the figure, or D-61 left as written with this ledger's count as the working figure. Claude's suggestion: a one-line records note, since D-61 is an approved decision and is not changed silently (D-13).
- HO-P02: the AUDIT examines on the A12 side the restart route of lead 2 (HO-S010): which A12 rows are rebuilt into A11's fill map after a restart, and how a trade they close is classified.
- HO-P03: the AUDIT examines the A12 side of every item marked A: 80 owner-row entries (section 5), 33 Owner-text records (section 6) and 29 Open Issues Register owner entries (section 7), with the six A rows of section 4; items marked R are carried into the AUDIT by their re-reading statements; items marked C are not examined further unless the AUDIT finds A12 code that carries them.
- HO-P04: leads 6 and 7 stay unresolved (OPEN FOR RAMA under OIR A11-03; UNKNOWN under A11-U-05); the AUDIT records any new fact against them without resolving either by inference (direction, section 4).
