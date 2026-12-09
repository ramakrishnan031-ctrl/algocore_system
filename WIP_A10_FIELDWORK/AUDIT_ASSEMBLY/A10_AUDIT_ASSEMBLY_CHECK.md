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
STATUS: IN PROGRESS

## C. Fields and categories
STATUS: IN PROGRESS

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
STATUS: IN PROGRESS

## J. D-17 and S3
STATUS: IN PROGRESS

## K. The assembler's CONFLICT and OPEN POINT items (section 15.4 rows 1 to 20)
STATUS: IN PROGRESS

## L. Summary counts and corrections for Claude
STATUS: IN PROGRESS
