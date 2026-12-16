## 14. Counts

Made by script (ASSEMBLY/tools/sec14.py, with counts.py, over the assembled AUDIT, the operations file, the ledger, the intent-sources file and the coverage keys). Records are counted from the part sections: each "##### <ID> — " block in n.3 and n.4 by the first word of its "Result and classification" field, and each row of an n.4 table whose first cell is a record ID of the part (MATCH). Superseded draft wording kept after a correction marker ("Draft wording: «...»") and the markers themselves are not read by the tests. Expected totals are not proof; the comparison with the RESOLUTION's expected counts is at the end.

### 14.1 Records by result

| Part | ISSUE | UNKNOWN / NOT ESTABLISHED | MATCH | Records | Duplicated IDs | Anomalies (result against place) |
|---|---|---|---|---|---|---|
| AU1 | 20 | 1 | 19 | 40 | none | none |
| AU2 | 32 | 1 | 18 | 51 | none | none |
| AU3 | 31 | 3 | 12 | 46 | none | none |
| AU4 | 37 | 2 | 22 | 61 | none | none |
| AU5 | 27 | 6 | 18 | 51 | none | none |
| AU6 | 30 | 1 | 28 | 59 | none | none |
| AU7 | 17 | 0 | 8 | 25 | none | none |
| Total | 194 | 14 | 125 | 333 | | |

IDs not counted: FP-41 (retired; its finding is counted once, in LC-05; RESOLUTION 4, 8.5, 8.6). Retired intent-source IDs are not records. No ID is renumbered or reused.

Record IDs by part (as counted):

- AU1: FP-01, FP-02, FP-03, FP-04, FP-05, FP-06, FP-07, FP-08, FP-09, FP-10, FP-11, FP-12, FP-13, FP-14, FP-15, FP-16, FP-17, FP-18, FP-19, FP-20, FP-21, FP-22, FP-23, FP-24, FP-25, FP-26, FP-27, FP-28, FP-29, FP-30, FP-31, FP-32, FP-33, FP-34, FP-35, FP-36, FP-37, FP-38, FP-39, FP-40
- AU2: RQ-01, RQ-02, RQ-03, RQ-04, RQ-05, RQ-06, RQ-07, RQ-08, RQ-09, RQ-10, RQ-11, RQ-12, RQ-13, RQ-14, RQ-15, RQ-16, RQ-17, RQ-18, RQ-19, RQ-20, RQ-21, RQ-22, RQ-23, RQ-24, RQ-25, RQ-26, RQ-27, RQ-28, RQ-29, RQ-30, RQ-31, RQ-32, RQ-33, RQ-34, RQ-35, RQ-36, RQ-37, RQ-38, RQ-39, RQ-40, RQ-41, RQ-42, RQ-43, RQ-44, RQ-45, RQ-46, RQ-47, RQ-48, RQ-49, RQ-50, RQ-51
- AU3: SB-01, SB-02, SB-03, SB-04, SB-05, SB-06, SB-07, SB-08, SB-09, SB-10, SB-11, SB-12, SB-13, SB-14, SB-15, SB-16, SB-17, SB-18, SB-19, SB-20, SB-21, SB-22, SB-23, SB-24, SB-25, SB-26, SB-27, SB-28, SB-29, SB-30, SB-31, SB-32, SB-33, SB-34, SB-35, SB-36, SB-37, SB-38, SB-39, SB-40, SB-41, SB-42, SB-43, SB-44, SB-45, SB-46
- AU4: XF-01, XF-02, XF-03, XF-04, XF-05, XF-06, XF-07, XF-08, XF-09, XF-10, XF-11, XF-12, XF-13, XF-14, XF-15, XF-16, XF-17, XF-18, XF-19, XF-20, XF-21, XF-22, XF-23, XF-24, XF-25, XF-26, XF-27, XF-28, XF-29, XF-30, XF-31, XF-32, XF-33, XF-34, XF-35, XF-36, XF-37, XF-38, XF-39, XF-40, XF-41, XF-42, XF-43, XF-44, XF-45, XF-46, XF-47, XF-48, XF-49, XF-50, XF-51, XF-52, XF-53, XF-54, XF-55, XF-56, XF-57, XF-58, XF-59, XF-60, XF-61
- AU5: GT-01, GT-02, GT-03, GT-04, GT-05, GT-06, GT-07, GT-08, GT-09, GT-10, GT-11, GT-12, GT-13, GT-14, GT-15, GT-16, GT-17, GT-18, GT-19, GT-20, GT-21, GT-22, GT-23, GT-24, GT-25, GT-26, GT-27, GT-28, GT-29, GT-30, GT-31, GT-32, GT-33, GT-34, GT-35, GT-36, GT-37, GT-38, GT-39, GT-40, GT-41, GT-42, GT-43, GT-44, GT-45, GT-46, GT-47, GT-48, GT-49, GT-50, GT-51
- AU6: SH-01, SH-02, SH-03, SH-04, SH-05, SH-06, SH-07, SH-08, SH-09, SH-10, SH-11, SH-12, SH-13, SH-14, SH-15, SH-16, SH-17, SH-18, SH-19, SH-20, SH-21, SH-22, SH-23, SH-24, SH-25, SH-26, SH-27, SH-28, SH-29, SH-30, SH-31, SH-32, SH-33, SH-34, SH-35, SH-36, SH-37, SH-38, SH-39, SH-40, SH-41, SH-42, SH-43, SH-44, SH-45, SH-46, SH-47, SH-48, SH-49, SH-50, SH-51, SH-52, SH-53, SH-54, SH-55, SH-56, SH-57, SH-58, SH-59
- AU7: LC-01, LC-02, LC-03, LC-04, LC-05, LC-06, LC-07, LC-08, LC-09, LC-10, LC-11, LC-12, LC-13, LC-14, LC-15, LC-16, LC-17, LC-18, LC-19, LC-20, LC-21, LC-22, LC-23, LC-24, LC-25

### 14.2 KNOWN DEFECT and severity words, per part

KNOWN DEFECT class of each block's result field, by script (rule: "given" only where the field gives "KNOWN DEFECT (provisional)" for the record itself; "contested" where the KNOWN DEFECT itself is called contested, or condition (d) is contested while no other condition fails or is not established; "not considered" where the field says so, (a) failing for want of a mechanism; "considered, not given" otherwise where the field considers the conditions). MATCH rows carry no KNOWN DEFECT field. Severity words: the records whose "Severity or impact" field uses "latent" or "minor" for the record or one of its parts, negated uses ("not minor", "\"minor\" not used", "not latent", "no severity word") not counted.

| Part | KNOWN DEFECT given | contested (none given) | considered, not given | not considered ((a) fails) | not stated in the result field | "latent" (records) | "minor" (records) |
|---|---|---|---|---|---|---|---|
| AU1 | 0 | 0 | 12 | 8 | 1: FP-16 | 12: FP-01, FP-02, FP-03, FP-05, FP-07, FP-09, FP-10, FP-14, FP-15, FP-17, FP-19, FP-40 | 2: FP-10, FP-11 |
| AU2 | 0 | RQ-06, RQ-26 | 20 | 11 | 0 | 15: RQ-02, RQ-05, RQ-07, RQ-08, RQ-09, RQ-10, RQ-11, RQ-18, RQ-19, RQ-24, RQ-25, RQ-27, RQ-28, RQ-29, RQ-31 | 2: RQ-12, RQ-30 |
| AU3 | 0 | 0 | 27 | 9 | 0 | 29: SB-01, SB-03, SB-04, SB-05, SB-06, SB-07, SB-08, SB-09, SB-10, SB-11, SB-12, SB-13, SB-14, SB-15, SB-16, SB-17, SB-18, SB-19, SB-22, SB-23, SB-24, SB-25, SB-26, SB-27, SB-28, SB-29, SB-30, SB-44, SB-45 | 0: - |
| AU4 | 0 | XF-22 | 14 | 25 | 0 | 23: XF-01, XF-02, XF-03, XF-04, XF-05, XF-06, XF-07, XF-08, XF-09, XF-10, XF-11, XF-12, XF-13, XF-14, XF-15, XF-16, XF-17, XF-21, XF-23, XF-25, XF-31, XF-60, XF-61 | 6: XF-14, XF-29, XF-33, XF-34, XF-35, XF-36 |
| AU5 | 0 | GT-13, GT-18 | 19 | 12 | 0 | 17: GT-01, GT-03, GT-04, GT-05, GT-08, GT-09, GT-10, GT-11, GT-12, GT-13, GT-14, GT-15, GT-19, GT-23, GT-24, GT-32, GT-51 | 0: - |
| AU6 | 0 | 0 | 11 | 21 | 0 | 20: SH-01, SH-02, SH-03, SH-04, SH-05, SH-06, SH-07, SH-08, SH-09, SH-10, SH-11, SH-13, SH-14, SH-15, SH-17, SH-21, SH-22, SH-23, SH-57, SH-59 | 3: SH-02, SH-12, SH-20 |
| AU7 | 0 | 0 | 16 | 1 | 0 | 13: LC-01, LC-04, LC-05, LC-07, LC-09, LC-10, LC-11, LC-12, LC-13, LC-14, LC-15, LC-16, LC-25 | 0: - |
| Total | 0 | 5: RQ-06, RQ-26, XF-22, GT-13, GT-18 | 119 | 87 | 1 | 129 | 13 |

### 14.3 Coverage keys

Keys per manifest section with exactly one row in section 2, and the outcome kinds of the parts' entries (one entry per part named by the key; the kind is the first of these words found in the entry, in this order: disposition in AU<k>, cited only, not applicable, reference only, stays as recorded, allocation note, OPEN FOR RAMA, CORRECTED, EXTENDED, NARROWED, CONFIRMED, pointer, read in full, answered, then a record outcome).

| Manifest section | Keys | Keys with one row | Part entries by outcome kind |
|---|---|---|---|
| A (points for the AUDIT) | 197 | 197 | CONFIRMED 128; EXTENDED 48; NARROWED 15; cited only (D-49, D-52 D1) 2; OPEN FOR RAMA, preserved 1; answered 1; allocation note 1; CORRECTED 1 |
| B (inherited items and records) | 169 | 169 | record outcome: ISSUE 98; record outcome: MATCH 47; record outcome: UNKNOWN 31; other wording (see the row) 13; pointer 11 |
| C (Open Issues Register entries) | 29 | 29 | stays as recorded 24; reference only 4; cited only (D-49, D-52 D1) 1 |
| D (UNKNOWN items) | 18 | 18 | record outcome: UNKNOWN 18 |
| E (functions) | 140 | 140 | other wording (see the row) 66; record outcome: MATCH 38; record outcome: ISSUE 36 |
| F (FH rows) | 38 | 38 | other wording (see the row) 66; record outcome: MATCH 32; record outcome: ISSUE 25; cited only (D-49, D-52 D1) 8; pointer 2; read in full 1 |
| G (STUDY areas, flows and statement lines) | 99 | 99 | other wording (see the row) 72; record outcome: MATCH 11; read in full 5; record outcome: ISSUE 4; cited only (D-49, D-52 D1) 3; allocation note 2; pointer 2; answered 1 |
| H (section 19 lines) | 4 | 4 | allocation note 5; OPEN FOR RAMA, preserved 2; other wording (see the row) 1 |
| Total | 694 | 694 | |

E-IDs with an outcome: 140 of 140. FH rows with an outcome: 38 of 38 (134 part entries, branch by branch as each part's section n.2.5 states them); FH-36, FH-37 and FH-38 "cited only (D-49, D-52 D1)": FH-36, FH-37, FH-38.

### 14.4 Intent sources

IS numbers 504 (IS-001 to IS-504); IC numbers 30; RS numbers 15; local IDs 529, of which 5 retired (section 3).

### 14.5 Operations per part and kind

| Part | CORRECT | ADD | MOVE | POINTER | PLAIN | NOTE | Total |
|---|---|---|---|---|---|---|---|
| AU1 | 30 | 39 | 1 | 1 | 10 | 0 | 81 |
| AU2 | 54 | 32 | 0 | 0 | 8 | 0 | 94 |
| AU3 | 32 | 48 | 1 | 0 | 6 | 0 | 87 |
| AU4 | 23 | 22 | 1 | 0 | 10 | 0 | 56 |
| AU5 | 46 | 10 | 0 | 2 | 8 | 1 | 67 |
| AU6 | 30 | 7 | 1 | 0 | 9 | 0 | 47 |
| AU7 | 40 | 24 | 0 | 3 | 11 | 5 | 83 |
| Total | 255 | 182 | 4 | 6 | 62 | 6 | 515 |

### 14.6 Ledger statuses

| Ledger rows | DONE | NOT APPLICABLE | CONFLICT | Rows |
|---|---|---|---|---|
| ANNEX A | 338 | 0 | 2 | 340 |
| RESOLUTION items | 51 | 0 | 4 | 55 |
| Total | 389 | 0 | 6 | 395 |

### 14.7 Recomputed against the RESOLUTION's expected counts (section 13; slice lines from 1.1)

| Item | Expected (RESOLUTION) | Recomputed (this section) | Difference |
|---|---|---|---|
| AU1 records I/U/M | 20/1/19 (40) | 20/1/19 (40) | none |
| AU2 records I/U/M | 32/1/18 (51) | 32/1/18 (51) | none |
| AU3 records I/U/M | 31/3/12 (46) | 31/3/12 (46) | none |
| AU4 records I/U/M | 37/2/22 (61) | 37/2/22 (61) | none |
| AU5 records I/U/M | 27/6/18 (51) | 27/6/18 (51) | none |
| AU6 records I/U/M | 30/1/28 (59) | 30/1/28 (59) | none |
| AU7 records I/U/M | 17/0/8 (25) | 17/0/8 (25) | none |
| Total records I/U/M | 194/14/125 (333) | 194/14/125 (333) | none |
| KNOWN DEFECT given | 0 | 0 | none |
| KNOWN DEFECT contested | 5: RQ-06, RQ-26, XF-22, GT-13, GT-18 | 5: RQ-06, RQ-26, XF-22, GT-13, GT-18 | none |
| AU1 slice lines (RESOLUTION 1.1) against the item lines of the part's allocation file | 54 | 54 (keys naming the part in section 2.1, added sides included: 58) | none |
| AU2 slice lines (RESOLUTION 1.1) against the item lines of the part's allocation file | 93 | 93 (keys naming the part in section 2.1, added sides included: 100) | none |
| AU3 slice lines (RESOLUTION 1.1) against the item lines of the part's allocation file | 122 | 122 (keys naming the part in section 2.1, added sides included: 125) | none |
| AU4 slice lines (RESOLUTION 1.1) against the item lines of the part's allocation file | 125 | 125 (keys naming the part in section 2.1, added sides included: 136) | none |
| AU5 slice lines (RESOLUTION 1.1) against the item lines of the part's allocation file | 111 | 111 (keys naming the part in section 2.1, added sides included: 113) | none |
| AU6 slice lines (RESOLUTION 1.1) against the item lines of the part's allocation file | 94 | 94 (keys naming the part in section 2.1, added sides included: 96) | none |
| AU7 slice lines (RESOLUTION 1.1) against the item lines of the part's allocation file | 108 | 108 (keys naming the part in section 2.1, added sides included: 110) | none |
| Slice lines, all parts | 707 | 707 | none |

Differences: none. A difference is reported, never adjusted to fit. The keys naming a part in section 2.1 exceed its slice lines where a key also names the part as an added side, or names several parts (section 19 lines); every key has one row (14.3).

