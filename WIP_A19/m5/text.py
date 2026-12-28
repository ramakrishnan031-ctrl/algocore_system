"""text.py : hand-written text of the A19 RECONCILED TOPIC RECORD. {NAME} marks are filled by build.py."""
HEAD = '''# A19 — RECONCILED TOPIC RECORD: Testing, test infrastructure and validation

**Status:** DRAFT — the RECONCILED TOPIC RECORD of topic A19 (Document 04, section 4, steps 9 and 10; D-80, M5). Prepared for ChatGPT's review of the topic package and for Rama's decision; not approved.
**Date:** 2026-12-28
**Revision history:** First version, 2026-12-28: written by Claude (Claude Opus 5.6) from the STUDY, the AUDIT, their evidence files and the registers as committed at `df114131` and, for section 7, from the five existing legacy technical records and the baseline lines that they describe. The tables of sections 8, 9.2, 10 to 13, 15.2, 18, 19 and 24 are made by program from the committed files. Revision 1, 2026-12-28: after ChatGPT's package review, the bullet on `ops_dashboard/tests/` in section 2; nothing else.
**Purpose and scope:** The authoritative topic document of A19 (Document 07, section 5; D-25). It joins the STUDY and the AUDIT and keeps apart the study findings (Part A), the audit conclusions (Part B), Rama's decisions (Part C) and the unresolved items (Part D). It applies the AUDIT's corrections to the STUDY, records the check of the existing technical records (Document 08, section 9) and carries every open item with the fields of Document 05, section 11.2. It adds no finding and changes no result, classification, severity word, label, count, ID, owner, treatment or status. **The depth of reading is that of D-80: of the 354 unit test files 65 were read in full, 30 in part and 24 at single places; 201 are only listed, and 34 are set aside and not opened (section 2).** The record describes the legacy system; it repairs nothing and is no V2 design.
**Sources:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (the baseline; D-21), through `A19_STUDY_2026-12-27.md` (Revision 2, committed at `f472021b`; passed by ChatGPT's step-5 review), `A19_AUDIT_2026-12-28.md` (Revision 1, committed at `d43b78f2`; passed by ChatGPT's step-7 review) and the ten evidence files of this topic (section 24), all DRAFT; the Audit Findings Register, the Open Issues Register, the Decision Register and the Topic Completion Register as committed at `df114131`.
**Related documents:** Documents 04, 05, 06 (section 4.2), 07, 08 and 10; the Master System Investigation Index, entry A19 and Appendix A; the Decision Register, D-07, D-12, D-13, D-17, D-21, D-23 to D-25, D-28, D-61, D-77, D-79 and D-80; the RECONCILED TOPIC RECORDS and AUDITs of A01 to A17 and A20 (section 15); the five existing legacy technical records (section 7).

## 1. How to read this record

### 1.1 Parts and labels

- **Part A, study findings (reconciled):** what the tests, tools, scenarios and scripts at the baseline say and do, from the STUDY, with the AUDIT's corrections and additions applied and marked "[refined: ...]". The STUDY stays as committed; where it and this record differ, this record governs (put to Rama as point P1, section 22.1).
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

The STUDY's files are unchanged. No other statement of the STUDY that the AUDIT compared was found to be wrong; what was compared stands in the coverage ledger (AUDIT 13).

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

{T_U}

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

{T_TOT}

The 19 provisional KNOWN DEFECTs are among the 52 ISSUE records.

### 9.3 Step 9: the reconciliation checks

Document 04, section 4, step 9. On 28-Dec-2026 Claude checked by program that the STUDY, the AUDIT, their evidence files and the registers agree, reading only what is committed at `df114131`. All checks passed; {N_MUT} deliberate errors were each detected. The scripts are working material (D-17).

{T_S9}

## 10. KNOWN DEFECTs

**The rule** (the A01 AUDIT's, section 1.6; AUDIT 1.5). A record is a KNOWN DEFECT only when all four hold: (a) the code has a mechanism for the case; (b) it fails for certain whenever the case occurs; (c) the code or a source says that it handles the case, and the case can arise under the documented set-up; (d) the outcome contradicts every source found. For A19 "the code" is the test, tool, scenario or script itself.

### 10.1 Given: 19, provisional; every label is OPEN

"Provisional" says nothing about whether the case ever occurred. Rama left all 19 labels OPEN, so none is final. Each record is an ISSUE in any case. In six records the label stands for a named part only and says nothing about the other parts.

{T_KD}

### 10.2 Contested: none

### 10.3 Considered and not given: 33

Each of the other ISSUE records names the condition that fails.

## 11. The 52 ISSUEs by unit

Finding, result, severity text and owner are the AUDIT's words. None establishes that the case occurred. The treatment of every row is OPEN (T3; section 18); "Open" names the register entries that bear on it.

{T_ISS}

**Findings that belong together** (AUDIT 12; INTERPRETATION, no further finding): a check that cannot fail, or passes without having looked (UN-01, UN-02, UN-03, EE-03, EE-04, XT-01, XT-05, XT-06, XT-14 for its health line, XT-17, XS-07, UN-07 for the test of the repeated signal); PASS stands for something else than "the wanted behaviour was seen" (XT-01, XT-02, XT-12, XS-07, XS-09, TS-02); a test whose own steps keep it from the program under test (EE-05, XT-04, XT-15, XT-16, XS-04, XS-05, XS-06, GU-01); a part that works by itself and is not shown to be connected (UN-06, UN-02 for the daily loss, EE-01, CV-01); a safeguard with a way round it (GU-02, XS-01, XS-02, XS-03, XT-10, XT-11, TS-01, TS-05, TS-06); two texts with two rules (RU-01, RU-03, XS-08, XS-09, EE-02).

**The 40 MATCH records** stand in the AUDIT (sections 4.2 to 11.2) and are not entered in the Audit Findings Register: {MATCH}.

## 12. The UNKNOWN / NOT ESTABLISHED records

Five, without treatment. They are in the Audit Findings Register.

{T_UNK}

## 13. Conflicts between the intent sources

Six places where the legacy sources differ (AUDIT 15.3). No side is chosen and none is treated as resolved. Whether they get entries of their own is OPEN (R-1, A19-29); each stands with its two sides in the entry of its finding's group.

{T_IC}

## 14. Questions about the intent

The AUDIT needed none to classify a record (AUDIT 15.1).

## 15. Cross-topic handoffs

### 15.1 The inherited items

The STUDY's PI file lists 98 items that the closed topics leave with A19, from A02 to A11, A16 and A17 (STUDY 11). A14 and A20 leave 35 test files without IDs; six of them were read (PI-S005).

- The coverage ledger (section 4) treats the 98 rows one by one: 30 were looked at again in the AUDIT and found right, but for one detail of PI-041 (M-14); the other 68 stay as the STUDY has them.
- Each item keeps its own topic's ID, owner, classification, status and treatment (Document 05, section 5; D-13). None was raised again, contradicted or closed. No test that was read speaks against an owner's finding (PI-S010).
- **The four register entries** whose Owner names A19 were not asked again and stay OPEN: {INH}. TS-04 confirms the case of the replay in A03-11; the proof with real money of A04-06 stays UNKNOWN / NOT ESTABLISHED (TS-20).
- That the crash-test tools can no longer clean the live system was marked in July 2026 for Rama's decision; no answer was found (AUDIT 15.4; XT-35). It concerns only the old system.

### 15.2 What A19's records touch in other topics

From AUDIT 14: topics to which a record's Owner field gives a part. It changes no record of that topic.

{T_OWN}

---

## Part C — Rama's decisions

## 16. How the decisions were made

- **Opening (27-Dec-2026, D-80):** A19 after A15, with A18 skipped; the conservative depth of reading; no helpers; xhigh effort while the legacy code is audited and high effort for all other work.
- **STUDY (28-Dec-2026):** committed as DRAFT after ChatGPT's reviews and Rama's approval (`f472021b`).
- **AUDIT (28-Dec-2026):** after ChatGPT's review of its first version Rama chose on a decision card "Read again at xhigh"; Revision 1 was committed as DRAFT after ChatGPT's review and Rama's approval (`d43b78f2`).
- **Issue discussion (28-Dec-2026; step 8):** one combined issue sheet, passed by ChatGPT, no answer preselected. Rama answered: "For all questions: 'OPEN' & For future system: ChatGPT suggestion is accepted (meaning add your suitable suggestion for each questions)". Claude read the answers back; ChatGPT found that the read-back had turned the answer OPEN on R-1 into a decision, Claude corrected it, and Rama confirmed the corrected read-back ("Confirmed"). The registers hold the result (`df114131`). Sheet, reviews and answers are not kept (D-17).

## 17. Rama's statements about the legacy system

None was given on what the old system was meant to do, and none is inferred.

## 18. The treatments: all OPEN

**T3 for all nine groups, with no exception.** All 52 findings stay visible as OPEN. T3 is no agreement to a treatment and no agreement to carry the findings forward: "Do not carry any group or finding forward as an agreed treatment at this stage."

The last column is ChatGPT's suggestion for the new system, word for word from the Open Issues Register. Rama accepts it as an **input for Phase 2 consideration only, NOT APPROVED**; it answers nothing about the old system.

{T_TR}

---

## Part D — Unresolved items

## 19. The open items: A19-01 to A19-30

The Open Issues Register holds the full text and governs. The same for all thirty:

- **Raised with Rama:** 28-Dec-2026, on the combined issue sheet; answered OPEN; read-back confirmed the same day.
- **Owner:** Rama decides; Claude records.
- **Next action:** none in Phase 1; each changes only by a later decision of Rama's in the Decision Register (D-13).

{T_OPEN}

**Process suggestions for A19-29 and A19-30** (ChatGPT's, word for word from the register; they are no answer of Rama):

{T_REC}

**Not A19's entries:** the four entries of section 15.1.

## 20. Treatments OPEN

All 52 (section 18; A19-01 to A19-09).

## 21. UNKNOWN items carried forward

The five records of section 12. Four could be settled only by evidence from outside the repository, such as results, logs and output of runs; none is known to survive. The fifth, UN-20, could be narrowed by reading more unit tests, which D-80 (D2) does not provide for. No further action is open in Phase 1.

## 22. Points carried forward

### 22.1 Points put to Rama with the package

- **P1. The 26 corrections and additions to the STUDY (section 6).** *Options:* (a) the STUDY stays as committed, this record applies them and governs where the two differ, as Rama decided for A12 to A17 and A20; (b) also issue a revised STUDY, which needs another review and changes no finding. *Claude's suggestion:* (a). *Rama's decision:* OPEN FOR RAMA.
- **P2. Closing A19 with everything open.** *Evidence:* the 30 entries A19-01 to A19-30 (all 52 treatments, 19 labels, R-1 and R-2), five UNKNOWN records, six unresolved conflicts, 202 test files that were only listed and 34 that were set aside (D-80). Document 05, section 11.2 allows this when its four conditions hold (section 23.2). *Options:* (a) A19 closes with these items open and visible; (b) A19 stays open until some are settled. *Claude's suggestion:* (a), because Rama left all of them OPEN and nothing more can be established in Phase 1 without a run or a wider reading. *Rama's decision:* OPEN FOR RAMA.

### 22.2 Other points

- **The unread and set-aside tests.** If Phase 2 wants to use an old test as a source of a wanted behaviour, it must know whether that test was read, only listed, or set aside. A test that asserts a behaviour does not make it right (UN-05).
- **D-07** stays in force until Phase 1 is complete.
- The five technical records (section 7) are not changed; whether an annotation is wanted is a matter for the end of Phase 1.

## 23. Closure position

A19 is not closed. After Rama's approval of the package, the approval commit is verified by ChatGPT; then a separate closure commit follows, and A19 is CLOSED when that commit too has been verified (D-61; D-80, D4).

### 23.1 The conditions of Document 04, section 11

| Condition | Position |
|---|---|
| The investigation is complete | met: 448 files to the depth of D-80 (D2); the six questions answered |
| The audit is complete for every area and flow | met for the depth that Rama approved in D-80; the 202 listed and 34 set-aside files are visibly named (section 2) |
| Every issue raised with Rama, treatment or OPEN status recorded | met: 52 findings, all OPEN (T3) |
| Study and audit are reconciled | met: sections 6 and 9.3 |
| Unknown and open questions are recorded | met: sections 8, 12, 13, 19 and 21 |
| ChatGPT has reviewed every file of the package | pending |
| Rama has approved the document and the package | pending |
| Committed and verified; topic status updated | pending |

### 23.2 The conditions of Document 05, section 11.2 (closing with unresolved issues)

| Condition | Position |
|---|---|
| Every issue was raised and discussed with Rama, who explicitly agreed that each unresolved one stays open | A19-01 to A19-30: Rama's answer of 28-Dec-2026 is OPEN for every one of them, listed point by point in the read-back that Rama confirmed. The closure as a whole: point P2, OPEN FOR RAMA |
| Each is OPEN in the Open Issues Register with question, impact, evidence, owner and next action, and is shown in this record | met: section 19. The six conflicts stand in the entries of their findings; whether they get their own is itself the open entry A19-29 |
| The Topic Completion Register lists them | met at `df114131` |
| Evidence and required coverage are otherwise complete, and no material gap is bypassed | for ChatGPT's review. Claude's assessment: met for the depth of D-80; the unread and set-aside tests are a limit that Rama approved, not a hidden gap; what is missing is evidence of runs, which the baseline does not hold |

## 24. Evidence index

The files this record was written from, as committed at `df114131`; hashes by program. Topic files are in this topic's folder, registers in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`.

{T_HASH}

| Baseline | Commit |
|---|---|
| trading-system-prod-snapshot, branch `main` | `970aabf3c78d777d9d34549e021f7c8e756c7bdb` |
| algocore_system, branch `main` | `df1141315fcbb0733521be1c37a3f0d110cbb632` |
'''
