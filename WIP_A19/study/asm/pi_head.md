# A19 STUDY evidence: the items that other topics left to A19

**Status:** @@STATUS@@
**Date:** 2026-12-27
**Purpose:** Every finding, statement and open item of the approved topics that names A19 as owner or as a side, with what the reading of tests and scripts adds to it. IDs: PI.
**Source:** the approved AUDIT records of A02 to A17 and A20, the Audit Findings Register and the Open Issues Register at `55ceb355`; the tests and scripts at `970aabf3`, read as text on 27-Dec-2026. Nothing was run.
**Related documents:** `A19_STUDY_2026-12-27.md`; `A19_RUNNER_SETUP_SCRIPTS_AND_INTEGRATION_TESTS_2026-12-27.md` (SC, IT); `A19_CRASH_TEST_TOOLS_AND_SCENARIOS_2026-12-27.md` (CR); `A19_UNIT_TESTS_READ_AND_COMPARISON_WITH_FINDINGS_2026-12-27.md` (UT, TF); `A19_SOURCE_INVENTORY_AND_COVERAGE_LEDGER_2026-12-27.md` (FI).

## 1. How the list was made

- PI-S001 FACT: @@N@@ items stand here: those which the owner tables of the approved AUDITs hand to A19, and those whose row in the Audit Findings Register names A19. An item found on both ways stands once.
- PI-S002: the owner, the ID, the classification, the status and the treatment stay as they are recorded. The column "What A19 can add" is FACT where it says what a test or script holds, and INTERPRETATION where it says what a test would or would not show. It is no new finding and no new classification.
- PI-S003: "names only" and "inferred from the names" mean that the test was not opened. "None" means that no test or script was read for the item.
- PI-S004: this list overlaps with the 121 findings compared in the UT file (TF numbers). The two must not be added.
- PI-S005 FACT: A14 (AUDIT section 16.2) and A20 (AUDIT section 14.2) hand over "the tests, which were read as text only", without an ID. Which files these are stands in their source inventories: 20 test files about A14's code and 16 that name A20's package, one of them in both lists, so 35. D-80 chooses what is read by kind of file (D2) and by the twelve areas (A2), not by the topic of the tested part; it has no exclusion for these tests. So six of the 35 were read: in full `test_alerts_pipeline.py` (an integration test; IT-S010), `test_alert_delivery_contract.py` (area 9, compared with the KNOWN DEFECT A14 NC-01; TF-096) and `test_sentinel_isolation.py` (area 12); in part `test_main.py` (22 of 81), `test_mis_squareoff_notifier.py` (9 of 23) and `test_config_auditor.py` (13 of 57). The other 29 are listed by program only and were not read. (Until Revision 1 this statement said that none of these tests had been read. That was wrong.) A11 (AUDIT section 13.1) has three rows for A19: `scripts/eod_cleanup.py`, corrected there to be A12's; the T2 script (PI rows of A11 below and SC-S010); and one row that relies on nothing. A01, A12, A13 and A15 hand over nothing with an ID.

Words of the class column: "UNKNOWN" stands for UNKNOWN / NOT ESTABLISHED; "no register row" means a MATCH or a pointer, which the Audit Findings Register does not hold.

## 2. The items

@@TABLES@@
## 3. Open items of the Open Issues Register that name A19 as an owner

All four are OPEN on Rama's word; A19 changes nothing in them.

| Item | Subject | What A19 can add |
|---|---|---|
| A03-11 | the read-only wish for programs that only read; `replay_signals.py` is one of them | PI rows of A03 D-05 and D-13: the script calls itself read-only and opens the store in writing mode |
| A03-46 | how long the files under `data_store/` are kept (G-29) | the crash-test tools and the T2 script leave folders there (CR file; `t2_cnc_gtt_realtest.py` 178 to 188); no test name speaks of their clean-up |
| A04-06 | the proof with real money of 29 to 31-Jul-2026 (CL-14) | the script is described in SC-S007 to SC-S011; whether and how it was run, no file of A19 shows |
| A04-28 | one request limit for all programs (RL-06) | the script builds a limiter of its own and reads three things without one |

## 4. Points that concern the tests as a whole

- PI-S010 INTERPRETATION: for most items the tests confirm the owner's reading from the other side: the case is not built, or the behaviour is asserted as it is. Tests that speak against an owner's finding were not met. Two add a detail: the text of the test on the allocator's weight agrees with A09 GA-05 while two other test heads contradict it, and the test on the plateau narrows A08 CZ-02 to flat tops shorter than the window, which is how A08 worded it.
- PI-S011 FACT: three items cannot be answered from A19's files at all: what production did (A07 SR-17, EG-15; A07 XS-04 but for the crash-test tools).
- PI-U001 UNKNOWN / NOT ESTABLISHED: the items marked "names only" beyond what the names say.
