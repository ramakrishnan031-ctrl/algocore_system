## 3. Intended-behaviour sources and conflicts

The inventory is the evidence file `evidence/A09_AUDIT_INTENT_SOURCES_2026-12-06.md` ("the intent-sources file"), committed with this AUDIT: its two halves (half (a), the project records; half (b), the legacy side) were each written by one read-only helper and checked and corrected by a second on 02-Dec-2026, and merged at assembly on 06-Dec-2026 with their numbers kept and their checks applied in place (the check reports are working material, not kept: D-17; each half's check is summarised in the intent-sources file, section 8), with the rows the checks added and the 75 rows that the cross-part check numbered from the passages the parts cite beyond the two halves (IS-110, IS-111 and IS-660 to IS-732; its section 2.10). Claude's decisions on half (a)'s check are applied there: a statement of how the system was operated states no intended A09 value unless it says so (STATES (Rama) read as the Open Issues Register reads it, OIR L13); RS-37 and RS-38 bear on A09 items at their context only; whether RS-06's stop-loss example bears on A09-AP-08 was left to part PD; the added rows keep the checkers' numbers (the intent-sources file, revision history). Counts: 335 IS numbers, 52 IC numbers (40 counted as conflicts among the legacy-side rows: IC-517 moved to section 4 as CD-549 and IC-532 re-labelled a records observation), 49 CD numbers and 56 RS numbers (its header, Counts).

The source families searched: on the project side, the approved index (entry A09), the Decision Register items bearing on A09 (D-44 and D-45, and the A09 parts of D-21, D-36, D-38, D-39, D-41 and D-43), the Topic Completion Register entry A09, the Open Issues Register entries that name A09 or concern an A09 subject, the Audit Findings Register rows of the inherited items, the Source Inventory, Documents 01 to 10, the Pre-Phase deliverables, the five existing legacy technical records, and the approved A01 to A08 RECONCILED TOPIC RECORDS, AUDITs and intent-sources files at their A09 lines; on the legacy side, the configuration by key, the legacy documents and records, the docstrings and comments of the A09 files and of the files that call them, names, log and alert texts, dated labels, the one available commit message, and the tests as stated expectations (the intent-sources file, header and section 1.2). Every legacy source is HISTORICAL; a test, comment or name is never by itself conclusive proof of intent.

Rama's own statements: RS-01 to RS-21 and RS-35 to RS-38 are this project's records of his statements, decisions, answers and treatments with their dates; RS-22 to RS-34 are legacy attributions as approved records or the STUDY record them, and RS-501 to RS-518 legacy attributions to him found in the legacy sources (HISTORICAL; never proof of what he decided) (the intent-sources file, section 5). Part XC's records point XC-05 sets the legacy attributions beside the project's own records of his statements (section 12). Treatments recorded as Phase 2 inputs are not legacy intent.

**The later-dated source rule.** Where a later-dated source names or replaces an earlier one, the record says "MATCH with a recorded conflict" (or counts the ISSUE against the later source); where the later source is undated, or a later restatement keeps the conflict alive, no supersession is taken (Claude's lessons from the PD and PS checks, item 5, a working note, not kept: D-17). The cross-part check found the rule applied uniformly (its duty A4): MATCH with a recorded conflict in PS-16 (IC-510), PS-20 (IC-542), PS-21 (IC-514), RE-17 (IC-508), RE-19 (M17 replaced by FIX-181), RE-23 (IC-523), LR-03 (IC-531), LR-09 (IC-541), LR-10 (IC-509) and FL-20's IC-537 part; no supersession in RE-02 (PATHS L366, an undated restatement), LR-11 (the undated FIX-113 and FIX-005; IC-527 and IC-502) and LR-12 item 6 (decision 11 against the undated DH1 and DH4); no conflict on which one part applies the rule and another refuses it. Twenty-one IC rows are cited by more than one part, each classified in one part and cited in the others, with no contrary label (its duty A4).

The conflicts, with the records that carry them (found by script in the assembled records, sections 5 to 11: every record whose title or text names the number, another topic's number of the same form excluded); none is chosen here. The behaviour cell is the intent-sources file's own (sections 3.1 and 3.3).

| Conflict | Behaviour or record point (the intent-sources file) | Records that carry it |
|---|---|---|
| IC-001 | The owner of `capital/shadow_engine.py` and `shadow_trades` | GA-06 |
| IC-002 | Where a sizer or risk-engine exception becomes `PLACEMENT_FAILED` | PS-08, RE-09, FL-04 |
| IC-003 | The capital and governor handoff of `scripts/compute_strategy_metrics.py` | GA-14 |
| IC-004 | Whether the circuit-proximity rule is A07's decision content or a placement constraint of A09 or A10 | cited by no record |
| IC-005 | Items handed to A09 whose Owner field does not name A09 | cited by no record |
| IC-006 | Records whose Owner field names A09 but which are not handed to A09 | cited by no record |
| IC-007 | The owner cells of the governor's builder and two neighbouring records | GA-12 |
| IC-008 | The name and source of the retest structure-stop buffer | PD-12 |
| IC-009 | The option letter of Rama's answer to RPQ-1 (RS-25) | PD-11 |
| IC-010 | Whether the live margin read was meant to be used for sizing | PS-05 |
| IC-501 | Whether broker `net` includes today's realized P&L (the live seed) | LR-01, LR-12, LR-18, LR-35 |
| IC-502 | Rounding in the invariant's negative-balance guards | LR-11 |
| IC-503 | The lifetime of a governor pause | GA-01 |
| IC-504 | The unit of `sl_gap_buffer_pct` | PD-08 |
| IC-505 | The stop and target methods of the three positional strategies | PD-24 |
| IC-506 | The reward-to-risk ratios | PD-10 |
| IC-507 | Which target governs the trade | PD-10 |
| IC-508 | The risk engine's check list | RE-01, RE-17, XC-02 |
| IC-509 | The capital invariant's equation | LR-10 |
| IC-510 | The sizing model | PS-06, PS-14, PS-16 |
| IC-511 | Defaults for the sizer's policy limits | cited by no record |
| IC-512 | The sizer's `constraint` vocabulary | PS-01, PS-06 |
| IC-513 | Whether the delivery (CNC) book trades | PS-13 |
| IC-514 | Where the SHORT stop arithmetic is inverted | PD-23, PS-21 |
| IC-515 | Whether sizing uses a live broker margin | PS-05 |
| IC-516 | Whether the performance weighting is applied | PS-11, GA-05 |
| IC-517 | Whether the floor of one share can lift a size above the rungs (moved in the legacy-side check to section 4 as CD-549; the row kept with its number) | PS-18 |
| IC-518 | What the symbol-direction rule counts | RE-01 |
| IC-519 | The scope of `max_open_positions` | RE-02 |
| IC-520 | The intended state of the symbol-direction rule | RE-10 |
| IC-521 | The value of `max_open_positions` | RE-02 |
| IC-522 | The consecutive-loss streak | RE-21 |
| IC-523 | The basis of the pre-trade daily-loss gate | RE-23 |
| IC-524 | Whether the NET `pnl_delta` contract is adopted | RE-22, FL-09, FL-27 |
| IC-525 | Whether the system uses leverage | PS-05, FL-20 |
| IC-526 | Whether the fund manager deducts broker costs | FL-11 |
| IC-527 | The invariant tolerance | LR-11 |
| IC-528 | When a realized profit becomes usable for new trades | LR-10 |
| IC-529 | The SL-M buffer's release | FL-02 |
| IC-530 | Which RESERVE row the signal lookup returns | FL-11, FL-33, LR-12 |
| IC-531 | The drift-escalation thresholds | LR-03 |
| IC-532 | What INV7 is (re-labelled in the legacy-side check a records observation, outside the IC count) | LR-11 |
| IC-533 | Whether drift escalation needs consecutive cycles | LR-03, LR-14 |
| IC-534 | Whether the sector cap is enforced | RE-23 |
| IC-535 | The production values of the TEMP keys | cited by no record |
| IC-536 | The source of truth for capital state | LR-09 |
| IC-537 (new) | The margin a position holds | FL-20, LR-01, LR-10, LR-33, XC-03 |
| IC-538 (new; from CD-517 in part) | A stop equal to the entry | PS-01, PS-21 |
| IC-539 (moved: CD-530 and CD-544 in part) | When the invariant is checked, and what a violation does | FL-11, LR-12 |
| IC-540 (moved: CD-537) | Whether the trades table carries the reservation ID | FL-11, FL-33 |
| IC-541 (moved: CD-540) | What rehydration replays from the ledger | FL-01, LR-05, LR-09, LR-12 |
| IC-542 (new) | Whether concentration and sector exposure are shared across the two books | PS-20, RE-02, RE-07, XC-03 |

Project-record statements that only the STUDY's code facts contradict (the intent-sources file, section 3.2, by IS number), with the records that carry them: IS-083 GA-09; IS-089 GA-12; IS-017 PD-17, PS-15, PS-22, RE-01, FL-22, LR-33; IS-017 PD-17, PS-15, PS-22, RE-01, FL-22, LR-33.

Statements that only the code contradicts (the intent-sources file, section 4), with the records that carry them: CD-501 PD-01; CD-502 PD-02; CD-503 PD-05, PD-17; CD-504 PD-04; CD-505 PD-07; CD-506 PD-06; CD-507 PD-06; CD-508 PD-08, PD-09; CD-509 PD-08, PD-09, XC-01; CD-510 PD-15; CD-511 PD-11; CD-512 PD-27; CD-513 PS-01; CD-514 PS-01; CD-515 PS-01; CD-516 PS-01; CD-517 PS-01; CD-518 PS-01, PS-10; CD-519 PS-01; CD-520 PS-02; CD-521 PS-01; CD-522 RE-01, XC-02; CD-523 RE-01; CD-524 RE-01; CD-525 RE-01; CD-526 RE-01; CD-527 RE-01; CD-528 RE-01; CD-529 RE-16; CD-530 cited by no record; CD-531 FL-04; CD-532 FL-02; CD-533 FL-05; CD-534 FL-03, FL-11; CD-535 FL-11; CD-536 RE-11, FL-03, FL-12; CD-537 cited by no record; CD-538 LR-01, LR-12; CD-539 FL-11, LR-09, LR-12; CD-540 FL-01; CD-541 LR-12; CD-542 FL-01, LR-12; CD-543 LR-03, LR-12; CD-544 LR-12; CD-545 GA-02; CD-546 GA-05; CD-547 GA-06; CD-548 FL-02, XC-01, XC-03; CD-549 PS-18. Rows moved to section 3 or merged there keep their numbers and are marked in the intent-sources file (CD-530, CD-532, CD-537, CD-538, CD-540; CD-517 and CD-544 in part).

A point that bears on every comparison with production: every file, value and declaration in this AUDIT is the one at the baseline. Which commit and which files were in force on the production machine, which configuration values were in effect, whether any switch was ever turned on and whether any declared job ran are UNKNOWN / NOT ESTABLISHED (Document 06, section 4.2; Document 08, section 10; A09-U-01, A09-U-34; section 19).

## 4. Inherited items and the register entries that mention A09

Every item of STUDY section 13: the 76 owner-row items that the approved records of A01 to A08 hand to A09 (STUDY section 13.2), the 22 Open Issues Register entries that name A09 (section 13.3) and the 71 related records (section 13.4, one row per record). Each was allocated to one part (the owning part, with its table in brackets), which records A09's side in its dispositions table (section 2). Every earlier ID, owner, result, classification, status and treatment is unchanged (D-24; D-44): the "as recorded" cells below are copied by script, verbatim, from the owning part's table, which quotes them unchanged; nothing is transferred, and no history question is put again.

### 4.1 The 76 owner-row items (STUDY section 13.2)

| Item | As recorded: classification; treatment; status (unchanged) | Owning part (its table) | Records |
|---|---|---|---|
| A01 C22 | "MATCH for A01's part: the re-sync thread and its subscription (L973 to L1039, L3858) do what FIX-164 states"; the consequence "lies in A09's and A13's code and is handed off"; no register row (MATCH for A01's part); Owner "A01 (call site and wiring); A09 (the ladder and the sync semantics; the seed-against-re-sync adjustment difference in STUDY C22 is A09's) and A13 (the kill effects), handed off" (A01 AUDIT L2042, L2043) | LR (9.2.4) | LR-01, LR-02, LR-03 (C22 keeps A01's record) |
| A01 C27 | "MATCH for A01's part"; no register row; Owner "A01 (call site and wiring); A13 (the callbacks) and A09 (the lock), handed off" (A01 AUDIT L2053, L2054) | LR (9.2.4) | LR-20 (pointer; FL-10); LR-27 (MATCH) (C27 keeps A01's record) |
| A01 C29 | "ISSUE; FACT, INTERPRETATION"; "Group I (AGREED, 06-Nov-2026, with its exceptions); A01's part only; part (c) is handed off (AUDIT section 8)"; "AGREED" (AFR L88); Owner "A01 (the bus, the event types, the two `main.py` subscriptions); ... A09 (drift handler), A13 (kill-switch publishing)" (A01 AUDIT L999) | LR (9.2.4) | LR-28 (MATCH, A09 side; C29 keeps A01's record) |
| A01 C36d | "ISSUE (minor; a design coupling). FACT; INTERPRETATION"; Owner "A01 wiring; A04, A14 and A09 for the attributes" (A01 AUDIT L1090 to L1099); "Group I (AGREED, 06-Nov-2026, with its exceptions)"; "AGREED" (Audit Findings Register row) | PD (5.2.4) | PD-29 (MATCH, A09 side; C36d keeps A01's record) |
| A01 B-22 | "MATCH (as wiring); FACT. Owner A01 (call site); A09" (A01 AUDIT L1990; row L516); "the arithmetic and its agreement with the re-sync are A09's (C22)"; no register row | LR (9.2.4) | LR-01 (B-22 keeps A01's record) |
| A01 M-11 | "ISSUE; FACT"; "Group I (AGREED, 06-Nov-2026, with its exceptions); A01's part only; the drift handler's part is A09's"; "AGREED" (AFR L136); Owner "A01 (the event type); A09 (the handler's internals, handed off), A12 (reconciler publishers)" (A01 AUDIT L1583) | LR (9.2.4) | LR-13, LR-12, LR-15 (M-11 keeps A01's record) |
| A01 M-28 | "ISSUE; FACT, INTERPRETATION"; "Group I (AGREED, 06-Nov-2026, with its exceptions); A01's part only; the site postures are their owners'"; "AGREED" (AFR L146; Owner: A01 for the constant, "the sites' owners A09, A10, A11, A12, A13", A01 AUDIT L1685 to L1694) | PS (6.2.4) | PS-21 (MATCH, A09 side; M-28 keeps A01's record) |
| A02 V-27 | "MATCH with a recorded conflict (replaced by the later source); FACT"; not entered (MATCH); Owner "A02" (A02 AUDIT row L865: "the sizer's clamp itself is A09's, mirrored as a constant") | PS (6.2.4) | PS-18 (MATCH, A09 side) |
| A02 V-33 | "MATCH; FACT, INTERPRETATION"; not entered (MATCH); Owner "A02; A09 (the constructors)" (row L871) | PS (6.2.4) | PS-25 (MATCH, A09 side) |
| A02 K-06 | "ISSUE; FACT"; "Batch T5 group G2 (AGREED, 09-Nov-2026)"; "AGREED" (AFR L302; Owner includes "A09 (leverage map)", A02 AUDIT L1890 to L1903) | PS (6.2.4) | PS-11 (A09 side, point 2; K-06 keeps A02's record) |
| A02 K-08 | "ISSUE; FACT"; "Batch T5 group G1 (AGREED, 09-Nov-2026)"; "AGREED" (AFR L304; Owner includes "A09 (`FundManager`, `PositionSizer`)", A02 AUDIT L1918 to L1931) | PS (6.2.4) | PS-12 (ISSUE, minor, A09 side; K-08 keeps A02's record) |
| A02 K-09 | "ISSUE; FACT"; "Batch T5 group G1 (AGREED, 09-Nov-2026)"; "AGREED" (AFR L305; Owner includes "A09 (sizer, allocator)", A02 AUDIT L1932 to L1945) | PS (6.2.4) | PS-11 (A09 side, point 3; K-09 keeps A02's record) |
| A03 D-14 | "ISSUE; FACT; INTERPRETATION"; "A03 treatment group TG3 (AGREED, 11-Nov-2026)"; "AGREED" (AFR L378); Owner "A03 (`checkpoint()`); A12 (the call site and its threads); A09 (the lock scope of the breach callback)" (A03 AUDIT L542) | LR (9.2.4) | LR-20 (pointer; FL-10) (D-14 keeps A03's record) |
| A03 H-04 | "ISSUE; FACT; HISTORICAL"; "A03 treatment group TG4 (AGREED, 11-Nov-2026)"; "AGREED" (AFR L386); Owner "A03 (statements and enforcement); A09 (`fm_ledger` replay); A12 (EOD clean-up); part Z (the retention mechanism, point 88)" (A03 AUDIT L780) | FL (8.2.4) | FL-28 (MATCH, A09 side; H-04 keeps A03's record) |
| A03 H-10 | "ISSUE; FACT; HISTORICAL"; "A03 treatment group TG13 (AGREED, 11-Nov-2026)"; "AGREED" (AFR L392); Owner "A03 (comments); A15 (items 6 and 7), A11 (item 8), A09 or A18 (item 3), A20 (item 5), A01 (item 2, with W-18), A10 and A12 (item 9, the values)" (A03 AUDIT L873) | GA (10.2.4) | GA-06 (A09 side; H-10 keeps A03's record); GA-09 |
| A03 H-49 | "ISSUE; FACT"; "A03 treatment group TG7 (AGREED, 11-Nov-2026)"; "AGREED" (AFR L403); Owner "A09 or A18 (index question); part R (point 62, unconstructed classes); A03 (table)" (A03 AUDIT L1027) | GA (10.2.4) | GA-06 (A09 side; H-49 keeps A03's record); section 8 |
| A03 P-07 | "ISSUE; FACT; INTERPRETATION"; "A03 treatment group TG5 (AGREED, 11-Nov-2026)"; "AGREED" (AFR L429; Owner "A03 (the SQL sets); A09 (risk engine, capital); A01 (EOD self-exit gate); A18 (allocator)", A03 AUDIT L1670) | RE (7.2.4) | RE-11 (ISSUE, with a MATCH part, A09 side; P-07 keeps A03's record) |
| A03 P-11 | "ISSUE; FACT; INTERPRETATION"; "A03 treatment group TG2 (AGREED, 11-Nov-2026)"; "AGREED" (AFR L433); Owner "A03 (the per-call transaction boundary); A12 (CHECK1, recovery, EOD, W8 script); A09 (capital steps); A06 (reservation status); A07, A08 (screener, gate, retest)" (A03 AUDIT L1724) | FL (8.2.4) | FL-16, FL-23, FL-12 (P-11 keeps A03's record) |
| A03 P-12 | "UNKNOWN / NOT ESTABLISHED"; "OPEN"; "UNKNOWN / NOT ESTABLISHED (no treatment)" (AFR L434; Owner "A03 (lock wait); A06, A09 (lock scope)", A03 AUDIT L1738) | RE (7.2.4) | RE-05 (UNKNOWN / NOT ESTABLISHED, A09 side) |
| A03 P-13 | "UNKNOWN / NOT ESTABLISHED"; "OPEN"; "UNKNOWN / NOT ESTABLISHED (no treatment)" (AFR L435; Owner "A09; A03 (snapshot semantics only)", A03 AUDIT L1752) | RE (7.2.4) | RE-28 (ISSUE, A09 side; P-13 keeps A03's record) |
| A03 P-14 | "UNKNOWN / NOT ESTABLISHED; FACT; HISTORICAL"; "OPEN"; "UNKNOWN / NOT ESTABLISHED (no treatment)" (AFR L436; Owner "A09; A03 (SQL)", A03 AUDIT L1766) | RE (7.2.4) | RE-12 (UNKNOWN / NOT ESTABLISHED, A09 side) |
| A03 P-28 | "MATCH; FACT; HISTORICAL"; not entered (MATCH); owner cell "A03; A09, A12" (A03 AUDIT row L1784) | FL (8.2.4) | FL-33 (MATCH, A09 side); FL-11 |
| A03 Q-06 | "ISSUE; FACT; INTERPRETATION"; "A03 treatment group TG2 (AGREED, 11-Nov-2026)"; "AGREED" (AFR L441); Owner "A11 (sequence and alert); A09 (capital release); A03 (the separate transactions and the guard predicates); the closure-axis wiring with part P (`set_trade_closure_axes`)" (A03 AUDIT L1979) | FL (8.2.4) | FL-09 (Q-06 keeps A03's record) |
| A03 Q-18 | "ISSUE; FACT; INTERPRETATION"; "A03 treatment group TG2 (AGREED, 11-Nov-2026)"; "AGREED" (AFR L452); Owner "A09 (caller); A03 (method contract)" (A03 AUDIT L2137) | FL (8.2.4) | FL-09 (Q-18 keeps A03's record) |
| A03 Q-19 | "ISSUE (low). FACT; INTERPRETATION" (A03 AUDIT L2149); "A03 treatment group TG6 (AGREED, 11-Nov-2026)"; "AGREED" (AFR L453); Owner "A03; A09, A15 (meaning)" (A03 AUDIT L2151) | LR (9.2.4) | LR-34 (MATCH); LR-09 (Q-19 keeps A03's record) |
| A03 Q-42 | "MATCH; FACT"; not entered (MATCH); Owner "A09; A03" (A03 AUDIT row L2269: "the effect of the EOD RESET_PNL counter-entry on this sum is A09's meaning") | RE (7.2.4) | RE-22 (MATCH, A09 side) |
| A03 Q-43 | "MATCH; FACT"; not entered (MATCH); owner cell "A09; A03" (A03 AUDIT row L2270) | FL (8.2.4) | FL-26 (MATCH, A09 side) |
| A03 R-05 | "ISSUE; FACT; INTERPRETATION"; "A03 treatment group TG2 (AGREED, 11-Nov-2026)"; "AGREED" (AFR L465); Owner "A12; A09 (release); A03 (the write sequence)" (A03 AUDIT L2472) | FL (8.2.4) | FL-12 route (d) (R-05 keeps A03's record) |
| A03 R-07 | "ISSUE; FACT; INTERPRETATION"; "A03 treatment group TG5 (AGREED, 11-Nov-2026)"; "AGREED" (AFR L467); Owner "A12; A09" (A03 AUDIT L2500) | FL (8.2.4) | FL-24, FL-06 (R-07 keeps A03's record) |
| A03 R-13 | "UNKNOWN / NOT ESTABLISHED"; "OPEN"; "UNKNOWN / NOT ESTABLISHED (no treatment)" (AFR L473); Owner "A09; A03 (the column's use as a clock)" (A03 AUDIT L2583) | GA (10.2.4) | GA-02 (A09 side; R-13 keeps A03's record) |
| A03 U-01 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "A03 treatment group TG14 (AGREED, 11-Nov-2026)"; "AGREED" (AFR L476); Owner "A15 (the script); A12 and A09 (meaning of the cancel and the capital release); A03 (the raw write path)" (A03 AUDIT L2766) | FL (8.2.4) | FL-12 route (e) (U-01 keeps A03's record) |
| A03 U-08 | "ISSUE; FACT; INTERPRETATION"; "A03 treatment group TG5 (AGREED, 11-Nov-2026)"; "AGREED" (AFR L483); Owner "A12 (prune rule); A09 (ledger); A03 (reference integrity)" (A03 AUDIT L2863) | FL (8.2.4) | FL-33 (MATCH, A09 side; U-08 keeps A03's record) |
| A03 Z-01 | "ISSUE; FACT (code, sources); HISTORICAL (sources); INTERPRETATION (replay effect)" (A03 AUDIT L4959); "A03 treatment group TG11 (AGREED, 11-Nov-2026)"; "AGREED" (AFR L588); Owner "A03 (retention); A09 (capital ledger meaning and replay)" (A03 AUDIT L4961) | LR (9.2.4) | LR-08 (Z-01 keeps A03's record) |
| A04 OA-10 | "ISSUE; FACT; INTERPRETATION"; "A04 treatment group TG13 (AGREED, 13-Nov-2026)"; "AGREED" (AFR L774); Owner "A04 (A09 for a quantity ceiling)" (A04 AUDIT L2209) | FL (8.2.4) | FL-04 (OA-10 keeps A04's record) |
| A04 OA-36 | "MATCH; FACT; INTERPRETATION"; owner "A04" (A04 AUDIT row L2463); not entered (MATCH) | PD (5.2.4) | PD-02 (A09's own record; OA-36 keeps A04's) |
| A04 RD-06 | "ISSUE; FACT (code); HISTORICAL (FIX-178's record); INTERPRETATION (consequences)" (A04 AUDIT L2692); "A04 treatment group TG15 (AGREED, 13-Nov-2026)"; "AGREED" (AFR L797); Owner "A04 (part RD); A01, A09 and A12 for the consumers' decisions (boundary)" (A04 AUDIT L2694) | LR (9.2.4) | LR-02 (RD-06 keeps A04's record) |
| A04 RD-10 | "ISSUE; FACT; INTERPRETATION"; "A04 treatment group TG15 (AGREED, 13-Nov-2026)"; "AGREED" (AFR L801; Owner "A04 (part RD); A09 for the sizer's conversion and the sizing decision; part CS for the unwired consumer", A04 AUDIT L2740 to L2753) | PS (6.2.4) | PS-05 (A09 side; RD-10 keeps A04's record) |
| A04 CS-07 | "ISSUE; FACT; INTERPRETATION"; "A04 treatment group TG18 (AGREED, 13-Nov-2026)"; "AGREED" (AFR L815; Owner "A09 (the sizer) and A01 (the wiring)" among others, A04 AUDIT L3101 to L3114) | PS (6.2.4) | PS-05 (A09 side; CS-07 keeps A04's record) |
| A04 RL-16 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "A04 treatment group TG28 (AGREED, 13-Nov-2026)"; "AGREED" (AFR L834); Owner "A04" (A04 AUDIT L3585; one of the items whose Owner field does not name A09, IC-005) | FL (8.2.4) | FL-10, FL-26 (RL-16 keeps A04's record) |
| A04 CG-07 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "A04 treatment group TG26 (AGREED, 13-Nov-2026)"; "AGREED" (AFR L884); Owner "A04 (the wrapper and its contract); A10 (the normal path's branch); A09 (the NET contract's readers)" (A04 AUDIT L4822) | FL (8.2.4) | FL-27 (MATCH, A09 side; CG-07 keeps A04's record) |
| A04 CG-12 | "ISSUE; FACT; INTERPRETATION" (owners A04; A09 for `orders/price_math.py`; A10, A11, A12); "A04 treatment group TG27 (AGREED, 13-Nov-2026)"; "AGREED" (Audit Findings Register row) | PD (5.2.4) | PD-21 (MATCH, A09 side); PD-03 (the mode) |
| A04 CG-15 | "UNKNOWN / NOT ESTABLISHED; HISTORICAL; OPEN QUESTION"; "OPEN"; "UNKNOWN / NOT ESTABLISHED (no treatment)" (AFR L892); Owner "A04 (the estimate); A09 and A13 (its use in capital and the daily-loss limit); A12 and A11 (the exit-price resolution and its label)" (A04 AUDIT L4934) | FL (8.2.4) | FL-27 (MATCH, A09 side; CG-15 keeps A04's record) |
| A05 IN-09 | "UNKNOWN / NOT ESTABLISHED"; "OPEN"; "UNKNOWN / NOT ESTABLISHED (no treatment)" (AFR L1024; Owner "A05 (the contract); the consumers' owners (A04, A06, A08, A09, A10, A11)", A05 AUDIT L1928 to L1941) | PS (6.2.4) | PS-07 (A09's own record of its side; IN-09 keeps A05's) |
| A05 IR-06 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "A05 treatment group TG14 (AGREED, 17-Nov-2026)"; "AGREED" (AFR L1033; "ISSUE (latent)", Owner "A05 (the refresh); A02 (the files; F-35 unchanged); A09, A18 (consumers of the sector)", A05 AUDIT L2247 to L2249) | RE (7.2.4) | RE-30 (MATCH, A09 side; IR-06 keeps A05's record) |
| A05 XC-04 | "ISSUE (minor), with a MATCH part. FACT; INTERPRETATION; HISTORICAL"; Owner includes "A09 (`DEFAULT_TICK`)" (A05 AUDIT, A05 XC-04 block); "A05 treatment group TG17 (AGREED, 17-Nov-2026)"; "AGREED" | PD (5.2.4) | PD-02 (MATCH part, A09 side; A05 XC-04 keeps A05's record) |
| A05 XC-06 | "ISSUE; FACT; HISTORICAL"; "A05 treatment group TG8 (AGREED, 17-Nov-2026)"; "AGREED" (AFR L1067); in the A05 AUDIT "ISSUE (minor), with a MATCH part"; Owner "A09 (the shadow engine); A11 (the breach monitor and the breakeven manager); A01 (the dispatcher's wiring); A15 (the registry); A05 (the feed and the candle store as their producers, interface only)" (A05 AUDIT L3197) | GA (10.2.4) | GA-06 (A09 side; A05 XC-06 keeps A05's record) |
| A06 WA-06 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "A06 treatment group TG1 (AGREED, 19-Nov-2026)"; "AGREED" (AFR L1160); in the A06 AUDIT "ISSUE, with MATCH parts and an UNKNOWN part"; Owner "A06 (receiver); part PQ for the processor's age check and the expiry order." (A06 AUDIT L2018); handed to "A07 to A10": "a NaN or infinite trigger price, and a `triggered_at` later than receipt, can be queued with an accepted signal" (L2271); its intent question A06-20: Rama "OPEN for all" (19-Nov-2026; RS-16) | XC (11.2.4) | XC-07 (MATCH, A09 side; WA-06 keeps A06's record) |
| A06 WA-07 | "ISSUE, with MATCH parts. FACT; INTERPRETATION; HISTORICAL" (Owner "A06 ...; A07 to A10 (later use of the price) ..."); "A06 treatment group TG1 (AGREED, 19-Nov-2026)"; "AGREED" | PD (5.2.4) | PD-14 (A09's own record; WA-07 keeps A06's) |
| A06 PQ-02 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "A06 treatment group TG7 (AGREED, 19-Nov-2026)"; "AGREED" (AFR L1183); Owner "... A07, A09, A04 (the durations of the calls made by drained signals)" (A06 AUDIT L3595 to L3596) | FL (8.2.4) | FL-24, FL-12 (PQ-02 keeps A06's record) |
| A06 EV-03 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "A06 treatment group TG10 (AGREED, 19-Nov-2026)"; "AGREED" (AFR L1193); Owner "... A09 (the reservation's fate); A03 (P-11, two transactions)" (A06 AUDIT L4398) | FL (8.2.4) | FL-12 route (b) (EV-03 keeps A06's record) |
| A06 EV-04 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "A06 treatment group TG10 (AGREED, 19-Nov-2026)"; "AGREED" (AFR L1194); Owner "... A09 (the reservation); A12 and A04 (the recovery, which A04 CS-08 records never runs)" (A06 AUDIT L4438 to L4439) | FL (8.2.4) | FL-06, FL-12 (EV-04 keeps A06's record) |
| A06 EV-05 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "A06 treatment group TG10 (AGREED, 19-Nov-2026)"; "AGREED" (AFR L1195); Owner "... A09 (the effect of a second release); A04 CS-05" (A06 AUDIT L4513 to L4514) | FL (8.2.4) | FL-24 (MATCH, A09 side; EV-05 keeps A06's record) |
| A06 EV-10 | "ISSUE (minor); FACT; INTERPRETATION; HISTORICAL"; "A06 treatment group TG14 (AGREED, 19-Nov-2026)"; "AGREED" (AFR L1200); Owner "A06 (the constructor and its docstrings); A09 (the shadow engine; the rule and the private names; CD-12); A01 (M-13, the bus)" (A06 AUDIT L4704 to L4705) | GA (10.2.4) | GA-06; GA-16 (A09 sides; EV-10 keeps A06's record); FL-17 (cited) |
| A06 ET-03 | "ISSUE (minor); FACT; INTERPRETATION; HISTORICAL"; "A06 treatment group TG12 (AGREED, 19-Nov-2026)"; "AGREED" (AFR L1206); Owner "... A09 (the reservation and what other signals see while it is held)" (A06 AUDIT L5120) | FL (8.2.4) | FL-24 (MATCH, A09 side; ET-03 keeps A06's record) |
| A06 ET-05 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "A06 treatment group TG12 (AGREED, 19-Nov-2026)"; "AGREED" (AFR L1208; "ISSUE, with MATCH part", Owner "A06 (the cooldown); A09 (the symbol-direction rule and the ruling it concerns)", A06 AUDIT L5146, L5148; "the intended rule is OPEN FOR RAMA") | RE (7.2.4) | RE-10 (ISSUE, with MATCH parts, A09 side; ET-05 keeps A06's record) |
| A06 ET-13 | "MATCH; FACT; INTERPRETATION"; not entered (MATCH); owner cell "A06; A09 (the release); A03 (the status write)" (A06 AUDIT row L5202) | FL (8.2.4) | FL-24 (MATCH, A09 side) |
| A06 XA-01 | "ISSUE (minor); FACT; INTERPRETATION; HISTORICAL"; "A06 treatment group TG9 (AGREED, 19-Nov-2026)"; "AGREED" (AFR L1224; "ISSUE (minor), with a MATCH part") | RE (7.2.4) | RE-31 (MATCH, A09 side; XA-01 keeps A06's record) |
| A07 SL-08 | "ISSUE; FACT; HISTORICAL; INTERPRETATION"; "A07 batch 1, T1: carried forward as a Phase 2 input"; "AGREED" (AFR L1316); Owner "A07 (the script); A09 (the governor and capital side, which reads nothing from the script; interface only); A14 (the notifier, not passed)" (A07 AUDIT L904) | GA (10.2.4) | GA-14 (MATCH, A09 side; SL-08 keeps A07's record) |
| A07 SL-09 | records observation, not counted (A07 AUDIT L908 to L914; no register row; no Owner field: "The A09 AUDIT may cite this record for its side") | GA (10.2.4) | GA-14 (A09 side; SL-09 unchanged) |
| A07 SL-12 | "ISSUE; FACT; HISTORICAL; INTERPRETATION"; "A07 batch 1, T1: carried forward as a Phase 2 input"; "AGREED" (AFR L1319); Owner "A07 (the script's status set); A09 (the governor and the allocator); A03 (the status values); A15 (the readers)" (A07 AUDIT L954) | GA (10.2.4) | GA-07 (A09 side; SL-12 keeps A07's record) |
| A07 SL-29 | "MATCH" (A07 AUDIT row L1175); owner "A07 (the logic); A06 (the call site and the handler, interface)"; not entered in the register (MATCH) | XC (11.2.4) | XC-08 (MATCH, A09 side; SL-29 keeps A07's record) |
| A07 SL-30 | "MATCH: the A07 logic on both resume paths does what its sources state" (row L1176); owner "A07 (the logic, counted here); A06 (the orchestration of both functions, interface only); EG part (the gate and its rehydration; cites this row); A08 and A18 (the retest path)"; not entered (MATCH) | XC (11.2.4) | XC-08 |
| A07 QS-01 | "ISSUE, with a MATCH part; FACT; HISTORICAL; INTERPRETATION"; "A07 batch 4, T1: carried forward as a Phase 2 input"; "AGREED" (AFR L1369; owner row A07 RTR L544) | PS (6.2.4) | PS-17 (MATCH, A09 side) |
| A07 QS-05 | "ISSUE; FACT; HISTORICAL; INTERPRETATION"; "A07 batch 4, T1: carried forward as a Phase 2 input"; "AGREED" (AFR L1373; Owner includes "A09 (the tier's use in sizing)", A07 AUDIT L2374 to L2387) | PS (6.2.4) | PS-17 (MATCH, A09 side); PS-06 (the reported constraint) |
| A07 HG-06 | "ISSUE (minor, latent), with MATCH parts; FACT; HISTORICAL; INTERPRETATION" (owner A07, with A02 and A18); "A07 batch 4, T1: carried forward as a Phase 2 input"; "AGREED" | PD (5.2.4) | PD-30 (ISSUE (minor, latent), with MATCH parts; A09 side) |
| A07 HG-07 | "ISSUE (minor), with a MATCH part; FACT; HISTORICAL; INTERPRETATION" (owner A07, with A18); "A07 batch 4, T1: carried forward as a Phase 2 input"; "AGREED" | PD (5.2.4) | PD-31 (MATCH, A09 side) |
| A07 HG-28 | "MATCH; FACT; HISTORICAL; INTERPRETATION. Owner A07; A09 (the margin; handoff, section 5)" (A07 AUDIT row L2989); not entered (MATCH) | PD (5.2.4) | PD-22 (MATCH: the margin); PD-06 (the crossed edges) |
| A07 EG-01 | "ISSUE; FACT; HISTORICAL; INTERPRETATION"; "A07 batch 5, T1: carried forward as a Phase 2 input"; "AGREED" (AFR L1404); Owner "A07 (the gate and its entry contract); A06 (the processor's routing and the comment L1074 to L1075, interface); A09 (the re-anchor); A02 (the strategy files and the fields, A02 T-14)." (A07 AUDIT L3182); its result: "the skipped re-anchor is A09's decision, handed off" (L3180) | XC (11.2.4) | XC-04 (pointer, not counted); PD-11, PD-25, PS-09 (cited) |
| A07 EG-24 | "MATCH at the interface ..." (owners A06 for the function; A07; A09 "(sizing, cap, risk, reservation)"; A10) (A07 AUDIT row L3418); not entered (MATCH) | PD (5.2.4) | PD-25 (MATCH) |
| A07 RP-09 | "ISSUE (Revision 2: its UNKNOWN part is now a second ISSUE part); FACT; HISTORICAL; INTERPRETATION"; owners A07; A09 (`_derive_prices`, the margin); A06 and A09 (the re-anchor); A10; "A07 batch 6, T1: carried forward as a Phase 2 input"; "AGREED" | PD (5.2.4) | PD-11 (A09's own record; RP-09 keeps A07's) |
| A07 RP-16 | "MATCH; FACT; INTERPRETATION" (owners "A07; A09 (the constant); A10 (the post-fill gate)") (A07 AUDIT row L3736); not entered (MATCH) | PD (5.2.4) | PD-22 (MATCH) |
| A07 RP-18 | "MATCH; FACT; INTERPRETATION" (owners "A07; A09") (A07 AUDIT row L3738); not entered (MATCH) | PD (5.2.4) | PD-23 (MATCH) |
| A07 XS-08 | "ISSUE (minor), with MATCH parts; FACT; HISTORICAL; INTERPRETATION"; "A07 batch 6, T1: carried forward as a Phase 2 input"; "AGREED" (AFR L1439); Owner "A07 (the components described); A06 (the processor's part of the architecture document); A09 (the sizing note's subject, interface)." (A07 AUDIT L4212) | XC (11.2.4) | XC-02 (ISSUE, minor, with a MATCH part; KNOWN DEFECT not given: (a) fails) |
| A08 RT-05 | "ISSUE (latent), with MATCH parts and an UNKNOWN part (changed in the check from UNKNOWN / NOT ESTABLISHED with MATCH parts, on A06 WI-01: the receiver's claim is evicted after 60 s at the baseline wiring); FACT; HISTORICAL; INTERPRETATION"; "A08 batch 5, group RT-B, T1: carried forward as a Phase 2 input"; "AGREED" (AFR L1556); Owner "... A09 (the sizing and reservation of a second entry, interface)" (A08 AUDIT L2298) | FL (8.2.4) | FL-23 (MATCH, A09 side; RT-05 keeps A08's record) |
| A08 RT-11 | "ISSUE (latent); FACT; HISTORICAL; INTERPRETATION" (A08 AUDIT L2380); "A08 batch 5, group RT-C, T1: carried forward as a Phase 2 input"; "AGREED" (AFR L1562); Owner "A01 (the start placement, interface; C13); A08 (the monitor's first poll and callback); A06 (the resumption, interface)" (A08 AUDIT L2382) | LR (9.2.4) | LR-26 (MATCH, A09 side; RT-11 keeps A08's record) |
| A08 RT-32 | "MATCH (A08's side ...)"; owner A08 (the values), with A06 (the function and the parameter's name), A09 (sizing, risk, reservation, target) and A10 (the protocols), interface (A08 AUDIT row L2534); not entered (MATCH) | PD (5.2.4) | PD-12 (A09's own record; RT-32 keeps A08's) |

### 4.2 The 22 Open Issues Register entries naming A09 (STUDY section 13.3)

| Item | Field naming A09; status (unchanged) | Owning part (its table) | Records |
|---|---|---|---|
| A01-12 | Owner field (OIR L228): "Rama; Claude records it (A01; A09 and A13 own the consequence)"; Status (L231): "History: OPEN QUESTION (Rama does not remember). Treatment: AGREED (accepted on 05-Nov-2026; read-back confirmed on 06-Nov-2026)" | LR (9.2.5) | LR-03 |
| A03-12 | Owner field (OIR L910): "AUDIT Owner fields: U-01: A15 (the script); A12 and A09 (meaning of the cancel and the capital release); A03 (the raw write path)"; Status (L913): "History: OPEN QUESTION (Rama answered OPEN on 10-Nov-2026). Treatment: AGREED in part (...); OPEN QUESTION in part (its design details, left for Phase 2). Not an approved V2 design decision." | FL (8.2.5) | FL-12 route (e) |
| A03-16 | Owner field (OIR L970): "AUDIT Owner fields: H-04: A03 (statements and enforcement); A09 (`fm_ledger` replay); A12 (EOD clean-up); part Z (the retention mechanism, point 88)"; Status (L973): "History: OPEN QUESTION (Rama answered OPEN on 10-Nov-2026). Treatment: AGREED in part (...); OPEN QUESTION in part (its design details, left for Phase 2)" | LR (9.2.5) | LR-08; FL-28 (cited) |
| A03-17 | Owner field (OIR L985): "... H-10: A03 (comments); A15 (items 6 and 7), A11 (item 8), A09 or A18 (item 3), ..."; Status (L988): "History: OPEN QUESTION (Rama answered OPEN on 10-Nov-2026). Treatment: AGREED in part (...); OPEN QUESTION in part (its design details, left for Phase 2). Not an approved V2 design decision." | GA (10.2.5) | GA-06 |
| A03-32 | Owner field (OIR L1201 to L1214): P-07's owners include "A09 (risk engine, capital)"; "History: OPEN QUESTION (Rama answered OPEN on 11-Nov-2026). Treatment: AGREED in part (11-Nov-2026: Rama's new-system input ...); OPEN QUESTION in part (its design details, left for Phase 2). Not an approved V2 design decision." | RE (7.2.5) | RE-11 |
| A03-33 | Owner field (OIR L1216 to L1229): P-17, P-19, P-16 and P-24 name "A03; A09"; "History: OPEN QUESTION for (b), for (c) and for (d) (Rama answered OPEN on 11-Nov-2026). Treatment: AGREED in part (...); OPEN QUESTION in part (...). Not an approved V2 design decision." | RE (7.2.5) | RE-20 ((b), (c)); RE-28 ((d)); RE-10 (the direction rule's use of (b)) |
| A03-44 | Owner field (OIR L1390): "AUDIT Owner fields: D-14: A03 (`checkpoint()`); A12 (the call site and its threads); A09 (the lock scope of the breach callback)"; Status (L1393): "History: OPEN QUESTION (Rama answered OPEN on 11-Nov-2026). Treatment: AGREED in part (...); OPEN QUESTION in part (its design details, left for Phase 2)" | LR (9.2.5) | LR-20 (pointer; FL-10) |
| A03-47 | Owner field (OIR L1435): "AUDIT Owner fields: Z-01: A03 (retention); A09 (capital ledger meaning and replay)"; Status (L1438): "History: OPEN QUESTION (Rama answered OPEN on 11-Nov-2026). Treatment: AGREED in part (...); OPEN QUESTION in part (its design details, left for Phase 2)" | LR (9.2.5) | LR-08 |
| A04-20 | Owner field (OIR L1841): "Rama answers; Claude records. Topic: A04 (part RD); A01, A09, A11, A12, A13 and part PR for the consumers' decisions"; Status (L1844): "History: OPEN QUESTION (Rama answered OPEN on 13-Nov-2026). Treatment: AGREED in part (...); OPEN QUESTION in part (its design details, left for Phase 2)" | LR (9.2.5) | LR-02 |
| A05-02 | Owner field (OIR L2179 to L2192): the consumers' owners include A09; "History: OPEN QUESTION (Rama answered OPEN on 15-Nov-2026). Treatment: AGREED in part (...); OPEN QUESTION in part (...). Not an approved V2 design decision." | PS (6.2.5) | PS-07 |
| A05-47 | Owner field (OIR L2824 to L2837): IR-06's owners include "A09, A18 (consumers of the sector)"; "History: OPEN QUESTION (Rama answered OPEN on 17-Nov-2026). Treatment: AGREED in part (...); OPEN QUESTION in part (...). Not an approved V2 design decision." | RE (7.2.5) | RE-30 |
| A05-48 | Owner field (OIR L2848): "Rama answers; Claude records. Topic: IR-06: A05 (the refresh); A02 (the files; F-35 unchanged); A09, A18 (consumers of the sector)."; Status (L2851): "History: OPEN QUESTION (Rama answered OPEN on 17-Nov-2026). Treatment: AGREED in part (17-Nov-2026: ChatGPT's suggestion, accepted by Rama as a new-system input ...); OPEN QUESTION in part (its design details, left for Phase 2). Not an approved V2 design decision." | XC (11.2.5) | XC-09 (MATCH, A09 side; the entry unchanged) |
| A05-55 | Owner field (OIR L2953): "... XC-06: A09 (the shadow engine); ..."; Status (L2956): "History: OPEN QUESTION (Rama answered OPEN on 17-Nov-2026). Treatment: AGREED in part (...); OPEN QUESTION in part (its design details, left for Phase 2). Not an approved V2 design decision." | GA (10.2.5) | GA-06; section 8 (context for A09-Q-03) |
| A06-02 | Owner field (OIR L3030 to L3043): "A07 and A09 (the admission decisions before it, decision B)"; "History: OPEN QUESTION (Rama answered OPEN on 19-Nov-2026). Treatment: AGREED in part (...); OPEN QUESTION in part (...). Not an approved V2 design decision." | RE (7.2.5) | RE-13 |
| A06-08 (cite only) | Owner field (OIR L3129): "... A09 (the strategy governor) ..."; Status (L3132): "Decision: AGREED (20-Nov-2026, D-38: reading (b) ...)" | GA (10.2.5) | GA-13 |
| A06-09 | Owner field (OIR L3135); "Who confirms A02's effect readings for T-07, T-12 and A02-03"; Rama's decision OPEN (19-Nov-2026), "no option is adopted or inferred" (RS-16); D-44 P2: A09 records the effects as facts "without calling them a confirmation", A06-09 staying OPEN (IS-022, IS-004) | PD (5.2.5) | PD-08; PD-24; PD-15 |
| A07-03 | Owner field (OIR L3801): "... A09's governor and capital logic at the interface only (they read nothing the script writes, SL-08)"; Status (L3804): "History: OPEN QUESTION (Rama answered D, Leave OPEN / not established, on 24-Nov-2026). Not a V2 design decision." | GA (10.2.5) | GA-14 |
| A07-05 | Owner field (OIR L3831): "... A09 at the interface only"; Status (L3834): "History: OPEN QUESTION (Rama answered OPEN on 24-Nov-2026). Not a V2 design decision." | GA (10.2.5) | GA-07 |
| A07-06 | Owner field (OIR L3846): "Topic: A09 (prices, sizing, risk, reservation, governor; the capital metrics), as a hand-off from A07; Rama decides; Claude records. ..."; Status (L3849): "OPEN QUESTION (a suspicion, not an established defect; no classification). Not a V2 design decision." | GA (10.2.5) | GA-07; section 8 (A09-Q-01) |
| A07-02 (cite only) | names A09 outside its Owner field (Evidence: "hands nothing to A09"); Owner field (OIR L3786) names A07 only; Status (L3789): "History: OPEN QUESTION (Rama answered D, Leave OPEN / not established, on 24-Nov-2026). Not a V2 design decision." | GA (10.2.5) | GA-14 |
| A07-21 | Impact field (OIR L4062 to L4075): "the tier's sizing effect is A09's"; "History: OPEN QUESTION (Rama answered D, Leave OPEN / not established, on 25-Nov-2026). Not a V2 design decision." | PS (6.2.5) | PS-17 |
| A07-33 (cite only) | names A09 in its Question ("A09 may cite the capital and governor handoff"); Owner field (OIR L4251) names A07; Status (L4254): "OPEN QUESTION, a records question (Rama answered D, Leave OPEN / not established, on 25-Nov-2026). The index is unchanged. ..." | GA (10.2.5) | GA-14 |

### 4.3 The 71 related records (STUDY section 13.4)

| Item | As the record states it (unchanged) | Owning part (its table) | Records |
|---|---|---|---|
| A03 P-22 | "MATCH; FACT"; owner "A03; A09" (A03 AUDIT row L1778) | RE (7.2.6) | RE-03 |
| A03 P-23 | "MATCH; FACT"; owner "A03; A09" (row L1779) | RE (7.2.6) | RE-24 |
| A03 P-25 | "MATCH; FACT"; owner "A03; A09" (row L1781) | RE (7.2.6) | RE-21 |
| A03 R-12 | "ISSUE; INTERPRETATION"; "A03 treatment group TG6 (AGREED, 11-Nov-2026)"; "AGREED" (AFR L472); in the A03 AUDIT "ISSUE (latent)"; Owner "A12, A09; A03 (storage format of the time stamps)" (A03 AUDIT L2570) | GA (10.2.6) | GA-05 |
| A03 R-15 | withdrawn; pointers only, not counted (A03 AUDIT L2599 onward; Owner L2604) | GA (10.2.6) | GA-05, GA-06 (pointers only) |
| A06 EV-20 | "MATCH"; owner "A06; A09 (the lock); A03" (A06 AUDIT row L4919) | RE (7.2.6) | RE-27 |
| A06 PQ-20 | "MATCH. Owner A06 (call sites); A01 (the class ...)" (A06 AUDIT L3997) | GA (10.2.6) | GA-13 (MATCH, A09 side) |
| A02 K-49 | "MATCH (13), FACT; ISSUE K-08 (`price_drift_threshold`)"; owners "A09, A06, A10, A20" (A02 AUDIT row L2316) | RE (7.2.6) | RE-29 |
| A02 K-72 | "MATCH (4), FACT; the dashboard's display default False (`capacity.py` L259) is a handoff to A15"; owner "A09" (A02 AUDIT L2339; the A15 row L2383) | GA (10.2.6) | GA-11 (MATCH); GA-03 |
| A02 L-12 (items 3 and 4) | "ISSUE. FACT."; Owner "A02." (A02 AUDIT L366 to L387; detail rows 3 and 4) | GA (10.2.6) | GA-03; GA-05 |
| A02 L-42 | "MATCH; FACT"; owner "A02" (row L524) | RE (7.2.6) | RE-08 |
| A02 F-20 | "ISSUE; KNOWN DEFECT (provisional)"; "Batch T4 group G1 (AGREED, 09-Nov-2026)"; "AGREED" (AFR row; A02 AUDIT L1630 to L1643) | RE (7.2.6) | RE-29 |
| A02 F-41 | "MATCH. FACT"; owner "A20; A02 (values)" (row L1740) | RE (7.2.6) | RE-29 |
| A07 SL-13 | "UNKNOWN / NOT ESTABLISHED. FACT; INTERPRETATION."; Owner "A07 (the script); A03 and the writers' owners (the updates)." (A07 AUDIT L958 to L972, Owner L968) | GA (10.2.6) | GA-02; GA-07 |
| A07 IC-011 | OPEN QUESTION on the owner cells of A01 W-23, A01 S-53 and A04 CS-31 (A07 intent-sources file L720) | GA (10.2.6) | GA-12 |
| A07 XS-17 | records observation, not counted (A07 AUDIT L4290 to L4296) | GA (10.2.6) | GA-12 |
| D-38 | context only: the Decision Register's decision on Open Issues A06-08 (reading (b)), counted once in section 2.5 | GA (10.2.6) | GA-13 (context) |
| A01 R16 | "OPEN QUESTION"; "Needed by A09 to classify C22's handed-off consequence (A01's part, the wiring, is a MATCH); can wait for the post-AUDIT discussion" (A01 AUDIT L2263) | LR (9.2.6) | LR-03 |
| A01 S-27 | MATCH; FACT; owner cell "A01 (call site); A09; A13" (A01 AUDIT row L520); "MATCH; FACT (A09 and A13 own the internals; B-22)" (row L1994) | PS (6.2.6) | PS-25 (MATCH, A09 side) |
| A01 W-08 | "MATCH (IC-44 recorded)"; "FACT; HISTORICAL"; owner cell "A01; A09, A12" (A01 AUDIT row L529) | LR (9.2.6) | LR-28 (MATCH, A09 side) |
| A01 W-23 | "MATCH; FACT (A09, A07)"; owner cell "A01 (call site); A09, A07" (A01 AUDIT L532; the detail row L2006) | GA (10.2.6) | GA-12 |
| A02 K-40 | "NO MATCH PART: K-05"; owners "A04, A06, A07, A09" (A02 AUDIT row L2307); K-05: "ISSUE; FACT; INTERPRETATION"; "Batch T5 group G3 (AGREED, 09-Nov-2026)"; "AGREED" (AFR L301) | XC (11.2.6) | XC-10 (MATCH, A09 side; K-40 and K-05 keep A02's records) |
| A02 K-41 | "NO MATCH PART: K-05"; owners "A06, A07, A09" (row L2308) | XC (11.2.6) | XC-10 |
| A02 K-42 | "NO MATCH PART: K-05"; owners "A04, A09, A11" (row L2309) | XC (11.2.6) | XC-10 |
| A02 K-47 | "MATCH (9), FACT; ISSUE K-07 (2), K-08 (`slm_margin_buffer_pct`), K-10 (`max_allowed`); the BRACKET_ORDER leverage note is in K-06"; owners "A09, A10, A11, A13" (row L2314) | XC (11.2.6) | XC-11 (MATCH, the configuration path); the per-key records cited |
| A02 K-48 | "MATCH (12), FACT; ISSUE K-08 (2), K-09 (3)"; owners "A09, A20, A16" (row L2315) | XC (11.2.6) | XC-11; the PS records cited |
| A02 K-71 | "MATCH (4), FACT; the revert script's copies are 13.2 item 16 (other part)"; owner "A09" (row L2338) | XC (11.2.6) | XC-11; LR-36, LR-28 (cited) |
| A03 H-03 | "ISSUE (the header's claim is not true of the DDL). FACT; INTERPRETATION" (A03 AUDIT L764); Owner "A03; A09 (`fm_ledger` meaning), A11 (slippage tables), A20 (pre-flight tables)" (A03 AUDIT L766) | LR (9.2.6) | LR-31 (MATCH, A09 side) |
| A03 H-30 | "MATCH; FACT"; owner cell "A09; A03" (A03 AUDIT row L1058) | LR (9.2.6) | LR-30 (MATCH, A09 side) |
| A03 H-36 | "MATCH; FACT"; owner cell "A09; A03" (A03 AUDIT row L1064) | FL (8.2.6) | FL-33 (MATCH, A09 side) |
| A03 P-05 | "ISSUE; FACT; INTERPRETATION"; "A03 treatment group TG5 (AGREED, 11-Nov-2026)"; "AGREED" (AFR L427); Owner "A03 (the setters); A11 (the retry manager); A12 (stuck-EXITING reader); A09 (governor windows)." (A03 AUDIT L1642) | GA (10.2.6) | GA-02 (MATCH part) |
| A03 P-09 | "ISSUE (a conflict between sources that the code resolves differently method by method). FACT; INTERPRETATION; HISTORICAL" (A03 AUDIT L1695); Owner "A03 (the joins); A10 (the multiplicity, P04-S212); A09, A12 (consumers)" (A03 AUDIT L1697) | LR (9.2.6) | LR-07 |
| A03 P-16 | "MATCH; FACT"; owner "A03; A09" (row L1772) | RE (7.2.6) | RE-19 |
| A03 P-17 | "MATCH; FACT"; owner "A03; A09" (row L1773) | RE (7.2.6) | RE-20 |
| A03 P-19 | "MATCH; FACT"; owner "A03; A09" (row L1775) | RE (7.2.6) | RE-20 |
| A03 P-24 | "MATCH; FACT"; owner "A03; A09" (row L1780) | RE (7.2.6) | RE-07 |
| A03 R-32 | "MATCH with a recorded conflict (replaced by the later source); FACT"; owner cell "A09" (A03 AUDIT row L2638) | LR (9.2.6) | LR-29 (MATCH, A09 side) |
| A03 R-42 | "MATCH; FACT"; owner cell "A06, A09, A10, A11, A12, A13" (A03 AUDIT row L2648) | LR (9.2.6) | LR-32 (MATCH, A09 side) |
| A04 RD-27 | "MATCH; FACT; UNKNOWN / NOT ESTABLISHED (the symmetry claim and the broker's pricing basis, P03-S280)" (A04's statement ID); owner "A04 (A09 for sizing)" (A04 AUDIT row L2880) | PS (6.2.6) | PS-05 (its MATCH part) |
| A05 IN-15 | "MATCH; FACT"; owner "A05; A09 (the lambda's use)" (A05 AUDIT row L1990) | RE (7.2.6) | RE-30 |
| A06 ET-06 | "UNKNOWN / NOT ESTABLISHED; FACT; INTERPRETATION; HISTORICAL; OPEN QUESTION"; "None (UNKNOWN / NOT ESTABLISHED items receive no treatment)"; "UNKNOWN / NOT ESTABLISHED (no treatment)" (AFR row; owner includes "A07 and A09 (the admission decisions before it, decision B)", A06 AUDIT L5162) | RE (7.2.6) | RE-13 |
| A06 EV-06 | "ISSUE (minor); FACT; INTERPRETATION; HISTORICAL"; "A06 treatment group TG10 (AGREED, 19-Nov-2026)"; "AGREED" (AFR L1196); owner "A06; A09 (the release)" (A06 AUDIT L4551) | FL (8.2.6) | FL-24, FL-33 |
| A06 EV-08 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "A06 treatment group TG7 (AGREED, 19-Nov-2026)"; "AGREED" (AFR L1198); owner "... A09, A10 and A12 (reservations and orders across a restart)" (A06 AUDIT L4629 to L4630) | FL (8.2.6) | FL-12 route (h) |
| A06 EV-22 | "MATCH ... Owner A06; A04 (RD-14 ...); A09 (the re-anchor decision)" (A06 AUDIT row L4921) | PD (5.2.6) | PD-11 |
| A07 HG-22 | "UNKNOWN / NOT ESTABLISHED"; Owner "A07 (the rule); A05 (the reference data the quote carries); A09 (the margin constant)" (A07 AUDIT L2966 to L2978) | PD (5.2.6) | PD-06; PD-16 point 8 |
| A07 HG-26 | "MATCH ... Owner A07; A09 (the margin constant)" (A07 AUDIT row L2987) | PD (5.2.6) | PD-22 |
| A07 HG-27 | "MATCH ... That the unchecked price reaches A09's and A10's code is WA-07's own record" (A07 AUDIT row L2988) | PD (5.2.6) | PD-14 |
| A07 QS-17 | "MATCH; FACT. Owner A07; A09 (the multiplier)" (A07 AUDIT row L2509) | PS (6.2.6) | PS-17 (MATCH, A09 side) |
| A07 RP-04 | "UNKNOWN / NOT ESTABLISHED; FACT; HISTORICAL; INTERPRETATION"; no treatment (AFR row; owner includes "A09 (the admission decisions after screening)", A07 AUDIT L3607) | RE (7.2.6) | RE-13 |
| A07 RP-11 | "UNKNOWN / NOT ESTABLISHED. FACT about the files; UNKNOWN for the values in force"; Owner "A02 (the configuration); A07 (its readers); A01, A06, A09, A18 (their keys)." (A07 AUDIT L3705) | XC (11.2.6) | XC-11; PD-16 (cited) |
| A07 RP-12 | "UNKNOWN / NOT ESTABLISHED"; Owner "A07; A06, A08, A09, A10 (their steps of each path)" (A07 AUDIT L3709 to L3722) | PD (5.2.6) | PD-16 points 2, 3 and 6; PD-25; PD-12 |
| A07 RP-14 | "MATCH (A07 side); FACT; INTERPRETATION"; owner "A06 (the claim); A07 (no guard of its own, as designed); A09" (row L3734) | RE (7.2.6) | RE-04 |
| A07 RP-21 | "MATCH; FACT; INTERPRETATION" (A07 AUDIT row L3741); owner cell "A06 (orchestration); A07 (its two steps); A01, A08, A09, A10, A18 (theirs)" | XC (11.2.6) | XC-08 (MATCH, A09 side); GA-13, PD-11, RE-27 (cited) |
| A07 SX-17 | "UNKNOWN / NOT ESTABLISHED; FACT; HISTORICAL; INTERPRETATION"; no treatment (AFR row; owner includes "A09 (admission decisions after screening)", A07 AUDIT L2063) | RE (7.2.6) | RE-13 |
| A07 SX-30 | context only: "MATCH. Owner A07; A09 (the decisions not taken here)" (row L2118) | XC (11.2.6) | XC-06 (records point, not counted) |
| A08 RT-19 | "UNKNOWN / NOT ESTABLISHED, with a MATCH part"; owners include "A09 and A10 (sizing, placement and the slippage guard, interface)"; its question: whether a non-finite price reaches a V1 candidate on the direct path is A06's and A09's (A08 AUDIT L2484 to L2496) | PD (5.2.6) | PD-14 |
| A01 S-07 | "ISSUE (G5a, SPEC and CT-085 against the code; MAIN6 agrees with the code). FACT; sources conflict (IC-29)" (A01 AUDIT L1295); Owner "A01" (L1296) | LR (9.2.6) | LR-33 (MATCH, A09 side; S-07 keeps A01's record) |
| A02 T-26 | row L1273: "the inverted SL arithmetic is the consumer's (`signal_processor.py` L1836 to L1839; A06, A09)" | PD (5.2.6) | PD-23 |
| A03 R-02 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "A03 treatment group TG5 (AGREED, 11-Nov-2026)"; "AGREED" (AFR L462); the capital consequence named as "A09's and A12's" (A03 AUDIT L2429) | FL (8.2.6) | FL-06 |
| A04 CS-05 | "ISSUE; FACT; INTERPRETATION"; "A04 treatment group TG17 (AGREED, 13-Nov-2026)"; "AGREED" (AFR L814); "which reservation, if any, is then released is A06's and A09's to establish" (A04 AUDIT L3089) | FL (8.2.6) | FL-24 (MATCH, A09 side) |
| A06 EV-11 | "ISSUE (latent); FACT; INTERPRETATION; HISTORICAL"; "A06 treatment group TG6 (AGREED, 19-Nov-2026)"; "AGREED" (AFR row); L4743: "only the later admission checks (A09's) could stop a second order" | RE (7.2.6) | RE-04 |
| A06 EV-19 | "MATCH (the order and the contracts follow the sources)"; owner "A06 up to the line, A07 after it; which reading holds is OPEN FOR RAMA" (A06 AUDIT row L4918) (the line decided by D-38, reading (b); OIR A06-08) | XC (11.2.6) | XC-08 |
| A06 PQ-08 | "ISSUE (minor); FACT; HISTORICAL"; "A06 treatment group TG16 (AGREED, 19-Nov-2026)"; "AGREED" (AFR L1189); item (8): "the lot size it passes to the sizer is `strategy_obj.lot_size` (L1119; the sizer is A09's)" (A06 AUDIT L3892 to L3945) | PS (6.2.6) | PS-24 (MATCH, A09 side; PQ-08 keeps A06's record) |
| A07 QS-04 | "UNKNOWN / NOT ESTABLISHED, with a MATCH part; FACT; HISTORICAL; INTERPRETATION"; "None (UNKNOWN / NOT ESTABLISHED items receive no treatment)"; "UNKNOWN / NOT ESTABLISHED (no treatment)" (AFR L1372); Owner "A07." (A07 AUDIT L2370); L2369: "the tier's sizing effect is A09's" | XC (11.2.6) | XC-03 point 2; PS-17 (cited) |
| A07 RP-01 | context only: L3561, "after a pass, A06's and A09's later statuses" | XC (11.2.6) | XC-06 |
| A07 SR-19 | L1607: "the heartbeat, then A09's `_derive_prices`" | PD (5.2.6) | PD-23 |
| A08 XW-07 | context only: L3237, a records observation listing A07 EG-01's Owner field as naming A09 | XC (11.2.6) | XC-06 |
| A07 focused question Q15 | context only: L487, "The exact decision handed to A09; what A07 does not decide" | XC (11.2.6) | XC-06 |
| A07 focused question Q18 | context only: L490, "... the handoff to A09" | XC (11.2.6) | XC-06 |
| A07-SP-162 | context only: L288, repeated L3534, "the multiplier is A09's" | XC (11.2.6) | XC-06 |
| A07-SP-167 | context only: L293, repeated L3539, "a placement constraint A09 or A10 owns" | XC (11.2.6) | XC-06 |

### 4.4 What stays as recorded

- **A06-09** stays OPEN, with its ID, owners, classification and treatment unchanged (D-44, P2): the effects behind A02's T-07, T-12 and A02-03 are recorded as A09-side code facts, not as a confirmation (part PD: PD-08, PD-24).
- **A07 IC-011** is not closed (D-44, P3): the related record is disposed at A09's side in part GA (GA-12); the owner cells of A01 W-23, A01 S-53 and A04 CS-31 stay exactly as written.
- **The ownership of `shadow_trades`** (A03 H-49) is not decided: part GA records A09's side (GA-06), and A09-Q-03 stays a draft question (section 14).
- **A01-12 and A08-29** are not re-asked: A01-12 goes with LR-03 (part LR's table 9.2.5), and A08-29 is not reopened by PD-12's use of A08's retest band and buffer (D-44, P1).
- **D-38** (decided): the line of A06 EV-19 that D-38 decided (reading (b)) is recorded as decided in XC-08, wherever part XC's first text called it open; A06-08 is a cite-only entry, decided by D-38, disposed in part GA (GA-13) with A07-02 and A07-33 (A07's), also cite-only.
- No inherited item, register entry or related record changes owner, ID, classification, treatment or status by this AUDIT; the Audit Findings Register and the Open Issues Register are not changed (section 1.1).

