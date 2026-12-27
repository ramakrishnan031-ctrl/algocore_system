# A15 — AUDIT evidence: the sources of the intent

**Status:** DRAFT — evidence for the A15 AUDIT. Checked by Claude against its sources with a script and by reading; ChatGPT's review is recorded in the Topic Completion Register, entry A15.
**Date:** 2026-12-27
**Revision history:** First version, 27-Dec-2026, written with the AUDIT. Revision 1, 27-Dec-2026, after ChatGPT's review: row IS-092 added. Revision 2, 27-Dec-2026: row IS-093 added. Revision 3, 27-Dec-2026: a quotation added to row IS-057.
**Purpose and scope:** The texts of the legacy system that say what the audited part of A15 was meant to do (D-77, A1 and A2), with the records of the AUDIT that use them. Sources about set-aside files are not listed.
**Source:** trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb`, files and commit messages up to that commit, read as text only. The excluded files (D-07) were not opened.
**Related documents:** `A15_AUDIT_2026-12-27.md`; the A15 STUDY and its evidence, above all FI, section 7 (pointers to intent); Documents 04 (section 5), 06 (section 4.2) and 08 (section 6).

## 1. How to read the table

- Every row is HISTORICAL: it says what was wanted or claimed at its time. It proves neither the behaviour of the code nor a run on the machine, and it does not govern the new system.
- Words in quotation marks are the source's own. A script compared all @@N_Q@@ quotations with the named lines at the baseline or with the named commit message; none differs. The script joins lines and leaves out line breaks and comment signs.
- "whole" means a commit message without line numbers. Code comments and docstrings are sources of intent only; what the code does stands in the AUDIT.
- Where two rows differ, the AUDIT takes no side (AUDIT, section 17.3).

## 2. The sources (@@N_IS@@ rows)

@@ROWS@@

## 3. What was looked for and not found

- A decision on what a check has to say when its input is missing (AUDIT, section 14, family 1). Single programs have a rule of their own, for example the shared rule of the evening check's thresholds (IS-069) and the codes of the candle check (IS-039).
- A document outside the program that describes the evidence records (FI-S043), and a decision on who reads them.
- A rule on how long the metrics, the tables of the tower and its pages are kept (A03 E-12, H-17).
- A source for the choice of the evening check to take trades by the day of their opening (SM-01).
