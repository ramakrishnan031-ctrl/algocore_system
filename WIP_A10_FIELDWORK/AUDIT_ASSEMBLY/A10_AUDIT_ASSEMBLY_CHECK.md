# A10 AUDIT ASSEMBLY CHECK

Checked files: AUDIT_ASSEMBLY/A10_AUDIT_2026-12-09.md and AUDIT_ASSEMBLY/evidence/A10_AUDIT_INTENT_SOURCES_2026-12-09.md
(assembler's final build 20:18 IST, 09-Dec-2026). Checker: read-only; the assembly is not edited.

## A. Completeness
STATUS: DONE

Method: the checker's own scripts (`AUDIT_ASSEMBLY/checkwork/chk_a.py`, `chk_ids.py`; `python3 -I`, standard library; they read only
the AUDIT, the four drafts and the manifest). Every first cell of every table row in AUDIT sections 5.2, 6.2, 7.2 and 8.2.1 to 8.2.3
was normalised (both forms "A04 CS-10" and "CS-10 (A04)") and compared with the 204 manifest rows.

| Check | Result |
|---|---|
| Manifest rows | 204 (AE 52, AS 65, AL 55, AX 32; AP 40, U 24, INH 140) |
| Disposition rows found in the AUDIT | 204 (AE 52, AS 65, AL 55, AX 32); unparsed rows: none |
| Missing / disposed twice / extra / outside the allocated part | none / none / none / none |
| Record IDs defined in the drafts (headings and MATCH rows) | AE 31, AS 32, AL 20, AX 10 = 93 |
| Record IDs defined in the AUDIT | AE 32, AS 32, AL 20, AX 10 = 94; every draft ID present exactly once; the only ID not in a draft is AE-36 (from AE-M01). AS-32's second hit (L2191) is its listing in the section 9 table, not a second definition |
| Missed items | AE-M01 carried as the new record AE-36 (L897), marked "(added at check: AE-M01)", with the check's proposed result (ISSUE (latent)) and an OPEN POINT; AS-M01 carried as a handoff (section 6.5 L1442; section 10 L2218) and as an AS-01 source (L1178-1179), not counted; AL-M01 carried in AL-08 (L1771) and AL-20 (L1826); AL-M02 in AL-12 (L1818), section 7.5 rows A03 and A09 (L1835, L1837) and section 7.2.3 A09 RE-28 (L1651); AX-M01 in AX-01's cross-reference (L2056), section 8.5 row A12 (L2107) and the A04 CS-08 row (L1632, L456). Each is placed where its check said it belongs (AE check D; AS check D; AL check D table "Where it belongs"; AX check D "Fix to the draft") |
| Sections 2.2, 2.3, 2.4 (matrices) | 40, 24 and 140 rows, one per manifest item (re-counted with section I) |

Result: complete. No item omitted, duplicated or placed in the wrong part; every draft record ID present once; every missed item carried.
Whether AL-M01, AL-M02 and AX-M01 leave a finding uncounted is examined in section K, row 16.

## B. Corrections
STATUS: DONE

Method: every CORRECTED verdict, every addition and every NOT SUPPORTED part in the four checks (AE check A.1, A.2, C, D, E.1, E.2;
AS check A.1, A.2, C.1, C.2, D, E.3; AL check A.1, A.2.1 to A.2.8, A.3, C, D, E; AX check A.1 to A.4, C, D, E) was listed and looked
up in the AUDIT; every "(corrected at check" and "(added at check" marker in the AUDIT (126 markers) was listed by script and mapped
back to its check item; every quoted draft wording (60) was compared by script with the part's draft (`checkwork/chk_b.py`).

| Check | Verdicts and additions | Applied in the AUDIT |
|---|---|---|
| AE | 7 CORRECTED (AE-04, AE-05 (1) and (2), AE-06 (1) to (3), AE-07 label, AE-11 narrowing, AE-16 (1) to (4), AE-32 citation); LR-22 inline pointer; E.2 pointer fixes (AE-02 category and cross-reference); E.1 point 3 (WA-07, RT-19 into AE-05); additions to AE-02 (FIX-068 source) and AE-15 (IA26 L1218-1227); AE-M01 | all applied, draft wording kept (L614, L667, L689-698, L720, L733-741, L746-755, L765-772, L823, L871, L886-891, L926, L1039); AE-16's KNOWN DEFECT reading carried as the writer's text with the check's view and an OPEN POINT (L889), as the assembler's brief requires. The check's "AE.9 rows to update" for the adapter line (L2080) and SP:2263 name rows that the draft's AE.9 does not have; both lines were corrected where they occur (AE-05 L733, AE-06 L746, L751) |
| AS | 6 CORRECTED (AS-04, AS-08, AS-09, AS-14 point 8, AS-31, AS-32); A04 CL-17 disposition; additions to AS-01 (two operator guides; AS-M01) and AS-15 (OP L134-L140); AS-M01 handoff; C.1 (a) environment variables "CORRECTED in one respect" | all applied with draft wording (L402, L1093, L1122, L1178-1179, L1220-1225, L1277-1279, L1292-1297, L1366, L1379, L1392, L1421, L1442, L1456), except the C.1 (a) environment-variable correction: **not applied** (finding B-1) |
| AL | 7 CORRECTED (AL-01, AL-04, AL-07, AL-08, AL-09, AL-12, AL-14); precisions AL-03, AL-19; additions AL-10, AL-20; A.2.4 (AE-11 (ii) precisions); A.2.5 (PENDING handoff); A.2.6 (CS-08 pointer); AL.5 row A01; AL.6 tallies; AL-M01, AL-M02 | all applied with draft wording (L456, L475, L1595, L1604, L1632, L1651, L1670-1673, L1699, L1758, L1771-1775, L1781-1790, L1803, L1818-1826, L1834-1843, L1857); AL-04 (i)'s KNOWN DEFECT carried as given by the writer with the check's reasons and an OPEN POINT (L1716), as the assembler's brief requires |
| AX | 4 CORRECTED (AX-01 corrections 1 to 3, AX-03 point (6), AX-05, AX-06); the ten D-49 rows and PR-10; AX.2.4 (three status wordings); AX.5 A01 and A12 lines; AX.6; AX.7; AX.9 entries 4 and 6; AX-02 evidence; AX-M01 | all applied with draft wording (L491-509, L515, L548-550, L1961, L1981-1999, L2002, L2035-2037, L2046-2056, L2065, L2076, L2093-2094, L2107, L2125, L2133, L2152-2154); AX-01 correction 2 and the AX.5 A01 line carried as the writer's text with the check's corrected text and an OPEN POINT (L2052, L2105), as the assembler's brief requires |
| NOT SUPPORTED parts | AL-01 (timeout-queue and lost-attempt routes), AL-09 (rehydrate-key text), AX-01 (the A2-design parenthesis); no record-level NOT SUPPORTED or OUT OF SCOPE verdict in any check | applied as corrections, the checks giving the corrected text, the draft wording kept below each (L1670, L1790, L2052); listed in 15.4 row 18 |

Draft wording: 59 of the 60 quoted draft wordings occur verbatim in the drafts; the 60th (L1818) differs only in "(AL.5)" written
"(section 7.5)" (the assembly's section renaming; no change of meaning). Every "(corrected at check" marker has its draft wording
except the section 3 summary (L341) and the section 9 table (L2191), which state the change inline.

**Finding B-1 (correction not applied).** AS check C.1, row "(a) Environment variables, by key", corrects the writer's statement:
"CORRECTED in one respect: whether the two alerts of this part (ORDER PLACED, ORDER REJECTED) are sent depends on the notifier that
`main.py` L2628 to L2640 builds from the environment key named by `alerts.telegram.bot_token_env` (TELEGRAM_BOT_TOKEN ...) and the
channel keys TELEGRAM_CHANNEL_PRIMARY and TELEGRAM_CHANNEL_SECONDARY ... These are A14's; for part AS they decide only alert delivery
(AS-08, AS-11), not any placement route." The AUDIT's section 6.1 (a), L1063, still reads "No environment variable decides any
behaviour in this part's scope (names only would be recorded; there are none to record)", with no marker. The evidence file's
section 5 row (L368) does carry the names (AS and AL checks), so the two files disagree. Correction in section L (L-01).

## C. Fields and categories
STATUS: DONE

Method: `checkwork/chk_c.py` read every record block of sections 5.3, 6.3, 7.3 and 8.3 and every MATCH table header.
- Document 04 section 5.4 fields: all eleven (area and flow; issue category; intended behaviour and source; actual code path; actual
  behaviour and effective value; evidence; result and classification; severity or impact; owner; cross-reference; Rama) are present
  in each of the 44 ISSUE and UNKNOWN records (16 + 1 in AE, 13 + 2 in AS, 9 + 1 in AL, 2 + 1 in AX). AS-32, a records observation,
  carries its own four fields, as the A09 model allows. The MATCH tables carry the fields in short form (ID; area and flow; intended
  behaviour and source; actual code path and behaviour; evidence; result, owner, cross-reference); the AS and AL tables add a
  categories column; the AE and AX tables state the categories in their preambles (L911, L2088: "Each row was examined under the six
  Document 04 section 5.3 categories ...").
- Document 04 section 5.3 categories: each part's method statement says all six were considered for each item (5.1.2, 6.1, 7.1.2,
  8.1.2); every ISSUE record's category field names the categories in which a difference was found (one to six each); the three
  aggregate UNKNOWN records (AE-15, AL-10, AX-03) name a runtime category, as the A09 model's aggregate UNKNOWN records do. The four
  checks confirmed fields and categories in their sections B.
- Gaps by record: none.

## D. Cross-part
STATUS: IN PROGRESS

## E. Inherited items
STATUS: IN PROGRESS

## F. Intent-source completeness (M-01)
STATUS: IN PROGRESS

## G. Results and labels
STATUS: IN PROGRESS

## H. Spot check against the code
STATUS: IN PROGRESS

## I. Totals
STATUS: DONE (KNOWN DEFECT tallies discussed in section G and K row 20)

Method: the checker's own scripts (`checkwork/chk_i.py`, `chk_matrix.py`, `chk_kd.py`) over the assembled AUDIT only; the
assembler's scripts in `AUDIT_ASSEMBLY/work/` were not used.

| Count | Section 14 / 1.5 / n.6 | Recomputed | Agree |
|---|---|---|---|
| Items by part | 52 / 65 / 55 / 32 = 204 | 52 / 65 / 55 / 32 = 204 | yes |
| IDs | 94 (AE 32, AS 32, AL 20, AX 10) | 94 (32, 32, 20, 10) | yes |
| ISSUE | 40 (16, 13, 9, 2) | 40 (16, 13, 9, 2) | yes |
| UNKNOWN / NOT ESTABLISHED | 5 (1, 2, 1, 1) | 5 (1, 2, 1, 1) | yes |
| MATCH | 48 (15, 16, 10, 7) | 48 (15, 16, 10, 7) | yes |
| Not counted | 1 (AS-32) | 1 (AS-32, records observation) | yes |
| Section 2.2 / 2.3 / 2.4 rows | 40 / 24 / 140 | 40 / 24 / 140; every item in the manifest, once, in its part | yes |
| Section 2.4 by kind | record 112, pointer 22, inline 6 (AE 36/0/1, AS 36/5/2, AL 35/2/1, AX 5/15/2) | the same | yes |
| "minor" / "latent" tallies | 14 / 23 (AE 6/10, AS 6/8, AL 2/3, AX 0/2) | the same, from each part's n.6 lists (5.6, 6.6, 7.6, 8.6) | yes |
| KNOWN DEFECT given | 1 as carried (AL-04 (i)); 0 on the AL check's reading | the same | yes |
| KNOWN DEFECT considered, not given | 27 by result fields (AE 11, AS 10, AL 4, AX 2); 28 on the AL check's reading; 26 in the parts' own lists | the same 27 by the literal wording of the result fields; but see section G finding G-1: 24 on the AUDIT's own section 1.6 convention | the arithmetic agrees; the category is applied inconsistently |
| Sources | 211 IS (51 + 37 + 43 + 22 + 17 + 41); 28 IC; 12 RS | see section F | see F |

Each part's n.6 agrees with its records after the checks: AE ISSUE 16 (with AE-36; 15 without), UNKNOWN 1, MATCH 15; AS 13 / 2 / 16
and 1 records observation (14 ISSUE if A04 CL-17's inline side were counted); AL 9 / 1 / 10; AX 2 / 1 / 7 and records observations 0.

## J. D-17 and S3
STATUS: IN PROGRESS

## K. The assembler's CONFLICT and OPEN POINT items (section 15.4 rows 1 to 20)
STATUS: IN PROGRESS

## L. Summary counts and corrections for Claude
STATUS: IN PROGRESS
