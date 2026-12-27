# A15 evidence: the chain of every component, and the way of every metric

**Status:** DRAFT — evidence for the A15 STUDY. Checked by Claude against its sources in a separate pass; no independent helper checked it (D-76, D4). ChatGPT's review is recorded in the Topic Completion Register, entry A15.
**Date:** 2026-12-27
**Revision history:** First version, 2026-12-27: written by Claude from the other A15 evidence files after they were compared with the source once more.
**Purpose and scope:** Questions 27 and 10 of the A15 opening direction. Sections 1 to 6 follow the chain of Document 08 for every component of A15, with one entry for each; section 7 follows each metric and statistic from its source to the place where a person or a program sees it. The entries repeat facts of the other evidence files in the order of the chain and name their statements; where a wording differs, the statement governs. Nothing is judged here.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 26 and 27-Dec-2026 as text only. No file of the legacy system was run, imported, tested or installed, and no broker, machine, database service, dashboard, messaging, mail, model or other service was contacted.
**Related documents:** the A15 STUDY (`A15_STUDY_2026-12-27.md`); the other A15 evidence files; Document 08, section 5; the Decision Register, D-07, D-12, D-21 and D-76; the Master System Investigation Index, entry A15.

## 0. Conventions

- Labels, statement prefixes, placeholders and the rules of the tools underneath are those of `A15_LOGGING_EVIDENCE_TELEMETRY_AND_WATCHMAN_UNIT_2026-12-27.md` (CL), sections 0 and 8. All lines are at `970aabf3`. Every entry is a FACT about the text of the programs unless a word in it says otherwise.
- The eight links stand in the order of Document 08: SOURCE (source or configuration), INPUT, LOGIC (calculation, logic, override), GUARD (validation, guard), VALUE (effective value), OUTPUT, STORAGE (storage or handoff), NEXT (next consumer). "none" means that the text search found none.
- A schedule named under SOURCE is a declaration of A16. It does not prove that a job ran.
