# A19 — RECONCILED TOPIC RECORD: Testing, test infrastructure and validation

**Status:** APPROVED — the RECONCILED TOPIC RECORD of topic A19 (Document 04, section 4, steps 9 and 10; D-80, M5), the topic's authoritative document, approved by Rama on 2026-12-28 with the A19 topic package (Decision Register, D-81), after ChatGPT's review of the package.
**Date:** 2026-12-28
**Revision history:** First version, 2026-12-28: written by Claude (Claude Opus 5.6) from the STUDY, the AUDIT, their evidence files and the registers as committed at `df114131` and, for section 7, from the five existing legacy technical records and the baseline lines that they describe. The tables of sections 8, 9.2, 10 to 13, 15.2, 18, 19 and 24 are made by program from the committed files. Revision 1, 2026-12-28: after ChatGPT's package review, the bullet on `ops_dashboard/tests/` in section 2; nothing else. At the approval, 28-Dec-2026, after ChatGPT's package review of the same day (step 12) had passed Revision 1 with no required and no minor point: Rama's approval and decisions on the points P1 and P2 (D-81) recorded in section 22.1 and where they bear (the Sources and Related documents lines; sections 1.1, 6, 16, 22.1 and 23); section 24 gives the hashes of the topic files as approved beside those at `df114131`; status marked APPROVED; no finding, result, classification, severity word, label, count, ID, owner, treatment or issue status changed.
**Purpose and scope:** The authoritative topic document of A19 (Document 07, section 5; D-25). It joins the STUDY and the AUDIT and keeps apart the study findings (Part A), the audit conclusions (Part B), Rama's decisions (Part C) and the unresolved items (Part D). It applies the AUDIT's corrections to the STUDY, records the check of the existing technical records (Document 08, section 9) and carries every open item with the fields of Document 05, section 11.2. It adds no finding and changes no result, classification, severity word, label, count, ID, owner, treatment or status. **The depth of reading is that of D-80: of the 354 unit test files 65 were read in full, 30 in part and 24 at single places; 201 are only listed, and 34 are set aside and not opened (section 2).** The record describes the legacy system; it repairs nothing and is no V2 design.
**Sources:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (the baseline; D-21), through `A19_STUDY_2026-12-27.md` (Revision 2, committed at `f472021b`; passed by ChatGPT's step-5 review), `A19_AUDIT_2026-12-28.md` (Revision 1, committed at `d43b78f2`; passed by ChatGPT's step-7 review) and the ten evidence files of this topic (section 24), committed at the DRAFT stage and approved with this record; the Audit Findings Register, the Open Issues Register, the Decision Register and the Topic Completion Register as committed at `df114131`.
**Related documents:** Documents 04, 05, 06 (section 4.2), 07, 08 and 10; the Master System Investigation Index, entry A19 and Appendix A; the Decision Register, D-07, D-12, D-13, D-17, D-21, D-23 to D-25, D-28, D-61, D-77, D-79, D-80 and D-81 (the approval of this package); the RECONCILED TOPIC RECORDS and AUDITs of A01 to A17 and A20 (section 15); the five existing legacy technical records (section 7).

## 1. How to read this record

### 1.1 Parts and labels

- **Part A, study findings (reconciled):** what the tests, tools, scenarios and scripts at the baseline say and do, from the STUDY, with the AUDIT's corrections and additions applied and marked "[refined: ...]". The STUDY stays as committed; where it and this record differ, this record governs (Rama's decision on point P1, section 22.1; D-81).
- **Part B, audit conclusions:** what the AUDIT found when it compared them with their intent. The AUDIT holds each record in full; findings, results, severity texts and owners are given here in its own words.
- **Part C, Rama's decisions:** Rama's answers of 28-Dec-2026. The registers govern. ChatGPT's suggestions are inputs for Phase 2 consideration only: not approved, no V2 requirement or design, and no permission to begin Phase 2 work.
- **Part D, unresolved items:** everything that is not settled, with where it is tracked.
- **Labels** (Document 04, section 6): FACT, INTERPRETATION, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION, UNKNOWN / NOT ESTABLISHED; what only Rama can decide is OPEN FOR RAMA. Every legacy text about intent or about runs is HISTORICAL.
- **What a finding means here:** the examined code is the test, the tool, the scenario or the script itself. A finding says that it does not do or show what it should. It does not say that the trading program is wrong (AUDIT 1.5).
- **References:** "STUDY 6" and "AUDIT 8.1" are sections of those documents. RN-, SC-, IT-, CR-, UT-, TF-, FI- and PI- numbers are statements and rows of the STUDY's evidence files; A19-P001 to A19-P022 are its points. RU (runner and failing tests), GU (guards), EE (integration tests), UN (unit tests), XT (crash-test tools), XS (scenarios and reports on them), TS (the four scripts) and CV (coverage) numbers are the AUDIT's records. IS-nnn are rows of its intent-sources file, IC-01 to IC-06 its conflicts between sources, M-01 to M-14 its notes on the STUDY, L-1 to L-19 the provisional labels as put to Rama, G1 to G9 the treatment groups, R-1 and R-2 the two points about the project's own records, and A19-nn the Open Issues Register entries. An ID of another topic carries its topic (A03 H-14).
- **Words:** a "stand-in" is anything that takes the place of a real part; "scratch" is a throwaway copy of the database; scenarios are written with a hyphen (CT-105). A file named without a folder lies where AUDIT 1.6 says.

### 1.2 Baseline and runtime limit

Every statement about a file is about commit `970aabf3` (D-21), read as text; nothing was run, imported, installed or contacted. The baseline holds no result of a test run, of a scenario or of a script, no log and no measurement of coverage (STUDY 1.3; AUDIT 1.3), and its machines no longer exist (reported by Rama on 05-Oct-2026; Document 06, section 4.2). A test in the repository proves no run and no result; a passing test would prove no behaviour of the trading system. That a test "would" fail or pass is INTERPRETATION from reading.

### 1.3 Security

D-07 is in force. No credential file was opened, no credential value was looked for or written down. No account label, address, chat identifier or machine path stands here. Some legacy tests and tools hold sample values of such kinds; the evidence names them by type and place only.

## 2. Scope and coverage

| Group | Files | Lines | Read for the STUDY |
|---|---:|---:|---|
| Runner, requirements, shared set-up | 5 | 1,137 | in full |
| The four scripts | 4 | 1,194 | in full |
| Crash-test tools | 33 | 6,810 | in full |
| Crash-test scenarios | 31 | 1,666 | in full |
| Integration tests | 15 | 6,163 | in full |
| Unit tests | 354 | 127,909 | 65 in full, 30 in part, 24 at single places, 201 listed by program, 34 by file and test name only |
| `tests/core/` | 1 | 238 | listed by program |
| Data files | 5 | 17 | in full |
| **Total** | **448** | **145,134** | 158 in full, 30 in part, 24 at places, 202 listed, 34 names only |

- **What "listed" means.** A program counted the test functions, checks and stand-ins; nobody read the test. Nothing is concluded about it (UN-20).
- **What "set aside" means.** 34 unit test files (601 test functions, 11,122 lines) test parts that Rama set aside: A18 (D-79) and the parts of D-77. Their file and test names are listed and nothing else. That is no finding, no MATCH and no statement that they have no defect.
- `ops_dashboard/tests/` (49 files, 20,153 lines) is excluded from A19 under D-80 (D3). It is not included in the 448 files, 145,134 lines or any count in this record.
- **How the unit tests were chosen:** twelve areas of critical paths with their recorded findings and tests were fixed in writing before the reading (STUDY 1.4). They are no sample of the rest, and no result is projected from them (D-80, A1).
- **STUDY (M2):** eight evidence files; the comparison of 1,162 test functions in 94 files with 121 recorded findings; 22 points for the AUDIT, 7 UNKNOWN items, 98 items of other topics. It answers the six questions of ChatGPT's direction (STUDY 1.8) and classifies nothing. ChatGPT's step-5 review passed its Revision 2.
- **AUDIT (M3):** 97 records: ISSUE 52, UNKNOWN / NOT ESTABLISHED 5, MATCH 40, against 94 rows of intent sources, with six conflicts between sources. It read single places in 25 files that the STUDY had only listed; the coverage ledger, section 2.2 gives the reason for each. For one of them the question whether the reason was enough is OPEN (R-2; A19-30). ChatGPT's step-7 review passed its Revision 1.
- **Two deviations from D-80 (D3) in the STUDY** (STUDY 1.5): two test files of parts of D-77 were read by mistake and taken out; the first version of the inventory program had parsed all set-aside test files, and its output was discarded. No figure, count or finding of the STUDY or the AUDIT rests on either.
- **One deviation from D-80 (D4) in the AUDIT** (AUDIT 1.4): part of the code analysis for its first version ran at high effort instead of xhigh. On Rama's direction, "Read again at xhigh", every place in the code that a finding names was read again.
- **No independent helper** checked the STUDY or the AUDIT (D-80, D4). Claude checked its own work in separate passes (STUDY 1.5; AUDIT 18.1); a check by the writer finds fewer errors than one by a second reader.

---

## Part A — Study findings (reconciled)

## 3. A19 in brief

- FACT: the suite is large: 5,896 test functions, of them 5,752 unit tests and 103 integration tests, beside 31 crash scenarios and their tools (STUDY 3). Many tests use the real store, the real money manager and the real reconciler (UT-S017).
- FACT: no committed job, hook or build service runs the tests, and none measures their coverage (RN-S003, RN-S006, CV-01). HISTORICAL: they were run by hand before a push, and nine failing tests were the normal state in August 2026 (RN-S007, RN-S008).
- INTERPRETATION: none of the 121 findings compared would have made one of the read tests fail (STUDY 9). It says where these tests were blind, not that they found nothing: a fault that they had shown would have been repaired and is no finding.
- FACT: the runner of the crash scenarios never evaluates their 82 assertions (CR-S002, XT-01). INTERPRETATION: apart from two scenarios that rest on a comparing program, a scenario's PASS shows at most that its commands ran, or that the receiver still answered (CR-S032, XS-07).
- INTERPRETATION: the script that sends real orders can remove the protection of shares that are still held, after a failed answer of the broker (SC-S008, TS-01).
- FACT: four guards keep a test away from the real database, other machines, the real logs and the real alert folder (RN-S010), within the limits of section 4.2.
- **What this means for the closed topics** (AUDIT 12): a passing test, a PASS of a scenario or the final report of June 2026 is no evidence against any of their findings. Whether one of their records had used it so was not searched for.
- UNKNOWN / NOT ESTABLISHED: whether, when and with what result the tests, scenarios and scripts were run (sections 8 and 12).

## 4. Key study facts by area

Every line says what the committed text declares or does when it is reached.

### 4.1 The runner and the failing tests (STUDY 4, 10; AUDIT 4)

- FACT: `run_tests.py` hands pytest the whole folder `tests/` and returns pytest's code (RN-S001, RN-S002; RU-30). [refined: with the option used, pytest leaves out the traceback and still prints one line with the reason for each failure; the runner hides no reason; M-01]
- FACT: there is no pytest configuration and no mark to choose a group of tests; pytest and its coverage tool are fixed to exact versions, and nothing calls the coverage tool (RN-S003, RN-S004; CV-01).
- HISTORICAL: the later working rule names two folders and forbids the runner, so 41 test functions stood outside the run in use (RN-S007; RU-01). [refined: the README is the main source for the run of the whole folder; M-11]
- INTERPRETATION: seven unit tests must fail at the baseline: one because it does its work, two because they are out of date, four because a bare stand-in breaks the code under test (RN-S009). [refined: with the crash-test folder at least nine; M-03, RU-03, GU-01] HISTORICAL: two more, of the instance lock, failed in recorded runs; the cause is not established (RU-20).
- FACT: the list of instruments is not in the repository. HISTORICAL: without a copy of it 26 more tests fail (RN-S015; RU-34).

### 4.2 The guards around a test run (STUDY 5; AUDIT 5)

- FACT: four guards act in every test under `tests/`: no database in the real data folder, no connection to other machines, no writing into the real logs and reports, no alert file in the real folder (RN-S010; GU-30 to GU-33). HISTORICAL: before, test alerts had gone out by mail and false "market is closed" messages to the operator (RN-S011).
- INTERPRETATION: they work inside the test's own process while a test runs. A second program, code that runs while tests are collected, a renamed or deleted file and a function bound before are outside them; `config/` has no guard (RN-S012, RN-S013; GU-02).
- FACT: the crash tools have a guard of their own that gives a writable connection to the scratch database only (CR-S010; GU-34, GU-35). [refined: the guard of the data folder also blocks this scratch file, so two of the 16 tests that prove the crash tools safe fail every time, and a third where a live database exists; GU-01, M-03]

### 4.3 The integration tests (STUDY 6, 7; AUDIT 6)

- FACT: a web request goes through receiver, processor, screener, sizer, risk check, money manager, kill switch and placer with real classes; prices come from a stand-in, the broker is the real adapter in its paper mode, and the time is fixed in four modules (IT-S001, IT-S002; EE-30).
- FACT: not in them are the live side of the adapter, the polling of orders, a partial fill of an entry, a delivery trade with money, and `main.py` (IT-S004, IT-S006). [refined: the plan had asked for a broker with scripted answers for orders, positions and margins, and for a set of failure tests that was a condition for real money; neither was built; EE-01, EE-02]
- FACT: two tests cannot fail at their main point, or hardly: one accepts nearly any refusal, one swallows every error (IT-S014, IT-S015). [refined: four of the seven planned scenarios accept more than the plan or leave out its checks; EE-03, EE-04]
- INTERPRETATION: the test on yesterday's losses fails on the first day of every month (IT-S018; EE-05).

### 4.4 The unit tests that were read (STUDY 6, 7, 10; AUDIT 7)

- FACT: the broker is a stand-in in every read test (UT-S019). `main.py` is tested with nearly all classes replaced, so sequence and exit codes are seen, not what it hands to the parts (UT-S018). [refined: 15 further files run single functions of `main.py` with parts that the test hands over, and a small group looks for words in its text; for the reaction to the daily loss no test runs the real function; UN-06]
- FACT: some tests check little or nothing of what their name says (UT-S013). [refined: 41 tests of the whole suite, the set-aside files not counted, hold no check of any kind; the STUDY had counted 72; M-04, UN-01. At least 20 tests run a copy of the program that stands in the test, nine of them a copy of a function that the program no longer has; UN-02]
- FACT: tests named as a comparison of paper and live run the same code twice (UT-S014). [refined: seven tests in six files; four would notice a branch on the label of the mode; M-13, UN-03]
- FACT: stand-ins differ from the real part in the very point of a finding (UT-S012). [refined: the row of the square-off test carries five fields that the query does not return, not three; M-13, UN-04]
- INTERPRETATION: some tests depend on the time of day (UT-S015). [refined: at least seven; M-13, UN-07]
- INTERPRETATION: the strongest sets join several real parts and look for wrong results: recovery after a lost answer, the guard on finished states, the replay of the money ledger, the kill switch in threads, the instance lock (UT-S017).

### 4.5 The comparison with 121 recorded findings (STUDY 9; AUDIT 7)

66 findings with the label KNOWN DEFECT, given or contested, and 55 ISSUE findings of eleven areas were compared with the tests read (UT-S001). The findings stay with their topics, unchanged.

| Why the tests did not show the finding | Findings |
|---|---:|
| P: a read test asserts the reported behaviour, or a part of it, as right | 18 |
| B: the case is not built | 54 |
| S: a stand-in or a ready-made value stands where the fault lies | 17 |
| W: the part is tested by itself; that the program does not call it, or calls it differently, is not seen | 10 |
| A: the code runs, and the wrong result is not looked at | 12 |
| N: no read test reaches the place | 10 |
| **All** | **121** |

- [refined: of the 18 rows with code P, 15 are sure and three stand only beside the behaviour: TF-035, TF-048 and TF-055; M-02, UN-05. The table gives the STUDY's codes; that no read test would have failed holds for all 121.] The AUDIT did not read the other 103 rows again (AUDIT 17.2).
- INTERPRETATION, limit: this is no measure of the suite's worth and says nothing about unread tests (UT-S002, UT-S011).

### 4.6 The crash-test tools (STUDY 8.1, 8.2; AUDIT 8)

- FACT: the runner's verdict rests on errors of the steps and on a check of eight invariants; codes of web answers are not compared, and a broken invariant alone counts as passed with a risk (CR-S003, CR-S004; XT-01, XT-02). INTERPRETATION: at the baseline one invariant always fails, because its table is no longer written, so "passed with a risk" is the best result a scenario can reach (CR-S015).
- FACT: the switch `--force` has no effect, and the kind of a malformed message is lost on the way (CR-S007, CR-S008; XT-03, XT-04).
- FACT: of the eight invariants one tests a sum that it has just made itself, and two always pass (CR-T03). [refined: the look for stuck signals asks for a state that is never stored, and the quick check before a scenario runs only three invariants, which can report nothing but a missing capital row or an unreadable database; XT-05, XS-02]
- FACT: the "exactly once" check of signals counts the key of the table and cannot fail; a failed query counts as clean (CR-T06). [refined: a given time window finds events of other hours, because the stored times are read as UTC; XT-06]
- FACT: the validator of states looks at no change of state (CR-T10; XT-07); the clean-up tool works on the scratch file only (CR-T09; XT-35). [refined: its refusal ends with the code for success; XT-11] [refined: the rebuild of a trade from the logs looks for file names that the logger never writes, while the rebuild from the database does check the links; M-08, XT-09]
- FACT: many checks of the isolated programs are constants or made true by the test itself (CR-T19 to CR-T21, CR-T26 to CR-T28; XT-17). Real comparisons are the double release, the list of states with its limits, and the pytest files of the folder (CR-T25, CR-T10, CR-T29 to CR-T31; XT-30, XT-31).

### 4.7 The scenarios (STUDY 8.1; AUDIT 9)

- FACT: 22 of the 29 restoring steps are passed over without a message; nothing asks for open positions, the time of day or the machine (CR-S005, CR-S006, CR-S033; XS-01, XS-02). [refined: after CT-105 the service manager starts the service again; the marker row of CT-117 stays in the live database; M-09]
- FACT: four scenarios write into the live database by a command line, past the guard (CR-S012; XS-03).
- INTERPRETATION: of the 31 scenarios two rest on a program that compares a result, three can fail on an unexpected error, the rest show at most that the commands ran and, in four, that the receiver still answered (CR-S032; XS-07). [refined: CT-105 ends in its first round, CT-116 sends its signal after the lock has ended, and the query of CT-130 fails as soon as its table has a row; M-06, M-07, XS-04 to XS-06]
- HISTORICAL: reports tell of runs in paper mode in June 2026; the last authorises paper trading while two invariants stand as failed (CR-S034, CR-S035; XS-09).

### 4.8 The four scripts (STUDY 8.3; AUDIT 10)

- FACT: `t2_cnc_gtt_realtest.py` buys, protects and sells with real money, after a confirmation switch and in market hours only (SC-S007; TS-31). INTERPRETATION: a failed question about the position counts as "no position", and the protection is then deleted; a buy or a sale that has not ended is not cancelled (SC-S008; TS-01). [refined: with `--close-overnight` the given quantity is sold without a question whether it is still held; TS-02]
- FACT: `replay_signals.py` calls itself read-only, opens the store for writing and uses none of the real sizing and risk code (SC-S005, SC-S006; TS-04). [refined: it never applies the global score limit; TS-03]
- FACT: `load_test_signals.py` sends signals that a running system cannot tell from real ones, and looks at codes and speed only (SC-S002, SC-S003; TS-05). `test_webhook.py` answers a health question on the port of the real receiver and checks nothing (SC-S001; TS-06).

### 4.9 Coverage of the code (STUDY 3; AUDIT 11)

- FACT: of 197 production files looked at, 24 are named by no test file, the set-aside files not counted (FI-S018; CV-01). That a file is named does not say how much of it runs (CV-20).

## 5. Cross-topic boundaries

A19 owns the tests, the tools and the four scripts, and what they can and cannot show. The behaviour that a test checks, and every finding on it, stays with its topic (STUDY 12; AUDIT 1.2; D-80, A5). The dependency declaration of `requirements-dev.txt` is A17's. No file changes its owner. A18 stays skipped (D-79), and nothing is said about its parts.

## 6. Refinements that the AUDIT made to the STUDY

The content of the STUDY's files is unchanged (Rama's decision on point P1, section 22.1; D-81). No other statement of the STUDY that the AUDIT compared was found to be wrong; what was compared stands in the coverage ledger (AUDIT 13).

**Points.** All 22 points of the STUDY are answered in the AUDIT (coverage ledger, section 3.1).

| No. | STUDY | Correction or addition | AUDIT | Applied in |
|---|---|---|---|---|
| 1 | RN-S001; A19-P001 | with `--tb=no` pytest leaves out the traceback and still prints one line with the reason for each failure | M-01 | 4.1 |
| 2 | UT-S010; 2; 9 | "a test asserts it as right" is sure for 15 of the 18 findings, not for TF-035, TF-048 and TF-055 | M-02 | 4.5 |
| 3 | CR-T30; RN-S009 | the test of the untouched live database is stopped by the guard and compares nothing; with the crash-test folder at least nine tests must fail | M-03 | 4.1, 4.2 |
| 4 | FI-S013; 10 | 41 tests are without any check, not 72 | M-04 | 4.4 |
| 5 | FI-S015; 10 | a fourth pair of tests does the same: `test_one_trade_per_symbol_direction.py` L172 and L218 | M-05 | here |
| 6 | CR-C22; CR-C20; CR-C31 | CT-116: the runner waits for the lock command; CT-105: the loop ends in the first round; CT-135: the clean-up is always carried out and never blocked | M-06 | 4.7 |
| 7 | CR-C28; CR-C03 | CT-130: the second query fails as soon as the table has a row; CT-003: the first command cannot fail, and two paths of its list do not exist | M-07 | 4.7 |
| 8 | CR-T11; CR-T16 | "one log line" holds for the source `logs` only, whose files do not exist under the name looked for; the afternoon check stops at a missing table | M-08 | 4.6 |
| 9 | CR-S006 | CT-117 is missing in the list; after CT-105 the service is started again | M-09 | 4.7 |
| 10 | SC-U001; CR-U001 | more legacy texts on runs were found; both items stay UNKNOWN | M-10 | sections 8, 12 |
| 11 | 15.2 | the README and the catalogue of the crash tests say which run must pass and what must pass before paper trading and before real money | M-11 | 4.1, 4.3 |
| 12 | TF-097 | the listed file `test_e4_event_loop_safety.py` also stops the receiver; the answer of the comparison stays | M-12 | here |
| 13 | UT-S012; UT-S014; UT-S015 | five fields, not three; in four of the tests the mode is a label on an object; at least seven tests depend on the time of day | M-13 | 4.4 |
| 14 | PI-041 | only the second of the two tests named checks that a step which ran out of time is no error step; the item is unchanged | M-14 | here |
| 15 | 7; UT-S013 | nine tests of the rounding of prices and eight of the reaction to the daily loss run a copy of the program's function; one file filters positions with a copy | UN-02 | 4.4 |
| 16 | UT-S018 | 15 test files besides `test_main.py` run single functions of `main.py` | UN-06 | 4.4 |
| 17 | IT-S004; IT-S007 | what the plan had asked for: scripted answers of the broker, a check for threads left over, failure tests as a condition for real money | EE-01, EE-02 | 4.3 |
| 18 | CR-T03 | the state that check G looks for is never stored; the switch `--quick` runs A, C and D only | XT-05 | 4.6 |
| 19 | CR-T06 | the given time window finds events of other hours, on all days | XT-06 | 4.6 |
| 20 | CR-T08 | a block or a delay can stay without a time limit | XT-10 | here |
| 21 | CR-T09 | a refusal ends with code 0; the mode `--soft` does not delete signals in the state that is really written | XT-11 | 4.6 |
| 22 | CR-T24 | with a spoiled scratch file and an empty live table the test passes for a wrong reason | XT-16 | here |
| 23 | CR-S034 | planned steps that the report of the final test does not show, such as the loss of the whole network | XS-09 | here |
| 24 | CR-S030 | the 119 numbers that both lists of scenarios hold name different scenarios in every case | XS-08 | here |
| 25 | SC-S006 | the limit of all 16 strategies is 0 and the global limit of 60 is not read, so the replay can say "would trade" for a signal that today's limit refuses | TS-03 | 4.8 |
| 26 | SC-S009 | one mode sells without asking whether the share is still held; the verdict of the first evening does not need a buy that was seen as filled | TS-02 | 4.8 |

Rows 1 to 14 are the AUDIT's notes on the STUDY. Rows 15 to 26 are facts that the AUDIT's records add; they contradict no statement of the STUDY, and none is a new finding.

## 7. The existing technical records (Document 08, section 9)

The five existing legacy technical records (`00_EXISTING_LEGACY_TECHNICAL_RECORDS/`) stay unchanged. Document 08, section 9 asks each topic to record, with evidence, statements of theirs that Phase 1 finds wrong. The check was made on 28-Dec-2026 for this record and for A19's files only; for the comparison with the baseline xhigh effort was requested. It adds no finding, and no finding rests on these records. They describe another copy of the system (commit `e7bf477` with an uncommitted change set) and a testing machine. "01" and "02" are the numbers of the files; "Index" is the manual index.

**Agreement.** The records hold no description of a test: the chapter on testing was never started, with the note that a number of tests proves no coverage (Index L56), which agrees with CV-01. What they say about A19's files are counts, lists of names and the question which test imports a module. A program compared the lists "Imported by" of 02 with the import lines of the baseline: 392 entries name a test or script of A19 that the baseline holds, and all 392 are right; 17 name tests that only the other copy has; 72 name set-aside test files and were not checked. No complete list lacks a test file of A19. Apart from the rows below no wrong statement was found.

| Record and line | What it says | What the baseline shows | Evidence |
|---|---|---|---|
| 02 L3511; 01 L57 | "chapter 19 covers the suite"; "chapter 19" | wrong: the Index marks this chapter as not started (L56), and the folder holds none | the five files |
| 02 L20, L3520; Index L24, L29 | 413 test modules; 451 files under `tests/`, 363 of them unit tests | right for the other copy only. The baseline has 404 Python files and 442 files, 354 of them unit tests; the nine more stand in the list of 02: eight for the S&R shadow part and `test_force_qty_override_17sep` | list of paths; STUDY 3 |
| 02 L103, L952, L1678, L1697, L1943 | "9 test modules"; "ten unit/integration test modules"; "eight test modules" twice; "the ten unit/integration tests" | wrong numbers: they fit a shortened list. The line "Imported by" beside each gives 21, 16, 24, 16 and 20 importers; at the baseline 19, 13, 21, 14 and 18 test files import these modules, the set-aside files not counted | import lines, 28-Dec-2026 |
| 02 L1612 (`capital.drift_handler`) | an accessor "used by integration tests" | wrong: only the unit test file `test_order_reconciler.py` calls it (L2139, L2152). The comment in the code says the same as the record | text search, set-aside files not searched |
| 02 L141 (`core.account_registry`) | a function that clears a cache "(tests only)" | incomplete: no program and no test of the baseline calls it | text search, set-aside files not searched |
| 02 L3513, L3524 | the four scripts of A19 stand in the list of what is "not import-reachable from an entry point" | incomplete: each is a tool that a person starts. One sends real orders, one sends signals to a running receiver, one opens the live database for writing, and `test_webhook` is no test | SC-S001, SC-S002, SC-S005, SC-S007 |

**Unknowns of those records that A19 answers:** none was found.

## 8. What the STUDY and the AUDIT could not establish

The STUDY's 7 UNKNOWN items. None could be closed; the AUDIT's five UNKNOWN records carry them (section 12).

| Item | What is not established (the STUDY's words) | Carried by |
|---|---|---|
| RN-U001 | when, where and with what result the tests were run; whether other tests than those of RN-S009 failed at the baseline of 11-Sep-2026. | RU-20 |
| SC-U001 | whether any of the four was run, when and with what result. For the real-order script the question stays with A04-06 (OPEN). | TS-20 |
| CR-U001 | which of the 31 scenario files were run with the runner, and with what result; whether the unrestored states of CR-S006 ever occurred. The runner's result files are not in the baseline. | XS-20 |
| UT-U001 | whether one of the unread unit tests would show one of the findings. | UN-20 |
| UT-U002 | which of the read tests passed at the baseline. | RU-20 |
| FI-U001 | how much of the production code the tests run (no measurement of coverage is in the baseline), and how many of the tests passed at the baseline. | CV-20, RU-20 |
| PI-U001 | the items marked "names only" beyond what the names say. | UN-20 |

The AUDIT's own limits (AUDIT 17.2): no occurrence of any finding is established; nothing was run; the behaviour of pytest, SQLite, the shell and the service manager is taken from their published rules or from small models of Claude's own; the numbers of UN-02 to UN-05 and UN-07 are lower limits; a legacy text that names none of the examined files and no word on testing could have been missed.

---

## Part B — Audit conclusions

## 9. Method and totals

### 9.1 How the AUDIT was made

- **Comparison** of the runner, guards, tests, tools, scenarios and scripts with the intended behaviour in the legacy sources: plans, working rules, decisions, commit messages, the heads of the files. Every source is HISTORICAL; where sources differ, no side is chosen (AUDIT 1.4, 1.5, 3).
- **Results:** MATCH, ISSUE or UNKNOWN / NOT ESTABLISHED. "Minor": the case changes no result that a person would act on, and the test or tool still does what it is there for. "Latent": the case needs an input, a setting or an event that no source shows (AUDIT 1.5).
- **Effort and check:** AUDIT 1.4 and 18.1 state which parts were first read at high effort and then again at xhigh, what that changed, and what each check found.

### 9.2 Totals

Counted again by program for this record; equal to AUDIT 17.1.

| Unit | ISSUE | of these KNOWN DEFECT (provisional) | contested | minor | latent | UNKNOWN | MATCH |
|---|---:|---:|---:|---:|---:|---:|---:|
| RU | 3 | 0 | 0 | 0 | 0 | 1 | 5 |
| GU | 2 | 1 | 0 | 0 | 1 | 0 | 9 |
| EE | 6 | 1 | 0 | 1 | 0 | 0 | 6 |
| UN | 8 | 0 | 0 | 1 | 0 | 1 | 5 |
| XT | 17 | 11 | 0 | 1 | 0 | 0 | 6 |
| XS | 9 | 4 | 0 | 0 | 0 | 1 | 3 |
| TS | 6 | 2 | 0 | 0 | 0 | 1 | 5 |
| CV | 1 | 0 | 0 | 0 | 0 | 1 | 1 |
| **Total** | **52** | **19** | **0** | **3** | **1** | **5** | **40** |

The 19 provisional KNOWN DEFECTs are among the 52 ISSUE records.

### 9.3 Step 9: the reconciliation checks

Document 04, section 4, step 9. On 28-Dec-2026 Claude checked by program that the STUDY, the AUDIT, their evidence files and the registers agree, reading only what is committed at `df114131`. All checks passed; eleven deliberate errors were each detected. The scripts are working material (D-17).

| Check | What was compared | Result |
|---|---|---|
| C1 | the 57 record blocks and 40 MATCH rows against AUDIT 2.1 and 17.1, by unit | agree |
| C2 | the 57 rows of the Audit Findings Register against the record blocks, cell by cell, with their 342 references to AUDIT lines | agree |
| C3 | the nine groups: each ISSUE once; T3 for all 52 in the register's text, rows and entries | agree |
| C4 | the 19 labels: the AUDIT's results against the entries A19-10 to A19-28, each OPEN | agree |
| C5 | the 30 entries A19-01 to A19-30: all fields of Document 05, section 11.2, each OPEN; the list and figures in the Topic Completion Register | agree |
| C6 | the 22 points and 7 UNKNOWN items: each once in the coverage ledger; the records named there exist, the five UNKNOWN records among them | agree |
| C7 | the 98 inherited items: ID, class and status in the STUDY's file and in the ledger; the four earlier entries whose Owner names A19, in both registers | agree; 30 looked at again, 68 not |
| C8 | the 121 compared findings by the reason why no test showed them, against STUDY 9 and this record's table | agree |
| C9 | every statement, row, UNKNOWN item and intent source that the STUDY, the AUDIT and the ledger cite | exists; all 94 sources are used |
| C10 | the six conflicts of AUDIT 15.3 against the entries of their findings and A19-29 | agree |
| C11 | the 448 files and 145,134 lines of the coverage ledger against the list of paths at the baseline and, but for the 34 set-aside files, its line counts; the depth of reading of each against STUDY 1.4 | agree |
| C12 | the 12 topic files against the commits that ChatGPT verified | unchanged |
| C13 | AUDIT 14 against the Owner fields of the records, in both directions | agree |
| C14 | 333 line references of the records | lie inside the baseline files |

## 10. KNOWN DEFECTs

**The rule** (the A01 AUDIT's, section 1.6; AUDIT 1.5). A record is a KNOWN DEFECT only when all four hold: (a) the code has a mechanism for the case; (b) it fails for certain whenever the case occurs; (c) the code or a source says that it handles the case, and the case can arise under the documented set-up; (d) the outcome contradicts every source found. For A19 "the code" is the test, tool, scenario or script itself.

### 10.1 Given: 19, provisional; every label is OPEN

"Provisional" says nothing about whether the case ever occurred. Rama left all 19 labels OPEN, so none is final. Each record is an ISSUE in any case. In six records the label stands for a named part only and says nothing about the other parts.

| Record | Finding | For the label, as put to Rama | Against it | Entry |
|---|---|---|---|---|
| GU-01 (L-1) | The guard of the live data folder also blocks the scratch database of the crash tools, so two of the 16 tests that prove the crash tools safe fail every time, and a third where a live database exists | Every old text wants the work on the scratch file to pass. | The tests can pass when the scratch folder is configured elsewhere; the failure described here is under the committed folder configuration. | A19-10 |
| EE-05 (L-2) | The test that yesterday's losses do not count today fails on the first day of every month | The old rules want the same result on every day. | It is one day a month, and the behaviour itself is sound. | A19-11 |
| XT-02 (L-3) | A failed invariant is classed as PASS_WITH_RISK, and the day report counts it as passed | Framework and catalogue want FAIL. | The class can have been a choice of the tool's author. No source for such a choice was found. | A19-12 |
| XT-03 (L-4) | The switch `--force` of the runner has no effect, so a scenario that passed once is never run again, and the test of repeated runs compares runs that did not happen | The help text and another tool rely on it. | It matters only after a plain PASS, and that is rare in the committed state (XT-02). When the switch is used then, it still has no effect. | A19-13 |
| XT-05 (L-5); parts A and G only (G: the look for stuck signals) | The checker of the eight invariants cannot find a fault for A, C and D, and looks at a part only of B, E, F, G and H | The framework wants both faults found. | Check A can report a missing capital row; that does not show that it can detect an incorrect money balance. For G: the framework means a list in the program's memory, which this tool cannot see. | A19-14 |
| XT-06 (L-6); the time window and the alerts only | The "exactly once" check looks at other hours than the ones it is given, cannot find a signal processed twice, and calls a failed query clean | The framework gives the window as the command, and alerts sent once are one of its four aims. | For the alerts only: the entries are missing because no program writes them. The label concerns only that this check cannot see the attempts to send; it says nothing on who has to write them, and no owner changes. | A19-15 |
| XT-07 (L-7); the given date only | The validator of states looks at no change of state, ignores a given date and lacks states that the program writes | The help offers a date. | A check over all days is wider, and not wrong. | A19-16 |
| XT-09 (L-8); the source "logs" only | The rebuild of a trade from the logs looks for files that the logger never writes, and the comparison of both rebuilds compares two yes-or-no values | The framework names the logs as a source. | The file name of another time can have been meant. | A19-17 |
| XT-04 (L-9) | The runner drops the kind of a malformed message, so eight planned kinds were sent as one and the same | Six scenarios give a kind, and the sending tool knows it. | Unit tests cover some kinds, so the gap lies in the scenarios. | A19-18 |
| XT-14 (L-10) | The check of the afternoon test asks a table that does not exist and ends before its own assertions | Every scenario was to give a verdict. | It ends with an error, not with a false PASS. The error does not show that the test was carried out. | A19-19 |
| XT-15 (L-11) | The test of the square-off without the broker stops itself after ten seconds, and by plan its block would end a minute before the square-off | The catalogue wants the block to last over the square-off. | It ends with an error, not with a false PASS. The error does not show that the test was carried out. | A19-20 |
| XT-16 (L-12) | The test of a violated capital rule can never see the violation: it skips itself with success, or it looks at another database than the one it spoiled | The catalogue wants the hard kill for this case. | A note in the file says that the full test needs the running system. The note does not explain why the test skips itself with success, or why it checks another database than the one it spoiled. | A19-21 |
| XS-04 (L-13) | The test of the restart limit kills its own command after the first round, so the limit is never tried | The catalogue wants six crashes. | The defect is in the scenario definition, not in executable Python code. The AUDIT's A19 rule nevertheless includes the scenario itself among the mechanisms being assessed. | A19-22 |
| XS-05 (L-14) | The test of a locked database sends its signal after the lock has ended | The catalogue wants it during the lock. | The defect is in the scenario definition, not in executable Python code. The AUDIT's A19 rule nevertheless includes the scenario itself among the mechanisms being assessed. | A19-23 |
| XS-06 (L-15) | The test of a silent job fails by its own query as soon as a job has ever been recorded, and lacks the step that would make a job silent | Its own aim is a table with entries, and with entries it fails. | The defect is in the scenario definition, not in executable Python code. The AUDIT's A19 rule nevertheless includes the scenario itself among the mechanisms being assessed. | A19-24 |
| XT-11 (L-16); the exit code of a refusal only | The clean-up tool reports success to its caller when it refuses or is blocked, and its strongest mode restarts the real service while it cleans the scratch file | The old texts want a loud stop. | The refusal is printed, so a person sees it. A program that calls the tool does not; it gets the code for success. | A19-25 |
| XS-01 (L-17) | The runner carries out only 7 of the 29 restoring steps; a service stays stopped, a configuration file renamed or a test row in the live database | Framework and scenarios want the restoring. | The seven steps that name the clean-up tool are carried out. | A19-26 |
| TS-01 (L-18); the failed question for the position only | The real-order script takes a failed answer about the position for "no position" and then deletes the protection of shares that are still held | Every old text wants the protection kept until the position is confirmed as closed. | A note in the script says "0 on error". It explains the sale only, not the deletion. | A19-27 |
| TS-03 (L-19) | The replay never applies the global score limit, so it can say "would trade" for a signal that today's limit refuses | The settings say that 0 means the global limit, and the script promises the live rules. | A signal that the screener had refused on its day is still refused. | A19-28 |

### 10.2 Contested: none

### 10.3 Considered and not given: 33

Each of the other ISSUE records names the condition that fails.

## 11. The 52 ISSUEs by unit

Finding, result, severity text and owner are the AUDIT's words. None establishes that the case occurred. The treatment of every row is OPEN (T3; section 18); "Open" names the register entries that bear on it.

**RU, The runner and the failing tests (AUDIT 4.1)**

| ID | Finding | Result | Severity or impact | Owner | Open |
|---|---|---|---|---|---|
| RU-01 | The sources name two different runs as the check before a change goes live, and 41 test functions stand outside the run that was in use | ISSUE | a fault that only one of the 41 tests can show is not seen before a push. No order, exit or stored value changes by itself. | A19 | G1: A19-01, IC-01 |
| RU-02 | No committed program runs the tests or makes a push depend on them, although the working rules call the run the gate that authorises pushes | ISSUE | whether a change was tested before it reached the machine rested on a person and on how the result was read. | A19; A17 (hooks and deployment) | G1: A19-01 |
| RU-03 | At least nine tests fail at the baseline whenever they are reached, and two of the reasons were never found | ISSUE | a run that ends with failures every time cannot be read by its end alone; a new failure is seen only when the names are compared. The path from the entry gate to placing had no passing unit test of these three. | A19; A06 (webhook setting, processor limit), A11, A12 (closing sources), A01 (secret at the start) | G1: A19-01, IC-02 |

**GU, The guards around a test run (AUDIT 5.1)**

| ID | Finding | Result | Severity or impact | Owner | Open |
|---|---|---|---|---|---|
| GU-01 | The guard of the live data folder also blocks the scratch database of the crash tools, so two of the 16 tests that prove the crash tools safe fail every time, and a third where a live database exists | ISSUE; KNOWN DEFECT (provisional) | the proof that the destructive tools stay on the scratch file was missing after 27-Jul-2026; the refusal of the live path itself is still tested (GU-34). | A19 | G4: A19-04, A19-10 |
| GU-02 | The guards work inside the test's own process and at one named function only | ISSUE, latent | none shown; the safety of a run on the machine rests on the tests' own care for these ways. | A19 | G8: A19-08 |

**EE, The integration tests (AUDIT 6.1)**

| ID | Finding | Result | Severity or impact | Owner | Open |
|---|---|---|---|---|---|
| EE-01 | The planned broker with scripted answers for orders, positions and margins was not built: the stand-in only gives prices, and the live way of an order is in no integration test | ISSUE | the way that real orders took is the part that the end-to-end tests do not show; unit tests cover pieces of it with stand-ins (UN-04). | A19; A04 (adapter, order monitor) | G3: A19-03 |
| EE-02 | The planned tests of failures (chaos tests) were never built, although they were a condition for real money | ISSUE | real trading began without this condition being shown as met in the snapshot; whether it was met in another way is UNKNOWN / NOT ESTABLISHED. | A19; A13 (failure and recovery) | G3: A19-03, IC-03 |
| EE-03 | Four of the seven planned scenarios accept more results than the plan, or leave out its checks | ISSUE | a square-off at the end of the day that sends no order would pass this test. The unit tests of the square-off look closer (A12's files). | A19; A12 (the square-off), A09 (the release) | G2: A19-02, IC-04 |
| EE-04 | Two of the tests from order to close swallow the error they are there to show | ISSUE | a daily report that is no longer made shows in no integration test. | A19; A15 (the report) | G2: A19-02 |
| EE-05 | The test that yesterday's losses do not count today fails on the first day of every month | ISSUE; KNOWN DEFECT (provisional) | one wrong failure a month in the run before a push; the behaviour it tests (FIX-183) is sound on every other day. | A19 | G4: A19-04, A19-11 |
| EE-06 | Two test files describe in their heads a behaviour that the tests themselves no longer expect | ISSUE, minor | a reader of the head takes an old rule for the present one. | A19; A13, A09 (the rules) | G4: A19-04 |

**UN, The unit tests (AUDIT 7.1)**

| ID | Finding | Result | Severity or impact | Owner | Open |
|---|---|---|---|---|---|
| UN-01 | Some tests cannot fail for what their name says: they hold no check, or check only when a condition happens to hold | ISSUE | the number of passing tests is higher than the number of behaviours shown; two repairs (FIX-079, FIX-083) have only a named test that checks nothing. A third such test stands for a repair that was postponed (FIX-082). | A19; A05 (feed), A06, A07, A09, A10, A12 (the behaviours) | G2: A19-02 |
| UN-02 | At least 20 tests run a copy of the production code that stands in the test, nine of them a copy of a function that production no longer has | ISSUE | a change of the real function leaves these tests green. For the daily loss the real function in `main.py` (alert, kill, square-off) has no test that runs it. | A19; A06 (receiver), A10 and A04 (rounding), A09 and A13 (daily loss) | G2: A19-02 |
| UN-03 | Seven tests in six files that are named as a comparison of paper and live run the same code twice, or accept a result from one mode alone | ISSUE | a difference between paper and live would not show here. | A19; A04, A06, A10, A12 (the parts) | G2: A19-02 |
| UN-04 | In the clearest cases the stand-in differs from the real part in the very point that decides | ISSUE | the tests could not show A12 AM-06, A01 C10g, A08 RT-01 and A12 EQ-09. | A19; the topics of the findings keep them | G3: A19-03 |
| UN-05 | At least 15 findings of the closed topics have a test that asserts the reported behaviour, or a part of it, as right | ISSUE | whoever takes these tests as the wanted behaviour copies the fault; and a green run after a repair does not show that the repair is seen by a test. It does not change the classification of any finding. | A19; the topics of the 18 findings | G3: A19-03 |
| UN-06 | The connection of the parts in `main.py` has almost no test, although the old project had named this as the reason why thousands of passing tests proved little | ISSUE | a part that is built and never called, or called without one of its inputs, passes the whole run. | A19; A01 (`main.py`) | G3: A19-03 |
| UN-07 | Seven tests depend on the time of day at which they run | ISSUE | the result of the run is read by the person who decides on a deploy (IS-002, IS-015). In two minutes of a day new names stand beside the list of accepted failures. In about a third of the runs the test of the repeated signal is green and has shown nothing about it, so a repeated signal that is let through could pass. Not minor: both can change what that person decides. | A19; A06, A10 | G4: A19-04 |
| UN-08 | Doubled tests and lists for a run by hand that name tests which do not exist | ISSUE, minor | minor: a higher count, no wrong result. | A19 | G4: A19-04 |

**XT, The crash-test tools (AUDIT 8.1)**

| ID | Finding | Result | Severity or impact | Owner | Open |
|---|---|---|---|---|---|
| XT-01 | The runner never evaluates the assertions of a scenario: PASS means that the commands ran | ISSUE | a report that says PASS does not show that the wanted behaviour was seen. | A19 | G5: A19-05 |
| XT-02 | A failed invariant is classed as PASS_WITH_RISK, and the day report counts it as passed | ISSUE; KNOWN DEFECT (provisional) | a violated invariant did not stop the way to the next day. | A19 | G5: A19-05, A19-12 |
| XT-03 | The switch `--force` of the runner has no effect, so a scenario that passed once is never run again, and the test of repeated runs compares runs that did not happen | ISSUE; KNOWN DEFECT (provisional) | a repeated test after a repair does not run, and "IDEMPOTENT" can mean "ran once". As XT-02 shows, a plain PASS is rare at the baseline, so the case is rarer than it looks. | A19 | G5: A19-05, A19-13 |
| XT-04 | The runner drops the kind of a malformed message, so eight planned kinds were sent as one and the same | ISSUE; KNOWN DEFECT (provisional) | the resistance of the receiver to most malformed messages was not shown by these scenarios. Unit tests of the receiver cover some kinds (A06's files). | A19; A06 (receiver) | G7: A19-07, A19-18 |
| XT-05 | The checker of the eight invariants cannot find a fault for A, C and D, and looks at a part only of B, E, F, G and H | ISSUE; KNOWN DEFECT (provisional), for check A and for the look for stuck signals in check G only | "Capital balanced" says nothing about the money. Three of eight checks give the same answer whatever happened, but for a missing capital row. A signal that hangs in the processor is reported by no check, unless it still holds a reservation of money. | A19; A09 (capital), A03 (tables) | G6: A19-06, A19-14 |
| XT-06 | The "exactly once" check looks at other hours than the ones it is given, cannot find a signal processed twice, and calls a failed query clean | ISSUE; KNOWN DEFECT (provisional), for the time window and the alerts only | a check with a window can end CLEAN beside a double order inside the window; a doubled alert is never found. | A19; A03 (stored times, empty table), A14 (alerts) | G6: A19-06, A19-15 |
| XT-07 | The validator of states looks at no change of state, ignores a given date and lacks states that the program writes | ISSUE; KNOWN DEFECT (provisional), for the given date only | "CLEAN" says that the present states are known names, not that no illegal change happened. False alarms are possible with newer states, and with a date also from other days. | A19; A06, A10, A11 (the states) | G6: A19-06, A19-16 |
| XT-08 | The idempotency tester leaves out what it has collected on signals, and compares no money when the capital table is empty | ISSUE | a second trade row or a doubled signal by a repeated run shows only as far as open trades, orders or reservations grow. | A19 | G6: A19-06 |
| XT-09 | The rebuild of a trade from the logs looks for files that the logger never writes, and the comparison of both rebuilds compares two yes-or-no values | ISSUE; KNOWN DEFECT (provisional), for the source `logs` only | a second, independent way to rebuild a trade did not exist. The statement "0 DB/log discrepancies" of the last report cannot come from the committed tool's run over all trades (XS-09). | A19; A15 (log files) | G6: A19-06, A19-17 |
| XT-10 | The network tool can leave a block or a delay without a time limit, and any further call of it lifts every block | ISSUE | a live machine could stay cut off from the broker or slowed for as long as nobody notices. No scenario of the baseline uses the tool through the runner. | A19; A13 (loss of the network) | G8: A19-08 |
| XT-11 | The clean-up tool reports success to its caller when it refuses or is blocked, and its strongest mode restarts the real service while it cleans the scratch file | ISSUE; KNOWN DEFECT (provisional), for the exit code of the refusal only | a program that calls the tool cannot tell a refusal from a success. A restart with open positions is possible with `--nuclear --force`, and nothing asks for them. | A19; A17 (service) | G8: A19-08, A19-25 |
| XT-12 | The day report says "All clear" and marks the day as completed whatever was not run or could not be read | ISSUE | a day of which half was not run looks like a finished day. | A19 | G5: A19-05 |
| XT-13 | The resource monitor measures the whole machine, calls every further thread a leak and needs a package that no list names | ISSUE, minor | minor: false alarms in a file; no verdict uses them. | A19; A17 (package list) | G6: A19-06 |
| XT-14 | The check of the afternoon test asks a table that does not exist and ends before its own assertions | ISSUE; KNOWN DEFECT (provisional) | this test cannot give its verdict. | A19; A03 (schema) | G7: A19-07, A19-19 |
| XT-15 | The test of the square-off without the broker stops itself after ten seconds, and by plan its block would end a minute before the square-off | ISSUE; KNOWN DEFECT (provisional) | how the square-off behaves without the broker is not shown by this test. HISTORICAL: the last report gives a "retest" PASS under this number for another subject, the clean-up of stale orders (IS-079). | A19; A12 (the square-off without the broker) | G7: A19-07, A19-20 |
| XT-16 | The test of a violated capital rule can never see the violation: it skips itself with success, or it looks at another database than the one it spoiled | ISSUE; KNOWN DEFECT (provisional) | that a spoiled capital record stops trading was never shown by this scenario. Unit tests of the money manager cover the rule in memory (A09's files). | A19; A09, A13 (the reaction) | G7: A19-07, A19-21 |
| XT-17 | In the isolated tests and the edge-case tools many checks are fixed to True, are made true by the test itself, or accept every outcome | ISSUE | for the loss limits, the clock and the capital rule these files show that the kill switch can be set, not that the program sets it. | A19; A09, A13, A01 (the behaviours) | G2: A19-02 |

**XS, The scenarios and the reports on them (AUDIT 9.1)**

| ID | Finding | Result | Severity or impact | Owner | Open |
|---|---|---|---|---|---|
| XS-01 | The runner carries out only 7 of the 29 restoring steps; a service stays stopped, a configuration file renamed or a test row in the live database | ISSUE; KNOWN DEFECT (provisional) | a scenario leaves the machine unable to trade, or trading with a changed clock or without a strategy, until a person notices. | A19; A17 (service), A02 (configuration) | G8: A19-08, A19-26 |
| XS-02 | Nothing stops a destructive scenario on the live machine or with open positions | ISSUE | `kill -9`, a changed clock or a full disk could meet real positions. Whether it ever did is UNKNOWN / NOT ESTABLISHED (XS-20). | A19; A17 (machines) | G8: A19-08 |
| XS-03 | Four scenarios write into the live database by a command line, past the guard that was to make this impossible | ISSUE | the rule of 18-Jul-2026 holds for the tools and not for the scenarios. The dropped table has not existed since table version 28, so that one does nothing (XS-07). | A19; A03 (the live database) | G8: A19-08 |
| XS-04 | The test of the restart limit kills its own command after the first round, so the limit is never tried | ISSUE; KNOWN DEFECT (provisional) | that the service does not start without end after repeated crashes was not shown. | A19; A01, A17 (the restart settings) | G7: A19-07, A19-22 |
| XS-05 | The test of a locked database sends its signal after the lock has ended | ISSUE; KNOWN DEFECT (provisional) | the behaviour of the receiver and the processor under a long lock was not shown by this scenario. | A19; A03, A06 | G7: A19-07, A19-23 |
| XS-06 | The test of a silent job fails by its own query as soon as a job has ever been recorded, and lacks the step that would make a job silent | ISSUE; KNOWN DEFECT (provisional) | a FAIL here says nothing about the watch over the jobs, and that watch is not tried. | A19; A16 (heartbeats) | G7: A19-07, A19-24 |
| XS-07 | Most of the 31 scenarios show at most that commands ran, and for several of them the verdict cannot depend on what they are for | ISSUE | 22 of the 31 results say nothing about the behaviour named in their title, and four more only that the receiver still answered. | A19; the topics of the behaviours | G5: A19-05 |
| XS-08 | The two lists of scenarios give the same number to different scenarios, and most planned numbers have no scenario file | ISSUE | a result quoted by its number alone can be read as another scenario. | A19 | G5: A19-05, IC-05 |
| XS-09 | Paper trading was authorised on a final test that broke its own rules, by the report's own words | ISSUE | the last proof before the paper trial is weaker than its words; what it would have shown is not known. | A19; A09 (limits), A13 | G5: A19-05, IC-06 |

**TS, The four scripts (AUDIT 10.1)**

| ID | Finding | Result | Severity or impact | Owner | Open |
|---|---|---|---|---|---|
| TS-01 | The real-order script takes a failed answer about the position for "no position" and then deletes the protection of shares that are still held | ISSUE; KNOWN DEFECT (provisional), for the failed question about the position | real money: one share or the quantity given, unprotected and without a critical line in the log, or sold twice. | A19 (the script); A11 (protection), A04 (broker answers) | G9: A19-09, A19-27 |
| TS-02 | The verdict of the real-order script leaves out things its own list names, and one mode sells without looking whether the share is still there | ISSUE | "passed" does not cover the whole list of criteria; a second sale is possible. | A19; A11, A12 (emergency exit) | G9: A19-09 |
| TS-03 | The replay never applies the global score limit, so it can say "would trade" for a signal that today's limit refuses | ISSUE; KNOWN DEFECT (provisional) | a list that a person reads before changing a limit shows no effect of the limit. | A19; A07 (score) | G9: A19-09, A19-28 |
| TS-04 | The replay opens the live database for writing although it promises none, and works out the quantity with fixed figures instead of the program's sizer | ISSUE | "would trade" does not say what the program would have done. A run beside the trading program takes part in the locks of the live database. | A19; A09 (sizer), A03 (store) | G9: A19-09 |
| TS-05 | The load test has no stand-in server of its own, does not ask before it sends to a real receiver, and one of its three checks cannot be met | ISSUE | run in market hours with trading on, it would send up to 250 signals that the program treats as real; what follows is the program's own checks. | A19; A06 (receiver) | G9: A19-09 |
| TS-06 | The stand-in of the receiver answers "ok" on the real port, so a check of the port finds a healthy system that is not there | ISSUE | a watcher that asks this port would see a living system (A15's probes ask it). | A19; A06 (port), A15 (probes) | G9: A19-09 |

**CV, Coverage of the code (AUDIT 11.1)**

| ID | Finding | Result | Severity or impact | Owner | Open |
|---|---|---|---|---|---|
| CV-01 | How much of the program the tests run was never measured, although the tool for it was fixed in the list | ISSUE | the number of tests stood for the quality of the check; which paths of the program no test runs was not known. | A19 | G1: A19-01 |

**Findings that belong together** (AUDIT 12; INTERPRETATION, no further finding): a check that cannot fail, or passes without having looked (UN-01, UN-02, UN-03, EE-03, EE-04, XT-01, XT-05, XT-06, XT-14 for its health line, XT-17, XS-07, UN-07 for the test of the repeated signal); PASS stands for something else than "the wanted behaviour was seen" (XT-01, XT-02, XT-12, XS-07, XS-09, TS-02); a test whose own steps keep it from the program under test (EE-05, XT-04, XT-15, XT-16, XS-04, XS-05, XS-06, GU-01); a part that works by itself and is not shown to be connected (UN-06, UN-02 for the daily loss, EE-01, CV-01); a safeguard with a way round it (GU-02, XS-01, XS-02, XS-03, XT-10, XT-11, TS-01, TS-05, TS-06); two texts with two rules (RU-01, RU-03, XS-08, XS-09, EE-02).

**The 40 MATCH records** stand in the AUDIT (sections 4.2 to 11.2) and are not entered in the Audit Findings Register: RU-30 to RU-34, GU-30 to GU-38, EE-30 to EE-35, UN-30 to UN-34, XT-30 to XT-35, XS-30 to XS-32, TS-30 to TS-34, CV-30.

## 12. The UNKNOWN / NOT ESTABLISHED records

Five, without treatment. They are in the Audit Findings Register.

| ID | What is not established | Actual behaviour, as the AUDIT has it | Evidence | Owner |
|---|---|---|---|---|
| RU-20 | When, where and with what result the tests were run, and why the two tests of the instance lock failed | UNKNOWN / NOT ESTABLISHED. The snapshot holds no result file. Legacy texts name results up to 10-Aug-2026 (RN-S008) and two possible causes for the lock tests; they are statements, not evidence. | RN-U001, UT-U002, RN-S009. | A19 |
| UN-20 | What the unread unit tests would show | UNKNOWN / NOT ESTABLISHED: whether one of them would show a finding of the closed topics, or holds more cases like UN-01 to UN-05. The numbers in this unit are therefore lower limits, but for the 41 tests of UN-01 and the pairs of UN-08, which a program counted over all files but the set-aside ones. For the items of other topics marked "names only" nothing is said beyond the names. | UT-U001, PI-U001; UT-S002. | A19 |
| XS-20 | Which scenarios were run, with what result, and whether an unrestored state remained on the machine | UNKNOWN / NOT ESTABLISHED. The result files of the runner are not in the snapshot. HISTORICAL texts tell of runs in June 2026 before the guard of 18-Jul-2026, and one commit names a residue of CT-133 (IS-077). | CR-U001, CR-S011, CR-S034, CR-S035. | A19 |
| TS-20 | Whether the four scripts were run, and what they showed | UNKNOWN / NOT ESTABLISHED. For the real-order script legacy texts say more than its own head ("NOT recorded here", IS-081): five protective orders accepted on 29-Jul-2026 and orphan orders found later (IS-087), and a card of 05-Aug-2026 that forbids running it (IS-088). They do not say that this script placed the orders. No output of any of the four is in the snapshot. | SC-U001. | A19; A04 (A04-06 stays OPEN) |
| CV-20 | How much of the production code the tests run | UNKNOWN / NOT ESTABLISHED: only a run with a measurement could say it, and nothing is run. | FI-U001. | A19 |

## 13. Conflicts between the intent sources

Six places where the legacy sources differ (AUDIT 15.3). No side is chosen and none is treated as resolved. Whether they get entries of their own is OPEN (R-1, A19-29); each stands with its two sides in the entry of its finding's group.

| ID | The two sides | Finding | Its group and entry |
|---|---|---|---|
| IC-01 | the full run is the whole folder `tests/` (IS-001, IS-003 to IS-006), against two of its folders and "NOT `run_tests.py`" (IS-007) | RU-01 | G1, A19-01 |
| IC-02 | every test must pass (IS-005, IS-020, IS-023), against named failures that are carried and compared (IS-002, IS-012 to IS-014) | RU-03 | G1, A19-01 |
| IC-03 | failure tests before real money (IS-044, IS-045, IS-047), against a start of real trading for which no such result was found (HISTORICAL) | EE-02 | G3, A19-03 |
| IC-04 | scenario 4 answers DUPLICATE (IS-040), against two answers by two rules of the receiver (the test's own text) | EE-03 | G2, A19-02 |
| IC-05 | the catalogue's scenario for a number, against the detailed scenario with the same number (IS-064) | XS-08 | G5, A19-05 |
| IC-06 | "ANYTHING ELSE = fix and re-run before paper" (IS-070, IS-071), against a PASS with two failed invariants that the report explains (IS-079, IS-080) | XS-09 | G5, A19-05 |

## 14. Questions about the intent

The AUDIT needed none to classify a record (AUDIT 15.1).

## 15. Cross-topic handoffs

### 15.1 The inherited items

The STUDY's PI file lists 98 items that the closed topics leave with A19, from A02 to A11, A16 and A17 (STUDY 11). A14 and A20 leave 35 test files without IDs; six of them were read (PI-S005).

- The coverage ledger (section 4) treats the 98 rows one by one: 30 were looked at again in the AUDIT and found right, but for one detail of PI-041 (M-14); the other 68 stay as the STUDY has them.
- Each item keeps its own topic's ID, owner, classification, status and treatment (Document 05, section 5; D-13). None was raised again, contradicted or closed. No test that was read speaks against an owner's finding (PI-S010).
- **The four register entries** whose Owner names A19 were not asked again and stay OPEN: A03-11, A03-46, A04-06, A04-28. TS-04 confirms the case of the replay in A03-11; the proof with real money of A04-06 stays UNKNOWN / NOT ESTABLISHED (TS-20).
- That the crash-test tools can no longer clean the live system was marked in July 2026 for Rama's decision; no answer was found (AUDIT 15.4; XT-35). It concerns only the old system.

### 15.2 What A19's records touch in other topics

From AUDIT 14: topics to which a record's Owner field gives a part. It changes no record of that topic.

| Topic | Records with a part for it |
|---|---|
| A01 | RU-03, UN-06, XT-17, XS-04 |
| A02 | XS-01 |
| A03 | XT-05, XT-06, XT-14, XS-03, XS-05, TS-04 |
| A04 | EE-01, UN-02, UN-03, TS-01, TS-20 |
| A05 | UN-01 |
| A06 | RU-03, UN-01, UN-02, UN-03, UN-07, XT-04, XT-07, XS-05, TS-05, TS-06 |
| A07 | UN-01, TS-03 |
| A09 | EE-03, EE-06, UN-01, UN-02, XT-05, XT-16, XT-17, XS-09, TS-04 |
| A10 | UN-01, UN-02, UN-03, UN-07, XT-07 |
| A11 | RU-03, XT-07, TS-01, TS-02 |
| A12 | RU-03, EE-03, UN-01, UN-03, XT-15, TS-02 |
| A13 | EE-02, EE-06, UN-02, XT-10, XT-16, XT-17, XS-09 |
| A14 | XT-06 |
| A15 | EE-04, XT-09, TS-06 |
| A16 | XS-06 |
| A17 | RU-02, XT-11, XT-13, XS-01, XS-02, XS-04 |

---

## Part C — Rama's decisions

## 16. How the decisions were made

- **Opening (27-Dec-2026, D-80):** A19 after A15, with A18 skipped; the conservative depth of reading; no helpers; xhigh effort while the legacy code is audited and high effort for all other work.
- **STUDY (28-Dec-2026):** committed as DRAFT after ChatGPT's reviews and Rama's approval (`f472021b`).
- **AUDIT (28-Dec-2026):** after ChatGPT's review of its first version Rama chose on a decision card "Read again at xhigh"; Revision 1 was committed as DRAFT after ChatGPT's review and Rama's approval (`d43b78f2`).
- **Issue discussion (28-Dec-2026; step 8):** one combined issue sheet, passed by ChatGPT, no answer preselected. Rama answered: "For all questions: 'OPEN' & For future system: ChatGPT suggestion is accepted (meaning add your suitable suggestion for each questions)". Claude read the answers back; ChatGPT found that the read-back had turned the answer OPEN on R-1 into a decision, Claude corrected it, and Rama confirmed the corrected read-back ("Confirmed"). The registers hold the result (`df114131`). Sheet, reviews and answers are not kept (D-17).
- **Approval of the package (28-Dec-2026, D-81):** after ChatGPT's review of the package (Revision 1: PASS, no required and no minor point) Rama approved it, with option (a) on P1 and P2 (section 22.1). The approval accepts no underlying finding or interpretation and decides no treatment, label, R-1 or R-2: everything in section 19 stays OPEN.

## 17. Rama's statements about the legacy system

None was given on what the old system was meant to do, and none is inferred.

## 18. The treatments: all OPEN

**T3 for all nine groups, with no exception.** All 52 findings stay visible as OPEN. T3 is no agreement to a treatment and no agreement to carry the findings forward: "Do not carry any group or finding forward as an agreed treatment at this stage."

The last column is ChatGPT's suggestion for the new system, word for word from the Open Issues Register. Rama accepts it as an **input for Phase 2 consideration only, NOT APPROVED**; it answers nothing about the old system.

| Group | Findings | Rama's answer | Entry | Input for Phase 2 consideration only, NOT APPROVED (ChatGPT) |
|---|---|---|---|---|
| G1. Which tests must run, and who reads the result | RU-01, RU-02, RU-03, CV-01 | T3, OPEN, no exception | A19-01 | "For the new system, define one authoritative set of checks that must pass before a change can be released. Tie the release decision to the exact version checked. A missing, incomplete or failed result must never be represented as a successful check. Any exception must be explicit, recorded and separately approved. Report test coverage and uncovered areas; test count alone is not evidence." |
| G2. Tests that stay green without having shown anything | UN-01, UN-02, UN-03, EE-03, EE-04, XT-17 | T3, OPEN, no exception | A19-02 | "A test should count as passed only when it executes the behaviour it claims to test and compares the result with an expected outcome. A skipped condition, empty assertion, copied implementation or test-created success must not count as proof. Tests should demonstrate that they can detect a deliberately introduced failure. The old paper/live comparison is historical only; the new system remains Live-only and this suggestion does not introduce paper mode." |
| G3. The way through the whole program is not tested | EE-01, EE-02, UN-04, UN-05, UN-06 | T3, OPEN, no exception | A19-03 | "Phase 2 should examine how to obtain credible evidence across the complete critical workflow, not just isolated functions. Test substitutes should represent the relevant behaviour of the real boundary, including refusal, delay, partial completion and failure where applicable. Tests should exercise the actual assembled application path. Findings owned by other topics remain with those topics; A19 records only what the tests do or fail to demonstrate." |
| G4. Tests that depend on the day or the set-up, and their upkeep | GU-01, EE-05, EE-06, UN-07, UN-08 | T3, OPEN, no exception | A19-04 | "Tests should be repeatable regardless of calendar date, time of day or unrelated machine state. Their clock and working data should be controlled and isolated. Test descriptions and run instructions should agree with the behaviour actually checked. A guard must protect live data without preventing legitimate isolated test work." |
| G5. Crash tests: PASS does not mean that the wanted behaviour was seen | XT-01, XT-02, XT-03, XT-12, XS-07, XS-08, XS-09 | T3, OPEN, no exception | A19-05 | "A crash or failure scenario should be reported as passed only when its intended condition and resulting behaviour have both been verified. Missing, unreadable or unrun scenarios must remain visible as not run or not verified, never silently become “All clear”. Scenario identity and the catalogue used to interpret it should be unambiguous. Historical paper-trading evidence is not a reason to introduce paper mode into the new Live-only system." |
| G6. Crash tests: checkers that cannot see the fault they look for | XT-05, XT-06, XT-07, XT-08, XT-09, XT-13 | T3, OPEN, no exception | A19-06 | "Independent checkers should compare meaningful values and state across reliable sources, rather than repeat the same calculation or accept a query failure as clean. They should state the exact scope checked and what they could not inspect. Time values should be interpreted consistently with their time zone. A checker should be tested against known-good and deliberately faulty cases before its result is relied upon." |
| G7. Crash tests that do not do what they are named for | XT-04, XT-14, XT-15, XT-16, XS-04, XS-05, XS-06 | T3, OPEN, no exception | A19-07 | "A failure scenario should prove that its preconditions were established, the intended failure actually occurred, and the system response was observed. A scenario that skips, times out too early, uses the wrong database or never creates the intended condition must be reported as not run or not demonstrated, not passed." |
| G8. Safeguards around the tests, and cleaning up after them | GU-02, XT-10, XT-11, XS-01, XS-02, XS-03 | T3, OPEN, no exception | A19-08 | "Test and diagnostic tools should be isolated from live services, live data and live trading activity by enforceable controls, not warnings or operator care alone. Any permitted action should have bounded duration and scope. Cleanup should verify restoration, and an incomplete restoration or refused operation must be reported as a failure or unresolved state, never success. Phase 2 must decide the actual safeguards; this is not a design prescription." |
| G9. Scripts that can touch real money or the live system | TS-01, TS-02, TS-03, TS-04, TS-05, TS-06 | T3, OPEN, no exception | A19-09 | "Any script that could affect live trading, broker orders, positions or production services should be examined under strict authorization and safety controls. An uncertain broker response must not be treated as confirmation that no position exists. Read-only work should be demonstrably read-only, and test traffic must not reach the live receiver accidentally. These are safety principles for Phase 2 examination, not approval to reuse or repair legacy scripts." |

---

## Part D — Unresolved items

## 19. The open items: A19-01 to A19-30

The Open Issues Register holds the full text and governs. The same for all thirty:

- **Raised with Rama:** 28-Dec-2026, on the combined issue sheet; answered OPEN; read-back confirmed the same day.
- **Owner:** Rama decides; Claude records.
- **Next action:** none in Phase 1; each changes only by a later decision of Rama's in the Decision Register (D-13).

| Entry | Subject | Question | Impact | Evidence | Status |
|---|---|---|---|---|---|
| A19-01 | G1 | What treatment do the 4 findings of G1 receive: T1 (agree, carry forward as an input for Phase 2), T2 (agree, do not carry forward) or T3 (leave OPEN)? | The findings stay visible as OPEN; no result, label or owner of the AUDIT changes | AUDIT records RU-01, RU-02, RU-03, CV-01 | T3: treatment OPEN |
| A19-02 | G2 | What treatment do the 6 findings of G2 receive: T1 (agree, carry forward as an input for Phase 2), T2 (agree, do not carry forward) or T3 (leave OPEN)? | The findings stay visible as OPEN; no result, label or owner of the AUDIT changes | AUDIT records UN-01, UN-02, UN-03, EE-03, EE-04, XT-17 | T3: treatment OPEN |
| A19-03 | G3 | What treatment do the 5 findings of G3 receive: T1 (agree, carry forward as an input for Phase 2), T2 (agree, do not carry forward) or T3 (leave OPEN)? | The findings stay visible as OPEN; no result, label or owner of the AUDIT changes | AUDIT records EE-01, EE-02, UN-04, UN-05, UN-06 | T3: treatment OPEN |
| A19-04 | G4 | What treatment do the 5 findings of G4 receive: T1 (agree, carry forward as an input for Phase 2), T2 (agree, do not carry forward) or T3 (leave OPEN)? | The findings stay visible as OPEN; no result, label or owner of the AUDIT changes | AUDIT records GU-01, EE-05, EE-06, UN-07, UN-08 | T3: treatment OPEN |
| A19-05 | G5 | What treatment do the 7 findings of G5 receive: T1 (agree, carry forward as an input for Phase 2), T2 (agree, do not carry forward) or T3 (leave OPEN)? | The findings stay visible as OPEN; no result, label or owner of the AUDIT changes | AUDIT records XT-01, XT-02, XT-03, XT-12, XS-07, XS-08, XS-09 | T3: treatment OPEN |
| A19-06 | G6 | What treatment do the 6 findings of G6 receive: T1 (agree, carry forward as an input for Phase 2), T2 (agree, do not carry forward) or T3 (leave OPEN)? | The findings stay visible as OPEN; no result, label or owner of the AUDIT changes | AUDIT records XT-05, XT-06, XT-07, XT-08, XT-09, XT-13 | T3: treatment OPEN |
| A19-07 | G7 | What treatment do the 7 findings of G7 receive: T1 (agree, carry forward as an input for Phase 2), T2 (agree, do not carry forward) or T3 (leave OPEN)? | The findings stay visible as OPEN; no result, label or owner of the AUDIT changes | AUDIT records XT-04, XT-14, XT-15, XT-16, XS-04, XS-05, XS-06 | T3: treatment OPEN |
| A19-08 | G8 | What treatment do the 6 findings of G8 receive: T1 (agree, carry forward as an input for Phase 2), T2 (agree, do not carry forward) or T3 (leave OPEN)? | The findings stay visible as OPEN; no result, label or owner of the AUDIT changes | AUDIT records GU-02, XT-10, XT-11, XS-01, XS-02, XS-03 | T3: treatment OPEN |
| A19-09 | G9 | What treatment do the 6 findings of G9 receive: T1 (agree, carry forward as an input for Phase 2), T2 (agree, do not carry forward) or T3 (leave OPEN)? | The findings stay visible as OPEN; no result, label or owner of the AUDIT changes | AUDIT records TS-01, TS-02, TS-03, TS-04, TS-05, TS-06 | T3: treatment OPEN |
| A19-10 | L-1 | Is the provisional KNOWN DEFECT label of GU-01 accepted, rejected or left OPEN? | The label only; GU-01 stays an ISSUE in any case | AUDIT record GU-01; section 10.1 | OPEN; the label stays provisional |
| A19-11 | L-2 | Is the provisional KNOWN DEFECT label of EE-05 accepted, rejected or left OPEN? | The label only; EE-05 stays an ISSUE in any case | AUDIT record EE-05; section 10.1 | OPEN; the label stays provisional |
| A19-12 | L-3 | Is the provisional KNOWN DEFECT label of XT-02 accepted, rejected or left OPEN? | The label only; XT-02 stays an ISSUE in any case | AUDIT record XT-02; section 10.1 | OPEN; the label stays provisional |
| A19-13 | L-4 | Is the provisional KNOWN DEFECT label of XT-03 accepted, rejected or left OPEN? | The label only; XT-03 stays an ISSUE in any case | AUDIT record XT-03; section 10.1 | OPEN; the label stays provisional |
| A19-14 | L-5 | Is the provisional KNOWN DEFECT label of XT-05 (parts A and G only (G: the look for stuck signals)) accepted, rejected or left OPEN? | The label only; XT-05 stays an ISSUE in any case | AUDIT record XT-05; section 10.1 | OPEN; the label stays provisional |
| A19-15 | L-6 | Is the provisional KNOWN DEFECT label of XT-06 (the time window and the alerts only) accepted, rejected or left OPEN? | The label only; XT-06 stays an ISSUE in any case | AUDIT record XT-06; section 10.1 | OPEN; the label stays provisional |
| A19-16 | L-7 | Is the provisional KNOWN DEFECT label of XT-07 (the given date only) accepted, rejected or left OPEN? | The label only; XT-07 stays an ISSUE in any case | AUDIT record XT-07; section 10.1 | OPEN; the label stays provisional |
| A19-17 | L-8 | Is the provisional KNOWN DEFECT label of XT-09 (the source "logs" only) accepted, rejected or left OPEN? | The label only; XT-09 stays an ISSUE in any case | AUDIT record XT-09; section 10.1 | OPEN; the label stays provisional |
| A19-18 | L-9 | Is the provisional KNOWN DEFECT label of XT-04 accepted, rejected or left OPEN? | The label only; XT-04 stays an ISSUE in any case | AUDIT record XT-04; section 10.1 | OPEN; the label stays provisional |
| A19-19 | L-10 | Is the provisional KNOWN DEFECT label of XT-14 accepted, rejected or left OPEN? | The label only; XT-14 stays an ISSUE in any case | AUDIT record XT-14; section 10.1 | OPEN; the label stays provisional |
| A19-20 | L-11 | Is the provisional KNOWN DEFECT label of XT-15 accepted, rejected or left OPEN? | The label only; XT-15 stays an ISSUE in any case | AUDIT record XT-15; section 10.1 | OPEN; the label stays provisional |
| A19-21 | L-12 | Is the provisional KNOWN DEFECT label of XT-16 accepted, rejected or left OPEN? | The label only; XT-16 stays an ISSUE in any case | AUDIT record XT-16; section 10.1 | OPEN; the label stays provisional |
| A19-22 | L-13 | Is the provisional KNOWN DEFECT label of XS-04 accepted, rejected or left OPEN? | The label only; XS-04 stays an ISSUE in any case | AUDIT record XS-04; section 10.1 | OPEN; the label stays provisional |
| A19-23 | L-14 | Is the provisional KNOWN DEFECT label of XS-05 accepted, rejected or left OPEN? | The label only; XS-05 stays an ISSUE in any case | AUDIT record XS-05; section 10.1 | OPEN; the label stays provisional |
| A19-24 | L-15 | Is the provisional KNOWN DEFECT label of XS-06 accepted, rejected or left OPEN? | The label only; XS-06 stays an ISSUE in any case | AUDIT record XS-06; section 10.1 | OPEN; the label stays provisional |
| A19-25 | L-16 | Is the provisional KNOWN DEFECT label of XT-11 (the exit code of a refusal only) accepted, rejected or left OPEN? | The label only; XT-11 stays an ISSUE in any case | AUDIT record XT-11; section 10.1 | OPEN; the label stays provisional |
| A19-26 | L-17 | Is the provisional KNOWN DEFECT label of XS-01 accepted, rejected or left OPEN? | The label only; XS-01 stays an ISSUE in any case | AUDIT record XS-01; section 10.1 | OPEN; the label stays provisional |
| A19-27 | L-18 | Is the provisional KNOWN DEFECT label of TS-01 (the failed question for the position only) accepted, rejected or left OPEN? | The label only; TS-01 stays an ISSUE in any case | AUDIT record TS-01; section 10.1 | OPEN; the label stays provisional |
| A19-28 | L-19 | Is the provisional KNOWN DEFECT label of TS-03 accepted, rejected or left OPEN? | The label only; TS-03 stays an ISSUE in any case | AUDIT record TS-03; section 10.1 | OPEN; the label stays provisional |
| A19-29 | R-1 | Do the six conflicts IC-01 to IC-06 get entries of their own? | Their visibility only; each stands in the entry of its finding's group | AUDIT 15.3; section 13 | OPEN; no decision made on separate entries |
| A19-30 | R-2 | Was the reason for reading one test of `test_instrument_cache.py`, a file that was only to be listed, enough under D-80 (D2)? | None on a finding, a count or a label; the reading is no permission for more | AUDIT 15.5; coverage ledger, section 2.2 | OPEN; no decision made (OPEN FOR RAMA) |

**Process suggestions for A19-29 and A19-30** (ChatGPT's, word for word from the register; they are no answer of Rama):

| Entry | Subject | Suggestion |
|---|---|---|
| A19-29 | R-1 | "Keep all six conflicts unresolved and visible at their linked AUDIT findings. Do not infer that decisions for A14 or A20 automatically govern A19. Leave the separate-register-entry question OPEN until Rama decides it." |
| A19-30 | R-2 | "Keep the question OPEN. D-80's limits on reading unselected tests remain in force. Do not treat this one narrow read as permission for broader discretionary reading, and do not change findings, counts or labels because of it." |

**Not A19's entries:** the four entries of section 15.1.

## 20. Treatments OPEN

All 52 (section 18; A19-01 to A19-09).

## 21. UNKNOWN items carried forward

The five records of section 12. Four could be settled only by evidence from outside the repository, such as results, logs and output of runs; none is known to survive. The fifth, UN-20, could be narrowed by reading more unit tests, which D-80 (D2) does not provide for. No further action is open in Phase 1.

## 22. Points carried forward

### 22.1 Points put to Rama with the package, decided on 28-Dec-2026 (D-81)

- **P1. The 26 corrections and additions to the STUDY (section 6).** *Options:* (a) the STUDY stays as committed, this record applies them and governs where the two differ, as Rama decided for A12 to A17 and A20; (b) also issue a revised STUDY, which needs another review and changes no finding. *Claude's suggestion:* (a); ChatGPT recommended the same. *Rama's decision:* (a).
- **P2. Closing A19 with everything open.** *Evidence:* the 30 entries A19-01 to A19-30 (all 52 treatments, 19 labels, R-1 and R-2), five UNKNOWN records, six unresolved conflicts, 202 test files that were only listed and 34 that were set aside (D-80). Document 05, section 11.2 allows this when its four conditions hold (section 23.2). *Options:* (a) A19 closes with these items open and visible; (b) A19 stays open until some are settled. *Claude's suggestion:* (a), because Rama left all of them OPEN and nothing more can be established in Phase 1 without a run or a wider reading; ChatGPT recommended the same. *Rama's decision:* (a). Closing resolves none of them.

### 22.2 Other points

- **The unread and set-aside tests.** If Phase 2 wants to use an old test as a source of a wanted behaviour, it must know whether that test was read, only listed, or set aside. A test that asserts a behaviour does not make it right (UN-05).
- **D-07** stays in force until Phase 1 is complete.
- The five technical records (section 7) are not changed; whether an annotation is wanted is a matter for the end of Phase 1.

## 23. Closure position

A19 is approved and not closed. ChatGPT verifies the approval commit; then a separate closure commit follows, and A19 is CLOSED when that commit too has been verified (D-61; D-80, D4).

### 23.1 The conditions of Document 04, section 11

| Condition | Position |
|---|---|
| The investigation is complete | met: 448 files to the depth of D-80 (D2); the six questions answered |
| The audit is complete for every area and flow | met for the depth that Rama approved in D-80; the 202 listed and 34 set-aside files are visibly named (section 2) |
| Every issue raised with Rama, treatment or OPEN status recorded | met: 52 findings, all OPEN (T3) |
| Study and audit are reconciled | met: sections 6 and 9.3 |
| Unknown and open questions are recorded | met: sections 8, 12, 13, 19 and 21 |
| ChatGPT has reviewed every file of the package | met on 28-Dec-2026: this record read in full in the package review; the STUDY, the AUDIT and the ten evidence files, unchanged since, in the reviews of steps 5 and 7 |
| Rama has approved the document and the package | met on 28-Dec-2026 (D-81) |
| Committed and verified; topic status updated | pending: the approval commit and its verification, then the closure commit and its verification |

### 23.2 The conditions of Document 05, section 11.2 (closing with unresolved issues)

| Condition | Position |
|---|---|
| Every issue was raised and discussed with Rama, who explicitly agreed that each unresolved one stays open | A19-01 to A19-30: Rama's answer of 28-Dec-2026 is OPEN for every one of them, listed point by point in the read-back that Rama confirmed. The closure as a whole: point P2, decided (a) on 28-Dec-2026 (D-81) |
| Each is OPEN in the Open Issues Register with question, impact, evidence, owner and next action, and is shown in this record | met: section 19. The six conflicts stand in the entries of their findings; whether they get their own is itself the open entry A19-29 |
| The Topic Completion Register lists them | met at `df114131` |
| Evidence and required coverage are otherwise complete, and no material gap is bypassed | met for the depth of D-80, in Claude's assessment and ChatGPT's package review; the unread and set-aside tests are a limit that Rama approved, not a hidden gap; what is missing is evidence of runs, which the baseline does not hold |

## 24. Evidence index

The files this record was written from, as committed at `df114131`, with the hashes of the topic files as approved (where the hash differs: status line and revision history only; the manifest and the inventory program carry no DRAFT mark and are approved as they stand); hashes by program. Topic files are in this topic's folder, registers in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`.

| File | Lines | SHA-256 at `df114131` | SHA-256 as approved |
|---|---:|---|---|
| `A19_STUDY_2026-12-27.md` | 373 | `8ddd44ca7c23fcd7cb8bb61e9fadd4d14a908e2de84120c69c3754fbd65e554e` | `96b4790f4362218e12b46ef64624b5d021091f322b3508a847cc70ecba9b018f` |
| `A19_AUDIT_2026-12-28.md` | 1,261 | `07139a4aef3a126ee209830152795fa9e732e30b8f9b149ba617dc25b66b61fe` | `e3aa0e6d1c7a223c7ee1f399c40d861d3f25d7ce33af36035aa4005bfa99d951` |
| `evidence/A19_CRASH_TEST_TOOLS_AND_SCENARIOS_2026-12-27.md` | 122 | `2c83d352e0de3d3030f8a516891a4eb0f1b7aa2134cbc865ac63bca6bcea240d` | `6529e24aeea214f433ddc361532cfb15b151c29abeca914e9257bdaa05c310b3` |
| `evidence/A19_INHERITED_ITEMS_2026-12-27.md` | 195 | `7cf4cdd3e7a5c3b59798945498cc0efaa4e5790ab77d368031a16b304bb08a2b` | `3d2d295677bd87b96ef5dac74f5e905c9ca3c2a7be364050a14a067f90f8469e` |
| `evidence/A19_INVENTORY_PROGRAM_2026-12-27.txt` | 395 | `b737a1ef39c43075b5636174625aaba967ea5a21e316d8350ef2c837a8fd8041` | unchanged |
| `evidence/A19_MANIFEST_TWELVE_AREAS_2026-12-27.md` | 424 | `b371ea2e6983cee7a41c6c5cf78ff83bdb42b710022e156309c24f9a3402b55c` | unchanged |
| `evidence/A19_RUNNER_SETUP_SCRIPTS_AND_INTEGRATION_TESTS_2026-12-27.md` | 91 | `d13849ad4c2f198c76741402232a8d17a550ad259cdccacce4630c42cd5c0406` | `f990aa53b998c2a7176791553b2e6307dec4917ac251a13d8b4c6bee6b94645e` |
| `evidence/A19_SOURCE_INVENTORY_AND_COVERAGE_LEDGER_2026-12-27.md` | 610 | `b83bbca495b118735b42fb63f3416f704c0fdb0d7ea0e1e337e11ca4063c761e` | `f8cb6c9f90b3afcb2df921b5904d6923ca28a04d3ae6f487cc89239e5c7112a2` |
| `evidence/A19_TEST_FUNCTIONS_BY_FILE_2026-12-27.md` | 2,242 | `fe16deb2aaacee73a482dec53863c8d42d9f98eb7533e10aae82f168e2538d6f` | `89909049b3e6abe9e3f7792159ae41f073dc2bfa995a728f05897d79a13f87af` |
| `evidence/A19_UNIT_TESTS_READ_AND_COMPARISON_WITH_FINDINGS_2026-12-27.md` | 391 | `85d9b12b41945792422c7cb4f056c94d4efde97f2e9b3c80b4d356d6415a3c0c` | `f2d2d32e75361e7596fac14b17ff09874596633e14d322770b7c6bfbce47721c` |
| `evidence/A19_AUDIT_COVERAGE_LEDGER_2026-12-28.md` | 702 | `35deaa40021f33c0c6070da1ca9bf2a5199984502c0e1648ac7842487e6fa9bb` | `3d6601fd451c1a4e4828942cdb1e2fe4c90bff2d084a1a0c6d955c6f298e8929` |
| `evidence/A19_AUDIT_INTENT_SOURCES_2026-12-28.md` | 115 | `22805a45c8ccd7298ea131b170aea275dc70ce858cc97cbcdb56d262d29b7cc1` | `0934f7e3102843230d4e2617298c917e8d50c6ec88b74d6ed063d0747c4a6f14` |
| `AUDIT_FINDINGS_REGISTER_2026-11-06.md` | 3,092 | `2055e4f1a6952cfdf74e03216eaa62da0cb2f02ea4311ad67aaa57c954794cbc` | – |
| `DECISION_REGISTER_2026-11-04.md` | 1,129 | `807e04469b25d56ff4bd131c5776dc8be62e90cd1930b315e1f5caef845ea27b` | – |
| `OPEN_ISSUES_REGISTER_2026-11-05.md` | 9,619 | `cd0cf3d646dad55c979926e3a277b312354dd62b7ae9e7584697c31d1e520468` | – |
| `TOPIC_COMPLETION_REGISTER_2026-11-04.md` | 390 | `eddf45c777255746b69fa4166bd7767cc650675894a58d382bee18ee4929b8d8` | – |

| Baseline | Commit |
|---|---|
| trading-system-prod-snapshot, branch `main` | `970aabf3c78d777d9d34549e021f7c8e756c7bdb` |
| algocore_system, branch `main` | `df1141315fcbb0733521be1c37a3f0d110cbb632` |
