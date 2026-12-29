# S3 — Known issues and historical findings

**Status:** APPROVED — synthesis deliverable S3 (Document 04, section 14), approved by Rama on 2026-12-29 (Decision Register, D-85), after ChatGPT's review.
**Date:** 2026-12-29
**Revision history:** First version, 2026-12-29: written by Claude on ChatGPT's S3 direction of 29-Dec-2026, which Rama authorised the same day. Final version, 2026-12-29: status and history only.
**Purpose and scope:** One view of every finding in the Audit Findings Register (AFR) and every entry in the Open Issues Register (OIR), reconciled with the approved RECONCILED TOPIC RECORDS of A01 to A17, A19 and A20, and of the historical material that those records preserve. It consolidates only: it is no new study or audit and no design for the new system.
**Source:** algocore_system, branch main, commit `9156b1af25b77a54623a2f73e29f511c77e04959`: the 19 approved RECONCILED TOPIC RECORDS, the AFR, the OIR, the Decision Register and the Source Inventory; the approved AUDITs where section 3 says so. The legacy baseline behind them is trading-system-prod-snapshot, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21); it was not opened for S3.
**Related documents:** `evidence/S3_RECONCILIATION_CROSSWALK_2026-12-29.csv` (every row behind this document), `evidence/S3_CHECK_PROGRAM_2026-12-29.py`, `evidence/S3_CHECK_RESULTS_2026-12-29.txt`, `evidence/S3_MANIFEST_2026-12-29.md`.

**No change is made by S3.** No ID, classification, result, status, treatment, severity, owner, register row, topic record or decision is changed, closed, merged, split or proposed for change. Where this document and a topic record differ, the topic record is right.

## 1. The result in short

- **Findings.** The AFR holds 1,867 finding rows: 1,621 ISSUE and 246 UNKNOWN / NOT ESTABLISHED. Every row was found in its owner topic's record (section 11 for ISSUE, section 12 for UNKNOWN), and no record holds a counted finding that the AFR lacks.
- **Open issues.** The OIR holds 589 entries. Every entry is cited in its own topic's record. 582 are OPEN, 3 are open in part and 4 are answered.
- **Differences.** 15 differences or observations are listed in section 9. None changes a finding's result, status, treatment or owner. Seven are points of record keeping that no source corrects; they are marked there for ChatGPT and Rama.
- **KNOWN DEFECT.** The label is given to 62 findings (54 of them provisional, 8 in A01 without that word) and contested for 53 (section 6).
- **Treatment.** 1,383 ISSUE findings are AGREED, 19 agreed in part, 208 OPEN and 11 covered by an earlier topic's treatment. Agreement to a treatment means only what the source says of it; it approves no requirement of the new system.
- **Historical material.** 885 lines of the records are carried as HISTORICAL material in four kinds (section 8). They are not findings and are never added to them.

## 2. Sources and where each topic stands

Exact files, sections and line ranges at commit `9156b1af`. The evidence of each finding (legacy file and line) and its AUDIT record stand in its crosswalk row, word for word from the AFR. SHA-256 values of the sources stand in the manifest.

| Topic | RECONCILED TOPIC RECORD (authoritative) | Approved by | ISSUE (section 11) | UNKNOWN (section 12) | KNOWN DEFECT (section 10) | AFR rows | OIR entries |
|---|---|---|---|---|---|---|---|
| A01 | `A01_RECONCILED_TOPIC_RECORD_2026-11-06.md` | D-30 | L230 to L246 | L247 to L254 | L215 to L229 | L53 to L164 | L54 to L414 |
| A02 | `A02_RECONCILED_TOPIC_RECORD_2026-11-09.md` | D-31 | L217 to L259 | L260 to L272 | L206 to L216 | L221 to L331 | L451 to L661 |
| A03 | `A03_RECONCILED_TOPIC_RECORD_2026-11-11.md` | D-32 | L278 to L296 | L297 to L305 | L258 to L277 | L365 to L612 | L736 to L1486 |
| A04 | `A04_RECONCILED_TOPIC_RECORD_2026-11-14.md` | D-33 | L251 to L283 | L284 to L291 | L238 to L250 | L696 to L893 | L1547 to L2087 |
| A05 | `A05_RECONCILED_TOPIC_RECORD_2026-11-17.md` | D-35 | L307 to L330 | L331 to L340 | L297 to L306 | L959 to L1071 | L2164 to L2944 |
| A06 | `A06_RECONCILED_TOPIC_RECORD_2026-11-20.md` | D-37 | L333 to L353 | L354 to L363 | L323 to L332 | L1131 to L1228 | L3015 to L3705 |
| A07 | `A07_RECONCILED_TOPIC_RECORD_2026-11-25.md` | D-40 | L290 to L345 | L346 to L358 | L272 to L289 | L1309 to L1441 | L3762 to L4242 |
| A08 | `A08_RECONCILED_TOPIC_RECORD_2026-11-30.md` | D-43 | L313 to L351 | L352 to L364 | L279 to L312 | L1502 to L1588 | L4302 to L4827 |
| A09 | `A09_RECONCILED_TOPIC_RECORD_2026-12-08.md` | D-47 | L365 to L485 | L486 to L511 | L325 to L364 | L1659 to L1757 | L4917 to L5892 |
| A10 | `A10_RECONCILED_TOPIC_RECORD_2026-12-10.md` | D-51 | L328 to L395 | L396 to L407 | L286 to L327 | L1847 to L1891 | L5957 to L6557 |
| A11 | `A11_RECONCILED_TOPIC_RECORD_2026-12-21.md` | D-60 | L593 to L839 | L840 to L909 | L547 to L592 | L2138 to L2345 | L6668 to L7958 |
| A12 | `A12_RECONCILED_TOPIC_RECORD_2026-12-22.md` | D-64 | L398 to L517 | L518 to L529 | L363 to L397 | L2388 to L2484 | L7997 to L8207 |
| A13 | `A13_RECONCILED_TOPIC_RECORD_2026-12-23.md` | D-66 | L335 to L405 | L406 to L415 | L315 to L334 | L2524 to L2574 | L8237 to L8312 |
| A14 | `A14_RECONCILED_TOPIC_RECORD_2026-12-26.md` | D-75 | L388 to L474 | L475 to L486 | L358 to L387 | L2859 to L2905 | L8847 to L8892 |
| A15 | `A15_RECONCILED_TOPIC_RECORD_2026-12-27.md` | D-78 | L280 to L367 | L368 to L381 | L257 to L279 | L2945 to L2986 | L8933 to L9113 |
| A16 | `A16_RECONCILED_TOPIC_RECORD_2026-12-23.md` | D-69 | L331 to L405 | L406 to L414 | L301 to L330 | L2615 to L2668 | L8352 to L8577 |
| A17 | `A17_RECONCILED_TOPIC_RECORD_2026-12-24.md` | D-71 | L350 to L424 | L425 to L435 | L326 to L349 | L2710 to L2754 | L8611 to L8746 |
| A19 | `A19_RECONCILED_TOPIC_RECORD_2026-12-28.md` | D-81 | L308 to L407 | L408 to L419 | L272 to L307 | L3028 to L3084 | L9171 to L9606 |
| A20 | `A20_RECONCILED_TOPIC_RECORD_2026-12-24.md` | D-73 | L310 to L363 | L364 to L373 | L290 to L309 | L2793 to L2814 | L8774 to L8819 |

Registers: `AUDIT_FINDINGS_REGISTER_2026-11-06.md` (AFR), `OPEN_ISSUES_REGISTER_2026-11-05.md` (OIR), `DECISION_REGISTER_2026-11-04.md`, `SOURCE_INVENTORY_2026-11-04.md`, all in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`. The treatment decisions stand in the AFR under each topic's heading "treatment decisions", and in section 18 of the topic records.

## 3. Method and how to read this

1. Every AFR row and OIR entry was read by program and matched one to one, by its exact ID and topic, with the line of the topic record that carries it.
2. Title, result, severity and treatment group were compared wherever the record repeats them. Differences are in section 9.
3. References from one topic to another's finding were resolved. They stay references: each finding has one owner, the topic of its AFR row.
4. Where section 10 of a topic record gives no KNOWN DEFECT position for a finding by its ID, the AUDIT's own words were copied to the crosswalk with their line. The approved AUDITs were read by program for this, for the existence of cited IDs and for line references, and for nothing else.

**The crosswalk** has one row for each unit below. It needs more than finding rows, because a topic record also counts MATCH results, preserves historical lines and names IDs that are not counted. The column `record_type` keeps them apart, so that no total mixes them.

| `record_type` | Rows | Unit |
|---|---|---|
| FINDING | 1,867 | one AFR row |
| OPEN ISSUES REGISTER ENTRY | 589 | one OIR entry |
| MATCH TOTAL (count only) | 19 | one total per topic; MATCH records have no register row |
| ID NOT COUNTED | 66 | one ID that a record names as withdrawn, unused, a pointer or a records observation |
| HISTORICAL (four kinds) | 885 | one line of a topic record |
| **All** | **3,426** | |

**Kept apart in the crosswalk.** `result` is the audit result (ISSUE, UNKNOWN / NOT ESTABLISHED, MATCH). `classification` is the AFR's exact wording. The `label_…` columns say only that the row's text uses the word FACT, UNKNOWN, INTERPRETATION, HISTORICAL or OPEN QUESTION. `kd_position` is the KNOWN DEFECT position. `treatment`, `treatment_code` and `status` are the AFR's; `treatment_state` groups the status for counting. A treatment never decides a KNOWN DEFECT reading.

**Treatment codes** occur as codes from A07 on. T1: agree with the finding and carry it forward as a Phase 2 input. T2: agree with the finding, not carried forward. T3: treatment left OPEN. For A14, A17 and A20 the register adds that T1 is agreement to the treatment only and does not finally accept the underlying finding. A01 to A06 give the status in words; the names "Batch T1" to "Batch T5" of A02 are batch names, not codes.

## 4. Totals

### 4.1 Findings by topic and result

Unit: findings. "Counted in the topic record" is the record's own total (ISSUE, UNKNOWN and MATCH, its section 9).

| Topic | ISSUE | UNKNOWN / NOT ESTABLISHED (register) | AFR rows | MATCH (record only) | Counted in the topic record | OIR entries |
|---|---|---|---|---|---|---|
| A01 | 107 | 5 | 112 | 101 | 212 | 25 |
| A02 | 103 | 8 | 111 | 149 | 260 | 15 |
| A03 | 206 | 42 | 248 | 308 | 556 | 51 |
| A04 | 178 | 20 | 198 | 144 | 342 | 37 |
| A05 | 89 | 24 | 113 | 85 | 198 | 53 |
| A06 | 84 | 14 | 98 | 58 | 156 | 47 |
| A07 | 87 | 46 | 133 | 103 | 236 | 33 |
| A08 | 72 | 15 | 87 | 75 | 162 | 36 |
| A09 | 80 | 19 | 99 | 80 | 179 | 66 |
| A10 | 40 | 5 | 45 | 47 | 92 | 41 |
| A11 | 194 | 14 | 208 | 125 | 333 | 87 |
| A12 | 92 | 5 | 97 | 54 | 151 | 15 |
| A13 | 48 | 3 | 51 | 52 | 103 | 6 |
| A14 | 42 | 5 | 47 | 50 | 97 | 4 |
| A15 | 35 | 7 | 42 | 69 | 111 | 13 |
| A16 | 52 | 2 | 54 | 46 | 100 | 16 |
| A17 | 41 | 4 | 45 | 31 | 76 | 10 |
| A19 | 52 | 5 | 57 | 40 | 97 | 30 |
| A20 | 19 | 3 | 22 | 42 | 64 | 4 |
| **Total** | **1,621** | **246** | **1,867** | **1,659** | **3,525** | **589** |

The two bases differ by one: 1,621 + 246 + 1,659 = 3,526 against 3,525. The AFR gives A01 C38a's concurrency part its own UNKNOWN row, while the A01 record counts C38a once, as a MATCH (D-S3-01). MATCH records have no AFR row.

### 4.2 Findings by status and treatment

Unit: findings. The one OPEN finding of A01 is C32, which has no treatment code.

| Topic | AGREED | Agreed in part, open in part | OPEN | Covered by an earlier topic | No treatment (UNKNOWN) | T1 | T2 | T3 |
|---|---|---|---|---|---|---|---|---|
| A01 | 96 | 10 | 1 | 0 | 5 | 0 | 0 | 0 |
| A02 | 94 | 9 | 0 | 0 | 8 | 0 | 0 | 0 |
| A03 | 206 | 0 | 0 | 0 | 42 | 0 | 0 | 0 |
| A04 | 178 | 0 | 0 | 0 | 20 | 0 | 0 | 0 |
| A05 | 89 | 0 | 0 | 0 | 24 | 0 | 0 | 0 |
| A06 | 84 | 0 | 0 | 0 | 14 | 0 | 0 | 0 |
| A07 | 77 | 0 | 0 | 10 | 46 | 77 | 0 | 0 |
| A08 | 71 | 0 | 0 | 1 | 15 | 71 | 0 | 0 |
| A09 | 0 | 0 | 80 | 0 | 19 | 0 | 0 | 80 |
| A10 | 0 | 0 | 40 | 0 | 5 | 0 | 0 | 40 |
| A11 | 194 | 0 | 0 | 0 | 14 | 194 | 0 | 0 |
| A12 | 92 | 0 | 0 | 0 | 5 | 87 | 5 | 0 |
| A13 | 48 | 0 | 0 | 0 | 3 | 47 | 1 | 0 |
| A14 | 42 | 0 | 0 | 0 | 5 | 42 | 0 | 0 |
| A15 | 0 | 0 | 35 | 0 | 7 | 0 | 0 | 35 |
| A16 | 52 | 0 | 0 | 0 | 2 | 52 | 0 | 0 |
| A17 | 41 | 0 | 0 | 0 | 4 | 41 | 0 | 0 |
| A19 | 0 | 0 | 52 | 0 | 5 | 0 | 0 | 52 |
| A20 | 19 | 0 | 0 | 0 | 3 | 19 | 0 | 0 |
| **Total** | **1,383** | **19** | **208** | **11** | **246** | **630** | **6** | **207** |

### 4.3 Open Issues Register entries

Unit: entries. The kind follows the entry's Status field. An OIR entry often names several findings, and one finding can stand in several entries, so these totals are never added to those of 4.1.

| Topic | History, intent or other question | KNOWN DEFECT reading or label | Treatment | Process or records point | Entries | OPEN | Open in part | Answered |
|---|---|---|---|---|---|---|---|---|
| A01 | 24 | 0 | 1 | 0 | 25 | 22 | 0 | 3 |
| A02 | 15 | 0 | 0 | 0 | 15 | 14 | 1 | 0 |
| A03 | 51 | 0 | 0 | 0 | 51 | 51 | 0 | 0 |
| A04 | 37 | 0 | 0 | 0 | 37 | 37 | 0 | 0 |
| A05 | 53 | 0 | 0 | 0 | 53 | 53 | 0 | 0 |
| A06 | 41 | 0 | 0 | 6 | 47 | 46 | 1 | 0 |
| A07 | 33 | 0 | 0 | 0 | 33 | 32 | 0 | 1 |
| A08 | 26 | 4 | 0 | 6 | 36 | 35 | 1 | 0 |
| A09 | 22 | 12 | 30 | 2 | 66 | 66 | 0 | 0 |
| A10 | 13 | 0 | 28 | 0 | 41 | 41 | 0 | 0 |
| A11 | 56 | 5 | 0 | 26 | 87 | 87 | 0 | 0 |
| A12 | 6 | 9 | 0 | 0 | 15 | 15 | 0 | 0 |
| A13 | 3 | 3 | 0 | 0 | 6 | 6 | 0 | 0 |
| A14 | 2 | 2 | 0 | 0 | 4 | 4 | 0 | 0 |
| A15 | 1 | 5 | 7 | 0 | 13 | 13 | 0 | 0 |
| A16 | 5 | 11 | 0 | 0 | 16 | 16 | 0 | 0 |
| A17 | 5 | 5 | 0 | 0 | 10 | 10 | 0 | 0 |
| A19 | 2 | 19 | 9 | 0 | 30 | 30 | 0 | 0 |
| A20 | 3 | 1 | 0 | 0 | 4 | 4 | 0 | 0 |
| **Total** | **398** | **76** | **75** | **40** | **589** | **582** | **3** | **4** |

Open in part: A02-01, A06-08 and A08-14. Answered: A01-01, A01-02 and A01-04 (by Rama, treatment AGREED) and A07-04. IDs that do not exist by design: A02-06 and A02-07 (withdrawn), A05-24, A05-42 and A05-56 (reserved), and A14-05 to A14-15 (an option that was not chosen, A14 record L674).

### 4.4 IDs that are named but not counted

Unit: IDs (66). None has an AFR row.

| Topic | IDs | Why it is not counted, as the record says | Record line |
|---|---|---|---|
| A01 | C21b | REJECTED as not material | L211 |
| A01 | C38b | HANDED OFF, not an A01 path | L211 |
| A02 | F-02, F-05 | merged into T-02 and T-19 | L201 |
| A02 | F-18 | INFORMATION | L201 |
| A02 | F-19 | WITHDRAWN | L201 |
| A03 | N-09, Q-02, Q-15, R-15, U-16, U-19, G-14, G-18, G-46, J-21 | WITHDRAWN, counted once elsewhere | L253 |
| A04 | CS-06, CS-09, MO-18, TT-29 | WITHDRAWN, counted once elsewhere | L234 |
| A06 | EV-16 | WITHDRAWN | L318 |
| A06 | WA-02, EV-15, XA-12 | records observation | L318 |
| A07 | SL-09, SR-09, EG-03, EG-04, RP-22, XS-11, XS-12, XS-13, XS-14, XS-15, XS-16, XS-17 | records observation | L807 |
| A08 | FC-18, VO-19, RT-20, SC-02, SC-09, XW-06, XW-07, XW-08, XW-09, XW-10 | records observation | L740, L741, L742, L743, L744, L745, L746, L747, L748, L749 |
| A09 | LR-19, LR-20, XC-04 | pointer | L295 |
| A09 | PD-17, FL-22, LR-21, LR-22, GA-09 | records observation | L295 |
| A09 | XC-05, XC-06 | records point | L295 |
| A10 | AS-21 | pointer to AE-21 | L261 |
| A10 | AS-32 | records observation | L261 |
| A10 | AE-17, AE-18, AE-19, AE-20 | unused | L261 |
| A11 | FP-41 | retired, its evidence is in LC-05 | L374 |
| A17 | UN-01 | WITHDRAWN | L318 |
| A20 | CH-05, FX-03 | not used any more | L280 |

A07 has one more records observation without an ID. A11 has eight observations of its records in section 20.2, seven of them with OIR entries.

## 5. The findings by topic

Each table lists every ISSUE finding once, under the treatment group, batch item or register entry that the source gives it, with the source's own heading. The statement, evidence, exact classification, severity and status of each finding are in the crosswalk, by topic and ID. A finding stands here under its owner only; IDs repeat between topics, so an ID is complete only with its topic.

### 5.1 A01: System orchestration, startup, runtime and shutdown

Record: `A01_RECONCILED_TOPIC_RECORD_2026-11-06.md`, sections 11 and 12 (approved, D-30). 107 ISSUE, 5 UNKNOWN / NOT ESTABLISHED; 25 register entries (A01-01 to A01-25).

| Treatment group or entry, as the source names it | ISSUE findings | Treatment |
|---|---|---|
| C1 (KD), decided with A01-01 | C1 (1) | AGREED |
| C32 (an ISSUE in neither list) | C32 (1) | OPEN |
| Group A — start-up failures that end with the wrong exit code or message | C2, C3, C9, M-33, S-39, C4, C12, S-52, B-03, M-24 (10) | AGREED |
| Group B — start-up order, and cleaning up after a failed start | C13, C14, C15, C16, C37, C41, B-26, S-51, W-13, S-25 (10) | AGREED |
| Group C — start type, session record and configuration-change detection | S-11, C5, C6, C7a, C7b, C7c, C7d, C33, B-15, S-07, S-17 (11) | AGREED |
| Group D — time, calendar, holidays and fixed clock times | C10g, C10a, C10b, C10c, C10e, C11, C23, C24a, C35, B-33, B-34, B-35, B-36, B-37, B-39 (15) | AGREED (9: C10g, C10e, C23, C24a, B-34, B-35, B-36, B-37, B-39); part AGREED, part OPEN (6: C10a, C10b, C10c, C11, C35, B-33) |
| Group E — shutdown, supervision and logging at exit | C17, C18, C19, C20, C21c, C25, C28, C34, B-28, W-04, W-10 (11) | AGREED (9: C17, C18, C19, C20, C21c, C28, C34, B-28, W-10); part AGREED, part OPEN (2: C25, W-04) |
| Group F — start-up checks and their descriptions | C8, C30, B-07, S-38, S-40, S-42, S-44, S-45, S-46, S-56, S-22 (11) | AGREED (9: C8, B-07, S-38, S-40, S-44, S-45, S-46, S-56, S-22); part AGREED, part OPEN (2: C30, S-42) |
| Group G — single instance and ports | C31, B-32 (2) | AGREED |
| Group H — configuration, credentials and accounts | C36a, C36b, C40, M-32, M-34, M-35, M-36, M-37, M-38, M-39, M-40 (11) | AGREED |
| Group I — internal events and error types | C29, C36d, M-04, M-05, M-06, M-07, M-08, M-11, M-12, M-13, M-15, M-16, M-19, M-20, M-21, M-23, M-28, M-29, M-30, M-31 (20) | AGREED |
| Group J — documentation and operator text | B-01, B-05, B-16, B-19 (4) | AGREED |

UNKNOWN / NOT ESTABLISHED (5): B-40, B-41, M-41, W-24, C38a (concurrency).

KNOWN DEFECT given (8): C1, C2, C3, C9, C10g, M-33, S-11, S-39.

### 5.2 A02: Configuration and effective settings

Record: `A02_RECONCILED_TOPIC_RECORD_2026-11-09.md`, sections 11 and 12 (approved, D-31). 103 ISSUE, 8 UNKNOWN / NOT ESTABLISHED; 15 register entries (A02-01 to A02-05, A02-08 to A02-17).

| Treatment group or entry, as the source names it | ISSUE findings | Treatment |
|---|---|---|
| Batch T1, G1 — dates and times at load | L-01, L-02, L-03, L-06, L-17 (5) | AGREED |
| Batch T1, G2 — required settings and code defaults | L-04, L-13 (2) | AGREED |
| Batch T1, G3 — strict validation | L-09, L-10, L-11, L-12, L-14, L-15 (6) | AGREED |
| Batch T1, G4 — load failure handling | L-07, L-08 (2) | AGREED |
| Batch T1, G5 — structure and descriptions | L-05, L-16 (2) | AGREED |
| Batch T2, G1 — the key-usage validator | V-01, V-02, V-03 (3) | AGREED |
| Batch T2, G2 — the auditor | V-04, V-05, V-06, V-07, V-09 (5) | AGREED |
| Batch T2, G3 — the daily snapshot | V-10, V-11 (2) | AGREED |
| Batch T2, G4 — what the snapshot logs | V-13 (1) | AGREED |
| Batch T3, G1 — loading strategy files | T-01, T-03, T-04, T-05, T-16 (5) | AGREED |
| Batch T3, G2 — value rules and units | T-06, T-07, T-12 (3) | AGREED |
| Batch T3, G3 — unread fields, side readers and cross-checks | T-02, T-14, T-15, T-20 (4) | AGREED |
| Batch T3, G4 — out-of-date descriptions | T-13, T-17, T-18, T-19 (4) | AGREED |
| Batch T4, G1 — the TEMP revert tool | F-20, F-21, F-23, F-24 (4) | AGREED |
| Batch T4, G2 — configuration files outside the loader and their headers | F-01, F-03, F-04, F-06, F-07, F-08, F-09, F-11, F-12 (9) | AGREED |
| Batch T4, G3 — environment variable names | F-10, F-13, F-14, F-16, F-17 (5) | AGREED |
| Batch T5, G1 — settings that govern nothing | K-01, K-08, K-09, K-13, K-14, K-18, K-25, K-26, K-28, K-29, K-30, K-32 (12) | AGREED |
| Batch T5, G2 — values bypassed by fixed numbers or copies | K-02, K-06, K-10, K-11, K-15, K-19, K-20, K-23, K-27, K-31, K-33 (11) | AGREED |
| Batch T5, G3 — settings read in different ways | K-04, K-05, K-12, K-16, K-17, K-21, K-22, K-24 (8) | AGREED |
| Batch T5, G4 — a stale comment | X-01 (1) | AGREED |
| F-22, decided with A02-01 | F-22 (1) | part AGREED, part OPEN |
| K-03, K-07 (its stop-loss-offset part) and K-34, decided with A02-10, A02-11 and A02-12 | K-03, K-07, K-34 (3) | part AGREED, part OPEN |
| T-08 to T-11, decided with A02-02 to A02-05 | T-08, T-09, T-10, T-11 (4) | part AGREED, part OPEN |
| V-08, decided with A02-08 | V-08 (1) | part AGREED, part OPEN |

UNKNOWN / NOT ESTABLISHED (8): L-18, V-14, V-15, V-16, T-21, F-15, F-25, F-26.

KNOWN DEFECT (provisional) given (2): T-01, F-20.

### 5.3 A03: Database, persistence, migrations and backups

Record: `A03_RECONCILED_TOPIC_RECORD_2026-11-11.md`, sections 11 and 12 (approved, D-32). 206 ISSUE, 42 UNKNOWN / NOT ESTABLISHED; 51 register entries (A03-01 to A03-51).

| Treatment group or entry, as the source names it | ISSUE findings | Treatment |
|---|---|---|
| TG1 — Database access, paths and opening | D-01, D-02, D-03, D-05, D-06, D-07, D-08, D-09, D-16, H-19, N-08, Q-13, Y-02, Y-03, Y-04, Y-40, J-18, Z-04, Z-05, Z-20 (20) | AGREED |
| TG2 — Transactions, atomicity, failure propagation and connections | D-10, D-11, D-12, D-13, D-17, N-04, P-11, Q-06, Q-07, Q-10, Q-11, Q-12, Q-18, R-05, R-08, U-20, U-22, U-24, Y-05, Y-39, E-09 (21) | AGREED |
| TG3 — WAL checkpoint maintenance | D-14, D-15, Z-16, Z-17, Z-18, Z-19, Z-21 (7) | AGREED |
| TG4 — Schema constraints and data model | H-02, H-03, H-04, H-09, H-12, H-13, P-09, Q-01, Q-16, Q-17 (10) | AGREED |
| TG5 — Status vocabularies and state transitions | H-06, H-07, H-08, P-01, P-02, P-03, P-05, P-06, P-07, Q-03, Q-05, Q-08, Q-09, Q-21, R-01, R-02, R-03, R-04, R-06, R-07, R-09, R-10, R-11, U-05, U-06, U-08 (26) | AGREED |
| TG6 — Time stamps and dates | H-11, Q-14, Q-19, R-12, U-03, U-07, U-26, Y-06, Y-07, G-04, G-23 (11) | AGREED |
| TG7 — Unused tables, methods and code | H-14, H-15, H-16, H-17, H-49, H-50, N-15, Q-22, G-05, G-17 (10) | AGREED |
| TG8 — Migrations and schema versioning | H-01, N-01, N-02, N-03, N-05, N-06, N-10, N-11, N-12, N-13, N-14, Y-01 (12) | AGREED |
| TG9 — Failure visibility: logging, heartbeats, exit codes and dry runs | Q-04, Q-20, U-02, U-04, U-17, U-18, U-21, U-23, E-48, G-02, G-15, G-24, G-25, G-58, G-59, J-06, J-16, Z-02, Z-06, Z-07, Z-11, Z-12, Z-13, Z-14 (24) | AGREED |
| TG10 — File persistence: atomic writes, locks and sentinels | E-01, E-02, E-03, E-04, E-07, E-08, E-11, E-47, G-01, G-03, G-06, G-07, G-08, G-09, G-10, G-11, G-12, G-13, G-16, G-20, G-21, G-22, G-26, G-27, G-57 (25) | AGREED |
| TG11 — Retention | U-09, U-10, E-05, E-06, J-07, J-08, J-09, Z-01, Z-03, Z-08, Z-09, Z-10, Z-15 (13) | AGREED |
| TG12 — Backups and restore | Y-09, J-01, J-02, J-03, J-04, J-11, J-12, J-13, J-14, J-15, J-17, J-19, J-20, J-45 (14) | AGREED |
| TG13 — Descriptions and documents against code | H-10, N-07, P-10, Q-23, Y-08, E-10 (6) | AGREED |
| TG14 — Queries and scripts against the schema | U-01, U-11, U-12, U-13, U-14, U-15, U-25 (7) | AGREED |

UNKNOWN / NOT ESTABLISHED (42): D-04, D-18, H-05, H-18, H-20, N-16, N-17, N-18, N-19, P-04, P-08, P-12, P-13, P-14, Q-24, Q-25, Q-26, R-13, R-14, R-16, U-27, U-28, Y-10, Y-11, Y-12, Y-13, E-12, E-13, E-14, E-15, E-16, G-19, G-28, G-29, G-30, J-05, J-10, J-22, Z-22, Z-23, Z-24, Z-25.

KNOWN DEFECT (provisional) given (11): P-01, R-04, U-03, U-07, U-12, U-13, U-14, E-09, J-06, J-12, Z-02.

### 5.4 A04: Broker interface, authentication and broker state

Record: `A04_RECONCILED_TOPIC_RECORD_2026-11-14.md`, sections 11 and 12 (approved, D-33). 178 ISSUE, 20 UNKNOWN / NOT ESTABLISHED; 37 register entries (A04-01 to A04-37).

| Treatment group or entry, as the source names it | ISSUE findings | Treatment |
|---|---|---|
| TG1 — The broker boundary and the adapter contract | CL-01, CL-03, CL-10, CL-16, CL-17 (5) | AGREED |
| TG2 — Client construction, credentials and the account | CL-02, CL-04, CL-05, CL-07, CL-08, CL-09, CL-11, CL-12, CL-14, CL-15 (10) | AGREED |
| TG3 — The token file, its readers and the login | AU-01, AU-02, AU-03, AU-05 (4) | AGREED |
| TG4 — In-session authentication: the token monitor and authentication failures | AU-06, AU-08, AU-09, AU-10, AU-11, AU-13, AU-14 (7) | AGREED |
| TG5 — The broker clock reading | CL-06, AU-15, AU-16, AU-17, AU-18, AU-19 (6) | AGREED |
| TG6 — Token production: the headless refresh | TT-01, TT-02, TT-03, TT-04, TT-05, TT-06, TT-08, TT-09, TT-27 (9) | AGREED |
| TG7 — Token freshness, account selection and copying | TT-10, TT-11, TT-12, TT-24 (4) | AGREED |
| TG8 — The token watcher, the service start and the installer | TT-07, TT-13, TT-15, TT-16, TT-17, TT-18, TT-19, TT-25, TT-26 (9) | AGREED |
| TG9 — The PC morning scripts and their runbooks | TT-20, TT-21, TT-22, TT-23, TT-49 (5) | AGREED |
| TG10 — Exception translation and failure identity | OA-01, OA-02, OA-03, OA-04, OA-17, OA-19, RD-03, RD-04, RD-11 (9) | AGREED |
| TG11 — 429 handling in the adapter | OA-05, OA-06, OA-07, RD-01 (4) | AGREED |
| TG12 — Order action outcomes: placement, cancel and modify | OA-08, OA-09, OA-18, OA-20, OA-21 (5) | AGREED |
| TG13 — Validation, price snapping and tags | OA-10, OA-11, OA-12, OA-13, OA-14, OA-24, OA-25, RD-14 (8) | AGREED |
| TG14 — Varieties, market protection and the GTT gate | OA-16, OA-22, OA-23 (3) | AGREED |
| TG15 — Broker reads: shapes, statuses, quotes and margins | RD-05, RD-06, RD-07, RD-09, RD-10, RD-12, RD-13, RD-35 (8) | AGREED |
| TG16 — Adapter logging and operation names | OA-26, RD-02, RD-15 (3) | AGREED |
| TG17 — Callers' handling of adapter results and exceptions | CS-01, CS-02, CS-03, CS-04, CS-05, CS-12 (6) | AGREED |
| TG18 — Wiring and duplicated routes | CS-07, CS-08, CS-10, CS-11 (4) | AGREED |
| TG19 — The rate limiter and the broker limits | RL-01, RL-02, RL-03, RL-04, RL-05, RL-06, RL-07, RL-08, RL-09, RL-10 (10) | AGREED |
| TG20 — Order status mapping, fills and transitions | MO-01, MO-02, MO-03, MO-04, MO-05, MO-06, MO-08, MO-09, MO-10, MO-24, MO-25 (11) | AGREED |
| TG21 — Cancels, timeouts, the force close and shutdown | MO-12, MO-13, MO-15, MO-16, MO-17, MO-20, MO-49 (7) | AGREED |
| TG22 — Failure counters, callbacks and events | MO-07, MO-19, MO-26, MO-27 (4) | AGREED |
| TG23 — The monitor's and the state machine's texts | MO-22, MO-23 (2) | AGREED |
| TG24 — Product resolution and the product map | PR-01, PR-02, PR-03, PR-04, PR-05, PR-06, PR-07, PR-08, PR-09, PR-24 (10) | AGREED |
| TG25 — Position helpers and netting | PR-10, PR-11, PR-12, PR-13 (4) | AGREED |
| TG26 — The cost model | CG-01, CG-02, CG-03, CG-04, CG-05, CG-06, CG-07, CG-08, CG-09, CG-13 (10) | AGREED |
| TG27 — Slippage and tick rounding | CG-10, CG-11, CG-12 (3) | AGREED |
| TG28 — Hard-coded values | CL-25, AU-07, TT-35, TT-46, RD-28, RL-16, MO-46, CG-30 (8) | AGREED |

UNKNOWN / NOT ESTABLISHED (20): CL-13, CL-18, AU-04, AU-12, TT-14, TT-28, OA-15, OA-27, RD-08, RD-16, RL-11, RL-12, RL-13, RL-14, MO-11, MO-14, MO-21, PR-14, CG-14, CG-15.

KNOWN DEFECT (provisional) given (4): RD-01, RL-03, MO-03, MO-09.

### 5.5 A05: Market data, instruments and external reference data

Record: `A05_RECONCILED_TOPIC_RECORD_2026-11-17.md`, sections 11 and 12 (approved, D-35). 89 ISSUE, 24 UNKNOWN / NOT ESTABLISHED; 53 register entries (A05-01 to A05-23, A05-25 to A05-41, A05-43 to A05-55).

| Treatment group or entry, as the source names it | ISSUE findings | Treatment |
|---|---|---|
| TG1 — The live feed's failure handling, overload and recovery | LF-01, LF-02, LF-03, LF-05, LF-08, LF-09 (6) | AGREED |
| TG2 — Feed connection, subscriptions and data mode | LF-04, LF-10, LF-11, LF-12 (4) | AGREED |
| TG3 — Feed thread safety and the callback registry | LF-13, LF-14, LF-15 (3) | AGREED |
| TG4 — Live candle construction | CA-01, CA-02, CA-03 (3) | AGREED |
| TG5 — One candle-time contract | CA-04, HA-03, DC-03 (3) | AGREED |
| TG6 — Synthetic candles, starvation and reconnect gaps | CA-05, CA-06, CA-11 (3) | AGREED |
| TG7 — The candle store's lifecycle and the visibility of its failures | CA-07, CA-08, CA-10 (3) | AGREED |
| TG8 — The dormant tick feed and what hangs off it | LF-17, CA-09, XC-06 (3) | AGREED |
| TG9 — Indicator calculations | CM-06, CM-08, CM-10 (3) | AGREED |
| TG10 — Historical candle access | HA-01, HA-02, HA-06, HA-07, HA-08 (5) | AGREED |
| TG11 — Loading and validating the instrument data | IN-01, IN-02, IN-03, IR-08 (4) | AGREED |
| TG12 — The instrument data inside the running process | CA-12, IN-04, IN-05, IN-07, IN-08 (5) | AGREED |
| TG13 — What the instrument file holds and where its content comes from | IN-06, IR-01, IR-10, IR-13 (4) | AGREED |
| TG14 — The instrument refresh's outcome, checks and alerts | IR-03, IR-04, IR-05, IR-06, IR-07, IR-11 (6) | AGREED |
| TG15 — The after-close daily candles job | DC-01, DC-02, DC-04, DC-05, DC-06, DC-08, DC-10 (7) | AGREED |
| TG16 — The F&O ban-list job | FB-01, FB-02, FB-03, FB-04, FB-05 (5) | AGREED |
| TG17 — Shared sources and duplicated logic across programs | XC-02, XC-03, XC-04, XC-05 (4) | AGREED |
| TG18 — Texts that do not describe the code | LF-18, CA-14, CM-01, CM-02, CM-03, CM-09, HA-09, IN-11, IR-02, IR-12, DC-07, FB-06, XC-07 (13) | AGREED |
| TG19 — Hard-coded values | LF-16, CA-15, CM-04, XC-01, XC-14 (5) | AGREED |

UNKNOWN / NOT ESTABLISHED (24): LF-06, LF-07, LF-19, LF-20, CA-13, CA-16, CM-05, CM-07, CM-11, HA-04, HA-05, HA-10, IN-09, IN-10, IN-12, IR-09, IR-14, DC-09, DC-11, DC-12, FB-07, FB-08, XC-08, XC-09.

KNOWN DEFECT: given to none, contested for none.

### 5.6 A06: Signal intake and webhook lifecycle

Record: `A06_RECONCILED_TOPIC_RECORD_2026-11-20.md`, sections 11 and 12 (approved, D-37). 84 ISSUE, 14 UNKNOWN / NOT ESTABLISHED; 47 register entries (A06-01 to A06-47).

| Treatment group or entry, as the source names it | ISSUE findings | Treatment |
|---|---|---|
| TG1 — Request parsing and validation of the alert body | WI-10, WI-12, WI-13, WI-14, WI-16, WA-06, WA-07 (7) | AGREED |
| TG2 — Authentication, request size and what the receiver discloses | WA-01, WA-03, WA-04, WA-05, WA-08 (5) | AGREED |
| TG3 — The webhook server: network path, settings, errors and health | WI-05, WI-06, WI-08, WI-09 (4) | AGREED |
| TG4 — Duplicate control and the per-symbol in-flight claim | WI-01, WI-11, WD-01, WD-02, WD-03, WD-06, WD-07, WD-08 (8) | AGREED |
| TG5 — Queue capacity, back-pressure and full-queue recovery | WD-04, WD-05, WD-09, WD-10, WD-11, WD-12, WD-13 (7) | AGREED |
| TG6 — Processing deadline, worker failures and side entry points | WI-07, PQ-01, PQ-06, EV-11 (4) | AGREED |
| TG7 — Shutdown and restart of intake and processing | WI-03, PQ-02, EV-08 (3) | AGREED |
| TG8 — Signal age and expiry | WA-10, PQ-03 (2) | AGREED |
| TG9 — The signal status lifecycle and status writes | EV-01, EV-02, EV-07, XA-01 (4) | AGREED |
| TG10 — Reservation release around placement failures | EV-03, EV-04, EV-05, EV-06 (4) | AGREED |
| TG11 — Broker rate-limit retries | PQ-04, PQ-05, ET-02 (3) | AGREED |
| TG12 — The entry throttle | ET-01, ET-03, ET-04, ET-05 (4) | AGREED |
| TG13 — Request audit records, timing and evidence | WI-02, WI-18, WD-14, WD-15, EV-09 (5) | AGREED |
| TG14 — The hand-over to downstream stages and the collaborators | WI-04, WI-17, PQ-07, EV-10 (4) | AGREED |
| TG15 — The scanner pre-flight check | CK-01, CK-02, CK-03, CK-04, CK-05, CK-06, CK-07, CK-08, CK-09, CK-10, CK-19 (11) | AGREED |
| TG16 — Texts that do not describe the code | WI-15, WI-19, WI-20, WI-21, WI-25, PQ-08, ET-08, XA-02, XA-03 (9) | AGREED |

UNKNOWN / NOT ESTABLISHED (14): WI-22, WI-23, WI-24, WA-09, WA-11, WD-16, PQ-09, EV-13, EV-14, ET-06, ET-07, CK-11, XA-04, XA-05.

KNOWN DEFECT (provisional) given (1): PQ-07.

### 5.7 A07: Strategies, screening, filtering and trade decision

Record: `A07_RECONCILED_TOPIC_RECORD_2026-11-25.md`, sections 11 and 12 (approved, D-40). 87 ISSUE, 46 UNKNOWN / NOT ESTABLISHED; 33 register entries (A07-01 to A07-33).

| Treatment group or entry, as the source names it | ISSUE findings | Treatment |
|---|---|---|
| Batch 1, item 1 — An out-of-set control value | SL-01 (1) | AGREED (T1) |
| Batch 1, item 3 — The PAPER_ONLY demotion and its trigger | SL-08, SL-11 (2) | AGREED (T1) |
| Batch 1, item 4 — The `Verdict.product` texts | SL-03 (1) | AGREED (T1) |
| Batch 1, item 5 — The status table against the trading verdicts | SL-05 (1) | AGREED (T1) |
| Batch 1, item 6 — The trade population of the strategy metrics | SL-12 (1) | AGREED (T1) |
| Batch 2, item 1 — The direction registry against the strategy files | SL-22 (1) | AGREED (T1) |
| Batch 2, item 2 — Read, write and notification failures in the registry officer | SL-21, SL-23 (2) | AGREED (T1) |
| Batch 2, item 3 — Logging, alert severity and the scripts' job records | SL-10, SL-15, SL-17 (3) | AGREED (T1) |
| Batch 2, item 4 — The strategy set and the metric window | SL-14 (1) | AGREED (T1) |
| Batch 2, item 5 — Unused definitions and stale script texts | SL-07, SL-19 (2) | AGREED (T1) |
| Batch 2, coverage only — A07's sides of earlier topics' items | SL-16, SL-20, SL-24, SL-25 (4) | covered by an earlier topic |
| Batch 3, item 1 — Step inputs never supplied | SX-01 (1) | AGREED (T1) |
| Batch 3, item 2 — Reject statuses and step 1 without its average | SR-03, SX-03 (2) | AGREED (T1) |
| Batch 3, item 3 — Circuit limits and an absent last price | SR-04, SR-05 (2) | AGREED (T1) |
| Batch 3, item 4 — The unit of two thresholds | SX-04 (1) | AGREED (T1) |
| Batch 3, item 5 — Quote data, the session clock, timeouts and errors | SX-05, SX-09, SX-10, SX-11, SX-12, SX-15 (6) | AGREED (T1) |
| Batch 3, item 6 — Decision evidence, configurable parameters and texts | SR-01, SR-02, SR-07, SR-08, SR-10, SR-11, SX-13, SX-14, SX-16 (9) | AGREED (T1) |
| Batch 3, coverage only — A07's sides of earlier topics' items | SR-06, SX-06, SX-08 (3) | covered by an earlier topic |
| Batch 4, item 1 — A timed-out step in the score | QS-01, QS-02 (2) | AGREED (T1) |
| Batch 4, item 2 — The tier ladders and per-strategy minimums | QS-05, QS-07 (2) | AGREED (T1) |
| Batch 4, item 3, coverage only — The signal-age limit | HG-12 (1) | covered by an earlier topic |
| Batch 4, item 4 — The reliability and meaning of hard-gate decisions | HG-01, HG-02, HG-08, HG-10, HG-11, HG-14 (6) | AGREED (T1) |
| Batch 4, item 5 — The playbook gates' inputs and values | HG-04, HG-05, HG-06, HG-07 (4) | AGREED (T1) |
| Batch 4, item 6 — Documentation, telemetry pointers, test-only fields and unused code | QS-03, QS-06, QS-10, HG-09, HG-13 (5) | AGREED (T1) |
| Batch 5, item 1 — The gate never fed | EG-01 (1) | AGREED (T1) |
| Batch 5, item 2 — The end-of-day clear and restart rehydration | EG-02, EG-05 (2) | AGREED (T1) |
| Batch 5, item 3 — Restored values and failed releases | EG-07, EG-08, EG-13 (3) | AGREED (T1) |
| Batch 5, item 4 — Stop and time-out | EG-09, EG-10, EG-11 (3) | AGREED (T1) |
| Batch 5, item 5 — Monitoring, documentation and unused paths | EG-12, EG-16, EG-17 (3) | AGREED (T1) |
| Batch 5, coverage only — A07's sides of earlier topics' items | EG-06, EG-14 (2) | covered by an earlier topic |
| Batch 6, item 1 — The retry's re-screening and the price the circuit rule tests | RP-01, RP-09 (2) | AGREED (T1) |
| Batch 6, item 2 — Cross-signal effects, recorded reasons and counters | RP-03, RP-07, RP-08 (3) | AGREED (T1) |
| Batch 6, item 3 — Configured values that reach no check | XS-01, XS-02 (2) | AGREED (T1) |
| Batch 6, item 4 — Documents against the code | XS-03, XS-06, XS-08 (3) | AGREED (T1) |

UNKNOWN / NOT ESTABLISHED (46): SL-02, SL-04, SL-06, SL-13, SL-18, SL-26, SL-27, SR-12, SR-13, SR-14, SR-15, SR-16, SR-17, SX-02, SX-07, SX-17, SX-18, QS-04, QS-08, QS-09, QS-11, QS-12, QS-13, HG-03, HG-15, HG-16, HG-17, HG-18, HG-19, HG-20, HG-21, HG-22, EG-15, EG-18, RP-02, RP-04, RP-05, RP-06, RP-10, RP-11, RP-12, XS-04, XS-05, XS-07, XS-09, XS-10.

KNOWN DEFECT (provisional) given (1): SX-10.

### 5.8 A08: Technical analysis, S&R and retest context

Record: `A08_RECONCILED_TOPIC_RECORD_2026-11-30.md`, sections 11 and 12 (approved, D-43). 72 ISSUE, 15 UNKNOWN / NOT ESTABLISHED; 36 register entries (A08-01 to A08-36).

| Treatment group or entry, as the source names it | ISSUE findings | Treatment |
|---|---|---|
| Group CZ-A — What "HIGH confidence" means | CZ-01, CZ-12 (2) | AGREED (T1) |
| Group CZ-B — How zones are shaped | CZ-02, CZ-03, CZ-04 (3) | AGREED (T1) |
| Group CZ-C — Inputs, defaults and parameter checks | CZ-07, CZ-09, CZ-10, CZ-11 (4) | AGREED (T1) |
| Group CZ-D — Logged evidence and documentation | CZ-13, CZ-14 (2) | AGREED (T1) |
| Group FC-A — The two caches | FC-01, FC-02, FC-03 (3) | AGREED (T1) |
| Group FC-B — The warmer's lifecycle and coverage | FC-04, FC-11, FC-12, FC-13 (4) | AGREED (T1) |
| Group FC-C — Incomplete data, the prior day and the anchors | FC-06, FC-07, FC-10 (3) | AGREED (T1) |
| Group FC-D — Errors, logging and documentation | FC-08, FC-09, FC-16 (3) | AGREED (T1) |
| Group VO-A — The flags, the nearest zones and the stop buffers | VO-03, VO-11, VO-14 (3) | AGREED (T1) |
| Group VO-B — The row: missing rows and what a row holds | VO-04, VO-05, VO-06, VO-12, VO-16 (5) | AGREED (T1) |
| Group VO-C — The end-of-day backfill | VO-07, VO-08, VO-09, VO-10, VO-17 (5) | AGREED (T1) |
| Group VO-D — The texts and the stop | VO-13, VO-15 (2) | AGREED (T1) |
| Group RT-A — The monitor's decision and the confirming candle | RT-01, RT-02, RT-03, RT-04 (4) | AGREED (T1) |
| Group RT-B — Duplicates, storage and the day's end | RT-05, RT-06, RT-07, RT-08, RT-09 (5) | AGREED (T1) |
| Group RT-C — Start, stop and failed wiring | RT-10, RT-11, RT-12 (3) | AGREED (T1) |
| Group RT-D — Statuses, times, values and documentation | RT-13, RT-14, RT-15, RT-16, RT-17, RT-18 (6) | AGREED (T1) |
| Group SC-A — The level-export script | SC-01, SC-03, SC-04, SC-05, SC-06, SC-07 (6) | AGREED (T1) |
| Group SC-B — The split / bonus spot check | SC-08, SC-10, SC-11, SC-12, SC-13 (5) | AGREED (T1) |
| Group XW — Configuration checks, telemetry and thread connections | XW-01, XW-02, XW-03 (3) | AGREED (T1) |
| Coverage only | CZ-08 (1) | covered by an earlier topic |

UNKNOWN / NOT ESTABLISHED (15): CZ-05, CZ-06, CZ-15, FC-05, FC-14, FC-15, FC-17, VO-01, VO-02, VO-18, RT-19, RT-21, SC-14, XW-04, XW-05.

KNOWN DEFECT (provisional) given (3): FC-06, FC-07, SC-01.

### 5.9 A09: Entry price, R:R, sizing, risk and capital allocation

Record: `A09_RECONCILED_TOPIC_RECORD_2026-12-08.md`, sections 11 and 12 (approved, D-47). 80 ISSUE, 19 UNKNOWN / NOT ESTABLISHED; 66 register entries (A09-01 to A09-66).

| Treatment group or entry, as the source names it | ISSUE findings | Treatment |
|---|---|---|
| A09-37: Batch 2, group PD-A: the treatment of the price helpers' contracts at edge values | PD-03, PD-04, PD-05, PD-06, PD-07 (5) | OPEN (T3) |
| A09-38: Batch 2, group PD-B: the treatment of "Single source of truth" and the tick default | PD-01, PD-02 (2) | OPEN (T3) |
| A09-39: Batch 2, group PD-C: the treatment of the signal-time stop and target, and retest pricing | PD-08, PD-09, PD-10, PD-12 (4) | OPEN (T3) |
| A09-40: Batch 2, group PD-D: the treatment of the live-quote re-anchor | PD-11 (1) | OPEN (T3) |
| A09-41: Batch 2, group PD-E: the treatment of bad values: non-finite prices, side text and the stored reject name | PD-14, PD-15, PD-30 (3) | OPEN (T3) |
| A09-42: Batch 3, group PS-A: the treatment of the sizer's texts and its telemetry description | PS-01, PS-02 (2) | OPEN (T3) |
| A09-43: Batch 3, group PS-B: the treatment of the sizer's guards, limits and unchecked inputs | PS-03, PS-04, PS-10, PS-12 (4) | OPEN (T3) |
| A09-44: Batch 3, group PS-C: the treatment of margin sizing and consistency between sizing, reservation and placement | PS-05, PS-09 (2) | OPEN (T3) |
| A09-45: Batch 3, group PS-D: the treatment of what the sizer reports, its silent paths and its inert elements | PS-06, PS-07, PS-11 (3) | OPEN (T3) |
| A09-46: Batch 4, group RE-A: the treatment of the engine's texts, silent defaults and unchecked inputs | RE-01, RE-08 (2) | OPEN (T3) |
| A09-47: Batch 4, group RE-B: the treatment of which positions the caps count: the two books and the "active" set | RE-02, RE-11 (2) | OPEN (T3) |
| A09-48: Batch 4, group RE-C: the treatment of entries in flight: what the caps and the per-symbol checks can see | RE-03, RE-04, RE-15, RE-28 (4) | OPEN (T3) |
| A09-49: Batch 4, group RE-D: the treatment of the capital and sector checks' margin bases | RE-06, RE-07 (2) | OPEN (T3) |
| A09-50: Batch 4, group RE-E: the treatment of the symbol-direction rule against Ruling 2 | RE-10 (1) | OPEN (T3) |
| A09-51: Batch 5, group FL-A: the treatment of the fund manager's texts, uncalled methods and a missing guard | FL-05, FL-11, FL-14, FL-17, FL-18 (5) | OPEN (T3) |
| A09-52: Batch 5, group FL-B: the treatment of numeric inputs the lifecycle does not check | FL-04, FL-19 (2) | OPEN (T3) |
| A09-53: Batch 5, group FL-C: the treatment of the top-up, the 5 % buffer and the strategy tag | FL-01, FL-02, FL-03 (3) | OPEN (T3) |
| A09-54: Batch 5, group FL-D: the treatment of the commit and the release: single-shot commits, fills beyond the buffer, unchecked releases | FL-06, FL-07, FL-09 (3) | OPEN (T3) |
| A09-55: Batch 5, group FL-E: the treatment of reservations held with no holder, a stopped close, and the unreached recovery | FL-08, FL-12, FL-16 (3) | OPEN (T3) |
| A09-56: Batch 5, group FL-F: the treatment of the daily-loss check under the lock, the MTM's freshness stamp and the two-book split | FL-10, FL-13, FL-15 (3) | OPEN (T3) |
| A09-57: Batch 6, group LR-A: the treatment of the broker seed, the 09:15 sync and the drift ladder | LR-01, LR-02, LR-03, LR-04 (4) | OPEN (T3) |
| A09-58: Batch 6, group LR-B: the treatment of what the restart replay rebuilds wrongly or skips | LR-05, LR-06, LR-07, LR-08, LR-16 (5) | OPEN (T3) |
| A09-59: Batch 6, group LR-C: the treatment of the carry, the ledger's record and the timing of profits | LR-09, LR-10, LR-17 (3) | OPEN (T3) |
| A09-60: Batch 6, group LR-D: the treatment of the invariant's tolerance and the drift counter | LR-11, LR-14 (2) | OPEN (T3) |
| A09-61: Batch 6, group LR-E: the treatment of the ledger's texts, the overflow warning and the event payload | LR-12, LR-13, LR-15 (3) | OPEN (T3) |
| A09-62: Batch 7, group GA-A: the treatment of the governor's pause: how long it lasts | GA-01 (1) | OPEN (T3) |
| A09-63: Batch 7, group GA-B: the treatment of the governor's error and input handling, and its concurrency | GA-03, GA-04 (2) | OPEN (T3) |
| A09-64: Batch 7, group GA-C: the treatment of the two modules that are never built: the performance allocator and the shadow engine | GA-05, GA-06 (2) | OPEN (T3) |
| A09-65: Batch 8, group XC-A: the treatment of XC-01 | XC-01 (1) | OPEN (T3) |
| A09-66: Batch 8, group XC-B: the treatment of XC-02 | XC-02 (1) | OPEN (T3) |

UNKNOWN / NOT ESTABLISHED (19): PD-13, PD-16, PS-08, PS-13, PS-14, PS-15, PS-29, RE-05, RE-09, RE-12, RE-13, RE-14, FL-20, FL-21, LR-18, GA-02, GA-07, GA-08, XC-03.

KNOWN DEFECT contested, not given (15): PD-06, PD-11, PD-14, RE-02, RE-03, RE-04, RE-15, RE-28, FL-01, FL-03, FL-13, FL-15, LR-06, LR-17, GA-01.

### 5.10 A10: Order creation, placement and entry protocols

Record: `A10_RECONCILED_TOPIC_RECORD_2026-12-10.md`, sections 11 and 12 (approved, D-51). 40 ISSUE, 5 UNKNOWN / NOT ESTABLISHED; 41 register entries (A10-01 to A10-41).

| Treatment group or entry, as the source names it | ISSUE findings | Treatment |
|---|---|---|
| A10-01: Batch 1, item 1: the 15:15 cut-off checked once, before the waits (AE-16) | AE-16 (1) | OPEN (T3) |
| A10-02: Batch 1, item 2: the 15:15 cut-off after the 15:09 MIS square-off (AE-36) | AE-36 (1) | OPEN (T3) |
| A10-03: Batch 1, item 3: the reward-to-risk (R:R) gate (AE-11) | AE-11 (1) | OPEN (T3) |
| A10-04: Batch 1, item 4: the slippage guard skipped silently when no price is available (AE-06) | AE-06 (1) | OPEN (T3) |
| A10-05: Batch 1, item 5: the configured liquidity check never runs (AE-12) | AE-12 (1) | OPEN (T3) |
| A10-06: Batch 1, item 6: the order step validates none of its inputs (AE-05) | AE-05 (1) | OPEN (T3) |
| A10-07: Batch 2, item 1: a price move before sending changes the order price, but not the trade record (AE-03) | AE-03 (1) | OPEN (T3) |
| A10-08: Batch 2, item 2: the gate route's limit adjustment is not matched by the reserved money (AE-04) | AE-04 (1) | OPEN (T3) |
| A10-09: Batch 2, item 3: who releases the reserved money when the order step fails (AE-02) | AE-02 (1) | OPEN (T3) |
| A10-10: Batch 2, item 4: the price request key is built by hand with "NSE" written in (AE-13) | AE-13 (1) | OPEN (T3) |
| A10-11: Batch 2, item 5: price-band slippage overrides are never checked (AE-14) | AE-14 (1) | OPEN (T3) |
| A10-12: Batch 3, item 1: a refusal by the order step looks the same as a broker failure (AE-01) | AE-01 (1) | OPEN (T3) |
| A10-13: Batch 3, item 2: a rate-limit retry on the main route starts the whole signal again (AE-07) | AE-07 (1) | OPEN (T3) |
| A10-14: Batch 3, item 3: two record writes can fail, or change nothing, without stopping the order (AE-08) | AE-08 (1) | OPEN (T3) |
| A10-15: Batch 3, item 4: the sector data-quality counters are updated without a lock (AE-10) | AE-10 (1) | OPEN (T3) |
| A10-16: Batch 3, item 5: old descriptions in the order step no longer match what it does (AE-09) | AE-09 (1) | OPEN (T3) |
| A10-17: Batch 4, item 1: the strategy files name an entry method that the system never reads (AS-01) | AS-01 (1) | OPEN (T3) |
| A10-18: Batch 4, item 2: the entry engine's "soft failure" can no longer happen, but its texts and branch remain (AS-04) | AS-04 (1) | OPEN (T3) |
| A10-19: Batch 4, item 3: the order step relies on the concrete entry engine, not its stated interface (AS-05) | AS-05 (1) | OPEN (T3) |
| A10-20: Batch 4, item 4: two copies of the entry method that could differ (AS-12) | AS-12 (1) | OPEN (T3) |
| A10-21: Batch 4, item 5: the retest route's MARKET entry is sent with no market protection (AS-15) | AS-15 (1) | OPEN (T3) |
| A10-22: Batch 4, item 6: an unrecognised entry method gets no stop-loss or target at the fill, silently (AL-05) | AL-05 (1) | OPEN (T3) |
| A10-23: Batch 5, item 1: the order's own record is written only after the broker accepts it (AS-07) | AS-07 (1) | OPEN (T3) |
| A10-24: Batch 5, item 2: what the entry's order record stores (AS-06) | AS-06 (1) | OPEN (T3) |
| A10-25: Batch 5, item 3: an accepted order could drop out of tracking silently (AS-10) | AS-10 (1) | OPEN (T3) |
| A10-26: Batch 5, item 4: the submission loop's own texts do not match its code (AS-03) | AS-03 (1) | OPEN (T3) |
| A10-27: Batch 5, item 5: an order whose sending timed out is never resolved (AX-01) | AX-01 (1) | OPEN (T3) |
| A10-28: Batch 6, item 1: the clean-up after a failed placement alerts before it cancels (AS-08) | AS-08 (1) | OPEN (T3) |
| A10-29: Batch 6, item 2: errors of other kinds skip the clean-up altogether (AS-02) | AS-02 (1) | OPEN (T3) |
| A10-30: Batch 6, item 3: how the clean-up cancel reaches the broker (AS-09) | AS-09 (1) | OPEN (T3) |
| A10-31: Batch 6, item 4: the "ORDER PLACED" alert says more than is true at that moment (AS-11) | AS-11 (1) | OPEN (T3) |
| A10-32: Batch 7, item 1: after a restart, the fill of a still-waiting entry is dropped without trace (AL-01) | AL-01 (1) | OPEN (T3) |
| A10-33: Batch 7, item 2: a refused timeout cancel is treated as a broker rejection (AL-02) | AL-02 (1) | OPEN (T3) |
| A10-34: Batch 7, item 3: a refused cancel of a partly filled entry leaves the trade waiting, unprotected (AL-03) | AL-03 (1) | OPEN (T3) |
| A10-35: Batch 7, item 4: the guard against handling one fill twice depends on single-thread delivery (AX-02) | AX-02 (1) | OPEN (T3) |
| A10-36: Batch 8, item 1: the order record and the trade record of one fill can disagree (AL-07) | AL-07 (1) | OPEN (T3) |
| A10-37: Batch 8, item 2: a missing fill price can be used as 0.0 (AL-08) | AL-08 (1) | OPEN (T3) |
| A10-38: Batch 8, item 3: the partial-fill alert is never sent (AL-04) | AL-04 (1) | OPEN (T3) |
| A10-39: Batch 8, item 4: the two optional registrations after a fill cannot run as written (AL-06) | AL-06 (1) | OPEN (T3) |
| A10-40: Batch 8, item 5: an old description promises a retry and a soft kill that do not happen (AL-09) | AL-09 (1) | OPEN (T3) |

UNKNOWN / NOT ESTABLISHED (5): AE-15, AS-13, AS-14, AL-10, AX-03.

KNOWN DEFECT (provisional) given (1): AS-08. KNOWN DEFECT contested, not given (1): AE-16.

### 5.11 A11: Position Management, Protection and Trade Exits

Record: `A11_RECONCILED_TOPIC_RECORD_2026-12-21.md`, sections 11 and 12 (approved, D-60). 194 ISSUE, 14 UNKNOWN / NOT ESTABLISHED; 87 register entries (A11-01 to A11-87).

| Treatment group or entry, as the source names it | ISSUE findings | Treatment |
|---|---|---|
| B01-TG1: After the broker accepts a protective order, a later processing or clean-up failure can leave it without a reliable record or a completed resolution | FP-01, FP-02, FP-05, FP-09 (4) | AGREED (T1) |
| B01-TG2: A timeout on a protective order is treated as a known failure, not as an unknown outcome | FP-40 (1) | AGREED (T1) |
| B01-TG3: Protective-order failure states receive inconsistent handling across routes or entry methods | FP-06, FP-19 (2) | AGREED (T1) |
| B01-TG4: What the hard kill records about itself, and its stated rationale | FP-07 (1) | AGREED (T1) |
| B02-TG1: Stored verdicts and flags claim more than the system has established | FP-03, FP-04, FP-12, FP-15 (4) | AGREED (T1) |
| B02-TG2: Checks before the first placement are missing, or switch off without a visible record | FP-08, FP-14 (2) | AGREED (T1) |
| B02-TG3: Protective orders are placed while a hard kill is active | FP-36 (1) | AGREED (T1) |
| B02-TG4: The trade's own entry method and intent do not reach the protective step | FP-17, FP-18 (2) | AGREED (T1) |
| B02-TG5: Configuration texts, code descriptions and alerts do not match what the code does | FP-10, FP-11, FP-13 (3) | AGREED (T1) |
| B03-TG1: When the target retry runs: kill states and the market calendar | RQ-01, RQ-02 (2) | AGREED (T1) |
| B03-TG2: The retry's own failures are hidden, or escape its stated contract | RQ-03, RQ-06 (2) | AGREED (T1) |
| B03-TG3: Checks before re-placing a target are incomplete | RQ-05, RQ-24, RQ-25 (3) | AGREED (T1) |
| B03-TG4: What the retry writes, stores and says about itself | RQ-04, RQ-26, RQ-30 (3) | AGREED (T1) |
| B04-TG1: The queue's shared processing: one entry, or a race, disturbs the retries | RQ-07, RQ-08, RQ-09 (3) | AGREED (T1) |
| B04-TG2: What the exit retry does with a result that is not a clean success | RQ-10, RQ-11, RQ-28, RQ-29 (4) | AGREED (T1) |
| B04-TG3: Orders placed while a hard kill and its flatten run | RQ-13 (1) | AGREED (T1) |
| B04-TG4: A restart loses pending protection steps | RQ-27 (1) | AGREED (T1) |
| B04-TG5: Texts and labels that misdescribe the exit retry | RQ-12, RQ-31 (2) | AGREED (T1) |
| B05-TG1: Marking the trade and cancelling its resting orders around the closing order | RQ-14, RQ-15, RQ-23 (3) | AGREED (T1) |
| B05-TG2: What the emergency exit closes, and from which position reading | RQ-16, RQ-17 (2) | AGREED (T1) |
| B05-TG3: Pricing the last-resort closing order | RQ-18, RQ-19, RQ-20 (3) | AGREED (T1) |
| B05-TG4: What the emergency exit records and tells the operator | RQ-21, RQ-22, RQ-50 (3) | AGREED (T1) |
| B06-TG1: Whether a trade's stop is trailed at all: the switches, and a trade the trail cannot follow | SB-01, SB-17, SB-19 (3) | AGREED (T1) |
| B06-TG2: Where a trailed stop may be placed, and from which prices | SB-05, SB-06, SB-44 (3) | AGREED (T1) |
| B06-TG3: The trail's written rules against its code: tick rounding and the volume placeholder | SB-18, SB-20 (2) | AGREED (T1) |
| B06-TG4: How a change to a cover order's stop is sent to the broker | SB-11 (1) | AGREED (T1) |
| B07-TG1: Rebuilding the trail's state after a reconnect or a restart | SB-07, SB-12, SB-13 (3) | AGREED (T1) |
| B07-TG2: Keeping the trail's memory, its saved row and the broker in step | SB-08, SB-14, SB-15 (3) | AGREED (T1) |
| B07-TG3: How a failed stop change is classified, counted and reported | SB-09, SB-10, SB-16 (3) | AGREED (T1) |
| B07-TG4: Unused names in the trail's code | SB-21 (1) | AGREED (T1) |
| B08-TG1: Code that exists but is never started, and whether it could be started at all | SB-03, SB-04 (2) | AGREED (T1) |
| B08-TG2: How the breakeven manager would compute and send a stop change | SB-22, SB-23, SB-24, SB-25 (4) | AGREED (T1) |
| B08-TG3: How the breach monitor would decide to fire, and how it would run | SB-26, SB-29, SB-45 (3) | AGREED (T1) |
| B08-TG4: The breach monitor's emergency exit: its alert and its record | SB-27, SB-28 (2) | AGREED (T1) |
| B08-TG5: Coordination between the managers and the other exit paths | SB-30 (1) | AGREED (T1) |
| B09-TG1: Whether the structure exit is really running, and whether anyone can tell | XF-01, XF-02 (2) | AGREED (T1) |
| B09-TG2: When the break exit may act, and what it writes about the orders it cancels | XF-03, XF-04 (2) | AGREED (T1) |
| B09-TG3: The flatten order: what it reads, how much it sells, and at what price | XF-05, XF-06, XF-07 (3) | AGREED (T1) |
| B09-TG4: The flatten after it is sent: its record, its close, its alert and its failure | XF-08, XF-09, XF-10, XF-60 (4) | AGREED (T1) |
| B10-TG1: The stop the trail compares with, the order it changes, and the price it sends | XF-11, XF-12, XF-13 (3) | AGREED (T1) |
| B10-TG2: What the trail trusts: its settings, its candles and its zones | XF-15, XF-16, XF-17 (3) | AGREED (T1) |
| B10-TG3: Housekeeping and texts in the structure exit | XF-14, XF-33 (2) | AGREED (T1) |
| B11-TG1: Exit outcomes that leave a trade open or unprotected | XF-18, XF-19, XF-21, XF-26 (4) | AGREED (T1) |
| B11-TG2: The figures recorded for an exit fill | XF-22, XF-23 (2) | AGREED (T1) |
| B11-TG3: Computing the close: charges, entry price and partial fills | XF-24, XF-25, XF-27 (3) | AGREED (T1) |
| B12-TG1: The steps after the close: the other exit leg, late fills, the copy and the read-back | XF-28, XF-29, XF-30, XF-61 (4) | AGREED (T1) |
| B12-TG2: Restarts and operator alerts for trades left open | XF-31, XF-32 (2) | AGREED (T1) |
| B12-TG3: Stale or incomplete texts about closing | XF-34, XF-35, XF-36 (3) | AGREED (T1) |
| B13-TG1: The GTT's prices, and what happens when it cannot be placed | GT-01, GT-02 (2) | AGREED (T1) |
| B13-TG2: Routes that a delivery trade could take without the delivery check | GT-03, GT-08 (2) | AGREED (T1) |
| B13-TG3: Recording the placed protection | GT-04, GT-05, GT-07 (3) | AGREED (T1) |
| B14-TG1: What the monitor reads from the broker and the holding, and how far it trusts it | GT-09, GT-10, GT-11, GT-12 (4) | AGREED (T1) |
| B14-TG2: Several parts acting on the same protection at once | GT-06, GT-22 (2) | AGREED (T1) |
| B14-TG3: Adopting a broker GTT that has no local record | GT-23, GT-51 (2) | AGREED (T1) |
| B14-TG4: Repeated alerts, and errors that stop a pass | GT-24, GT-25 (2) | AGREED (T1) |
| B15-TG1: How a delivery close is labelled and attributed | GT-13, GT-17 (2) | AGREED (T1) |
| B15-TG2: The close's price, quantities and steps | GT-14, GT-15, GT-16 (3) | AGREED (T1) |
| B15-TG3: Putting protection back | GT-18, GT-19 (2) | AGREED (T1) |
| B15-TG4: The quantity mismatch and the review flag nobody clears | GT-20, GT-21 (2) | AGREED (T1) |
| B15-TG5: Restarts and the memory-only queues | GT-32 (1) | AGREED (T1) |
| B16-TG1: Innings rules where the sources disagree | SH-01, SH-02 (2) | AGREED (T1) |
| B16-TG2: Two threads acting on one inning, and the lock held across the write | SH-03, SH-04 (2) | AGREED (T1) |
| B16-TG3: A close that fails to save, or has no price | SH-05, SH-06 (2) | AGREED (T1) |
| B16-TG4: Day and process boundaries | SH-07, SH-08 (2) | AGREED (T1) |
| B17-TG1: The simulated stop, target and close price | SH-09, SH-11, SH-13 (3) | AGREED (T1) |
| B17-TG2: The tracker on the shared live-feed thread | SH-10, SH-57 (2) | AGREED (T1) |
| B17-TG3: The tracker's registry text, stored times and alert | SH-12, SH-14, SH-15 (3) | AGREED (T1) |
| B18-TG1: Recorder failures and substituted figures that leave no mark | SH-16, SH-20, SH-21 (3) | AGREED (T1) |
| B18-TG2: The recorder's broker reads on the shared rate limits | SH-17, SH-58 (2) | AGREED (T1) |
| B18-TG3: The recorder's event wiring | SH-26, SH-27, SH-59 (3) | AGREED (T1) |
| B19-TG1: What the stored slippage figures and columns mean | SH-18, SH-19, SH-22 (3) | AGREED (T1) |
| B19-TG2: How the records agree, their keys, and a table nothing reads | SH-23, SH-24, SH-25 (3) | AGREED (T1) |
| B20-TG1: One trade, several exit paths: the "exiting" mark and coordination | LC-01, LC-02 (2) | AGREED (T1) |
| B20-TG2: Broker orders and fills that nothing holds after a stop or restart | LC-03, LC-05 (2) | AGREED (T1) |
| B20-TG3: Start-up and shutdown order | LC-04, LC-06, LC-07 (3) | AGREED (T1) |
| B20-TG4: Failures that are only logged | LC-08 (1) | AGREED (T1) |
| B21-TG1: Status and order-type rules written separately in each component | LC-09, LC-14, LC-25 (3) | AGREED (T1) |
| B21-TG2: The target after A12's recovery and partial close | LC-10, LC-11 (2) | AGREED (T1) |
| B21-TG3: Ticks and non-finite prices | LC-12, LC-13 (2) | AGREED (T1) |
| B21-TG4: Which source governs one position: its quantity and its product | LC-15, LC-16 (2) | AGREED (T1) |

UNKNOWN / NOT ESTABLISHED (14): FP-16, RQ-51, SB-31, SB-32, SB-33, XF-37, XF-38, GT-26, GT-27, GT-28, GT-29, GT-30, GT-31, SH-29.

KNOWN DEFECT contested, not given (5): RQ-06, RQ-26, XF-22, GT-13, GT-18.

### 5.12 A12: End-of-day, square-off, closure and reconciliation

Record: `A12_RECONCILED_TOPIC_RECORD_2026-12-22.md`, sections 11 and 12 (approved, D-64). 92 ISSUE, 5 UNKNOWN / NOT ESTABLISHED; 15 register entries (A12-01 to A12-15).

| Treatment group or entry, as the source names it | ISSUE findings | Treatment |
|---|---|---|
| TG1: Positions the system did not open, and own positions it no longer recognises | AM-03, EQ-18, AR-10, AR-28 (4) | AGREED (T1) |
| TG2: Which position is which: symbol, side, intraday or delivery | EQ-09, AR-01, AR-11, AR-22, AR-29, AR-44, AR-46 (7) | AGREED (T1) |
| TG3: Two exits for one position: no shared rule between the parts that can close it | AM-07, EQ-06, EQ-20, EQ-26, AR-18, AR-25, AR-26, AR-27 (8) | AGREED (T1) |
| TG4: Cancelling a protective or other order: confirmed by the broker, or only assumed | AM-08, AM-15, EQ-12, EQ-19, EQ-27, AR-19, AR-20, AR-47, AR-49, EJ-04 (10) | AGREED (T1) |
| TG5: Entry orders still working or unresolved at the close | EQ-13, EQ-14, AR-14, AR-23 (4) | AGREED (T1) |
| TG6: Keeping, or putting back, the stop-loss | AM-06, AR-12, AR-15, AR-17 (4) | AGREED (T1) |
| TG7: The order type and price of last-resort exits | EQ-08, EQ-10, AR-16 (3) | AGREED (T1) |
| TG8: Failed, empty or late answers, and a step that fails half-way | AM-16, EQ-04, EQ-11, EQ-28, EQ-29, AR-02, AR-09, AR-48 (8) | AGREED (T1) |
| TG9: Times of the day, and a restart on the same day | AM-04, EQ-03, EQ-05, EQ-07, EQ-21, EQ-23, EQ-24, EJ-11 (8) | AGREED (T1) |
| TG10: The kill switch at the close, and reactions to a capital or quantity difference | EQ-01, EQ-02, AR-13, AR-42, EJ-08, EJ-10 (6) | AGREED (T1) |
| TG11: How a close is recorded: price, reason, capital and label | AM-05, EQ-15, EQ-17, AR-04, AR-05, AR-06, AR-07, AR-08, AR-50 (9) | AGREED (T1) |
| TG12: Alerts and watching over the closing parts | AM-02, AM-13, AM-14, EQ-25, AR-21, AR-51 (6) | AGREED (T1) |
| TG13: The jobs and reports after the close | EJ-01, EJ-02, EJ-03, EJ-05, EJ-06, EJ-07, EJ-09, EJ-12, EJ-14, EJ-15 (10) | AGREED (T1) |
| TG14: Out-of-date texts, unused code and a counter | AM-01, AM-09, AM-11, EQ-16, AR-03 (5) | AGREED (T2) |

UNKNOWN / NOT ESTABLISHED (5): AM-10, AM-12, EQ-22, AR-24, EJ-13.

KNOWN DEFECT (provisional) given (4): AM-02, AM-06, EQ-13, EQ-21. KNOWN DEFECT contested, not given (9): AM-08, EQ-02, EQ-09, EQ-19, EQ-28, AR-28, AR-29, AR-44, AR-46.

### 5.13 A13: Kill switch, circuit breakers, failure and recovery

Record: `A13_RECONCILED_TOPIC_RECORD_2026-12-23.md`, sections 11 and 12 (approved, D-66). 48 ISSUE, 3 UNKNOWN / NOT ESTABLISHED; 6 register entries (A13-01 to A13-06).

| Treatment group or entry, as the source names it | ISSUE findings | Treatment |
|---|---|---|
| G1: What a kill means, and how a stored kill ends | KE-01, KE-02, KE-03, BK-03, RV-01, RV-02 (6) | AGREED (T1) |
| G2: Storing and reading a kill | KE-05, KE-06, BK-08, RV-11, RV-12 (5) | AGREED (T1) |
| G3: The closing run of a hard kill: does it really close everything | KE-07, KE-08, KE-09, KE-10, KE-11, KE-12, KE-13, KE-16 (8) | AGREED (T1) |
| G4: Delivery and other products at a hard kill | KE-15, KE-21, KE-22 (3) | AGREED (T1) |
| G5: What raises a kill, and which kind | KE-04, BK-01, BK-06, BK-11 (4) | AGREED (T1) |
| G6: The daily-loss stop | BK-12, RV-13 (2) | AGREED (T1) |
| G7: The operator's controls: stop and resume | BK-04, RV-03, RV-08, RV-14 (4) | AGREED (T1) |
| G8: Stops, restarts and halts while positions are open | RV-04, RV-05, RV-06, RV-07 (4) | AGREED (T1) |
| G9: Telling the operator: messages, records and the alarm | KE-17, KE-18, KE-20, BK-02, BK-07, RV-10, RV-15 (7) | AGREED (T1) |
| G10: What the operator documents say | BK-09, RV-09 (2) | AGREED (T1) |
| G11: Old texts in the code, fixed limits and one start check | KE-14, KE-23, BK-05 (3) | AGREED (T1, T2) |

UNKNOWN / NOT ESTABLISHED (3): KE-19, BK-10, RV-16.

KNOWN DEFECT contested, not given (3): KE-04, KE-09, RV-10.

### 5.14 A14: Alerts and notifications

Record: `A14_RECONCILED_TOPIC_RECORD_2026-12-26.md`, sections 11 and 12 (approved, D-75). 42 ISSUE, 5 UNKNOWN / NOT ESTABLISHED; 4 register entries (A14-01 to A14-04).

| Treatment group or entry, as the source names it | ISSUE findings | Treatment |
|---|---|---|
| G1: What a message says about itself | SV-01, SV-02, SV-03, JN-02, JN-07, TE-01, TE-02 (7) | AGREED (T1) |
| G2: The switch that turns Telegram off | SV-04, DV-02 (2) | AGREED (T1) |
| G3: What the system writes down about its messages | DV-01, DV-04, DV-05, DV-07, DV-08, NC-04, JN-03, JN-04, TE-05 (9) | AGREED (T1) |
| G4: Messages that can be lost without a sign | DV-03, DV-06, NC-01, NC-02, NC-03, JN-01, JN-06 (7) | AGREED (T1) |
| G5: Whether the watcher stays at work | WT-01, WT-02, WT-08, WT-09, WT-10 (5) | AGREED (T1) |
| G6: What the watcher does with the waiting alerts | WT-03, WT-04, WT-05, WT-06, WT-07 (5) | AGREED (T1) |
| G7: Trading steps that wait for a message | OW-01, OW-02, OW-03, OW-04 (4) | AGREED (T1) |
| G8: Checks, limits and texts | TE-03, TE-04, TE-06 (3) | AGREED (T1) |

UNKNOWN / NOT ESTABLISHED (5): DV-10, WT-14, OW-10, JN-10, TE-10.

KNOWN DEFECT (provisional) given (4): SV-01, DV-01, WT-01, NC-01. KNOWN DEFECT contested, not given (2): DV-02, WT-05.

### 5.15 A15: Reports, logs, monitoring and evidence

Record: `A15_RECONCILED_TOPIC_RECORD_2026-12-27.md`, sections 11 and 12 (approved, D-78). 35 ISSUE, 7 UNKNOWN / NOT ESTABLISHED; 13 register entries (A15-01 to A15-13).

| Treatment group or entry, as the source names it | ISSUE findings | Treatment |
|---|---|---|
| A15-01: Group G1: the treatment of "Checks that say 'in order' without having looked" | CC-01, MD-04, XR-02, SM-05, TW-01, TW-02, TW-07 (7) | OPEN (T3) |
| A15-02: Group G2: the treatment of "Trades that are held over days, and groups of trades that are counted in different ways" | HP-04, XR-01, SM-01, SM-02 (4) | OPEN (T3) |
| A15-03: Group G3: the treatment of "Who watches the trading program" | TL-01, HP-01, HP-02, HP-03 (4) | OPEN (T3) |
| A15-04: Group G4: the treatment of "Alarms that come too often, or only once" | EV-03, MD-02, TW-03, TW-04, TW-05, TW-08 (6) | OPEN (T3) |
| A15-05: Group G5: the treatment of "Titles and texts that say something else than what is so" | HP-05, SM-03, SM-04, SM-06, TW-06 (5) | OPEN (T3) |
| A15-06: Group G6: the treatment of "Figures that do not measure what their name says" | TL-02, HP-06, MD-01, MD-03 (4) | OPEN (T3) |
| A15-07: Group G7: the treatment of "Log files and evidence records with gaps" | LG-01, LG-02, LG-03, EV-01, EV-02 (5) | OPEN (T3) |

UNKNOWN / NOT ESTABLISHED (7): LG-10, EV-10, TL-10, CC-10, HP-10, TW-10, XU-10.

KNOWN DEFECT (provisional) given (4): MD-01, XR-01, SM-01, TW-01. KNOWN DEFECT contested, not given (1): TW-04.

### 5.16 A16: Scheduler, cron registry and scheduled-job control

Record: `A16_RECONCILED_TOPIC_RECORD_2026-12-23.md`, sections 11 and 12 (approved, D-69). 52 ISSUE, 2 UNKNOWN / NOT ESTABLISHED; 16 register entries (A16-01 to A16-16).

| Treatment group or entry, as the source names it | ISSUE findings | Treatment |
|---|---|---|
| G1: The job list as the one source of the schedule | SD-01, SD-02, SD-03, SD-04, SD-05, SD-10, SD-12 (7) | AGREED (T1) |
| G2: Installing the crontab and starting a job | SD-06, SD-07, SD-08, SD-11 (4) | AGREED (T1) |
| G3: Trading days, holidays, the calendar and runs by hand | JR-01, JR-02, JR-03, JR-09 (4) | AGREED (T1) |
| G4: Time limits, repeats and locks | JR-10, JR-15 (2) | AGREED (T1) |
| G5: What a run leaves behind: status, result and signs | JR-04, JR-05, JR-06, JR-08, JR-11, JR-12, JR-14, JR-16, JR-18 (9) | AGREED (T1) |
| G6: Which jobs are watched, and how much each one weighs | SD-09, JR-07, JR-13, CW-02, CW-03, CW-16 (6) | AGREED (T1) |
| G7: What the officer's reports show | CW-01, CW-04, CW-05, CW-07, CW-18, CW-20, CW-21 (7) | AGREED (T1) |
| G8: Comparing the installed crontab with the job list | CW-08, CW-09, CW-17 (3) | AGREED (T1) |
| G9: Who watches the watchers | CW-06, CW-10, CW-11, CW-12, CW-13, CW-14, CW-15 (7) | AGREED (T1) |
| G10: Texts and documents that no longer fit | SD-13, SD-14, CW-19 (3) | AGREED (T1) |

UNKNOWN / NOT ESTABLISHED (2): SD-15, JR-17.

KNOWN DEFECT contested, not given (11): SD-07, JR-02, JR-07, JR-08, JR-15, JR-18, CW-01, CW-14, CW-17, CW-20, CW-21.

### 5.17 A17: Deployment, environment, security controls and dependencies

Record: `A17_RECONCILED_TOPIC_RECORD_2026-12-24.md`, sections 11 and 12 (approved, D-71). 41 ISSUE, 4 UNKNOWN / NOT ESTABLISHED; 10 register entries (A17-01 to A17-10).

| Treatment group or entry, as the source names it | ISSUE findings | Treatment |
|---|---|---|
| G1: The services, the installer and the way to a new machine | UN-02, UN-03, UN-04, UN-05, UN-08, DH-08 (6) | AGREED (T1) |
| G2: The clean-up of the logs, and a watch from outside | UN-06, UN-07 (2) | AGREED (T1) |
| G3: When a push is allowed | DH-01, DH-02 (2) | AGREED (T1) |
| G4: The checks before a commit, a push and a deploy | DH-04, DH-05, DH-07 (3) | AGREED (T1) |
| G5: What a push does on the machine, and the way back | DH-03, DH-06, DH-09, DH-10 (4) | AGREED (T1) |
| G6: The packages and the Python version | DD-01, DD-02, DD-03, DD-04, DD-09 (5) | AGREED (T1) |
| G7: The clock and the time zone | DD-06, DD-07 (2) | AGREED (T1) |
| G8: Guides and texts that no longer fit | UN-09, DH-11, DD-05, DD-08 (4) | AGREED (T1) |
| G9: What the security monitor looks at, and what it can see | SE-01, SE-04, SE-07, SE-11, SE-12 (5) | AGREED (T1) |
| G10: How the monitor reports, and the approval of a key | SE-03, SE-05, SE-10, SE-14 (4) | AGREED (T1) |
| G11: Copying files off the machine | SE-02, SE-06, SE-08, SE-09 (4) | AGREED (T1) |

UNKNOWN / NOT ESTABLISHED (4): UN-10, DH-12, SE-13, DD-10.

KNOWN DEFECT contested, not given (5): UN-06, DH-05, SE-01, SE-03, SE-12.

### 5.18 A19: Testing, test infrastructure and validation

Record: `A19_RECONCILED_TOPIC_RECORD_2026-12-28.md`, sections 11 and 12 (approved, D-81). 52 ISSUE, 5 UNKNOWN / NOT ESTABLISHED; 30 register entries (A19-01 to A19-30).

| Treatment group or entry, as the source names it | ISSUE findings | Treatment |
|---|---|---|
| A19-01: Group G1: the treatment of "Which tests must run, and who reads the result" | RU-01, RU-02, RU-03, CV-01 (4) | OPEN (T3) |
| A19-02: Group G2: the treatment of "Tests that stay green without having shown anything" | EE-03, EE-04, UN-01, UN-02, UN-03, XT-17 (6) | OPEN (T3) |
| A19-03: Group G3: the treatment of "The way through the whole program is not tested" | EE-01, EE-02, UN-04, UN-05, UN-06 (5) | OPEN (T3) |
| A19-04: Group G4: the treatment of "Tests that depend on the day or the set-up, and their upkeep" | GU-01, EE-05, EE-06, UN-07, UN-08 (5) | OPEN (T3) |
| A19-05: Group G5: the treatment of "Crash tests: PASS does not mean that the wanted behaviour was seen" | XT-01, XT-02, XT-03, XT-12, XS-07, XS-08, XS-09 (7) | OPEN (T3) |
| A19-06: Group G6: the treatment of "Crash tests: checkers that cannot see the fault they look for" | XT-05, XT-06, XT-07, XT-08, XT-09, XT-13 (6) | OPEN (T3) |
| A19-07: Group G7: the treatment of "Crash tests that do not do what they are named for" | XT-04, XT-14, XT-15, XT-16, XS-04, XS-05, XS-06 (7) | OPEN (T3) |
| A19-08: Group G8: the treatment of "Safeguards around the tests, and cleaning up after them" | GU-02, XT-10, XT-11, XS-01, XS-02, XS-03 (6) | OPEN (T3) |
| A19-09: Group G9: the treatment of "Scripts that can touch real money or the live system" | TS-01, TS-02, TS-03, TS-04, TS-05, TS-06 (6) | OPEN (T3) |

UNKNOWN / NOT ESTABLISHED (5): RU-20, UN-20, XS-20, TS-20, CV-20.

KNOWN DEFECT (provisional) given (19): GU-01, EE-05, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-09, XT-11, XT-14, XT-15, XT-16, XS-01, XS-04, XS-05, XS-06, TS-01, TS-03.

### 5.19 A20: Pre-flight orchestration and readiness checks

Record: `A20_RECONCILED_TOPIC_RECORD_2026-12-24.md`, sections 11 and 12 (approved, D-73). 19 ISSUE, 3 UNKNOWN / NOT ESTABLISHED; 4 register entries (A20-01 to A20-04).

| Treatment group or entry, as the source names it | ISSUE findings | Treatment |
|---|---|---|
| G1: What the result of the morning check says | TR-01, TR-02, TR-03 (3) | AGREED (T1) |
| G2: What reaches you, and what stays hidden | NT-01, NT-02, LG-01 (3) | AGREED (T1) |
| G3: The public address, a carried position, and the checks after a repair | CH-02, CH-03, CH-04, FX-02 (4) | AGREED (T1) |
| G4: What the checks look at, and what they leave out | CH-01, CH-06, CH-07, CH-09 (4) | AGREED (T1) |
| G5: Whether the trading program has started today | CH-08, LG-02 (2) | AGREED (T1) |
| G6: The list of permitted repairs, texts that no longer fit, and the old script | FX-01, LG-03, LG-04 (3) | AGREED (T1) |

UNKNOWN / NOT ESTABLISHED (3): NT-03, CH-10, FX-04.

KNOWN DEFECT contested, not given (1): TR-01.

## 6. KNOWN DEFECT positions

The rule and its four conditions (a) to (d) stand in section 10 of the topic records. The exact words of each position are in the crosswalk (`kd_wording`, with their place in `kd_position_source`). Unit: findings.

| Position as recorded | Findings | What the crosswalk value means |
|---|---|---|
| GIVEN | 8 | given (A01 records it without the word "provisional") |
| GIVEN (provisional) | 52 | given, provisional |
| GIVEN (provisional) + CONSIDERED, NOT GIVEN (other parts) | 2 | given (provisional) for one part, considered and not given for another |
| CONTESTED, NOT GIVEN | 53 | contested: the record states both sides and gives no label |
| CONSIDERED, NOT GIVEN | 423 | considered, not given, by name in section 10 or in the row |
| CONSIDERED, NOT GIVEN (derived in the record: INTERPRETATION) | 117 | considered, not given; A11 section 10 derives this list and labels it INTERPRETATION |
| CONSIDERED, NONE ON EITHER READING | 5 | considered; none on either reading (A09) |
| NOT CONSIDERED | 153 | not considered |
| NOT CONSIDERED (derived in the record: INTERPRETATION) | 85 | not considered; derived list of A11 section 10 |
| NOT CONSIDERED (CLASSIFIES NO MECHANISM) | 8 | classifies no mechanism (A08) |
| NOT APPLICABLE | 2 | not applicable (A05) |
| NOT CLASSIFIED HERE, LEFT TO THE OWNER | 2 | left to the owner topic (A05 IN-07, IN-08; owner A06 PQ-07) |
| NOT STATED IN THE RESULT FIELD | 1 | not stated in the result field (A11 FP-16) |
| NOT ITEMISED IN THE TOPIC RECORD (AUDIT WORDING GIVEN) | 602 | section 10 gives no position by ID; the AUDIT's own words stand in the crosswalk, no position is derived |
| NO KNOWN DEFECT WORDING IN TOPIC RECORD, ROW OR AUDIT RECORD | 354 | no KNOWN DEFECT wording found by program in any of the three |
| **Total** | **1,867** |  |

A05 says "not considered" once for all its other ISSUE findings (record L303); 63 of the 153 rest on that line. Three A12 rows (AM-11, EJ-04, EJ-11) also name a KNOWN DEFECT of another topic; it is counted there only. "No wording found" is not "not considered": it says only that the program found no such words.

### 6.1 The 62 findings with the label

All A02 to A19 labels are provisional.

| Topic | Finding | What the register row says (its opening) | AFR line | Treatment status |
|---|---|---|---|---|
| A01 | C1 | `main.py --interactive` stops with `NameError` and exit 2 (since 05-May-2026); Rama's statement (05-Nov-2026): the system was operated headless. | L53 | AGREED |
| A01 | C2 | a bad live token file ends with exit 2, not the named 6; an accounts.csv problem with exit 1. | L54 | AGREED |
| A01 | C3 | the token-invalidation guard (FIX-062) can never fire. | L55 | AGREED |
| A01 | C9 | a present but unreadable instruments.csv ends with exit 2, not the blocking exit 3. | L56 | AGREED |
| A01 | C10g | the start-up holiday check can never report a configured holiday in some starts (a start that crosses midnight through a bypass, or a VM not on IST). | L57 | AGREED |
| A01 | M-33 | a short accounts.csv row crashes with exit 2. | L58 | AGREED |
| A01 | S-11 | a configuration change seen by a failed start or a dry-run is never recorded or alerted. | L59 | AGREED |
| A01 | S-39 | a strategy file that is not valid UTF-8 ends with exit 2, not 3; the checks have no error isolation; the description counts 9 of its 16 steps. | L60 | AGREED |
| A02 | T-01 | `validate_strategy` does not raise `ConfigSchemaError` on every failure (S8) | L254 | AGREED |
| A02 | F-20 | The revert script's "TEMP" test is a substring test: it matches the word "ATTEMPT" and the comment the script itself writes | L290 | AGREED |
| A03 | P-01 | `update_eod_squareoff_log_complete` does not signal a missing row, so the documented fallback cannot run on the route it exists for | L423 | AGREED |
| A03 | R-04 | The EventBus order-status writer overwrites every completed order's fill quantity and price with the watch entry's stale values | L464 | AGREED |
| A03 | U-03 | `check_vm_state.py --health`: "Signals (last 10 min)" compares IST offset text with UTC SQLite text | L478 | AGREED |
| A03 | U-07 | `eod_cleanup.py` step 2 stamps `orders.updated_at` with host-local SQLite text, not ISO-8601 IST | L482 | AGREED |
| A03 | U-12 | `trade_journal.py`: the MFE query names `trade_excursions.created_at`, a column no committed schema has | L487 | AGREED |
| A03 | U-13 | Dashboard `last_successful_order` selects `orders.symbol`, a column no committed schema has | L488 | AGREED |
| A03 | U-14 | `gemini_premarket_brief.py`: the strategy-state query names three columns `strategy_metrics` does not have | L489 | AGREED |
| A03 | E-09 | The MIS blocklist counts a learned block as persisted even when the persist failed | L525 | AGREED |
| A03 | J-06 | `backup_retention.py`: the report log lines and every audit line are emitted at INFO with no handler configured, against "Audit is LOG-ONLY" | L571 | AGREED |
| A03 | J-12 | The drill's documented exit code 2 ("no backups found") is never produced | L577 | AGREED |
| A03 | Z-02 | `db_retention.py` logs through an unconfigured logger: the dry run reports nothing, and the cron log carries only undated error lines | L589 | AGREED |
| A04 | RD-01 | `get_quote_raw`: a broker 429 freezes and counts the `order` bucket, not the `quote` bucket the call took | L792 | AGREED |
| A04 | RL-03 | During a stop, the order monitor counts shutdown aborts as broker API failures, so three aborted history polls fire a hard kill | L822 | AGREED |
| A04 | MO-03 | The monitor reads `status_message` from the history entry, which carries the broker's text as `rejection_reason`, so no broker rejection text ever leaves the monitor | L837 | AGREED |
| A04 | MO-09 | Rehydration's one-step bring-forward cannot reach OPEN, PARTIAL or TRIGGER_PENDING from PENDING, so a reloaded order whose first polled status is COMPLETE, CANCELLED or PARTIAL is refused every cycle: no `OrderFilled`, no (…) | L843 | AGREED |
| A06 | PQ-07 | A05 IN-08's A06 side: `_sector_for` asks the instrument cache for `sector_for` and `get_sector`, which do not exist, so it returns "UNKNOWN" for every symbol; all four KNOWN DEFECT conditions hold on A06's own sources (…) | L1188 | AGREED |
| A07 | SX-10 | The spread step's "Missing bid/ask -> 0.5" is never applied on the live route, because the adapter sends an empty depth side as 0.0: an empty bid scores 0.0, an empty ask and a crossed quote score 1.0; the mid-price denominator (…) | L1360 | AGREED |
| A08 | FC-06 | Partial and empty results are stored like complete ones: `warm` stores whatever non-empty subset of the intervals came back, and an empty zone set, returning `True`; when the daily series is missing, `scored_zones_from_candles` (…) | L1522 | AGREED |
| A08 | FC-07 | The prior day is taken by list position: `prior_day_levels` returns the second-to-last daily candle whatever the dates, which is the previous trading day only when the series ends with a candle for the current day; no date is (…) | L1523 | AGREED |
| A08 | SC-01 | The export cannot produce its CSV: by reading, its real wiring stops at an import (if one raises where it runs) or else at L139 with a `TypeError` inside `load_all`, at every commit of its history; as written, L141, L142 and L143 (…) | L1572 | AGREED |
| A10 | AS-08 | `_handle_placement_failure`: the "ORDER REJECTED" alert runs before the broker cancel, against the docstring's "Cancellation is first"; the alert is titled "ORDER REJECTED" for every final status and reads "unknown" on five (…) | L1871 | OPEN |
| A12 | AM-02 | The unit's Telegram CRITICAL through `notifier.send` uses a keyword the notifier does not accept and omits two required ones, so every call raises and is logged as "notifier failed"; the critical sink is the only working alert (…) | L2389 | AGREED |
| A12 | AM-06 | The F1 restore cannot re-place the stop-loss on any failure path: it reads the SL row through a query that does not return the side, so its order call has an empty side and raises before any broker call, and without an open SL (…) | L2393 | AGREED |
| A12 | EQ-13 | EOD's PASS 1 cancels no working entry order, whole or part-filled, because it reads trades in PENDING_FILL, while the trade of a working entry is PENDING (FIX-071) | L2416 | AGREED |
| A12 | EQ-21 | A start after 15:30 on a trading day with no log row: the restart recovery declines to fire (and alerts "EOD Squareoff Missed" when the count of open intraday trades is not 0), but it leaves the day's flag unset, and the EOD (…) | L2424 | AGREED |
| A14 | SV-01 | A report that carries the word `WARN` goes out as CRITICAL when the watcher sends it by Telegram | L2859 | AGREED |
| A14 | DV-01 | The square-off notices are recorded as accepted by the provider although nothing was sent, and the line for a failed notice cannot come from a failed sending | L2863 | AGREED |
| A14 | WT-01 | Without the mail password the watcher neither refuses to start nor counts a mail error: it breaks off at the first alert, again at each new start, and then stays down | L2872 | AGREED |
| A14 | NC-01 | The warning that a signal was too old calls a function that the notifier does not have; it cannot be sent, and the error leaves no trace | L2888 | AGREED |
| A15 | MD-01 | Three of the seven sampled metrics (memory, threads and open files) describe the measuring script itself, neither the machine nor the trading program | L2965 | OPEN |
| A15 | XR-01 | For a trade held over three or more trading days the days in between are neither fetched nor missed, and the result is stored as complete | L2969 | OPEN |
| A15 | SM-01 | The evening check takes a trade only by the day it was opened, so a position held overnight never has its result in any evening report, and its loss does not count against the day's limit | L2971 | OPEN |
| A15 | TW-01 | When the check of the day's six stages fails, the control tower stores and shows the stages as OK | L2977 | OPEN |
| A19 | GU-01 | The guard of the live data folder also blocks the scratch database of the crash tools, so two of the 16 tests that prove the crash tools safe fail every time, and a third where a live database exists | L3032 | OPEN |
| A19 | EE-05 | The test that yesterday's losses do not count today fails on the first day of every month | L3038 | OPEN |
| A19 | XT-02 | A failed invariant is classed as PASS_WITH_RISK, and the day report counts it as passed | L3050 | OPEN |
| A19 | XT-03 | The switch `--force` of the runner has no effect, so a scenario that passed once is never run again, and the test of repeated runs compares runs that did not happen | L3051 | OPEN |
| A19 | XT-04 | The runner drops the kind of a malformed message, so eight planned kinds were sent as one and the same | L3052 | OPEN |
| A19 | XT-05 | The checker of the eight invariants cannot find a fault for A, C and D, and looks at a part only of B, E, F, G and H | L3053 | OPEN |
| A19 | XT-06 | The "exactly once" check looks at other hours than the ones it is given, cannot find a signal processed twice, and calls a failed query clean | L3054 | OPEN |
| A19 | XT-07 | The validator of states looks at no change of state, ignores a given date and lacks states that the program writes | L3055 | OPEN |
| A19 | XT-09 | The rebuild of a trade from the logs looks for files that the logger never writes, and the comparison of both rebuilds compares two yes-or-no values | L3057 | OPEN |
| A19 | XT-11 | The clean-up tool reports success to its caller when it refuses or is blocked, and its strongest mode restarts the real service while it cleans the scratch file | L3059 | OPEN |
| A19 | XT-14 | The check of the afternoon test asks a table that does not exist and ends before its own assertions | L3062 | OPEN |
| A19 | XT-15 | The test of the square-off without the broker stops itself after ten seconds, and by plan its block would end a minute before the square-off | L3063 | OPEN |
| A19 | XT-16 | The test of a violated capital rule can never see the violation: it skips itself with success, or it looks at another database than the one it spoiled | L3064 | OPEN |
| A19 | XS-01 | The runner carries out only 7 of the 29 restoring steps; a service stays stopped, a configuration file renamed or a test row in the live database | L3066 | OPEN |
| A19 | XS-04 | The test of the restart limit kills its own command after the first round, so the limit is never tried | L3069 | OPEN |
| A19 | XS-05 | The test of a locked database sends its signal after the lock has ended | L3070 | OPEN |
| A19 | XS-06 | The test of a silent job fails by its own query as soon as a job has ever been recorded, and lacks the step that would make a job silent | L3071 | OPEN |
| A19 | TS-01 | The real-order script takes a failed answer about the position for "no position" and then deletes the protection of shares that are still held | L3076 | OPEN |
| A19 | TS-03 | The replay never applies the global score limit, so it can say "would trade" for a signal that today's limit refuses | L3078 | OPEN |

### 6.2 The 53 contested findings

The records state the readings on both sides and give no label. Every reading is OPEN, whatever the treatment of the finding.

| Topic | Finding | What the register row says (its opening) | AFR line | Reading, OPEN in the OIR | Treatment status |
|---|---|---|---|---|---|
| A09 | PD-06 | `clamp_exit_into_band`: in a band of ratio at most 1.0408 the safe edges cross and the result lies outside the stated band; an unclamped price is (…) | L1664 | A09-01 | OPEN |
| A09 | PD-11 | The live-quote re-anchor: the pullback strategies skip it on the premise that the entry gate waits for the current price, a premise the code does not (…) | L1669 | A09-02 | OPEN |
| A09 | PD-14 | Non-finite inputs: no A09-side function refuses a NaN or infinite price; `_derive_prices` returns NaN or infinity past its `<= 0` reject, against the (…) | L1672 | A09-03 | OPEN |
| A09 | RE-02 | Book scope of the caps: an intraday entry counts every position, reservation and entry of both books against the global caps, while a delivery entry (…) | L1693 | A09-19 | OPEN |
| A09 | RE-03 | The delivery branches of checks 4 and 5 read database rows only: they add no live-reservation term and their inner join needs the CNC ENTRY order (…) | L1694 | A09-04 | OPEN |
| A09 | RE-04 | The per-symbol checks inside the lock (check 9, check 10 and the symbol-direction rule) read trade rows only, so a same-symbol entry that has (…) | L1695 | A09-05 | OPEN |
| A09 | RE-15 | Check 4's legacy total counts an entry twice while that entry is being placed (its PENDING_FILL row is in the database count and it is still in the (…) | L1706 | A09-06 | OPEN |
| A09 | RE-28 | The composite figures of checks 4, 5 and 8 and of the H-7 cap take the maximum of the database floor and the composite, so a reservation-less (…) | L1707 | A09-07 | OPEN |
| A09 | FL-01 | A topped-up reservation's chain (RESERVE, TOP_UP, COMMIT) is replayed without its TOP_UP row while the COMMIT row's excess includes it, so the (…) | L1708 | A09-08 | OPEN |
| A09 | FL-03 | The strategy tag is dropped when a record is topped up, restored or (were it wired) buffer-released, and replayed records carry none; against H-7's (…) | L1710 | A09-10 | OPEN |
| A09 | FL-13 | The unrealized MTM carries one freshness stamp for the whole map: a refresh that updates one open trade and skips another (no usable quote, "leave (…) | L1720 | not asked; follows A08-01 | OPEN |
| A09 | FL-15 | `resolve_bucket_allocation` ignores the configured `intraday_pct` on its enabled two-book branch and derives the intraday share as `1.0 − (…) | L1722 | not asked; follows A08-01 | OPEN |
| A09 | LR-06 | Partial closes are invisible to the replay: an OPEN or PARTIAL trade's chain never shows its earlier partial closes, so a restart puts the COMMIT (…) | L1734 | A09-09 | OPEN |
| A09 | LR-17 | The carry fields are set only by the rehydrate and never reduced when a carried position closes, so after the close they no longer mean what FIX 1 (…) | L1745 | A09-11 | OPEN |
| A09 | GA-01 | The pause lives only in an in-memory set that is never dated or cleared: a restart at or after the cutoff drops a pause that can no longer be (…) | L1747 | A09-12, A09-22 | OPEN |
| A10 | AE-16 | The FIX-073 EOD cut-off: checked with an IST `now` as the A01 contract requires and refusing a late entry as REJECTED, but checked once, before the (…) | L1862 | A10-01 | OPEN |
| A11 | RQ-06 | place_tgt_only "NEVER raises" but catches only BrokerError (ISSUE) | L2164 | A11-16 | AGREED |
| A11 | RQ-26 | The stored TGT price is the value before the adapter's tick snap, against "the price actually placed at the broker" (ISSUE) | L2184 | A11-17 | AGREED |
| A11 | XF-22 | OM writes an exit leg's orders row with no status predicate, and a COMPLETE row carries qty_filled 0 and avg_fill_price NULL unless a PARTIAL was (…) | L2246 | A11-36 | AGREED |
| A11 | GT-13 | An external close with a resting GTT is finalised as "GTT_EXIT", announced as "closed via GTT", after a delete whose outcome is not checked (ISSUE; (…) | L2277 | A11-44 | AGREED |
| A11 | GT-18 | `_recreate` retires the old row before placing; on failure the `needs_review` latch lands on the retired row and the trade leaves the monitor and the (…) | L2282 | A11-45 | AGREED |
| A12 | AM-08 | The cancel verification counts COMPLETE as cancelled, so a protective leg that fills during the cancel lets the exit go ahead, sized from the read (…) | L2395 | A12-06 | AGREED |
| A12 | EQ-02 | EOD's resume clears whatever kill state is active at the end of the fire, a HARD_KILL raised by another component during the fire included, although (…) | L2405 | A12-07 | AGREED |
| A12 | EQ-09 | EOD keys broker quantities by symbol and drops the sign; the promotion re-reads positions with no product filter; two OPEN intraday trades in one (…) | L2412 | A12-09 | AGREED |
| A12 | EQ-19 | The promotion's MARKET quantity is the one read before the LIMIT's cancel, so a LIMIT that fills between that read and its cancel is followed by a (…) | L2422 | A12-08 | AGREED |
| A12 | EQ-28 | Failed reads, and exits that fail after they were placed, are not counted as failures, so EOD stores a COMPLETE row without failures and a `fire_now` (…) | L2431 | A12-13 | AGREED |
| A12 | AR-28 | CHECK2 recognises the system's own filled entry only while its trade is PENDING or PENDING_FILL: a timed-out or force-cancelled entry that filled is (…) | L2460 | A12-10 | AGREED |
| A12 | AR-29 | CHECK2 takes the normal GTT sale of a carried delivery position for an over-sell by the system and sends a MARKET BUY (MIS) for the quantity sold | L2461 | A12-11 | AGREED |
| A12 | AR-44 | The start-up check for delivery positions carried overnight reads `positions()` only, where a carried holding does not appear, so it cannot warn of (…) | L2463 | A12-12 | AGREED |
| A12 | AR-46 | CHECK2's WARNING "NO protective stop at the broker" rests on regular open orders only: a delivery position protected by a GTT, and the negative CNC (…) | L2464 | A12-14 | AGREED |
| A13 | KE-04 | The counter of "consecutive" API failures is never set back, so three counted failures over the whole life of the process raise the kill | L2527 | A13-04 | AGREED |
| A13 | KE-09 | Three texts say that a running flatten also covers positions that appear later; the code never looks for them again | L2532 | A13-05 | AGREED |
| A13 | RV-10 | The liveness check reads any stored kill as "parked by operator" and stays silent, so it gives no alarm after an emergency HALT, and none when the (…) | L2568 | A13-06 | AGREED |
| A14 | DV-02 | With the switch off a message that nobody sent counts as delivered: the watcher marks waiting files as delivered, and two watching programs take the (…) | L2864 | A14-03 | AGREED |
| A14 | WT-05 | The limit of 30 seconds does not end the pass: the watcher goes on waiting until its last mail thread is finished, and a mail that gets through after (…) | L2876 | A14-04 | AGREED |
| A15 | TW-04 | A finding whose text holds a figure becomes a new one when the figure changes: the message is sent again and a person's acknowledgement is lost | L2980 | A15-12 | OPEN |
| A16 | SD-07 | The crontab's own header says that a guard rejects a crontab edited by hand; that guard is not installed by default, and as it stands it would reject (…) | L2621 | A16-06 | AGREED |
| A16 | JR-02 | The guard's texts promise that a run by hand works on any day, but the entry that a run from the shell uses is the guarded one, in every script with (…) | L2631 | A16-12 | AGREED |
| A16 | JR-07 | `evidence_backup` is declared `monitored: true` and writes no heartbeat, so every report of the officer is CRITICAL and every drift check ends at (…) | L2636 | A16-07 | AGREED |
| A16 | JR-08 | Monitored jobs end without a heartbeat in cases that are no failure or that are a named failure, so the watchers report "missed" for both | L2637 | A16-13 | AGREED |
| A16 | JR-15 | The lock of `reconstruct_excursions` trusts a process number: after a killed run another program with that number counts as a live run, and the job (…) | L2644 | A16-14 | AGREED |
| A16 | JR-18 | The canary looks at its five paths twice in one run and stores only the second look: a restart loop that its own message reports can stand in the row (…) | L2647 | A16-15 | AGREED |
| A16 | CW-01 | The texts say that the officer shows a bad functional status and a dead e-mail path; both checks stand in a function that only tests call, and the (…) | L2648 | A16-08 | AGREED |
| A16 | CW-14 | "Persistent=true catches a missed run after downtime": a run that is made up on a later day judges that day, not the missed one | L2661 | A16-09 | AGREED |
| A16 | CW-17 | `--check-change` reports a difference when there is none and misses real ones: a disabled job counts as missing, shell jobs are left out, and of (…) | L2664 | A16-10 | AGREED |
| A16 | CW-20 | When the strategy table of the briefing cannot be built, no line says so, and the evening's line on the sizing mode names the file's value, not the (…) | L2667 | A16-11 | AGREED |
| A16 | CW-21 | A report that is made for a past day takes the newest sign since that day, so later runs count as that day's | L2668 | A16-16 | AGREED |
| A17 | UN-06 | Read in the tool's source, the log rotation file removes each log, as A03 E-05 supposed, but only at the second daily run that sees it, and its third (…) | L2714 | A17-06 | AGREED |
| A17 | DH-05 | The scanner before a commit does not look at everything that its text names: renamed files, comment lines and unreadable files pass, and when the (…) | L2723 | A17-07 | AGREED |
| A17 | SE-01 | The unit of the security watcher forbids new privileges, and three of the watcher's questions are asked through `sudo`; under the committed unit they (…) | L2731 | A17-08 | AGREED |
| A17 | SE-03 | The approval of a log-in key also accepts, without naming them, every other change that the monitor has not yet reported | L2733 | A17-09 | AGREED |
| A17 | SE-12 | Several of the monitor's rules for reading text cut or widen what they compare: the names of conditions, IPv6 addresses, `sudo` commands and the time (…) | L2742 | A17-10 | AGREED |
| A20 | TR-01 | The result file holds no result of the day: each phase that writes replaces the overall status, the counts and both lists with its own, so a critical (…) | L2793 | A20-04 | AGREED |

## 7. What stays UNKNOWN and what stays OPEN

- **UNKNOWN / NOT ESTABLISHED: 246 findings**, listed by topic in section 5. None has a treatment. Many ISSUE findings also carry an UNKNOWN part; their `classification` cell states it. Nothing here turns an UNKNOWN into a FACT.
- **OPEN treatments: 208 findings.** All ISSUE findings of A09 (80), A10 (40), A15 (35) and A19 (52), each T3, and A01 C32.
- **Open in part: 19 findings.** Ten of A01 (tracked in A01-09, A01-14, A01-15 and A01-20) and nine of A02 (A02-01 to A02-05, A02-08, A02-10 to A02-12).
- **OPEN QUESTIONs: 582 OIR entries, and parts of 3 more.** They were put to Rama and answered OPEN, or recorded as OPEN. S3 asks none of them again.
- **Production.** Which commit, settings and environment values the production machine used, and what ran on any day, is UNKNOWN / NOT ESTABLISHED. By Rama's report, which is not independently verified, the legacy machines are gone and no copy of their databases, logs or crontab is known (Document 06, section 4.2; Source Inventory, SRC-50).

## 8. Historical findings

### 8.1 Four things kept apart

| Layer | Label | Example (A03 record, L312, IC-05: the off-box backup) |
|---|---|---|
| What a historical source says | HISTORICAL | early rules intend a separate copy; later records mark a first manual copy "DONE 27-Jul"; a 17-Jul audit says nothing is off-disk |
| What the topic record establishes about the source | FACT about the text | the sources conflict; the conflict is recorded, not resolved |
| What is established about the repository at the baseline | FACT | finding J-01, by the committed files |
| Production operation or intent | UNKNOWN / NOT ESTABLISHED | whether a copy was made or meant: OIR A03-51, OPEN |

A date, a "DONE", a test result or a schedule in an old text stays what that text says. It is never evidence that something ran.

### 8.2 Where the historical material stands

Unit: lines of the topic records. They are not findings: a line may name several findings or none (`related_findings`).

| Topic | Conflicts between intent sources (section 13) | Rows | Legacy technical records checked (section 7) | Rama's statements (section 17) | Other passages labelled HISTORICAL | Source list of the topic (`evidence/`) |
|---|---|---|---|---|---|---|
| A01 | IC-01 to IC-76 (range only) | 1 | 7 (L182 to L197) | 6 (L332 to L337) | 1 | `A01_AUDIT_INTENT_SOURCES_2026-11-05.md` |
| A02 | IC-32; IC-33; IC-06 to IC-08; IC-25 and IC-26; IC-39 and IC-40; IC-38 | 6 | 7 (L157 to L175) | 3 (L371 to L373) | 3 | `A02_AUDIT_INTENT_SOURCES_2026-11-06.md` |
| A03 | IC-05; IC-06; IC-03 and IC-04; IC-10 and IC-25; IC-12; IC-11; IC-13; IC-15; IC-21 | 9 | 12 (L186 to L211) | 3 (L438 to L440) | 12 | `A03_AUDIT_INTENT_SOURCES_2026-11-10.md` |
| A04 | IC-05; IC-06 and IC-12; IC-13; IC-19; IC-20; IC-22; IC-25 and IC-26; IC-18; IC-04; IC-15; IC-17; IC-28 and IC-29; IC-31 | 13 | 2 (L175 to L186) | 8 (L447 to L454) | 4 | `A04_AUDIT_INTENT_SOURCES_2026-11-12.md` |
| A05 | IC-01 to IC-17 | 17 | 4 (L226 to L241) | 8 (L499 to L506) | 14 | `A05_AUDIT_INTENT_SOURCES_2026-11-15.md` |
| A06 | IC-01 to IC-14, IC-16 to IC-30 | 29 | 4 (L259 to L274) | 7 (L572 to L578) | 23 | `A06_AUDIT_INTENT_SOURCES_2026-11-18.md` |
| A07 | IC-001 to IC-012, IC-501 to IC-540 | 52 | 4 (L216 to L222) | 15 (L594 to L608) | 15 | `A07_AUDIT_INTENT_SOURCES_2026-11-24.md` |
| A08 | IC-001 to IC-006, IC-501 to IC-515 | 21 | 7 (L221 to L231) | 8 (L546 to L554) | 14 | `A08_AUDIT_INTENT_SOURCES_2026-11-29.md` |
| A09 | IC-001 to IC-010, IC-501 to IC-542 | 52 | 8 (L248 to L257) | 7 (L673 to L680) | 14 | `A09_AUDIT_INTENT_SOURCES_2026-12-06.md` |
| A10 | IC-001 to IC-028 | 28 | 7 (L217 to L225) | 7 (L527 to L534) | 8 | `A10_AUDIT_INTENT_SOURCES_2026-12-09.md` |
| A11 | IC-001 to IC-032 | 32 | 4 (L319 to L322) | 19 (L1385 to L1409) | 5 | `A11_AUDIT_INTENT_SOURCES_2026-12-16.md` |
| A12 | IC-01 to IC-28 | 28 | 17 (L256 to L278) | 3 (L638 to L640) | 7 | `A12_AUDIT_INTENT_SOURCES_2026-12-21.md` |
| A13 | IC-01 to IC-21 | 21 | 18 (L222 to L247) | 2 (L518 to L519) | 11 | `A13_AUDIT_INTENT_SOURCES_2026-12-22.md` |
| A14 | IC-01 to IC-20 | 20 | 15 (L258 to L279) | 3 (L600 to L602) | 11 | `A14_AUDIT_INTENT_SOURCES_2026-12-25.md` |
| A15 | IC-01 to IC-06 | 6 | 14 (L164 to L182) | 1 (L446) | 2 | `A15_AUDIT_INTENT_SOURCES_2026-12-27.md` |
| A16 | IC-01 to IC-24 | 24 | 17 (L214 to L238) | 2 (L513 to L514) | 11 | `A16_AUDIT_INTENT_SOURCES_2026-12-23.md` |
| A17 | IC-01 to IC-18 | 18 | 14 (L227 to L249) | 3 (L525 to L527) | 25 | `A17_AUDIT_INTENT_SOURCES_2026-12-24.md` |
| A19 | IC-01 to IC-06 | 6 | 9 (L190 to L203) | 1 (L485) | 7 | `A19_AUDIT_INTENT_SOURCES_2026-12-28.md` |
| A20 | IC-01 to IC-09 | 9 | 13 (L200 to L220) | 3 (L466 to L468) | 14 | `A20_AUDIT_INTENT_SOURCES_2026-12-24.md` |
| **Total** |  | **392** | **183** | **109** | **201** |  |

- **Conflicts between intent sources.** 391 table rows and one paragraph of A01 that names the range IC-01 to IC-76. The records of A01 to A04 list only the conflicts that bear most on their findings, and the full lists stand in the topics' source lists. So 392 is the number of lines, not of conflicts. IC-15 of A06 is withdrawn.
- **Legacy technical records checked.** The five existing records describe another copy of the system: commit `e7bf477` with uncommitted changes, on a testing machine (D-21; for example A17 record, L229). They are HISTORICAL. The records of the topics name each statement that differs from the baseline, with its correction (for example A01 L190 to L195, A02 L168 to L173). Neither side says what ran in production.
- **Rama's statements.** Given as recollections and recorded as such: headless operation (A01-01), exit code 5 as the intended one for a missing credential (A01-02) and a start limit (A01-04); the operational background in the records of A04 (L450 to L453) and A05 (L502 to L504); and the answers in the A07 record (L594 to L601). Nearly every other history question put to Rama is OPEN. Statements that legacy files attribute to Rama are HISTORICAL texts, not decisions of this project.
- **Other passages.** Every further line that uses the label HISTORICAL, outside sections 7, 9 to 13 and 17. The label may cover only part of the line.

## 9. Differences between the registers and the topic records

"Explained" means that a source itself explains the difference. "For ChatGPT and Rama" means that no source corrects it. In every case the sources stay unchanged.

| No. | Side one | Side two | Effect | State |
|---|---|---|---|---|
| D-S3-01 | AFR L164 and L168: A01 has 5 UNKNOWN rows, one of them "C38a (concurrency)", whose cell reads "MATCH; UNKNOWN / NOT ESTABLISHED (component)" | A01 record L211 and L253: 4 UNKNOWN; C38a is a MATCH with an UNKNOWN component | totals differ by one | Explained (AFR L168) |
| D-S3-02 | AFR: 420 rows say "Not yet" under "Raised with Rama": A02 7, A03 179, A04 158, A05 76 | the treatment decisions of these topics are recorded, and the ISSUE rows are AGREED | the cell is out of date; no result depends on it | Already recorded: OIR A06-13 is OPEN (eleven rows; it names 413 lines, which are those of A03 to A05). Not asked again |
| D-S3-03 | AFR: 86 UNKNOWN rows of A03 (42), A04 (20) and A05 (24) have "OPEN" in the treatment cell | their status says "UNKNOWN / NOT ESTABLISHED (no treatment)"; other topics write "None" | wording only; counted as no treatment | For ChatGPT and Rama |
| D-S3-04 | AFR: the 87 ISSUE rows of A07 (from L1309) point to the "A07 treatment decisions", "below" | that section stands above them (AFR L1246) | wrong direction word | For ChatGPT and Rama |
| D-S3-05 | AFR: every topic but A02 has a section "counts" | the A02 counts stand only in its "Entries" line | none; the figures agree | Observation |
| D-S3-06 | A11 record: its citations of the form "A11-NN, Field (OIR line N)" (29 checked) | the cited fields stand two lines lower in the OIR (example: record L1951: Evidence of A11-85, cited as 7933, stands at 7935) | line numbers only; the IDs are right | For ChatGPT and Rama |
| D-S3-07 | AFR: the 99 rows of A09 cite "(AUDIT line N)" | in `A09_AUDIT` the text stands at line N − 1 | line numbers only; the record names are right | For ChatGPT and Rama |
| D-S3-08 | OIR: the Status field of 32 entries (A06-14 to A06-47, without A06-37 and A06-45) speaks of the history question only | the summary table and the "Next action" field of the same entries also give the treatment agreed later | none; both are true | Observation |
| D-S3-09 | OIR L7935 and L7965 (Evidence of A11-85 and A11-87) hold a shell command with an unescaped vertical bar | a rendered table cuts the cell there; the raw text is complete | display only | For ChatGPT and Rama |
| D-S3-10 | A09 record L610 and L818: "A06 ET-05, RP-09 and A07-33" | RP-09 is A07's finding, not A06's | the sentence can be misread; no owner changes | For ChatGPT and Rama |
| D-S3-11 | AFR L27 and L174 call the AUDITs of A01 and A02 "DRAFT" | both AUDITs have the status APPROVED (D-30, D-31) | out-of-date word in a source line | For ChatGPT and Rama |
| D-S3-12 | AFR: the cells of later topics are openings, shortened where marked "(…)" | the topic records of A10 to A20 repeat many results in a shorter form | wording only; both wordings stand in the crosswalk (`classification`, `rtr_result_wording`), and the full text in the AUDIT record | Observation; the A10 record explains its own cases (L332) |
| D-S3-13 | Topic records, section 19: question counts of A02 (16), A03 (68), A04 (38) and A05 (51 asked, 2 not asked) | OIR: 15, 51, 37 and 53 entries | different units: questions and parts against entries | Explained |
| D-S3-14 | AFR: 18 citations, in 11 rows, of an OIR entry of the same topic that does not name the finding | OIR: 70 cases in which an entry names a finding whose row does not cite it (A01 1, A07 13, A08 32, A10 2, A11 22) | one-way references; none is broken | Observation |
| D-S3-15 | AFR L274, L295 and L296 (A02 T-21, F-25, F-26) give "—" for the intended behaviour | the A02 record holds them as UNKNOWN / NOT ESTABLISHED | no source of intent is claimed | Observation |

**No broken reference.** The AFR, the OIR and the 19 records name findings or records of other topics by 749 different pairs of topic and ID. Each was found: 580 are findings, 6 are IDs not counted and 163 are other records of the owner topic's approved AUDIT (mostly MATCH). No finding row lacks an evidence cell.

**Claude's suggestion** for the seven points marked for ChatGPT and Rama: leave the sources as they are. None affects a result, and S3 authorises no correction. If a correction is wanted, it is a separate change with its own review.

## 10. Limitations

- **A18** (V3 chain, allocator, watchlist worker, forward shadow recorder) is SKIPPED / NOT EXAMINED by Rama's decision (D-79). It was not studied, audited or closed, and it has no finding here. References to A18 in other topics are only those topics' words. What A18 would have shown is UNKNOWN / NOT ESTABLISHED.
- **Set aside by D-77** and the five testing-derived records: S3 treats them as the topic records do and adds nothing about them.
- **No legacy source was opened.** Nothing was checked again against the code. S3 shows what the approved records say, not whether they are right.
- **Comparison by program.** It proves that IDs, places, cells and totals agree. It does not prove that two differently worded sentences mean the same.
- **Shortened cells.** The crosswalk copies the AFR and OIR cells in full, but those cells are themselves often openings (D-S3-12). For the full record, follow the `audit_record` column.
- **Items under the security restriction** (D-07) appear only with their ID and the register's own neutral wording.
- **Open for Phase 1.** S5 and S4 remain; OI-06 stays OPEN before Phase 2 (Document 10, section 11).
