# A19 — STUDY: Testing, test infrastructure and validation

**Status:** @@STATUS@@
**Date:** 2026-12-27
**Revision history:** First version, 2026-12-27: written by Claude from its own static reading of the baseline and the eight evidence files (section 15.3), after the A19 opening commit was verified (D-80; section 1.4). Revision 1, 2026-12-28: corrected after ChatGPT's review of the first version (section 1.5). Revision 2, 2026-12-28: after ChatGPT's review of Revision 1, the statement on the tests of A14 and A20 corrected (section 1.5).
**Purpose and scope:** The factual study of how the legacy system was tested, at the fixed baseline: the runner and its set-up, four scripts, the integration tests, the crash-test tools and scenarios, and a chosen part of the unit tests. It holds the complete list of A19's files with what was read of each, the comparison of the chosen tests with 121 recorded findings, and A19's side of the items that other topics leave with it. It answers the six questions of the investigation direction (section 1.8). It classifies nothing as ISSUE, MATCH or KNOWN DEFECT: the comparison with intent is the AUDIT's (Document 04, step 6).
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21; written `970aabf3`), read on 27-Dec-2026 as text (the inventory was made again on 28-Dec-2026), from the local read-only clone and from a plain copy without the excluded files, with a reader that masks identifiers, text searches, counting programs and read-only `git` commands. Nothing in it was written, run, imported, tested or installed, and no broker, machine, network, messaging, mail, model or other service was contacted. `config/accounts.csv`, `.env*`, `*.local.yaml`, `*token*.json` and `docs/web_claude/05_deployment/step2_cleanup_env_files.txt` were not opened and not searched (D-07). Project records: algocore_system `main` at `55ceb355571d9b3d40ceae3d9f228ae2e90c1375`, read only.
**Related documents:** Documents 02, 04, 05, 06 (section 4.2), 07 and 08; the Master System Investigation Index, entry A19 and Appendix A; the Decision Register, D-07, D-12, D-13, D-17, D-21, D-25, D-28, D-61, D-76, D-77, D-79 and D-80; the RECONCILED TOPIC RECORDS and AUDITs of A01 to A17 and A20; the Open Issues Register; the Audit Findings Register; the eight evidence files of section 15.3.

Statement IDs: the letters name the evidence file: RN, SC and IT (runner, scripts, integration tests), CR (crash tests), UT and TF (unit tests and the comparison), FI (inventory and ledger), PI (inherited items). The same IDs carry into the AUDIT and the RECONCILED TOPIC RECORD. IDs leave gaps. S marks a statement, U an UNKNOWN, P a point for the AUDIT. Line references stand in the evidence files.

Words used: a "test" is one test function; "real" means the old system's own class or function is called; a "stand-in" is anything that takes its place (a mock, a stub, a hand-made class, a simulated broker); the "wired system" is the set of real parts that the integration tests connect; to "show" a finding means that a test would fail while the reported behaviour is in the code; "inferred from the name" means that the test was not opened.

## 1. Purpose, scope, exclusions, baseline and method

### 1.1 Purpose and scope

The 448 files that the index gives to A19: 145,134 lines (section 3). D-80 sets a conservative depth: everything is listed by program; the runner, the set-up, the scripts, the integration tests and the crash tests are read in full; of the 354 unit test files a part is read, chosen by a rule fixed beforehand.

### 1.2 Exclusions and boundaries

- `ops_dashboard/tests/` (49 files, 20,153 lines) is excluded from A19 (D-80, D3). It is in no count of this STUDY.
- A18 is skipped (D-79). Its tests, and the tests of the parts that D-77 sets aside, are listed by file and test name and are not used: 34 unit test files with 601 test functions (FI-S005; FI file, section 5). Nothing of their contents stands in a count or a statement of this STUDY. For two deviations see section 1.5.
- The tested parts, their behaviour and the findings on them stay with their topics (section 12). A19 owns the tests, the tools and what they can and cannot show.
- Synthesis items S1 to S5 and the design of the new system, its tests included, are not part of this STUDY.

### 1.3 Fixed baseline

trading-system-prod-snapshot at `970aabf3` (D-21), a commit of 11-Sep-2026. It holds no result file of a test run, no log of one, and no measurement of coverage.

### 1.4 Method

1. Inventory: a program lists the 448 files. It takes the files that D-07 prohibits out of the list before it loads anything (FI-S006); of the 34 set-aside files it takes file name, lines and test names only (FI-S005); of the other Python files it reads the syntax tree without importing them (FI-S001 to S004). The program is kept as evidence.
2. Manifest: before the text of any selected unit test was read, twelve areas of critical paths were fixed with their findings and tests, on 27-Dec-2026 at 19:01 IST. For each area it takes every finding labelled KNOWN DEFECT, given or contested, and at most five of the most serious ISSUE findings. What the limit of five leaves out is listed there by ID. The text was fixed in the commit `4843813840f94fc58b18f43ec10909807eb1fb3b` of the working branch `wip/a19-topic`. The copy in `evidence/` differs from it by one hyphen in each of three class names (`TestBl12-OrderStatusEventPipeline`, `TestBl7c-OrderPlacerTrackingWiring`, `TestFix016-Fix017OrderStatusChanged`; eleven places), because the project's validator takes a word of 32 or more letters and digits for a key; without these hyphens its SHA-256 is that of the fixed text: `c15794f30ee259e11b475eede55753f8846b4074433dcea8063abcf565a57212`.
3. Reading: groups 1 to 5 and 8 in full; of the unit tests, the files and functions of the manifest with their helpers.
4. Comparison: for each finding, whether a read test would fail with the reported behaviour in the code, and if not, why (section 9).
5. Inherited items: single places in 24 further test files, read for the items that name A19 and for the tests that were known to fail; the reason stands in the ledger. Searches for a name over the test files leave the set-aside files out.

All counts are the output of Claude's own programs of 27 and 28-Dec-2026. Nobody has reproduced them.

### 1.5 No independent helper checked this STUDY; two deviations; Revisions 1 and 2

D-80 (D4) has Claude work alone. No independent helper has checked this STUDY or its evidence files. Claude's own separate pass: @@CHECK@@

Deviations from D-80 (D3), which allows names only for the tests of the set-aside parts:

1. Two test files of parts set aside by D-77 (`test_fix133_trade_journal.py`, 5 tests; `test_gemini_premarket_brief.py`, 25 tests) had come into the manifest and were read. They were taken out before the evidence was finished: they count as names only, and nothing rests on them (UT-S020).
2. The first version of the inventory program had parsed all set-aside test files like the others, and their figures stood in the totals. ChatGPT's review found this. Since Revision 1 only their file and test names are taken, the earlier output is discarded, and every figure that rests on the contents of test files was made again without them (FI-S005, S007).

Revision 1 also puts the filter of D-07 before the loading of any file. No file of D-07 had been loaded: of the three such paths in the baseline none belongs to A19 (FI-S006, S007). What changed in this STUDY are figures of the whole suite in sections 3, 4, 7 and 10, and the words on the set-aside files. The comparison with the 121 findings, the files read and the points for the AUDIT are the same: no set-aside file had been used for them. Four statements that rest on a search for a name over the test files (TF-029, TF-082, TF-113, TF-117) were searched again without the set-aside files, with the same result.

Revision 2 corrects one wrong statement. The PI file (PI-S005) had said that none of the tests that A14 and A20 leave to A19 were read, while the manifest, the ledger and the UT file show that some were. They were read as D-80 (D2 and A2) provides. The statement and the sentence on it in section 11 now say which. Nothing else changed: no figure, no comparison, no file read.

### 1.6 Runtime evidence limit

No test was run. A test in the repository is a declaration: that it was run, that it passed, and that anybody acted on the result is UNKNOWN / NOT ESTABLISHED (Document 06, section 4.2). Legacy texts about runs are HISTORICAL. That a test "would" fail or pass is INTERPRETATION from reading.

### 1.7 Labels

FACT (read in the files), INTERPRETATION (a reading of facts, with its basis), UNKNOWN / NOT ESTABLISHED, HISTORICAL (a legacy text's claim about the past or the machine), OPEN QUESTION. The class of a finding is quoted from its approved record.

### 1.8 Where the direction's questions are answered

| Question (shortened) | Section | Main statements |
|---|---|---|
| 1 How tests are found, selected and configured; what the runner, requirements, fixtures and tools do | 4, 5, 8 | RN-S001 to S016; SC-S001 to S011; CR-S001 to S014, CR-T01 to T31 |
| 2 What integration and targeted unit tests assert about the critical paths | 6 | IT-S010 to S023; UT-F001 to F094 |
| 3 Which tests run real code, and which only stand-ins | 7 | IT-S001 to S007; UT-S012, S018, S019; FI-S014 |
| 4 Would the tests have shown the known defects and the serious issues | 9 | UT-S001 to S011, TF-001 to TF-121 |
| 5 Skipped, expected to fail, stale, doubled, unreachable, without a real check, naming what is gone | 10 | FI-S011 to S017; UT-S013 to S016; RN-S009; CR-S020 |
| 6 What can and cannot be established without a run | 13 | all U statements |

### 1.9 Security restriction

D-07 is in force. No credential file was opened, no credential value was looked for or written down. Settings, accounts and addresses appear by name, place and purpose only. Some test and tool files hold sample account identifiers, a sample secret and a machine path; they are named by type and place in the evidence or left out.

## 2. A19 in brief

- FACT: the suite is large: 5,896 test functions, 5,752 of them unit tests, beside 14 integration files, 31 crash scenarios and their tools (section 3). It is not a list of empty tests: many use the real store, the real money manager and the real reconciler (section 7).
- FACT: no committed job, hook or build service runs the tests, and no measurement of coverage exists (RN-S003, RN-S006). HISTORICAL: they were run by hand before a push, without the crash-test folder, and nine failing tests were the normal state in August 2026 (RN-S007, S008).
- INTERPRETATION: by reading, seven of these nine must fail at the baseline: one because it does its work, two because they are out of date, four because a bare stand-in breaks the code under test (RN-S009).
- INTERPRETATION: none of the 121 findings compared would have made one of the read tests fail. For 18 of them a test asserts the reported behaviour as right (section 9). This says where the tests were blind; it does not say that they found nothing, because a fault that they had shown would have been repaired and is no finding.
- INTERPRETATION: the most frequent reasons are that the case was not built (54) and that a stand-in or a ready-made value stood where the fault lies (17). A smaller group are findings of wiring: a part is tested by itself, but the program does not call it (10). HISTORICAL: the old project had seen this itself and wrote it into its rules (RN-S016).
- FACT: the integration tests connect most of the entry path with real classes, but not the live side of the broker adapter, not the polling of orders, no partial fill of an entry, no delivery trade with money, and not `main.py` (IT-S004, S006).
- FACT: the crash scenarios do not check what they say: the runner prints their 82 assertions in a dry run and never evaluates them; PASS means that the commands ran (CR-S002, S003).
- FACT: some scenarios stop the service, rename the main configuration, shift the clock or drop a table on the running system, and 22 of the 29 restoring steps are passed over without a message (CR-S006, S012).
- INTERPRETATION: the script that sends real orders can remove the protection of a position after a failed answer from the broker, against its own text (SC-S008).
- FACT: since July 2026 four guards keep a test run away from the real database, the network, the real logs and the real alert folder; before, tests had sent real messages (HISTORICAL; RN-S010, S011).
- UNKNOWN / NOT ESTABLISHED: whether an unread test would show one of the findings, what the tests cover in all, and which tests passed at the baseline (section 13).

## 3. The files of A19

FACT (FI-S001, FI file sections 2 to 4):

| Group | Files | Lines | Test functions | Cases, where countable, without the set-aside files |
|---|---|---|---|---|
| 1 Runner, requirements, shared set-up | 5 | 1,137 | 0 | 0 |
| 2 A19 scripts | 4 | 1,194 | 0 | 0 |
| 3 Crash-test tools | 33 | 6,810 | 24 | 27 |
| 4 Crash-test scenarios | 31 | 1,666 | 0 | 0 |
| 5 Integration tests | 15 | 6,163 | 103 | 105 |
| 6 Unit tests | 354 | 127,909 | 5,752 | 5,333 |
| 7 `tests/core/` | 1 | 238 | 17 | 17 |
| 8 Data files | 5 | 17 | 0 | 0 |
| **All** | 448 | 145,134 | 5,896 | 5,482 |

What was read (FI-S020):

| Group | Full | In part | Places | Listed | Names only |
|---|---|---|---|---|---|
| 1 Runner, requirements, shared set-up | 5 | 0 | 0 | 0 | 0 |
| 2 A19 scripts | 4 | 0 | 0 | 0 | 0 |
| 3 Crash-test tools | 33 | 0 | 0 | 0 | 0 |
| 4 Crash-test scenarios | 31 | 0 | 0 | 0 | 0 |
| 5 Integration tests | 15 | 0 | 0 | 0 | 0 |
| 6 Unit tests | 65 | 30 | 24 | 201 | 34 |
| 7 `tests/core/` | 0 | 0 | 0 | 1 | 0 |
| 8 Data files | 5 | 0 | 0 | 0 | 0 |
| **All** | 158 | 30 | 24 | 202 | 34 |

- FACT: "In part" means the test functions named in the manifest with their helpers; "Places" means single places read for an inherited item or for a test known to fail. The ledger of the FI file has one line for every file.
- FACT: of the unit tests, 94 files with 1,162 test functions carry the comparison of section 9; one more file was read in full for an inherited item (`test_fix065_market_hours_guard.py`).
- INTERPRETATION: what is said of the read tests holds for them only. They are about a fifth of the unit test functions and were chosen for the critical paths, so they are no sample of the rest.
- FACT: of the 197 production Python files outside A18, D-77 and the old dashboard, 24 are named in an import, a patch or a path by no test file of A19, the set-aside files not counted; 13 of them are more than package markers (FI-S018, with its limits).
- FACT: 34 unit test files are set aside; of them the names of the files and tests are listed and nothing else (FI-S005, S019). Figures on the contents of tests in this STUDY are figures of the other files.

## 4. How the tests are found, configured and run (question 1)

- FACT: `run_tests.py` calls pytest with the folder `tests/` and with the output of reasons switched off (RN-S001). It covers unit, core, integration and the pytest files of the crash-test folder (RN-S002).
- FACT: there is no pytest configuration, so pytest's own naming rules decide what is a test (RN-S003). No group of tests can be chosen by a mark; a selection is possible by folder, file or name only.
- FACT: the development requirements pin pytest and its coverage plug-in to exact versions (RN-S004). No committed program calls the coverage plug-in (RN-S003).
- FACT: no committed job, unit file or hook runs the tests; the committed pre-commit hook searches for secrets and renews the job list (RN-S003, S006).
- HISTORICAL: the working rule was `pytest tests/unit tests/integration -q` by hand before a push, and a comparison of the names of the failing tests before and after a change (RN-S007, S008). INTERPRETATION: under this rule the 24 test functions in `tests/crash_test/` and the 17 in `tests/core/` were not part of the regular run.
- HISTORICAL: the result also depended on files outside the repository: without the list of instruments 26 more tests failed (RN-S015).
- FACT: the baseline holds 5,896 test functions, 601 of them in the set-aside files. The other 5,295 make 5,482 cases where the parameter lists can be counted (FI-S010; 28 lists are calculated, FI-S003).

## 5. The guards around a test run (question 1)

- FACT: four guards of `tests/conftest.py` are active in every test: no database in the real folder, no connection to other machines, no writing to the real logs and reports, no alert file in the real folder (RN-S010).
- HISTORICAL: the comments give the reasons: test alerts sent by mail, false "market is closed" messages to the operator on about 50 days, a holiday marker written by a test run, and a test database path that is the live database on the machine (RN-S011).
- INTERPRETATION: the guards work inside the test's own process while a test runs; a second process, code that runs while tests are collected, and a few ways of writing are outside them (RN-S012). The folder `config/` has no guard (RN-S013).
- FACT: the guards have tests of their own, all read (area 12: UT-F090 to F093). One of them opens and deletes a probe file in the real `data_store` folder by design (UT-F091).
- FACT: a small store on the real table definitions is offered to tests, because hand-made tables had hidden wrong column names (RN-S014).

## 6. What the tests assert about the critical paths (question 2)

FACT, from the files read; the remarks on what is not asked are the short form of the TF rows.

| Area | Read | What is really asserted | What the read tests do not ask |
|---|---|---|---|
| 1 Orders and order states | 9 files, 132 tests | an entry failure releases the money; fills become trades; exits are placed after a fill with the right side and type; retries at error 429; a timeout is cancelled | an order that is reloaded and already finished at the broker; a refused cancel of a partly filled order; a fill reported on the last row only |
| 2 Reconciliation | 7 files, 105 tests | a position closed by hand, partial closes, a missing stop, doubled exits and over-selling are found and treated; money, ledger and trade agree after a lost answer | delivery positions protected by a GTT or held as holdings; the product of an over-sold position; repeated flattening under a kill |
| 3 Capital, sizing, limits | 13 files, 164 tests | reserve, commit, release and the replay after a restart; the limits on positions, trades, loss and sector; several threads at one limit | intraday and delivery meeting at one limit; a reservation without a trade row beside another; a restart after a partial close; prices that are no number |
| 4 Protection and exits | 9 files, 79 tests | a lost target is placed again; no second exit; GTT adoption; prices on the tick | a second placement that fails; errors of another class; a kill while protection is being placed |
| 5 Kill switch | 9 files, 103 tests | the kill is stored, survives a restart, is idempotent, flattens in its own thread, spares delivery | an entry order still working during a kill; a failed read of trades or positions; an exit that is accepted and never filled |
| 6 End of day | 6 files, 127 tests | MIS positions are closed in two passes, cancels are checked before an exit, failed reads are not taken for "flat" | a working entry order; a kill raised during the run; a restored stop with the real row; `orders` rows for these exits |
| 7 Broker and login | 5 files, 54 tests | orders, cancels, positions, margins and quotes through the real adapter with a stand-in client; error classes; token expiry | an empty or strange answer; a failing callback |
| 8 Start | 10 files, 121 tests | sequence of the start and its exit codes; checks of settings, accounts, token file; drift of the settings | what `main.py` hands to the parts; unreadable files; the length of the stop |
| 9 Signal intake | 4 files, 51 tests | signature, double signals, full queue, status of a signal; the sector limit with money already reserved but not yet placed | another scanner in the same slot; the stop of the receiver; the real sector look-up |
| 10 Screening | 10 files, 118 tests | steps, scores, time limits, gate release, zones | that nothing feeds the gate; one empty side of the book; the clock with a time zone |
| 11 Database | 7 files, 69 tests | migrations with data, no way back from a finished state, retention, backup | the time that is written; logs of the scripts; a database error after a broker action |
| 12 Guards and lock | 5 files, 39 tests | the four guards; one instance only, with a second real process | no finding was chosen here |

- FACT, integration tests: a web request leads to a trade row; limits and kill switch refuse; a LONG and a SHORT round trip with money and result; a restart on the same store; the flatten with a broker that times out and fills in part; the alert file and its watcher (IT-S010 to S023).
- FACT: only one integration file lets a web request reach the real sizer (IT-S023), and every one that passes the screener hands it ready market figures (IT-S005).

## 7. Real code and stand-ins (question 3)

- FACT, whole suite without the set-aside files, by program (FI-S014): the real data store is built 400 times in 114 files; `Mock` or `MagicMock` objects 1,409 times in 102 files, 153 of them limited to real names by a `spec`; hand-made stand-in classes in 86 files. These figures count uses, not tests.
- FACT, read tests: the "Real or replaced" column of the UT file says for each of the 94 files what is real. In most, the part under test is real and what lies around it is replaced.
- FACT: the broker is a stand-in in every read test (UT-S019). The nearest to the real one is the real adapter with a stand-in client (`test_zerodha_adapter.py`) and the paper adapter of the integration tests (IT-S002, S006).
- FACT: `main.py` is tested with nearly all classes replaced; sequence and exit codes are seen, not what it hands over (UT-S018).
- FACT: stand-ins that differ from the real part in the very point of a finding: the stop row of the square-off, the holiday list, the clock without a time zone, the short position with a positive quantity, the money object that reports no reservation (UT-S012).
- FACT: seven places check a copy of the code, a function that is not called, or a text instead of behaviour in spite of the test's name (UT-S013); in the suite without the set-aside files 51 checks in 26 files look at the text of a source file (UT-S016, FI-S014).
- FACT: five tests named as a comparison of paper and live run the same code twice and cannot show a difference (UT-S014).
- INTERPRETATION: the strongest sets join several real parts and look for wrong results (UT-S017): recovery after a lost answer, the guard on finished states, the replay of the money ledger, the kill switch in threads, the instance lock.

## 8. Crash-test tools, scenarios and the four scripts (question 1)

### 8.1 The runner and its scenarios

- FACT: a scenario is a list of commands for the running system; its assertions are printed in a dry run and never evaluated (CR-S001, S002). The verdict rests on errors of the steps; a broken invariant alone counts as passed with a risk (CR-S003). INTERPRETATION: at the baseline one invariant always fails because its table is no longer written, so "passed with a risk" is the best result a scenario can reach (CR-S015).
- FACT: a web check does not compare the expected code; six scenarios for malformed messages send the same empty message, because the runner does not hand on the kind (CR-S004, S008).
- INTERPRETATION: of the 31 scenarios two rest on a program that compares a result, three more can fail on an unexpected error, the rest show at most that the commands ran (CR-S032).
- FACT: 22 of the 29 restoring steps are not carried out (CR-S006); nothing asks for open positions or the time of day (CR-S005, S033).
- FACT: since 18-Jul-2026 the Python tools can write to a scratch copy only (CR-S010); four scenarios still open the live database for writing in shell commands (CR-S012).

### 8.2 The tools

- FACT: of the eight invariants, one tests a sum that it has just made itself, and two always pass (CR-T03). The check "exactly once" for signals looks at a primary key and cannot fail (CR-T06). The tool that repeats a scenario does not repeat one that has passed (CR-T07, CR-S007).
- FACT: several isolated scenarios hold checks that are the constant True or call the kill switch themselves and then find it set (CR-T19 to T21). Three of the five hand-run edge files report PASS for nearly every outcome (CR-T26 to T28), a fourth skips itself or must fail (CR-T24).
- FACT: real comparisons are made by the double release (CR-T25), the state list (CR-T10, with limits) and the pytest files of the folder (CR-T29 to T31).
- INTERPRETATION: the scenario of the failing square-off lifts its own block of the broker before the time it wants to test (CR-S022).

### 8.3 The four scripts

- FACT: `test_webhook.py` answers a health check on the port of the real receiver and checks nothing (SC-S001). `load_test_signals.py` sends signals that a running system cannot tell from real ones, and looks at codes and speed only (SC-S002, S003).
- FACT: `replay_signals.py` calls itself read-only and "same logic as live"; it opens the store for writing and uses none of the real sizing and risk code (SC-S005, S006).
- FACT: `t2_cnc_gtt_realtest.py` buys, protects and sells with real money (SC-S007). INTERPRETATION: a failed read of the position counts as flat, and the protection is then deleted (SC-S008).
- HISTORICAL: three reports tell of crash-test runs in paper mode on 10-Jun and 11-Jun-2026 with raised limits; one ends with an authorisation for paper trading while two invariants stand as failed (CR-S034, S035).

## 9. Would the tests have shown the recorded findings? (question 4)

FACT, what was compared: 66 of the 99 findings that the approved records label KNOWN DEFECT, given (32) or contested (34), and 55 ISSUE findings, at most five an area.

INTERPRETATION, the answers (UT-S001 to S003, S010):

| Code | Meaning | Findings |
|---|---|---|
| P | A read test asserts the reported behaviour, or a named part of it, as right. It passes because of the behaviour and would fail if that were changed. | 18 |
| B | The tests run the part, but the case of the finding is not built. | 54 |
| S | A stand-in or a ready-made value stands where the fault lies, so the test cannot meet it. | 17 |
| W | The test calls the part itself; that the real program does not call it, or calls it differently, is not seen. | 10 |
| A | The code concerned runs in a read test, but the wrong result is not looked at. | 12 |
| N | No read test reaches the place. | 10 |
| | **All** | **121** |

| Area | Findings compared | A test asserts it as right (P) | Case not built (B) | Stand-in (S) | Wiring (W) | Not looked at (A) | Not reached (N) |
|---|---|---|---|---|---|---|---|
| 1 Order placement and order states | 11 | 2 | 5 | 3 | 0 | 1 | 0 |
| 2 Reconciliation and broker state | 9 | 0 | 7 | 1 | 0 | 1 | 0 |
| 3 Capital, sizing and risk limits | 20 | 6 | 12 | 1 | 0 | 0 | 1 |
| 4 Protection and exits | 10 | 1 | 3 | 1 | 0 | 3 | 2 |
| 5 Kill switch, circuit breakers and recovery | 9 | 3 | 3 | 1 | 1 | 0 | 1 |
| 6 End of day and square-off | 16 | 2 | 6 | 5 | 0 | 2 | 1 |
| 7 Broker adapter and login | 6 | 1 | 4 | 0 | 0 | 1 | 0 |
| 8 Startup, restart and market time | 13 | 1 | 5 | 1 | 4 | 2 | 0 |
| 9 Signal intake | 7 | 1 | 3 | 1 | 0 | 0 | 2 |
| 10 Strategy screening and hard gate | 10 | 0 | 4 | 3 | 3 | 0 | 0 |
| 11 Database and migrations | 10 | 1 | 2 | 0 | 2 | 2 | 3 |
| **All** | 121 | 18 | 54 | 17 | 10 | 12 | 10 |

- INTERPRETATION: none would have made a read test fail. For 103 the tests pass beside the behaviour, for 18 a test would fail if the behaviour were changed. Among the 66 KNOWN DEFECT findings these are 62 and 4; among the 55 ISSUE findings 41 and 14.
- INTERPRETATION, limits (UT-S002, S011): the answer speaks of the read tests, not of the suite; and it is no measure of the suite's worth, because findings are by their nature what the tests had let through.
- FACT, the four KNOWN DEFECT findings that a test asserts as right: A09 PD-11 (TF-022), A09 GA-01 (TF-035), A13 RV-10 (TF-054), A12 AM-08 (TF-066). All are contested, none is given.
- FACT, not compared, and named so that nothing is hidden: 33 KNOWN DEFECT findings, of which 30 lie outside the twelve areas (A02 F-20; A08 SC-01, VO-08, XW-02; A14 DV-02, SV-01, WT-01, WT-05; A15 MD-01, SM-01, TW-01, TW-04, XR-01; A16 CW-01, CW-14, CW-17, CW-20, CW-21, JR-02, JR-07, JR-08, JR-15, JR-18, SD-07; A17 DH-05, SE-01, SE-03, SE-12, UN-06; A20 TR-01) and three belong to parts set aside by D-77 (A03 U-12, U-13, U-14); and the ISSUE findings that qualified but were left out by the limit of five: 104 in eleven areas, by ID in the manifest and by area in this table.

| Area | Left out by the limit of five |
|---|---|
| 1 Order placement and order states | A04 MO-04, MO-05, MO-13; A10 AS-02, AL-07, AX-01 (6) |
| 2 Reconciliation and broker state | A12 AR-27, AR-10, AR-12, AR-17, AR-02, AR-04, AR-06, AR-13, AR-20, AR-22, AR-07, AR-51, EJ-02, EJ-03 (14) |
| 3 Capital, sizing and risk limits | A04 CG-08; A09 LR-01, LR-04, LR-05, FL-12 (5) |
| 4 Protection and exits | A11 LC-02, LC-03, FP-06, FP-08, RQ-01, RQ-14, RQ-17, RQ-23, XF-19, GT-20, GT-21, GT-25, FP-04, RQ-50, XF-18, XF-26, XF-27, GT-16, LC-25, RQ-22, XF-32, LC-08; A04 CS-01 (23) |
| 5 Kill switch, circuit breakers and recovery | A13 KE-12, KE-21, BK-06, RV-06, RV-07, KE-01, KE-02, KE-03, KE-05, KE-06, BK-03, BK-08, RV-01, RV-02, RV-03, RV-04, RV-13, KE-17, KE-18, BK-07, RV-15; A04 MO-07, CS-03 (23) |
| 6 End of day and square-off | A12 EQ-03, EQ-05, EQ-06, EQ-08, EQ-18, EQ-20, EQ-26, EQ-27, EQ-07, EQ-17, AM-14, EQ-25, EJ-05, EJ-09, EJ-15; A14 OW-04, JN-06; A04 MO-17 (18) |
| 7 Broker adapter and login | A04 OA-17 (1) |
| 8 Startup, restart and market time | A04 CS-08; A01 M-08 (2) |
| 9 Signal intake | A06 EV-01, EV-03, EV-05, EV-08 (4) |
| 10 Strategy screening and hard gate | A02 T-04; A07 SX-03, SR-06 (3) |
| 11 Database and migrations | A03 P-05, P-11, Q-06, U-06, H-13 (5) |
| 12 The tests that keep a test run away from the network and from real data | none |

## 10. Tests that are skipped, failing, stale, doubled or without a real check (question 5)

- FACT, skipped (here and below without the set-aside files): one file of ten tests without `bash`, three marked tests, and seven calls of `pytest.skip` in three files, for the operating system or a missing live database (FI-S012). None is marked as expected to fail (FI-S011).
- INTERPRETATION, failing at the baseline by reading: seven tests in four files (RN-S009). HISTORICAL: two more in `test_instance_lock.py` failed in the recorded runs (RN-S008).
- FACT, stale: among these seven, `test_fix181.py` 466 expects a name with an exchange prefix that the code no longer uses, and `test_main.py` 807 a rule withdrawn on 02-Jul-2026 (RN-S009). The head of `test_q9_capital_invariant_wired.py` describes a fault that its own class text calls repaired (IT-S017). Scenario CT118 drops a table that this database no longer has (CR-C24). Lists for a hand run in seven files name 13 tests that do not exist (FI-S017).
- FACT, doubled: no name stands twice in a file (FI-S011); three pairs of tests have the same body (FI-S015).
- FACT, not reached by pytest: five files of the crash-test folder that are named like tests but hold only a `main()`, and one test function inside another function (CR-S020, FI-S016).
- FACT, without a check: 72 tests have none of their own or of a helper in the same file; most are meant to fail on an error only. One holds nothing but `assert True` (FI-S013). Among the read tests, those that cannot fail for the reason in their name are listed in UT-S013; two integration tests cannot fail at their main point, or hardly: one accepts nearly any refusal (IT-S014, L192), one swallows every error (IT-S015, L322).
- INTERPRETATION, depending on the day or hour: four unit test files and one integration test (UT-S015; IT-S018).
- FACT, naming what is gone: no import and no patch names a production module or member that does not exist (FI-S011, with its limits).

## 11. What the closed topics leave with A19

FACT: the PI file holds 98 items, each with its owner, class and status as recorded and with what the tests and scripts add. Nothing in this STUDY changes a status, an owner or a treatment.

| From | Items | From | Items |
|---|---|---|---|
| A02 | 3 | A08 | 24 |
| A03 | 7 | A09 | 12 |
| A04 | 15 | A10 | 2 |
| A05 | 2 | A11 | 2 |
| A06 | 4 | A16 | 3 |
| A07 | 22 | A17 | 2 |

- FACT: four entries of the Open Issues Register name A19 as an owner (A03-11, A03-46, A04-06, A04-28). They stay OPEN (PI file, section 3).
- FACT: A14 and A20 hand over their tests without IDs: 35 test files. Six of them were read, because D-80 has them read as an integration test or for one of the twelve areas: three in full, three in part. The other 29 are listed by program only (PI-S005).
- INTERPRETATION: no test that was read speaks against an owner's finding (PI-S010).
- FACT: the PI items and the 121 findings of section 9 overlap and are not added (PI-S004).

## 12. Boundaries and interactions with other topics

| Topic | What stays with it | A19's side |
|---|---|---|
| A01 to A13, A20 | the tested parts, their behaviour and the findings on them | what the tests assert about them |
| A02 | the settings that tests and tools read or change | the tests on the committed settings; the tool that puts settings back (CR-T22) |
| A03 | the database, its definitions and guards | the guard of the test runs, the scratch copy, scripts that open the live database |
| A04 | the adapter, the limiter, the token | the real-order script and its own clients |
| A11 | GTT placing and its table | the real-order script's calls (SC-S010) |
| A14 | alerts and their files | tests that once sent real messages; the guard against it |
| A15 | logs and reports | the guard of their folders; the reader of the logs in the crash tools |
| A16 | jobs and registry | the tests of the holiday guard and of the crontab's text |
| A17 | hooks, units, security scripts | the tests of the market-hours guard; the missing tests of the security scripts |
| A18 | everything about the V3 chain, the allocator and the regime | skipped (D-79); 14 unit test files are set aside for it and listed by name only |

## 13. What cannot be established, and what is HISTORICAL (question 6)

### 13.1 What reading can establish

FACT: which tests exist, what they build, call and assert, what is replaced, which are skipped by their own rule, and what the runner and tools compare. INTERPRETATION: whether a given behaviour would make a given test fail.

### 13.2 UNKNOWN / NOT ESTABLISHED

- when and where the tests were run, with what result, and which passed at the baseline (RN-U001, UT-U002);
- how much of the code the tests run (FI-U001);
- whether one of the unread tests would show one of the findings (UT-U001);
- whether the two failing tests of the instance lock are an effect of the Windows machine only (RN-S009);
- which crash scenarios were run with the runner and with what result, and whether an unrestored state ever remained (CR-U001);
- whether the four scripts were run, the real-order script included (SC-U001; A04-06 stays OPEN);
- what the items marked "names only" really test (PI-U001).

### 13.3 HISTORICAL texts used

The heads and comments of the test files; the comment of `requirements-dev.txt`; six texts of the old project about its test runs (RN-S007 to S009, S015, S016); three reports of crash-test runs (CR-S034). They are statements about runs, never proof of them.

## 14. Points for the AUDIT

| Area | Point | IDs |
|---|---|---|
| Runner | a runner that hides the reasons and differs from the rule in use; no step that stops a push | A19-P001: RN-S001, S006, S007 |
|  | failing tests as the normal state; two that were out of date for weeks; four that never reached the code | A19-P002: RN-S008, S009 |
|  | tests that no regular run contains | A19-P003: RN-S007; section 4 |
| Guards | what the guards leave open: a second process, collection, `config/` | A19-P004: RN-S012, S013 |
| Integration tests | the written plan of the end-to-end test (a scripted broker client with orders and positions) against what `sim_kite.py` offers | A19-P005: IT-S002, S004, S007 |
|  | tests that accept nearly any result or swallow errors | A19-P006: IT-S014, S015, S018 |
| Unit tests | names that promise more than is checked; comparisons of paper and live that compare nothing | A19-P007: UT-S013, S014 |
|  | stand-ins that differ from the real part at the decisive point | A19-P008: UT-S012, TF codes S |
|  | behaviour recorded as a finding and asserted as right | A19-P009: TF codes P |
|  | parts tested by themselves that the program does not call | A19-P010: UT-S018, TF codes W |
|  | tests that depend on the clock | A19-P011: UT-S015, IT-S018 |
| Crash tests | assertions that are never evaluated; PASS that means "ran" | A19-P012: CR-S002 to S004, S008 |
|  | restoring steps that are passed over; no question about open positions | A19-P013: CR-S005, S006, S033 |
|  | shell commands that go round the guard of the live database | A19-P014: CR-S010 to S014 |
|  | tools whose checks cannot fail; a switch without effect | A19-P015: CR-S007, S015, CR-T03, T06, T07, T10, T16, T19 to T21, T24, T26 to T28 |
|  | the failing square-off that cannot meet its own time | A19-P016: CR-S021, S022 |
|  | an authorisation for paper trading beside failed invariants | A19-P017: CR-S034, S035 |
| Scripts | the real-order script against its own promise of protection | A19-P018: SC-S008, S009 |
|  | "read-only" and "same logic as live" in the replay | A19-P019: SC-S005, S006 |
|  | the load test: no mark, no confirmation, checks of the code only | A19-P020: SC-S002 to S004 |
|  | the stand-in for the receiver on the real port | A19-P021: SC-S001 |
| Coverage | no measurement; files that no test names | A19-P022: FI-S018, FI-U001 |

## 15. Sources of intent and evidence files

### 15.1 Sources of intent for the AUDIT

- the written plan of the integration test: `docs/web_claude/01_module_instructions/module_37_integration_smoke.txt`; of the chaos tests: `docs/web_claude/02_phase_instructions/phase_h_chaos_tests.txt`; the wrap-up `v2_foundation_wrapup.txt` in the same folder;
- the crash-test framework, catalogue and scenarios: `docs/web_claude/07_crash_test/` (4 files) and `docs/crash_test_info_04jun2026.md`;
- two repair instructions on tests: `docs/web_claude/05_deployment/fixes/fix1_weekend_test_bug.txt`, `fix4_requirements_split.txt`;
- the later rules and investigations: `docs/campaign_practices.md` (section V), `docs/decisions/DESIGN_ct_harness_safety.md`, `docs/decisions/ACTIONS_not_decisions.md`, and in `docs/audit/` `ct_harness_safety_18jul2026.md`, `fixture_blindness_investigation_17jul2026.md`, `clock_dependency_class_26jul2026.md`, `instance_lock_flake_mechanism_27jul2026.md`;
- the texts in the test files and tools themselves.

Read for this STUDY: only the places that section 13.3 names. The comparison with intent is the AUDIT's.

### 15.2 Sources of intent that are missing

FACT: no document that states which tests must pass before a start with real money was met by file name or by the searches made for this STUDY. A full search belongs to the AUDIT.

### 15.3 Evidence files

All in `evidence/`, dated 2026-12-27.

| File | Holds | IDs |
|---|---|---|
| `A19_RUNNER_SETUP_SCRIPTS_AND_INTEGRATION_TESTS_2026-12-27.md` | runner, guards, four scripts, 14 integration files | RN, SC, IT |
| `A19_CRASH_TEST_TOOLS_AND_SCENARIOS_2026-12-27.md` | 33 tool files, 31 scenarios | CR |
| `A19_UNIT_TESTS_READ_AND_COMPARISON_WITH_FINDINGS_2026-12-27.md` | 94 unit test files, 121 findings | UT, TF |
| `A19_SOURCE_INVENTORY_AND_COVERAGE_LEDGER_2026-12-27.md` | method, totals, one line for each of the 448 files | FI |
| `A19_TEST_FUNCTIONS_BY_FILE_2026-12-27.md` | 5,896 test names, machine-made | – |
| `A19_INHERITED_ITEMS_2026-12-27.md` | 98 items of other topics | PI |
| `A19_MANIFEST_TWELVE_AREAS_2026-12-27.md` | findings and tests chosen before the reading | – |
| `A19_INVENTORY_PROGRAM_2026-12-27.txt` | the program of the inventory, as text | – |
