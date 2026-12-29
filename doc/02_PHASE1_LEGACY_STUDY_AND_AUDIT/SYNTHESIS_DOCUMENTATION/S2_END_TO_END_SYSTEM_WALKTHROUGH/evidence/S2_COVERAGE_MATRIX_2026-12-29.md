# S2 — Workflow-to-topic coverage matrix

**Status:** APPROVED — evidence file of S2, approved with it by Rama on 2026-12-29 (Decision Register, D-84), after ChatGPT's review
**Date:** 2026-12-29
**Revision history:** First version, 2026-12-29. Revision 1, 2026-12-29: the file names follow Revision 1 of the walkthrough; no count and no section reference changed. Final version, 2026-12-29: status, history and file names only.
**Purpose and scope:** Where the walkthrough answers each point that ChatGPT's direction of 29-Dec-2026 asks for, and which topic records it uses in which workflow. It moves no ownership.
**Source:** `S2_END_TO_END_SYSTEM_WALKTHROUGH_2026-12-29.md`; the counts come from the check program.
**Related documents:** `S2_SOURCE_CROSSWALK_2026-12-29.csv`; `S2_CHECK_RESULTS_2026-12-29.txt`.

## 1. The points A to N in each workflow

The numbers are sections of the walkthrough.

| Point | WF1 | WF2 | WF3 | WF4 | WF5 | WF6 | WF7 | WF8 |
|---|---|---|---|---|---|---|---|---|
| A trigger; B preconditions | head of 4 | head of 5 | head of 6 | head of 7 | head of 8 | head of 9 | head of 10 | head of 11 |
| C normal path; D component; E input and output; F state; G external boundary | 4.1 | 5.1 | 6.1, 6.2 | 7.1, 7.2 | 8.1, 8.2 | 9.1 to 9.3 | 10.1 to 10.4 | 11.1 to 11.4 |
| H handoff | 4.3, 12 | 5.3, 12 | 6.4, 12 | 7.4, 12 | 8.5, 12 | 9.5, 12 | 10.6, 12 | 11.6, 12 |
| I alternate branches; J retry | 4.2 | 5.2 | 6.3 | 7.3 | 8.3, 8.4 | 9.4 | 10.5 | 11.5 |
| K restart and recovery | 4.3 | 5.3 | 6.4 | 7.4 | 8.5 | 9.5 | 10.6 | 11.2 to 11.4 |
| L end of day, next session | 4.3 | 5.3 | 6.4 | 7.4 | 8.5 | 9.5 | 10.6 | 11.6 |
| M evidence; N label | each row | each row | each row | each row | each row | each row | each row | each row |
| Differences from the Pre-Phase description | 4.4 | 5.4 | 6.5 | 7.5 | 8.6 | 9.6 | 10.7 | 11.7 |
| Gaps (section 13) | G-01 to G-04, G-18 | G-01, G-03, G-05, G-18 to G-20 | G-06, G-20 | G-07, G-15, G-20 | G-08 to G-10 | G-01, G-14 to G-16, G-20 | G-11 to G-13 | G-01, G-08, G-09, G-16, G-17, G-19 |

G-02 bears on all workflows.

## 2. Topic records used in each workflow

The number of citations. **Bold** = a main record of the workflow in the direction; – = not cited. The other records are cited where a step crosses into their topic.

| Record | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A01 | **27** | **9** | – | – | – | 1 | 2 | **9** |
| A02 | **5** | **2** | **1** | **1** | – | – | – | **1** |
| A03 | **4** | **3** | **7** | – | **1** | **1** | **1** | **6** |
| A04 | **5** | **2** | **1** | **1** | **2** | **1** | **1** | **4** |
| A05 | 3 | **4** | **23** | – | – | – | – | 1 |
| A06 | 1 | – | – | **26** | – | – | – | 1 |
| A07 | – | 1 | 3 | **9** | – | – | – | – |
| A08 | – | – | **3** | **1** | – | – | – | – |
| A09 | 1 | 2 | 2 | **9** | **3** | – | – | 1 |
| A10 | – | – | 1 | **4** | **22** | 2 | **1** | 1 |
| A11 | – | – | 2 | – | **20** | – | **1** | – |
| A12 | 2 | **7** | 1 | – | **1** | 1 | **39** | **4** |
| A13 | **5** | **1** | – | **1** | – | **3** | **3** | **27** |
| A14 | – | **1** | – | 1 | **1** | **16** | **1** | – |
| A15 | – | **9** | **3** | – | – | **17** | **1** | 2 |
| A16 | **1** | **21** | **1** | – | – | **9** | **1** | **1** |
| A17 | **3** | **2** | – | – | – | **2** | – | **5** |
| A20 | **7** | **4** | 1 | – | – | 1 | – | **1** |

- A18 has no record: SKIPPED / NOT EXAMINED (D-79). Its places are marked in steps 2.21 and 3.10, in sections 7.2 and 7.3, and in gap G-20.
- A19 (testing) is approved and closed; the direction names it in no workflow, and no step of the trading day runs a test. It is not cited.
- The 21 files of A18, the files set aside by D-77 and the three package markers of D-82 are not described.
