# A09 evidence: the 76 inherited owner-row items, the 22 Open Issues Register entries naming A09, and the related records

**Status:** DRAFT — evidence for the A09 STUDY (Document 04, section 4; Document 07, section 5; D-25); checked by the assembly checker and independently by Claude, 01-Dec-2026; reviewed with the STUDY by ChatGPT, step-5 review passed on 2026-12-01 (Document 04, section 4, step 5); not approved by Rama
**Date:** 2026-12-01
**Revision history:** First version, 2026-12-01: built by the read-only assembly helper, by script, from section 3 of the P07 evidence file (`A09_CONFIGURATION_AND_CROSS_TOPIC_ITEMS_2026-12-01.md`, statements P07-S032 to P07-S036 and Tables 3.1 to 3.3, with the P07 check's corrections applied there) and from P07-S058 (added at the P07 check); the rows are regrouped by source topic and copied cell for cell; nothing here adds a fact. Assembled on Rama's decision of 01-Dec-2026; to be checked by a second helper and then independently by Claude. Checked by a second helper (A09_ASSEMBLY_CHECK, not kept, D-17) and corrected by Claude in the independent check, 01-Dec-2026 18:43 (IST): the Check cells of A01 C36d, A03 R-05, A06-09 and A02 F-20 are changed as in the P07 evidence file's Tables 3.1 to 3.3, with which the rows stay identical, and the last sentence of the section 3 preface, which explained the A06-09 row's reference to a check note, is removed. Revision 1, 01-Dec-2026 19:38 (IST), after ChatGPT's STUDY review: the A08 RT-19 row's subject wording aligned with the corrected P01-S160 (the sizer raises before `_derive_target`); nothing else changed.
**Purpose and scope:** Lists, for the A09 STUDY's section 13, (A) the 76 items that the approved A01 to A08 RECONCILED TOPIC RECORDS hand to A09 in their A09 owner rows (A01 7, A02 5, A03 21, A04 9, A05 4, A06 11, A07 16, A08 3; Topic Completion Register, entry A09, Scope; D-44), (B) the 22 Open Issues Register entries that name A09 (19 in their Owner field, 3 in other fields; Topic Completion Register, entry A09, Open issues), and (C) the related records that name or touch A09 code without being in an A09 owner row. For each it gives the source location and the A09 part statements that record A09's side ("Primary"), the statements those cite ("Supporting"), the cited statements corrected at their part's check and the statements added at a check that bear on the item ("CHECK"), and other part statements naming it. Every ID, owner, classification, treatment and status stays as its record states it (D-44); nothing is re-owned, reclassified, re-treated or answered; A06-09 stays OPEN (D-44 P2); A08-29 is not answered; A01-12 is recorded as facts only; whether the shadow engine and `shadow_trades` are recorded under A09 or A18 stays an OPEN QUESTION (A03 H-49).
**Source:** the P07 evidence file named above (its sources: the approved A01 to A08 RECONCILED TOPIC RECORDS and AUDITs, the Open Issues Register and the Audit Findings Register in the algocore_system repository, branch `main`, read only; and the checked parts P01 to P06); trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb` for the code locations those statements give. Nothing in either repository was written or run; no endpoint was contacted.
**Related documents:** the A09 STUDY (`A09_STUDY_2026-12-01.md`, section 13); the P07 evidence file; the A09 evidence files of parts P01 to P06 (each part's inherited-items section); the Decision Register, D-38 and D-44; the Topic Completion Register, entry A09; the Open Issues Register; the Audit Findings Register; the approved A01 to A08 RECONCILED TOPIC RECORDS and AUDITs.

## 1. Method, and how the lists were confirmed

- The method and its results are P07's statements, cited here and not repeated: the 76 items read by script from the A09 owner row of each approved RECONCILED TOPIC RECORD, the 22 entries from the Open Issues Register, every cited part statement resolved (347 distinct statements), and the raw search for other mentions, whose 11 missed mentions are added at check (P07-S032, corrected at check); every item and entry has at least one covering statement, six of them covered only by part P07 (P07-S033); thirteen of the 76 items have an Owner field or owner cell that does not name A09, and reach A09 only through the hand-off tables (P07-S034, corrected at check); the scripted check for other records naming A09 found 109 records (63 owner-row items, 8 addendum candidates, 38 others) and 12 records naming A09 only outside an owner field (P07-S035, corrected at check); one records observation on A03 H-10 (P07-S036); and four A07 AUDIT rows naming A09 outside an owner field, context only (P07-S058, added at check).
- Each row below is copied from P07's Tables 3.1, 3.2 or 3.3 (or, in section 4.2, from P07-S058). "RTR" is a RECONCILED TOPIC RECORD and "OIR" the Open Issues Register; "CORRECTED" marks a cited statement whose text was corrected at its part's check (the evidence files carry the corrected text); "(added at the P0n check)" marks a statement added for a check's omission; "(added at check)" in the last column marks a mention added at the P07 check.

## 2. The 76 owner-row items, by source topic

### 2.1 The 7 A01 items (A01 RTR section 15, row A09 (L305))

Items: C22, C27, C29, C36d, B-22, M-11, M-28.

| Item | Owner row | Primary (A09 side) | Supporting | CHECK | Other part statements naming it |
|---|---|---|---|---|---|
| A01 C22 | A01 RTR L305 | P05-S083 | P05-S008 to P05-S021, P05-S069 to P05-S071, P05-S075 | P05-S008 CORRECTED, P05-S015 CORRECTED | P05-S096, P05-S100 (added at check) |
| A01 C27 | A01 RTR L305 | P05-S083, P05-S085 | P04-S096, P04-S126 | P04-S096 CORRECTED; P04-S137, P04-S138 (added at the P04 check) | — |
| A01 C29 | A01 RTR L305 | P05-S083 | P05-S016, P05-S047, P05-S068 to P05-S069, P05-S076 | none CORRECTED | — |
| A01 C36d | A01 RTR L305 | P01-S137, P03-S121 | P01-S035, P03-S013, P03-S093, P03-S101, P03-S113, P03-S115 | none CORRECTED; P01-S035 (`_safe_tick` falls back to `DEFAULT_TICK`) | P03-S135 |
| A01 B-22 | A01 RTR L305 | P05-S083 | P05-S003 to P05-S009, P05-S046 | P05-S006 CORRECTED, P05-S008 CORRECTED | — |
| A01 M-11 | A01 RTR L305 | P05-S083 | P05-S065 to P05-S067, P05-S072 to P05-S073 | none CORRECTED | — |
| A01 M-28 | A01 RTR L305 | P02-S162, P04-S120 | P02-S003, P02-S018, P02-S034, P02-S086, P02-S129, P04-S013 to P04-S014, P04-S041, P04-S079 to P04-S080, P04-S093, P04-S097, P05-S037 | P04-S041 CORRECTED, P04-S093 CORRECTED | P02-S173 |

### 2.2 The 5 A02 items (A02 RTR section 15.2, row A09 (L342))

Items: V-27, V-33, K-06, K-08, K-09.

| Item | Owner row | Primary (A09 side) | Supporting | CHECK | Other part statements naming it |
|---|---|---|---|---|---|
| A02 V-27 | A02 RTR L342 | P02-S163 | P02-S063, P02-S066, P02-S109, P02-S157 to P02-S159 | none CORRECTED | P02-S173 |
| A02 V-33 | A02 RTR L342 | P02-S164, P07-S010 | P02-S013 to P02-S014, P02-S155 to P02-S156 | none CORRECTED; P04-S143 (added at the P04 check) | P02-S173 |
| A02 K-06 | A02 RTR L342 | P02-S165 | P02-S003, P02-S041, P02-S047, P02-S138, P02-S151, P04-S116, P04-S119, P07-S005 | P04-S116 CORRECTED | P02-S173 |
| A02 K-08 | A02 RTR L342 | P02-S166, P04-S120, P07-S010, P07-S012 | P02-S125, P02-S151, P02-S153, P02-S155, P03-S115, P03-S117, P04-S020, P04-S116 | P04-S116 CORRECTED; P04-S143 (added at the P04 check) | P02-S161, P02-S173, P03-S040, P04-S058, P04-S117, P03-S134 (added at check) |
| A02 K-09 | A02 RTR L342 | P02-S167, P06-S102 | P02-S061, P02-S063, P02-S066, P02-S131, P02-S136, P02-S151, P02-S158, P06-S061 to P06-S063, P06-S115, P07-S011 | none CORRECTED | P02-S173, P02-S186, P06-S099, P06-S108, P06-S123 |

### 2.3 The 21 A03 items (A03 RTR section 15.2, row A09 (L406))

Items: D-14, H-04, H-10, H-49, P-07, P-11, P-12, P-13, P-14, P-28, Q-06, Q-18, Q-19, Q-42, Q-43, R-05, R-07, R-13, U-01, U-08, Z-01.

| Item | Owner row | Primary (A09 side) | Supporting | CHECK | Other part statements naming it |
|---|---|---|---|---|---|
| A03 D-14 | A03 RTR L406 | P05-S084 | P04-S096, P04-S126 | P04-S096 CORRECTED; P04-S138 (added at the P04 check) | P05-S083 |
| A03 H-04 | A03 RTR L406 | P04-S121, P05-S083 | P04-S120, P05-S024, P05-S027, P05-S032 | none CORRECTED | P05-S048, P06-S082 (added at check) |
| A03 H-10 | A03 RTR L406 | P06-S106 | P04-S120, P06-S068, P06-S071, P06-S079 to P06-S080, P06-S127 | none CORRECTED | P06-S124, P06-S082 (added at check) |
| A03 H-49 | A03 RTR L406 | P06-S105 | P06-S066, P06-S071, P06-S075 to P06-S084, P06-S125 | none CORRECTED | P06-S108, P06-S135 (added at check) |
| A03 P-07 | A03 RTR L406 | P03-S122, P03-S130 | P03-S024, P03-S041 to P03-S042, P03-S049, P03-S066, P03-S090, P03-S095, P03-S108 | P03-S024 CORRECTED | P03-S135 |
| A03 P-11 | A03 RTR L406 | P04-S122 to P04-S124 | P04-S120, P04-S028 | P04-S124 CORRECTED | P04-S099, P04-S102; P04-S144 (added at check) |
| A03 P-12 | A03 RTR L406 | P03-S123, P04-S120 | P03-S027, P03-S103, P03-S105, P04-S024, P04-S096 | P04-S096 CORRECTED | P03-S135, P03-S141 |
| A03 P-13 | A03 RTR L406 | P03-S124 | P03-S024, P03-S027, P03-S042, P03-S049, P03-S069, P03-S104 | P03-S024 CORRECTED | P03-S135, P03-S141 |
| A03 P-14 | A03 RTR L406 | P03-S125 | P03-S007, P03-S028, P03-S060, P03-S074 to P03-S076 | P03-S125 CORRECTED | P03-S135 |
| A03 P-28 | A03 RTR L406 | P04-S125, P05-S083 | P04-S120, P05-S037, P05-S050 | none CORRECTED | — |
| A03 Q-06 | A03 RTR L406 | P04-S120 | P04-S097, P04-S099, P04-S115 | none CORRECTED | — |
| A03 Q-18 | A03 RTR L406 | P04-S120 | P04-S089 to P04-S090, P04-S097 | none CORRECTED | — |
| A03 Q-19 | A03 RTR L406 | P05-S083, P05-S086 | P05-S001, P05-S029 | P05-S029 CORRECTED | P05-S079 |
| A03 Q-42 | A03 RTR L406 | P03-S126 | P03-S023, P03-S054, P03-S056, P03-S058 | none CORRECTED | P03-S135 |
| A03 Q-43 | A03 RTR L406 | P04-S120 | P04-S068 | none CORRECTED | — |
| A03 R-05 | A03 RTR L406 | P04-S120, P04-S124 | P04-S102 | P04-S124 CORRECTED (R-05 case (i)) | — |
| A03 R-07 | A03 RTR L406 | P04-S120 | P04-S049 to P04-S050, P04-S075 | none CORRECTED | — |
| A03 R-13 | A03 RTR L406 | P06-S104 | P06-S011, P06-S017 to P06-S024, P06-S090 | none CORRECTED | P06-S117, P06-S120, P06-S128 |
| A03 U-01 | A03 RTR L406 | P04-S120, P04-S124 | P04-S102 | P04-S124 CORRECTED | — |
| A03 U-08 | A03 RTR L406 | P04-S120 | — | none CORRECTED | — |
| A03 Z-01 | A03 RTR L406 | P05-S083 | P05-S032, P05-S048 | none CORRECTED | — |

### 2.4 The 9 A04 items (A04 RTR section 15.2, row A09 (L415))

Items: OA-10, OA-36, RD-06, RD-10, CS-07, RL-16, CG-07, CG-12, CG-15.

| Item | Owner row | Primary (A09 side) | Supporting | CHECK | Other part statements naming it |
|---|---|---|---|---|---|
| A04 OA-10 | A04 RTR L415 | P04-S120 | P04-S040 | none CORRECTED | P04-S052 |
| A04 OA-36 | A04 RTR L415 | P01-S138 | P01-S004 to P01-S005, P01-S120 | P01-S120 CORRECTED | P01-S035, P01-S137, P01-S156 |
| A04 RD-06 | A04 RTR L415 | P05-S083 | P05-S005 to P05-S006, P05-S018 to P05-S019 | P05-S006 CORRECTED; P05-S093 (added at the P05 check) | P05-S009, P05-S044, P05-S088 |
| A04 RD-10 | A04 RTR L415 | P02-S168 | P02-S042 to P02-S046 | none CORRECTED | P02-S125, P02-S173, P02-S175, P02-S181 |
| A04 CS-07 | A04 RTR L415 | P02-S169 | P02-S029, P02-S046, P02-S125 to P02-S126 | none CORRECTED | P02-S173, P02-S176, P02-S181 |
| A04 RL-16 | A04 RTR L415 | P04-S120, P04-S126 | P04-S023, P04-S026, P04-S074 | none CORRECTED | — |
| A04 CG-07 | A04 RTR L415 | P04-S120 | P04-S086, P04-S091 | none CORRECTED | — |
| A04 CG-12 | A04 RTR L415 | P01-S139 | P01-S009 to P01-S014, P01-S120 to P01-S121 | P01-S012 CORRECTED, P01-S014 CORRECTED, P01-S120 CORRECTED | P01-S008, P01-S135, P01-S006 (added at check) |
| A04 CG-15 | A04 RTR L415 | P04-S120 | P04-S088, P04-S094 | none CORRECTED | P04-S091 |

### 2.5 The 4 A05 items (A05 RTR section 15.2, row A09 (L467))

Items: IN-09, IR-06, XC-04, XC-06.

| Item | Owner row | Primary (A09 side) | Supporting | CHECK | Other part statements naming it |
|---|---|---|---|---|---|
| A05 IN-09 | A05 RTR L467 | P02-S170 | P02-S030 to P02-S032, P02-S099, P02-S137 | P02-S031 CORRECTED | P02-S173, P02-S175, P02-S183 |
| A05 IR-06 | A05 RTR L467 | P03-S127, P07-S030 | P03-S063, P03-S075 to P03-S076 | P03-S063 CORRECTED | P03-S081, P03-S135, P03-S137, P03-S132 (added at check) |
| A05 XC-04 | A05 RTR L467 | P01-S140 | P01-S004 to P01-S006 | none CORRECTED | — |
| A05 XC-06 | A05 RTR L467 | P06-S109 | P06-S066, P06-S069, P06-S072 to P06-S074, P06-S080, P06-S084 | none CORRECTED | P06-S082, P06-S118, P06-S124 |

### 2.6 The 11 A06 items (A06 RTR section 15.2, row A09 (L532))

Items: WA-06, WA-07, PQ-02, EV-03, EV-04, EV-05, EV-10, ET-03, ET-05, ET-13, XA-01.

| Item | Owner row | Primary (A09 side) | Supporting | CHECK | Other part statements naming it |
|---|---|---|---|---|---|
| A06 WA-06 | A06 RTR L532 | P07-S017 to P07-S019 | P01-S086, P01-S088, P01-S091 | none CORRECTED | — |
| A06 WA-07 | A06 RTR L532 | P01-S141 | P01-S011, P01-S017, P01-S026, P01-S049, P01-S057, P01-S070, P01-S079, P01-S089 | P01-S017 CORRECTED; P01-S160 (added at the P01 check) (the retest path) | P01-S154 |
| A06 PQ-02 | A06 RTR L532 | P04-S127, P07-S028 | P04-S120 | none CORRECTED | — |
| A06 EV-03 | A06 RTR L532 | P04-S120 | P04-S102 | none CORRECTED | — |
| A06 EV-04 | A06 RTR L532 | P04-S120 | P04-S050, P04-S081, P04-S084, P05-S041 | none CORRECTED | — |
| A06 EV-05 | A06 RTR L532 | P04-S120 | P04-S049, P04-S125 | none CORRECTED | — |
| A06 EV-10 | A06 RTR L532 | P06-S110, P03-S134 | P06-S066, P06-S070 to P06-S071, P06-S080, P03-S093, P03-S101 | none CORRECTED | P03-S121, P03-S135, P06-S082, P06-S124 |
| A06 ET-03 | A06 RTR L532 | P04-S120, P04-S128 | — | none CORRECTED | — |
| A06 ET-05 | A06 RTR L532 | P03-S128 | P03-S093 to P03-S098, P03-S108 | P03-S096 CORRECTED | P03-S135, P03-S146, P03-S117 (added at check) |
| A06 ET-13 | A06 RTR L532 | P04-S120 | P04-S047, P04-S049 | none CORRECTED | — |
| A06 XA-01 | A06 RTR L532 | P03-S134, P04-S120 | P04-S042 | none CORRECTED | P03-S135 (added at check) |

### 2.7 The 16 A07 items (A07 RTR section 15.2, row A09 (L544))

Items: SL-08, SL-09, SL-12, SL-29, SL-30, QS-01, QS-05, HG-06, HG-07, HG-28, EG-01, EG-24, RP-09, RP-16, RP-18, XS-08.

| Item | Owner row | Primary (A09 side) | Supporting | CHECK | Other part statements naming it |
|---|---|---|---|---|---|
| A07 SL-08 | A07 RTR L544 | P06-S111 | P06-S028, P06-S061 to P06-S062, P06-S094 | none CORRECTED | — |
| A07 SL-09 | A07 RTR L544 | P06-S112 | P06-S017, P06-S019, P06-S094, P06-S111 | none CORRECTED | — |
| A07 SL-12 | A07 RTR L544 | P06-S113 | P06-S085 to P06-S098 | none CORRECTED; P06-S131 (added at the P06 check) | — |
| A07 SL-29 | A07 RTR L544 | P07-S020, P07-S022 | — | none CORRECTED | — |
| A07 SL-30 | A07 RTR L544 | P07-S021 to P07-S022 | P06-S044 | none CORRECTED | — |
| A07 QS-01 | A07 RTR L544 | P02-S171 | P02-S003, P02-S034, P02-S061, P02-S139 | none CORRECTED | P02-S173 |
| A07 QS-05 | A07 RTR L544 | P02-S172 | P02-S066 to P02-S067, P02-S084, P02-S139, P02-S146 | P02-S067 CORRECTED | P02-S173, P02-S171 (added at check) |
| A07 HG-06 | A07 RTR L544 | P01-S142 | P01-S019, P01-S056, P01-S094 | none CORRECTED; P01-S165 (added at the P01 check) | — |
| A07 HG-07 | A07 RTR L544 | P01-S143 | P01-S074, P01-S124 | none CORRECTED | — |
| A07 HG-28 | A07 RTR L544 | P01-S144 | P01-S036 to P01-S038, P01-S044 | none CORRECTED | — |
| A07 EG-01 | A07 RTR L544 | P07-S023 to P07-S025 | P01-S091, P06-S044 | none CORRECTED | P06-S115 |
| A07 EG-24 | A07 RTR L544 | P01-S148 | P01-S103, P01-S105, P07-S024 | P01-S103 CORRECTED | — |
| A07 RP-09 | A07 RTR L544 | P01-S145 | P01-S057, P01-S083 to P01-S093 | P01-S087 CORRECTED, P01-S092 CORRECTED | P01-S038 (added at check) |
| A07 RP-16 | A07 RTR L544 | P01-S146 | P01-S036 to P01-S037, P01-S051 | none CORRECTED | P01-S038 (added at check) |
| A07 RP-18 | A07 RTR L544 | P01-S147, P03-S129 | P01-S054, P03-S021, P03-S035, P03-S102 | P03-S021 CORRECTED | P03-S135 |
| A07 XS-08 | A07 RTR L544 | P07-S026 to P07-S027 | — | none CORRECTED | — |

### 2.8 The 3 A08 items (A08 RTR section 15.2, row A09 (L508))

Items: RT-05, RT-11, RT-32.

| Item | Owner row | Primary (A09 side) | Supporting | CHECK | Other part statements naming it |
|---|---|---|---|---|---|
| A08 RT-05 | A08 RTR L508 | P04-S120 | P04-S040 | none CORRECTED | — |
| A08 RT-11 | A08 RTR L508 | P05-S083 | P05-S052 | none CORRECTED | — |
| A08 RT-32 | A08 RTR L508 | P01-S149 | P01-S094 to P01-S102, P01-S133 | P01-S100 CORRECTED | — |

## 3. The 22 Open Issues Register entries naming A09

Nineteen name A09 in their Owner field (A01-12, A03-12, A03-16, A03-17, A03-32, A03-33, A03-44, A03-47, A04-20, A05-02, A05-47, A05-48, A05-55, A06-02, A06-08, A06-09, A07-03, A07-05, A07-06) and three in other fields (A07-02, A07-21, A07-33) (P07-S032). Statuses, answers and Phase 2 inputs are unchanged; no question is asked or answered here. A06-08 was decided by Rama on 20-Nov-2026 (D-38; Topic Completion Register, entry A09, Open issues); A06-09 stays OPEN (D-44 P2); A01-12's history stays OPEN and the parts record its subject as facts only (P05-S017, P05-S019, P05-S083); A04-20's history stays OPEN (P05-S005, P05-S006).

| Entry | Register (field naming A09) | Primary (A09 side) | Supporting | CHECK | Other part statements naming it |
|---|---|---|---|---|---|
| A01-12 | OIR L219 (Owner) | P05-S017, P05-S019 | P05-S083 | none CORRECTED | — |
| A03-12 | OIR L901 (Owner) | P07-S029 | P04-S102, P04-S120, P04-S124 | P04-S124 CORRECTED | — |
| A03-16 | OIR L961 (Owner) | P05-S032 | P04-S121, P05-S083 | none CORRECTED | — |
| A03-17 | OIR L976 (Owner) | P07-S029, P06-S106 | P06-S071, P06-S079 to P06-S080, P04-S120, P04-S030 | P04-S030 CORRECTED | — |
| A03-32 | OIR L1201 (Owner) | P03-S130 | P03-S122 | none CORRECTED | P03-S135 |
| A03-33 | OIR L1216 (Owner) | P03-S131 | P03-S024 to P03-S025, P03-S042, P03-S049, P03-S069, P03-S095, P03-S101 | P03-S024 CORRECTED | P03-S135 |
| A03-44 | OIR L1381 (Owner) | P05-S084 | P05-S083 | none CORRECTED | — |
| A03-47 | OIR L1426 (Owner) | P05-S032, P05-S048 | P05-S083 | none CORRECTED | — |
| A04-20 | OIR L1832 (Owner) | P05-S005 to P05-S006 | P05-S083 | P05-S006 CORRECTED; P05-S093 (added at the P05 check) | — |
| A05-02 | OIR L2179 (Owner) | P02-S170 | P02-S030 to P02-S032 | P02-S031 CORRECTED | P02-S173 |
| A05-47 | OIR L2824 (Owner) | P03-S132 | P03-S127 | none CORRECTED | P03-S135 |
| A05-48 | OIR L2839 (Owner) | P07-S030 | P03-S127 | none CORRECTED | — |
| A05-55 | OIR L2944 (Owner) | P06-S114 | P06-S070, P06-S080, P06-S082, P06-S084 | none CORRECTED | — |
| A06-02 | OIR L3030 (Owner) | P03-S133 | P03-S102 to P03-S103, P03-S106 | none CORRECTED; P03-S152 (added at the P03 check) | P03-S135, P03-S141 |
| A06-08 | OIR L3120 (Owner) | P06-S115 | P06-S045 | none CORRECTED | — |
| A06-09 | OIR L3135 (Owner) | P07-S029 | P01-S109 to P01-S117 | none CORRECTED | — |
| A07-03 | OIR L3792 (Owner) | P06-S114 | P06-S028, P06-S094, P06-S111 | none CORRECTED | — |
| A07-05 | OIR L3822 (Owner) | P06-S114 | P06-S087, P06-S113 | none CORRECTED | P06-S097 |
| A07-06 | OIR L3837 (Owner) | P06-S114, P06-S126 | P06-S085 to P06-S098 | none CORRECTED; P06-S131 (added at the P06 check) | — |
| A07-02 | OIR L3777 (other field) | P06-S114 | P06-S028, P06-S094, P06-S111 | none CORRECTED | — |
| A07-21 | OIR L4062 (other field) | P07-S031 | P02-S061, P02-S139 | none CORRECTED | — |
| A07-33 | OIR L4242 (other field) | P06-S112, P06-S114 | — | none CORRECTED | — |

## 4. Related records (not in the A09 owner rows)

### 4.1 The records listed by P07 (Table 3.3: 63 rows)

The candidates flagged by the checked parts (Claude's addendum to the P07 brief, 01-Dec-2026), then the records found by P07's scripted check (P07-S035): 16 candidate rows and 47 script rows holding 50 records, of which 38 have A09 in an owner cell and 12 name A09 elsewhere (P07-S035, P07-S056, both corrected at check). Their owners are not changed and nothing here treats them as handed off; "context only" means that no A09-side statement is needed or claimed. Owner cells are quoted as written; a statement ID inside a quoted cell (for example "P04-S212" in A03 P-09's cell) is the earlier topic's own STUDY statement, not an A09 part statement.

| Record | Owner cell as written (or the A09 mention) | A09 code it touches | A09-side statements | Flagged by |
|---|---|---|---|---|
| A03 P-22 | "A03; A09" (MATCH; A03 AUDIT L1778) | risk engine checks 4 and 5, delivery branches (`capital/risk_engine.py`) | P03-S041, P03-S048 | P03-S151 (added at the P03 check) |
| A03 P-23 | "A03; A09" (MATCH; L1779) | risk engine checks 9 and 10 (contrary and duplicate) | P03-S065 to P03-S066 | P03-S151 (added at the P03 check) |
| A03 P-25 | "A03; A09" (MATCH; L1781) | risk engine check 6, the consecutive-loss streak (FIX-183) | P03-S052 to P03-S053 | P03-S151 (added at the P03 check) |
| A03 R-12 | "A12, A09; A03 (storage format of the time stamps)" (ISSUE (latent); L2560-2572) | the allocator's `DATE()` on `created_at` and `exit_time` (`capital/performance_allocator.py` L142, L146; class never built) | P06-S107, P06-S057 to P06-S058, P06-S090 | P06 draft |
| A03 R-15 | withdrawn; pointers only, not counted (L2599 onward) | the shadow engine (pointer to H-49) and the allocator (pointer to A02 K-09) | P06-S108 | P06 draft |
| A06 EV-20 | "A06; A09 (the lock); A03" (MATCH; A06 AUDIT L4919) | the `RESERVED` write inside `portfolio_lock` (`signals/signal_processor.py` L1307-1344, L2138-2171, L2474-2501) | P03-S102, P03-S105, P03-S123 | P03-S151 (added at the P03 check) |
| A06 PQ-20 | "Owner A06 (call sites); A01 (the class ...)" (MATCH; A06 AUDIT L3997) | the governor receives `now.time()` (L986-988, L2089-2091, L2428) | P06-S016, P06-S115 | P06 draft |
| A02 K-49 | "A09, A06, A10, A20" (MATCH (13); ISSUE K-08 for `price_drift_threshold`; A02 AUDIT L2316) | the `risk` block and the two private reads of the engine's attributes | P03-S115, P03-S134, P07-S007 | P03 draft |
| A02 K-72 | "A09" (MATCH (4); A02 AUDIT L2339; the display default handed to A15, L2383) | the governor's four keys (`capital/strategy_governor.py` L35-38) | P06-S099, P06-S102, P07-S008 | P06 draft |
| A02 L-12 (items 3 and 4) | "A02." (ISSUE; A02 AUDIT L366-387) | `cutoff_time`'s HH:MM format (`capital/strategy_governor.py` L37, L191-196); the positivity and order of `min_multiplier` and `max_multiplier` (no runtime reader) | P06-S102, P06-S007 to P06-S008 | P06 draft |
| A02 L-42 | "A02" (MATCH; A02 AUDIT L524) | the schema default False of `risk.one_trade_per_symbol_direction_per_day` (`core/config_loader.py` L784) against the committed true | P03-S118, P03-S134, P07-S014 | P03 draft |
| A02 F-20 | "A02." (A02 AUDIT L1630) | `scripts/revert_temp_config.py`, whose table also holds a 0.05 "production" value for `risk.daily_loss_limit_pct` (that value is A02 F-22, Open Issues A02-01 (b)) | P03-S120, P03-S134 | P03-S120 (corrected at check) |
| A02 F-41 | "A20; A02 (values)" (MATCH; A02 AUDIT L1740) | the pre-flight's literal caps 5 and 10 (`scripts/preflight/checks/config_integrity.py` L71-72) beside `risk.max_open_positions` and `risk.max_daily_trades` | P03-S119, P03-S134 | P03 draft |
| A07 SL-13 | "A07 (the script); A03 and the writers' owners (the updates)." (A07 AUDIT L958) | the governor's day key `trades.updated_at` (`capital/strategy_governor.py` L95-99, L111-122) | P06-S090, P06-S104, P06-S115 | P06 draft |
| A07 IC-011 and XS-17 | IC-011: OPEN QUESTION on the owner cells of A01 W-23, A01 S-53 and A04 CS-31 (A07 intent-sources file L720); XS-17: records observation (A07 AUDIT L4290) | the governor builder (`main.py` L846-862, A01's); D-44 P3 keeps the three owner cells and does not close IC-011 | P06-S115 | P06 draft; D-44 P3 |
| A06-08 and D-38 (cite only) | Open Issues A06-08, Decision AGREED (D-38, reading (b)); its Owner field names A09 (the strategy governor) among the calls before the screening call | the governor call before the screening call (`signals/signal_processor.py` L985-990) | P06-S045, P06-S115 | P06 draft; also Table 3.2 |
| A01 R16 | row L2263 of A01's question table: "Needed by A09 to classify C22's handed-off consequence" | the 09:15 sync and the drift ladder (C22; Open Issues A01-12) | P05-S017, P05-S019, P05-S083 | script |
| A01 S-27 | "A01 (call site); A09; A13" (row L520); MATCH, "A09 and A13 own the internals; B-22" (L1994) | the construction block `main.py` L2677-2925 (fund manager, sizer, risk engine) | P02-S123 to P02-S132, P03-S109 to P03-S114, P05-S003 to P05-S004 | script |
| A01 W-08 | "A01; A09, A12" (row L529) | the event-bus subscriptions `main.py` L3846-3866, the drift handler's included (L3853-3857) | P05-S076 | script |
| A01 W-23 | "A01 (call site); A09, A07" (row L532); MATCH (L2006) | the governor builder `main.py` L846-862 and its call site L3618 | P06-S035 to P06-S037, P06-S115, P06-S122 | script; P06 draft |
| A02 K-40 | "NO MATCH PART: K-05 \|\| A04, A06, A07, A09" (row L2307) | `force_intraday_only` (L142) | P07-S009, P02-S152, P03-S116 | script |
| A02 K-41 | "NO MATCH PART: K-05 \|\| A06, A07, A09" (row L2308) | `trade_type` (L149) | P07-S009, P02-S152, P03-S116 | script |
| A02 K-42 | "NO MATCH PART: K-05 \|\| A04, A09, A11" (row L2309) | `delivery_enabled` (L155) | P07-S009, P02-S152, P03-S116 | script |
| A02 K-47 | "MATCH (9), FACT; ISSUE K-07 (2), K-08 (`slm_margin_buffer_pct`), K-10 (`max_allowed`) ... \|\| A09, A10, A11, A13" (row L2314) | the `capital` block | P07-S005, P01-S134, P02-S151, P04-S116 | script |
| A02 K-48 | "MATCH (12), FACT; ISSUE K-08 (2), K-09 (3) \|\| A09, A20, A16" (row L2315) | the `position_sizing` block | P07-S006, P02-S151 | script |
| A02 K-71 | "MATCH (4), FACT ... \|\| A09" (row L2338) | the `drift_handler` block | P07-S008, P05-S080 | script |
| A03 H-03 | "A03; A09 (`fm_ledger` meaning), A11 (slippage tables), A20 (pre-flight tables)." (A03 AUDIT L756) | `fm_ledger`'s identifier columns without a FOREIGN KEY (`core/schema.sql` L518-542) | P05-S079, P04-S030 | script |
| A03 H-30 | "MATCH; FACT \|\| A09; A03" (row L1058) | `fm_ledger.entry_type`, the eight-type CHECK (`core/schema.sql` L521-524) | P05-S079 | script |
| A03 H-36 | "MATCH; FACT \|\| A09; A03" (row L1064) | `trades.reservation_id`, read by `_resolve_reservation_id` at `capital/fund_manager.py` L2218-2220 (the function L2214-2224; L2221-2223 is its fallback by signal ID; corrected at check) | P04-S125 | script |
| A03 P-05 | "A03 (the setters); A11 (the retry manager); A12 (stuck-EXITING reader); A09 (governor windows)." (A03 AUDIT L1632) | writes that move `updated_at`, the governor's day key | P06-S090, P06-S104 | script |
| A03 P-09 | "A03 (the joins); A10 (the multiplicity, P04-S212); A09, A12 (consumers)." (A03 AUDIT L1687) | the open-trade read's join used by the replay: a trade with two ENTRY rows is replayed twice | P05-S035 to P05-S036 | script |
| A03 P-16, P-17, P-19, P-24 | "MATCH; FACT \|\| A03; A09" (rows L1772, L1773, L1775, L1780) | the executed, settled and open trade sets (Open Issues A03-33) | P03-S131 | script; also Table 3.2 |
| A03 R-32 | "MATCH with a recorded conflict (replaced by the later source); FACT \|\| A09" (row L2638) | the fund manager's ledger write-ahead (`_write_ledger`, `capital/fund_manager.py` L2520-2574) | P05-S024, P05-S027 | script |
| A03 R-42 | "MATCH; FACT \|\| A06, A09, A10, A11, A12, A13" (row L2648) | the runtime reads of trades, orders and the ledger by A09 code | P05-S078, P03-S105 | script |
| A04 RD-27 | "MATCH; FACT; UNKNOWN / NOT ESTABLISHED ... \|\| A04 (A09 for sizing)" (row L2880) | `get_live_margin_pct`, whose only consumer is the sizer's unreachable live-margin branch | P02-S042 to P02-S046 | script |
| A05 IN-15 | "MATCH; FACT \|\| A05; A09 (the lambda's use)" (row L1990) | the sector lambda (`main.py` L2908) into `capital/risk_engine.py` `_resolve_sector` (L819-836) | P03-S074 to P03-S077 | script |
| A06 ET-06 | "A06 (the throttle's admission order); A07 and A09 (the admission decisions before it, decision B); A18 ..." (A06 AUDIT L5152) | the cap, the rule, the engine and the reservation inside `portfolio_lock` | P03-S133 | script; also Table 3.2 (A06-02) |
| A06 EV-06 | "A06; A09 (the release)." (A06 AUDIT L4520) | the FIX-069 re-queue: the release before it and a later reservation for the same signal | P04-S049, P04-S125 | script |
| A06 EV-08 | "A06 (the statuses the pipeline leaves); A12 ...; A03 (retention); A09, A10 and ..." (A06 AUDIT L4597) | rows left `RESERVED` or parked at a stop; the reservation's fate in memory and at a restart | P04-S102, P04-S124, P05-S033 to P05-S052 | script |
| A06 EV-22 | "MATCH ... Owner A06; A04 (RD-14 ...); A09 (the re-anchor decision)" (row L4921) | the re-anchor's `get_quote([symbol])` call (L1085) | P01-S084 | script |
| A07 HG-22 | "A07 (the rule); A05 (the reference data the quote carries); A09 (the margin constant)." (A07 AUDIT L2966) | `DEFAULT_CIRCUIT_MARGIN_PCT` (`orders/price_math.py` L256) | P01-S036 to P01-S037 | script |
| A07 HG-26 | "MATCH ... Owner A07; A09 (the margin constant)" (row L2987) | the same constant | P01-S036, P01-S144 | script |
| A07 HG-27 | "MATCH ... Owner A07; A06 (...). That the unchecked price reaches A09's and A10's ..." (row L2988) | the unchecked trigger price reaching `_derive_prices` | P01-S141 | script |
| A07 QS-17 | "MATCH; FACT. Owner A07; A09 (the multiplier)" (row L2509) | the tier's multiplier (`capital/position_sizer.py` L542) | P02-S061, P02-S139 | script |
| A07 RP-04 | "A06 (ET-06; the throttle); A07 (...); A09 (the admission decisions after screening); A04 (the limiter); A03 (the store); A15 (the recorder)." (A07 AUDIT L3597) | the admission order under `portfolio_lock` | P03-S102 to P03-S108 | script |
| A07 RP-11 | "A02 (the configuration); A07 (its readers); A01, A06, A09, A18 (their keys)." (A07 AUDIT L3695) | A09's configuration keys | P07-S003 to P07-S014 | script |
| A07 RP-12 | "A07; A06, A08, A09, A10 (their steps of each path)." (A07 AUDIT L3709) | A09's steps on each admission path | P01-S103, P07-S020 to P07-S021 | script |
| A07 RP-14 | "A06 (the claim); A07 (no guard of its own, as designed); A09" (row L3734) | the A09-side per-symbol guards: the symbol-direction rule and check 10; `reserve` has none | P03-S093 to P03-S098, P04-S040 | script |
| A07 RP-21 | MATCH (row L3741): "the stages added later (the per-strategy window, the governor, the retest diverter, the re-anchor, ...)" | the governor and the re-anchor stages | P07-S020, P01-S083 | script |
| A07 SX-17 | "A07 (the executor); A06 (...); A09 (admission decisions after screening)." (A07 AUDIT L2053) | the admission order under `portfolio_lock` | P03-S102 to P03-S108 | script |
| A07 SX-30 | "MATCH. Owner A07; A09 (the decisions not taken here)" (row L2118) | the price, sizing, risk and capital decisions that screening does not take | context only | script (context only) |
| A08 RT-19 | "A08 (...); A06 and A07 (...); A03 (...); A09 and A10 (sizing, placement and the slippage guard, interface)." (A08 AUDIT L2484) | a NaN band edge or price on the retest path reaching the sizer, which raises `ValueError` before `_derive_target` | P01-S094 to P01-S102 | script; P01-S160 (added at the P01 check) |
| A01 S-07 | L1293: "crash recovery is done scenario-independently by the startup reconcile and the rehydrates (A12, A09, A04)" | the fund manager's rehydration | P05-S033 to P05-S052 | script |
| A02 T-26 | row L1273: "the inverted SL arithmetic is the consumer's (`signal_processor.py` L1836 to L1839; A06, A09)" | `_derive_prices`' SHORT stop | P01-S056, P01-S058 | script |
| A03 R-02 | L2429: "a lost race would leave a held position recorded CANCELLED or FAILED (the capital consequence is A09's and A12's)"; also the Audit Findings Register (L462) | the capital records of a trade written CANCELLED or FAILED while held | context only | script (context only; nearest A09-side facts P04-S124 and P05-S094 (added at the P05 check), pointer only) |
| A04 CS-05 | L3089: "which reservation, if any, is then released is A06's and A09's to establish" | the release after a placement exception | P04-S049 | script |
| A06 EV-11 | L4743: "only the later admission checks (A09's) could stop a second order" | the symbol-direction rule and `reserve` on a second resumption | P03-S093 to P03-S098, P04-S040 | script |
| A06 EV-19 | row L4918: "strategy control (A07), per-strategy window (A01), governor (A09), each added later between the lookup and the screener" | the order of the processor's steps before and after screening | P07-S020, P03-S102 | script |
| A06 PQ-08 | L3922: "the lot size it passes to the sizer is `strategy_obj.lot_size` (L1119; the sizer is A09's)" | the sizer's lot-size input | P02-S030, P02-S170, P07-S003 | script |
| A07 QS-04 | L2369: "the tier's sizing effect is A09's"; also the Audit Findings Register (L1372) | the tier-to-multiplier map | P07-S031 | script |
| A07 RP-01 | L3561: "after a pass, A06's and A09's later statuses" | the statuses after a pass (A06's writes) | context only | script (context only) |
| A07 SR-19 | L1607: "the heartbeat, then A09's `_derive_prices`" | `_derive_prices` after screening | P01-S054 to P01-S071 | script |
| A08 XW-07 | L3237: records observation that lists A07 EG-01's Owner as naming A09 | none directly (EG-01's A09 side is section 2.3) | context only | script (context only) |

### 4.2 Four further A07 AUDIT rows naming A09 (context only; P07-S058, added at check)

| Record | The A09 mention (A07 AUDIT) | Records it points to | Coverage |
|---|---|---|---|
| A07 focused question Q15 | L487 (section 2.6, "By focused question (Q1 to Q26)", L467): "The exact decision handed to A09; what A07 does not decide" | SX-30, RP-18, RP-09 | SX-30 in section 4.1; RP-18 and RP-09 in the owner rows |
| A07 focused question Q18 | L490: "... the handoff to A09" | SL-08 to SL-14, SL-43 to SL-45 | SL-08, SL-09 and SL-12 in the owner rows; SL-13 a candidate |
| A07-SP-162 | L288, repeated L3534: "the multiplier is A09's" | QS-05, QS-01, RP-18 | in the owner rows |
| A07-SP-167 | L293, repeated L3539: "a placement constraint A09 or A10 owns" | counted in RP-09 | RP-09 in the owner rows |

Their owners and statuses are unchanged; they are context only (P07-S058). Section 4.1 already lists the comparable A01 question row R16.

## 5. Notes that the STUDY's section 13 carries

- A07 RP-09 and A07-SP-167 keep their A07 records; the circuit-proximity rule is split by file and use (D-44 P4: A07 the pre-fill decision in `screening/hard_gate.py`; A09 the shared `DEFAULT_CIRCUIT_MARGIN_PCT` and `clamp_exit_into_band`; A10 the post-fill use), which settles where RP-09's question lies (the A09 side: P01-S145; P01 sections 1.11 and 1.13).
- A01 W-23, A01 S-53 and A04 CS-31 keep their owner cells exactly as written (D-44 P3); the governor's builder and its call site stay A01's (P06-S035 to P06-S037); A07 IC-011 is not closed by D-44.
- A08-29 (one stop buffer shared by the entry and the exit) is not answered (P01-S133, P01-S149; D-44 P1).
- The `shadow_trades` question (A03 H-49) stays an OPEN QUESTION for Rama (P06-S083, P06-S125).
- The six items covered only by part P07 (A06 WA-06, A07 SL-29, SL-30 and XS-08, and the entries A05-48 and A07-21) were checked against the code at the P07 check (P07-S033; P07-S056, corrected at check).
