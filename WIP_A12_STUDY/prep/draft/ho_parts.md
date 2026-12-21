# A12 evidence: prior-topic handoffs ledger

**Status:** DRAFT — Claude's A12 STUDY fieldwork (D-61, M2); not checked; not reviewed by ChatGPT; not approved.
**Date:** 2026-12-21
**Revision history:** First version, 2026-12-21: written by Claude from the approved project records and the A12 evidence files (D-61 D1 and D4, method M2).
**Purpose and scope:** The inherited-items ledger of D-61 D4: (a) the 156 entries of the A12 owner rows of the approved A01 to A10 records and the 7 rows under "Owner topic A12" in the A11 AUDIT's section 13.1, with the seven A11 leads of the direction (section 4) and the fourteen handoff points that the seventh row names; (b) the 34 Open Issues Register entries whose Owner field names A12, with the entries that name A12 only in other fields listed as context; (c) the AUDIT records of A01 to A11 whose Owner text names A12 with no owner-row handoff. For each item the ledger gives the A12 statement that reads its A12 side and a disposition. Each item keeps its original owner, ID, classification, status and treatment; A12 records its own side only, and nothing here changes, closes or re-classifies an item. Statement IDs HO-S001 onward.
**Source:** algocore_system `main` at `0d819dcec6f03fea1e6adb5a56dc632675e055bb` (written `0d819dc`): the topic records, AUDITs and STUDY evidence of A01 to A11, the Audit Findings Register, the Open Issues Register and the Decision Register, read only on 21-Dec-2026; the A12 evidence files (EM, RC, SN, INV) for the pointers; for the seven leads, trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (written `970aabf`), read from the local read-only clone as stated in those files. Counts are the output of read-only counting scripts run on 21-Dec-2026 (lesson L-04); each count names its step.
**Related documents:** the A12 STUDY (`A12_STUDY_2026-12-21.md`); the other A12 evidence files; the Decision Register, D-13, D-61; the Open Issues Register; the Audit Findings Register; the A01 to A10 RECONCILED TOPIC RECORDS (A12 owner rows); the A11 AUDIT, section 13.1, and the A11 RECONCILED TOPIC RECORD, section 15.3; the A11 STUDY evidence `A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md` (P7-S044); the investigation direction for A12, section 4.

## 0. Conventions

- Labels and boundaries as in `A12_SESSION_CLOSE_EOD_AND_MIS_SQUAREOFF_2026-12-21.md`, section 0. A12 statements are cited by ID: EM (in-process close), RC (reconciler and closure classification), SN (scripts, report chain, force close, next session), INV (inventory).
- Disposition of an item on the A12 side: **R** — the cited A12 statements re-read the same mechanism on the A12 side at `970aabf`; **A** — the A12 side is examined in the AUDIT (the pointer names the nearest A12 statement; "—" where no STUDY statement covers it yet); **C** — context only: no code in the 13 A12 files carries the item's mechanism. A disposition is A12's working note only; the item's original classification, status and treatment stand as recorded.
- "Original classification; status" is copied from the Audit Findings Register row of the item where one exists, otherwise from the topic AUDIT's table row ("AUDIT row (no AFR finding)"), shortened to its first clause.
- Short texts in the tables are first clauses of the recorded wording, cut at a word boundary and marked "…"; the record named in the row is the authority.

## 1. Counts

- HO-S001 FACT (count step C3, owner rows): a read-only script read the row whose first cell is "A12" in the owner-row table of each approved A01 to A10 RECONCILED TOPIC RECORD, split it into item IDs (expanding "X-nn to X-mm" ranges and keeping A01's C23 whole and its parts (e) and (g) as two entries), and looked up each item in the Audit Findings Register. Output: "ITEMS 156; FOUND IN AFR 135; NOT FOUND 21"; per topic A01 20, A02 11, A03 34, A04 39, A05 2, A06 4, A07 6, A08 7, A09 25, A10 8. The totals agree with D-61 D4 (a). For the 21 items with no Audit Findings Register row the classification and finding were taken from the topic AUDIT's table row.
- HO-S002 FACT (count step C3b): the table of section 5 was generated from that output and Claude's mapping of each item to A12 statements; the generator reported "ROWS 156; MISSING MAP 0; R 70 A 79 C 7".
- HO-S003 FACT (count step C3c): the A11 AUDIT's section 13.1, sub-heading "Owner topic A12", holds 7 table rows whose first cell begins "A12" (count of such rows between that sub-heading and the next); they are the 7 rows of D-61 D4 (a) and are tabled in section 4.
- HO-S004 FACT (count step C4, Owner text): a read-only script read every line of the eleven A01 to A11 AUDITs that is a bullet or bold "Owner…:" line containing the token "A12", attributed it to the record ID of the nearest preceding heading, and marked it covered when that ID is in the topic's A12 owner row (A01 to A10) or is cited in the A11 rows of HO-S003. Output: "OWNER LINES NAMING A12 214; COVERED BY OWNER ROW / 13.1 161; NOT COVERED 53 (53 distinct topic+ID)". The 53 are 51 records and 2 section-level lines (A01 "12. Coverage gaps"; A09 "8.1 Scope and method"). Per topic: A01 1, A02 3, A03 22, A04 7, A05 0, A06 0, A07 1, A08 1, A09 5, A10 0, A11 13. These are the records of D-61 D4 (c), tabled in section 6; the generator reported "OWNER-TEXT ROWS 53; MISSING MAP 0; R 17 A 33 C 3".
- HO-S005 FACT (count step C5, Open Issues Register): a read-only script split the register at its "### <ID> — " headings (an entry ends at the next "## " or "### " heading) and classed an entry OWNER when its "Owner" row contains the token "A12", MENTION when another line or the title does. Output: "ENTRIES 491; OWNER 34; MENTION 19"; of the 19, "MENTION TOPIC 18; MENTION LABEL-ONLY 1: A09-11" (A09-11 uses "A12" only as the label of item A12 of A09's batch 1: its title "A12: A delivery position sold before startup (LR-17)" and "item A12" in its Resolution). The 34 owner entries are those of D-61 D4 (b) by ID; the generator of section 7 reported "OIR OWNER ROWS 34; MENTION ROWS 19; MISSING MAP 0; R 2 A 29 C 3".
- HO-S006 FACT (records observation): D-61 D4 (b) says "the 20 entries that mention A12 only in other fields". Count step C5 gives 19 such entries, 18 of which name topic A12. The opening's count of 20 included A08-36: that entry names no A12 (its Owner row reads "Rama answers; Claude records. Topic: A08 (records); D-21 and D-12 unchanged."); the A12 matches counted with it lie after the entry's end, in the "## A09" section's introduction and summary table. OPEN FOR RAMA (records): HO-P01. No register is changed by this file.
- HO-S007 FACT: items in the ledger: 156 owner-row entries, 7 A11 section 13.1 rows, 7 leads, 53 Owner-text records (51 records and 2 section-level lines) and 34 Open Issues Register owner entries; the 19 mention entries are context. The fourteen handoff points (section 3) are the content of the seventh A11 row and are not counted again.

## 2. The seven A11 leads (direction, section 4)

Marks as the direction asks: re-proved, not found, not reachable or unresolved. The A12 path, conditions and effects are those of the cited statements at `970aabf`.

| # | Lead (direction wording, shortened) | Mark | A12 path and conditions | Effect | Depends on | Label | Statements |
|---|---|---|---|---|---|---|---|
| 1 | A11 XF-09: an A11 flatten fill may leave a trade EXITING until A12's stuck-EXITING check | re-proved | `_check_stuck_exiting` (ORC L1500-1551), run only when positions were read; trades EXITING whose `updated_at` is at or before now minus the configured timeout (30 minutes); symbol absent or quantity 0 at the broker → CHECK1; held → reverted to OPEN | the trade is finalised as CLOSED_MANUAL no earlier than 30 minutes after its last update, and only while the broker shows the symbol flat | A11 (the EXITING write), A03 (the selection), A04 (the position read) | INTERPRETATION on FACTs | RC-S026, RC-S027, RC-S028 |
| 2 | A11 LC-11: exits placed by A12 may not close the A11-side trade until CHECK1 marks it CLOSED_MANUAL | re-proved (same process) | EOD exits are tracked with leg 'EOD' (EM-S056); MIS and residual exits are untracked (EM-S029, EM-S060, EM-S061); the local trade stays OPEN or PARTIAL until CHECK1 finds the broker symbol gone | close as CLOSED_MANUAL with `exit_reason` MANUAL; `closure_source` OWN_EOD only for a COMPLETE or broker-named 'EOD' row, otherwise EXTERNAL_UNATTRIBUTED | A10 and A11 (the fill handler), A04 (the order monitor), A03 | INTERPRETATION on FACTs | RC-S011, RC-S013, RC-S020, RC-S022, RC-S023, RC-S071 |
| 3 | A11 LC-11: CHECK4's partial close may leave the trade with a stop-loss only | re-proved | CHECK4 (ORC L2351-2541) on broker quantity below local: compare-and-set of `qty_filled`, then always the SL and TGT cancel; no TGT flag; G5b places an SL only, on a later cycle | SL only after a partial close; neither leg between the cancel and the next G5b | A11 (the target side), A03 | INTERPRETATION on FACTs | RC-S038, RC-S039, RC-S040, RC-S057 |
| 4 | A11 LC-09: CHECK9's cascade guard may count only MARKET 'EOD' rows | re-proved | CHECK9 (ORC L2774-2961): after a naked confirmation, no new exit only when an 'EOD' row with order type MARKET and status PENDING, SUBMITTED or OPEN exists (FIX-155, L2884-2898); the soft kill follows on every detection | an 'EOD' row stored as LIMIT (EOD's 15:17 first phase; A11's emergency exit with an LTP) does not stop a second exit | A11 (the emergency-exit row), A13 (the soft kill) | INTERPRETATION on FACTs | RC-S047, RC-S048, RC-S049, EM-S051 |
| 5 | A delivery or CNC trade may reach target-only placement through A12's writers | (a) not reachable; (b) re-proved as a path | (a) the in-flight recovery's `mark_needs_tgt_retry` (ORC L4461) runs only when `order_placer` is set, which the committed wiring never does; (b) G5b writes an SL `orders` row for any OPEN or PARTIAL trade with no ACTIVE `gtt_state` row, a delivery trade included | (b) gives such a trade the SL row that A11's target-only route needs for its first guard | A11 (GTT state, the target retry), A01 (the wiring), A10 (A10 STUDY 6.2) | INTERPRETATION on FACTs; occurrence UNKNOWN / NOT ESTABLISHED (RC-U03) | RC-S052, RC-S055, RC-S064, RC-S065 |
| 6 | OIR A11-03: who follows exits placed by A12 remains OPEN FOR RAMA and is carried forward | unresolved (carried) | the facts of lead 2 only | none decided | — | OPEN FOR RAMA (OIR A11-03, carried unchanged; not resolved by inference) | RC-S071, EM-S029, RC-S023 |
| 7 | A11-U-05: which A12 handoffs actually occurred remains UNKNOWN / NOT ESTABLISHED | unresolved | no runtime database, log or report survives in the baseline (INV-S015) | none established | — | UNKNOWN / NOT ESTABLISHED (stays) | EM-U05, RC-U01 to RC-U05, SN-U01 |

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
| 14 | Closure classification: OM's `close_trade` and CHECK1 | RC-S017, RC-S021 to RC-S024, INV-S022 | re-read |

## 4. The seven rows under "Owner topic A12" (A11 AUDIT 13.1; A11 record 15.3)

| # | Part, place | A12 side named in the row (shortened) | A12 statements | Disp. |
|---|---|---|---|---|
| 1 | AU1, 5.5 | the reconciler named as backstop in OP comments; the post-restart fill with no rebuilt fill-map entry (A12's adoption); a comment mirroring the reconciler's terminal statuses | RC-S050, RC-S064, RC-S067, RC-S071 | A |
| 2 | AU2, 6.5 | the recovery adoption's `needs_tgt_retry` flag; G5b's SL against a queued exit retry; broker orders with no local row; closure classification of an emergency fill stored as EOD_SQUAREOFF; stuck EXITING | RC-S017, RC-S023, RC-S026 to RC-S028, RC-S052 to RC-S057, RC-S064, RC-S065 | A |
| 3 | AU3, 7.5 | U-06's EOD rule; checks 8 and 9; `eod_cleanup` step 3 and the `smart_tgt_state` rows | SN-S022, RC-S047 to RC-S049, RC-S050, RC-S062 | A |
| 4 | AU4, 8.5 | stuck-EXITING resolution of a flatten whose fill closes no trade (XF-09); CHECK4; the oversell flatten; closure classification; the EOD close | RC-S017, RC-S023, RC-S028, RC-S033, RC-S038 to RC-S040, EM-S041, INV-S022 | A |
| 5 | AU5, 9.5 | the GTT monitor's call sites and cadence in ORC; the delivery exclusion and its "spurious" SL comment; G5b and CHECK9 consequences | RC-S004, RC-S006, RC-S065, RC-S066 | A |
| 6 | AU6, 10.5 | the reconciler's publishes after a failed financials write; the EOD module's write-ahead row, step-6 publish and recovery fire | RC-S018, EM-S041, EM-S064 | A |
| 7 | AU7, 11.5 | the fourteen handoff points (P7-S044) and P7-S132 SQ1; CHECK9's guard (LC-09), the adoption flag (LC-10), CHECK4 and CHECK1 on A11 trades (LC-11) | section 3; RC-S028, RC-S040, RC-S049, RC-S065, RC-S071 | R |

## 5. The 156 entries of the A01 to A10 owner rows

- HO-S040 FACT: the table lists the 156 entries in owner-row order, with the original classification and status, the finding's first clause, the A12 statements and the disposition (count step C3b).

{{TABLE_156}}

## 6. AUDIT records whose Owner text names A12 with no owner-row handoff (D-61 D4 (c))

- HO-S050 FACT: the table lists the 53 lines of count step C4 (51 records and 2 section-level lines), with the record's heading, what the Owner text names A12 for, the A12 statements and the disposition. These records were not handed to A12 in an owner row; the Owner text names A12 as a consumer, caller or co-owner. They keep their topic's classification and status.

{{TABLE_OT}}

## 7. Open Issues Register entries that name A12

- HO-S060 FACT: the first table lists the 34 entries whose Owner field names A12 (count step C5), with the AUDIT item, the question's first clause, the recorded status and treatment, the A12 statements and the disposition. Each entry stays as recorded: an OPEN QUESTION of history is not answered by the A12 STUDY, and an agreed treatment is not reopened. The second table lists the 19 entries that name A12 in other fields, as context, with the nearest A12 statement.

{{TABLE_OIR}}

## 8. Notes on particular items

- HO-S070 FACT: several A03 and A04 records already raised mechanisms that the SN and RC files re-read at `970aabf` (A03 H-06, H-07, H-13, Q-05, U-04, U-06, U-07, U-10, U-20, U-21, U-23; A04 OA-16, RD-07, RD-35); they are marked R with the re-reading statements and keep their original classification.
- HO-S071 FACT: A04 CG-08 and OIR A04-36 (CHECK4 charges each closed slice a full round trip, entry leg included) agree with RC-S038 as read at `970aabf` (`round_trip_costs_or_zero` for the slice, L2457-2467); CHECK4 writes no financials on the `trades` row.
- HO-S072 FACT: A09 LR-20's owner-row entry is a pointer to FL-10 (A09 AUDIT 9.3); A09 GA-02's classification is written from its Audit Findings Register row ("UNKNOWN / NOT ESTABLISHED; no treatment"), whose escaped pipes shift the row's columns for a script.
- HO-S073 FACT: A04 AU-05 names A12 among the owners of eight scripts that read the token file themselves; none of the eight is an A12 script (C). A12's own script reads of the credentials are A04 AU-01's subject (SN-S010, SN-S040, SN-S052).
- HO-S074 FACT: A11 SH-05 names the reconciler in a text; ORC has no innings code (C).

## 9. UNKNOWN / NOT ESTABLISHED

- HO-U01: which inherited mechanisms acted on which days: no runtime evidence survives in the baseline (INV-S015); every runtime part of an inherited item stays as its owner recorded it (A11-U-05 included).
- HO-U02: whether the restart route of HO-S010 occurred (OIR A11-64; EM-U05).

## 10. Points for the AUDIT and for Rama

- HO-P01 OPEN FOR RAMA (records; HO-S006): D-61 D4 (b) gives 20 entries that mention A12 only in other fields; the count is 19 (18 naming the topic, 1 label-only), the opening having included A08-36. Choice for Rama at the STUDY commit: a records note in the Decision Register correcting the figure, or D-61 left as written with this ledger's count as the working figure. Claude's suggestion: a one-line records note, since D-61 is an approved decision and is not changed silently (D-13).
- HO-P02: the AUDIT examines on the A12 side the restart route of lead 2 (HO-S010): which A12 rows are rebuilt into A11's fill map after a restart, and how a trade they close is classified.
- HO-P03: the AUDIT examines the A12 side of every item marked A: 79 owner-row entries (section 5), 33 Owner-text records (section 6) and 29 Open Issues Register owner entries (section 7), with the six A rows of section 4; items marked R are carried into the AUDIT by their re-reading statements; items marked C are not examined further unless the AUDIT finds A12 code that carries them.
- HO-P04: leads 6 and 7 stay unresolved (OPEN FOR RAMA under OIR A11-03; UNKNOWN under A11-U-05); the AUDIT records any new fact against them without resolving either by inference (direction, section 4).
