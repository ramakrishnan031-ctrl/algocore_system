@@HEAD
# A19 — AUDIT: Testing, test infrastructure and validation

**Status:** DRAFT — the AUDIT of topic A19 (Document 04, section 4, step 6; D-80). Revision 1. Checked by Claude in separate passes; no independent helper checked it (D-80, D4; section 18.1). ChatGPT's review is recorded in the Topic Completion Register, entry A19.
**Date:** 2026-12-28
**Revision history:** First version, 28-Dec-2026: written by Claude alone after ChatGPT's PUSH VERIFIED of the A19 STUDY (28-Dec-2026, 11:04 IST) and checked by Claude in separate passes (section 18.1). Revision 1, 28-Dec-2026, after ChatGPT's review of the first version (NOT PASS; two required and two minor points): UN-07 is no longer minor; section 1.4 states openly which analysis ran at the wrong effort, and what a second reading at the right effort changed; the reasons for seven files stand in the coverage ledger; XT-05 and XT-17 show their parts by letters. The first version was never committed.
**Purpose and scope:** The comparison of the legacy system's tests, test tools and four scripts with what they were intended to do: the runner and its set-up, the guards, the integration tests, the unit tests that D-80 has read, the crash-test tools and scenarios, the scripts, and the question of coverage. It checks the claims of the STUDY independently and answers its 22 points. This AUDIT classifies; it proposes no treatment and no design.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21; written `970aabf3`), read on 28-Dec-2026 as text only, from the local read-only clone, from a plain copy of it without the excluded files, and from the commit messages up to the baseline. No test, runner, script or tool of the legacy system was run, imported, installed or changed, and no broker, machine, database service, network, mail, messaging, model or other service was contacted. `config/accounts.csv`, `.env*`, `*.local.yaml`, `*token*.json` and `docs/web_claude/05_deployment/step2_cleanup_env_files.txt` were left out of every search and not opened (D-07).
**Related documents:** Documents 04 (sections 4 to 6), 05, 06 (section 4.2), 07 and 08 (section 6); the Master System Investigation Index, entry A19; the Decision Register, D-07, D-12, D-17, D-21, D-77, D-79 and D-80; the A19 STUDY (`A19_STUDY_2026-12-27.md`) and its eight evidence files; `evidence/A19_AUDIT_INTENT_SOURCES_2026-12-28.md` and `evidence/A19_AUDIT_COVERAGE_LEDGER_2026-12-28.md`; the A01 AUDIT, section 1.6 (the KNOWN DEFECT rule), and the A15 AUDIT, section 1.5 (the labels).

Record IDs: RU (unit 1, runner and failing tests), GU (unit 2, guards), EE (unit 3, integration tests), UN (unit 4, unit tests), XT (unit 5, crash-test tools), XS (unit 6, scenarios and reports), TS (unit 7, the four scripts) and CV (unit 8, coverage). ISSUE records count from 01, UNKNOWN records from 20, MATCH records from 30; numbers that do not appear are not used. IS-nnn is a row of the intent-sources file. RN-, SC-, IT-, CR-, UT-, TF-, FI- and PI- numbers are statements, rows and UNKNOWN items of the STUDY's evidence files, unchanged; A19-P001 to A19-P022 are its points.

## 1. Scope, method and rules

### 1.1 What is examined and what is not

- Examined, as D-80 (D2, D3, A1, A2) sets the depth: the runner, the requirements, the shared set-ups and guards, `sim_kite.py`, the four scripts, the 14 integration files, the 33 files of crash-test tools with all their checking logic, the 31 scenarios, and the unit tests that the STUDY read by its choice.
- Deeper than the STUDY at single places: where a point of the STUDY, a count or a doubt led to a unit test file that the STUDY had only listed, the test in question was read, and no more of the file. D-80 (D2) allows this for a documented contradiction, a critical path or a material risk. It asks for the reason in the STUDY; because these places were read for the AUDIT, section 2.2 of the coverage ledger names each file with its reason. For one of them the reason is weak; it is marked OPEN FOR RAMA there and in section 15.5.
- Not opened and not searched: the 34 unit test files of the parts that Rama set aside (A18 by D-79; the parts of D-77). `ops_dashboard/tests/` is outside A19. Nothing is said about them.
- The unit tests that stay unread are "listed" only: nothing is concluded about them (UN-20).

### 1.2 Boundaries with other topics

A19 owns the tests, the tools and the four scripts. The behaviour that a test checks stays with its topic. **Findings of the closed topics keep their IDs, classifications, owners and statuses and are not raised again**; a record here says only what a test shows or hides about them. Two kinds of record touch other topics' programs: TS-01 to TS-04 (scripts that use A04's, A07's, A09's and A11's parts) and XS-01 to XS-06 (scenarios that act on the service, the database and the clock).

### 1.3 Baseline and limit

All lines are at `970aabf3`. The snapshot holds no result of a test run, no result file of a crash scenario, no log and no output of a script (RN-U001, CR-U001, SC-U001), and its machines no longer exist (Rama, 05-Oct-2026; Document 06, section 4.2). So every statement says what a text does when it is run. What a test would do "by reading" is INTERPRETATION. That a file is committed proves no run.

### 1.4 Method

The seven steps of Document 08, section 6, in eight units. For each unit: the sources of the intent first, found by searches through documents, instructions, commit messages and heads of files; then the code beside them; then the STUDY's statement beside both; then the records. Legacy texts that report a run or a figure are used as HISTORICAL only. The answers to the STUDY's own claims stand in the records, in section 13 (notes on the STUDY) and in the coverage ledger. Claude worked alone, without helpers (D-80, D4), on Opus 5.6.

**Effort: the first version did not keep to the rule.** Rama's rule, recorded in D-80 (D4), asks for xhigh effort while the old code is audited and for high effort for everything else. What was requested on 28-Dec-2026:

| Time (IST) | Work | Effort requested |
|---|---|---|
| 11:04 to 11:18 | reading of the code, units 1 to 8 | xhigh |
| 11:18 to 11:47 | writing and checking of the first version | high |
| 13:38 to 13:53 | second reading of the code | xhigh |
| 13:53 to @@W1@@ | writing of Revision 1 | high |
| @@W1@@ to @@W2@@ | the changed sentences compared with the code again | xhigh |
| @@W2@@ to @@W3@@ | corrections, evidence files | high |
| @@W3@@ to @@W4@@ | the places that the check from @@W1@@ had left out (UN-01, UN-02, UN-05, UN-06, TS-05), compared with the code | xhigh |
| from @@W4@@ | last corrections and package | high |

Two kinds of work stood in the second row, and only the first of them belonged there:

- **Checking a citation:** a line was opened to compare it with a sentence that was already written. This gave no new fact.
- **Further analysis of the code:** lines were read that gave a new fact, a new count or a new reading. This belonged at xhigh and ran after the request for high. Affected were EE-05 (the closing times), UN-02 (the number of copied rounding tests), XT-05 to XT-09, parts of XT-10 and XT-11, XT-16, XS-01 (the number of scenarios), XS-04, XS-07 (CT-135), XS-09, RU-30 with note M-01, and eleven inherited items (PI-007, PI-016, PI-029, PI-040, PI-041, PI-054, PI-055, PI-057, PI-061, PI-062, PI-069). The first version spoke of "single new facts" and named a part of these only; that was incomplete.

**The second reading.** At xhigh, every place in the code that a finding names was read again, not only the affected ones; so were the eleven items, the 18 rows with code P, and the two counts of tests. It added no record and dropped none. It changed these:

| Kind of change | Records |
|---|---|
| Label KNOWN DEFECT (provisional) given, for a named part only | XT-07 (the given date), XT-11 (the exit code of the refusal) |
| Label widened to a second part | XT-05 (stuck signals in check G), XT-06 (alerts) |
| A statement was wrong or too strong and is corrected | XT-12, XT-13, XS-01 (CT-105, CT-114), UN-01, UN-03 (seven tests, not six), UN-04, UN-05 (the sentence on a repair), UN-06, UN-07 (seven tests, not four), EE-01 |
| The reason why the label is not given is corrected | XT-05 (C, D), XT-10, TS-02, EE-04, UN-02 |
| Facts added | UN-02 (d), XT-01, XT-08, XT-09, XT-10, XT-16, XT-17, XS-07, XS-09, TS-01, TS-03, TS-05 |

All other records were found as written, but for small changes of wording (RU-02, TS-04, XS-02).

**Rama's direction on this deviation:** @@DIR@@ The level that a program applies is not something Claude can prove; the table states what was requested.

### 1.5 Results, labels and the KNOWN DEFECT rule

- **MATCH:** the test, tool or script does what the sources intend. **ISSUE:** a difference from the intent; sources that differ, of which the code follows one; or, without a stated intent, a weakness of a kind of Document 04, section 5.3, that the text itself shows. **UNKNOWN / NOT ESTABLISHED:** only evidence of a run could answer.
- Every legacy source of an intent is HISTORICAL. Where sources differ, no side is chosen (section 15.3).
- **Minor:** the case changes no result that a person would act on, and the test or tool still does what it is there for. It is given three times (EE-06, UN-08, XT-13). **Latent:** the case needs an input, a setting or an event that no source shows.
- **KNOWN DEFECT** (rule of the A01 AUDIT, section 1.6, unchanged) needs all four: (a) the code has a mechanism for the case; (b) by the language's rules it fails for certain whenever the case occurs; (c) the case is one that the code or a source says it handles, and it can arise under the documented set-up; (d) the outcome contradicts every source found. **Provisional:** the label stands for ChatGPT's review and Rama's decision and says nothing about whether the case ever occurred. For A19 the "code" is the test, the tool, the scenario or the script itself, not the trading program: a label here says that a check does not check, not that the program is wrong.
- **Result: KNOWN DEFECT (provisional) given @@NKD@@** (@@LKD@@); in six of them for a named part only (XT-05, XT-06, XT-07, XT-09, XT-11, TS-01), and the label then says nothing about the other parts. Contested: none. For every other ISSUE the record names the condition that fails.
- The record fields are those of Document 04, section 5.4, with the issue category (5.3), the impact, the owner and the cross-references. No record needs an answer of Rama to be classified.

### 1.6 Names of files and scenarios

A file named without a folder lies in: `tests/unit/` (unit tests), `tests/integration/` (the files named in unit 3 and the `test_q9_…_wired.py` files), `tests/crash_test/` (the tools, `test_ct_harness_safety.py`, `test_ct_guard_invariant.py`, `test_ramcoind_oversell_prevented.py`, `test_capital_invariant_violation.py`, `test_double_release.py` and the three `…_edges.py` files), `tests/crash_test/scenarios/` (the `ct….yaml` files) or `scripts/` (the four scripts of unit 7). Scenarios are written with a hyphen (CT-105); the files write them without. "L" is a line. "The framework", "the catalogue" and "the detailed scenarios" are the files 01, 02 and 03 in `docs/web_claude/07_crash_test/`.

### 1.7 Security

No credential value, address, account label, chat identifier or machine path is written here. D-07 is in force: no credential was looked for, and no statement about a possible leak is made. The STUDY names places of two kinds of such values by type and file only (SC-S007, CR-T05, CR-T15); nothing is added.

## 2. Coverage

### 2.1 By unit

@@T21@@

The numbers of files count each of the 448 files in one unit; the 34 set-aside files are in no unit. Three unit tests belong to the scripts of unit 7 and are named there.

### 2.2 Points, UNKNOWN items and inherited items

| What the STUDY left for the AUDIT | Number | Answered here | Where |
|---|---|---|---|
| Points A19-P001 to A19-P022 | 22 | 22 | coverage ledger, section 3.1 |
| UNKNOWN / NOT ESTABLISHED items | 7 | none can be closed; each is carried on in one of 5 UNKNOWN records, two with more HISTORICAL text | coverage ledger, section 3.2 |
| Items of other topics (PI) | 98 | @@PIN@@ looked at again, all found right as the STUDY has them, but for one detail of PI-041 (note M-14); the others taken as the STUDY left them | coverage ledger, section 4 |
| Findings compared with tests (TF) | 121 | the 18 rows with code P read again; the other rows not read again | UN-05; note M-02 |

### 2.3 Kinds of issues looked for (Document 04, section 5.3)

@@T23@@

### 2.4 Counts and comparisons made for this AUDIT

All were made over the text, with Python's own syntax reader, with a YAML reader or with text searches; nothing of the legacy system was imported or run. Three small models of Claude's own (a loop that ends its own shell, a waiting background program, two failing tests of its own under pytest 9.1.1) show only how the shell, Python and pytest behave.

| What was counted or compared | Result | Used in |
|---|---|---|
| Test functions without the 34 set-aside files | 5,295: 5,151 unit, 103 integration, 17 core, 24 crash-test | UN-34 |
| Tests with no check of any kind, also not in a helper, an alias or a function of the program that checks | 41 (the STUDY had 72) | UN-01 |
| Test files besides `test_main.py` that import `main.py` | 18: 15 run single functions of it, one runs its first steps, one reads its text, one compares constants | UN-06 |
| Tests with the same body but for the text at their head | 4 pairs (the STUDY had 3) | UN-08 |
| Scenarios, steps, assertions, restoring steps | 31, 140, 82, 29 (22 passed over, 7 carried out) | XT-01, XS-01 |
| Numbers that the catalogue (159) and the detailed scenarios (119) share, by title | 119 shared, all with another scenario | XS-08 |
| Tables named in the crash-test folder against `core/schema.sql` | one unknown: `events` | XT-14 |
| Names of log files looked for, against the names that the logger writes | none in common | XT-09, XS-07 |
| `min_score` in the 16 committed strategies | 0 in all | TS-03 |

## 3. Sources of the intent (summary)

The intent-sources file holds @@NIS@@ rows with file, lines and quoted words; a script compared every quotation with the baseline (@@NQ@@ quotations, none missing).

- **The run before a change goes live:** two groups of sources that differ: the README, the runner's own commits and the early instructions (the whole folder), and the working rules of July and August 2026 (two folders, with accepted failures). This is the main conflict of the topic (IC-01, IC-02).
- **Guards:** four commit messages of July 2026 and the heads of the guards; they say the same.
- **Integration tests:** a written plan (module 37) and a plan of failure tests (phase H) that was put off and then made a condition for real money.
- **Unit tests:** no plan was found. The intent is in the general rules on what a check is worth ("evidence ONLY if it could have been red") and in the instruction on fixed dates.
- **Crash tests:** the framework, the catalogue and the detailed scenarios; later the design for the safety of the tools. The catalogue also says what must pass before paper trading and before real money. The STUDY had found no such text (its section 15.2); that question is answered.
- **The four scripts:** their own heads and commit messages, and later texts on the real-order script.
@@TAIL
## 12. Findings that belong together

INTERPRETATION. This section adds no finding and no count.

1. **A check that cannot fail, or passes without having looked:** UN-01, UN-02, UN-03, EE-03, EE-04, XT-01, XT-05, XT-06, XT-14 (its health line), XT-17, XS-07, and the test of the repeated signal in UN-07. The old project had the rule against it in words (IS-011).
2. **PASS stands for something else than "the wanted behaviour was seen":** XT-01, XT-02, XT-12, XS-07, XS-09, TS-02.
3. **A test that does not do what it is named for, because its own steps are wrong:** EE-05, XT-04, XT-15, XT-16, XS-04, XS-05, XS-06, GU-01. In all of these the program under test is not reached.
4. **A part that works by itself and is not shown to be connected:** UN-06, UN-02 (daily loss), EE-01, CV-01.
5. **A safeguard with a way round it:** GU-02, XS-01, XS-02, XS-03, XT-10, XT-11, TS-01, TS-05, TS-06.
6. **Two texts with two rules:** RU-01, RU-03, XS-08, XS-09, EE-02.

What this means for the closed topics: a passing test, a PASS of a scenario or the final report of June 2026 is not evidence against any of their findings. Whether one of their records had used it so was not searched for.

## 13. Notes on the STUDY

The STUDY is not changed. For the RECONCILED TOPIC RECORD:

- **M-01.** RN-S001 is wrong in its last part: with `--tb=no` pytest leaves out the traceback, but still prints one line for each failure with its reason ("short test summary info", the default of pytest 9.0 by its documentation; seen in a model of Claude's own with pytest 9.1.1). So the runner does not hide the reasons, as A19-P001 supposes.
- **M-02.** UT-S010 and the summary say that for 18 findings a test asserts the behaviour as right. By the STUDY's own rule (UT-S005) this is sure for 15 and not sure for three: TF-035, TF-048 and TF-055 (UN-05). For all 121 it still holds that no read test would have failed.
- **M-03.** CR-T30 is wrong in two points: `test_live_db_untouched…` does not compare "nothing with nothing", because it is stopped before by the guard, and on the machine it would not read the live database for the same reason (GU-01). RN-S009 counts only the failing tests of the unit folder; with the crash-test folder they are at least nine (RU-03).
- **M-04.** FI-S013: of the 72 tests "with none at all", 31 do check, by an error raised when nothing is raised, by a helper from another file, by a shortened name of pytest, or by a function of the program that checks. Without any check are 41 (UN-01).
- **M-05.** FI-S015: there is a fourth pair, `test_one_trade_per_symbol_direction.py` L172 and L218 (UN-08).
- **M-06.** CR-C22 (CT-116) says that "the lock command runs in the background". In the shell it does; the runner waits for it all the same (XS-05). CR-C20 (CT-105) speaks of six kills; the loop ends in the first round (XS-04). CR-C31 (CT-135): with the empty scratch file the clean-up is always carried out and never blocked (XS-07).
- **M-07.** CR-C28 (CT-130) says that the queries ran; the second fails as soon as the table has a row (XS-06). CR-C03 (CT-003) left open whether the first command can fail; it cannot, and two paths of its list do not exist at the baseline (XS-07).
- **M-08.** CR-T11 is incomplete: "one log line" is said for the source `logs` only; the rebuild from the database checks the links one by one; and the log files it looks for do not exist (XT-09). CR-T16 does not say that the program stops at a missing table (XT-14).
- **M-09.** CR-S006 leaves out CT-117, whose marker row stays in the live database. It says that after CT-105 the service stays stopped; after the one kill that happens the service manager starts it again (XS-01).
- **M-10.** SC-U001 and CR-U001: legacy texts say more than the STUDY had found (IS-077, IS-087, IS-088). They stay UNKNOWN (TS-20, XS-20).
- **M-11.** The README was not used in the STUDY; it is the main source for the scope of a full run (IS-001, RU-01). Section 15.2 of the STUDY is answered (section 3).
- **M-12.** TF-097 says that the tests ask only for the processor's stop. That holds for the read tests; the listed file `test_e4_event_loop_safety.py` also stops the receiver (L319, L339). The answer of the comparison (no test would have failed) stays.
- **M-13.** Three statements on the unit tests are incomplete. UT-S012: the row of the square-off test carries five fields that the query does not return, not three (UN-04). UT-S014: in four of the tests the mode is a label on an object, so they would notice it if the program ever asked for the label (UN-03). UT-S015 names four tests that depend on the time of day; there are at least seven (UN-07).
- **M-14.** PI-041: of the two tests named, only the second checks that a step which ran out of time is no error step. The item itself is unchanged.

Facts that the STUDY does not state and that this AUDIT adds are marked in their records as an own count, an own reading or an own model. No other statement of the STUDY that was compared was found to be wrong; what was compared stands in the coverage ledger.

## 14. Ownership and hand-offs, by topic

A19 owns or shares every record. This table names the other topics that a record's owner field gives a part to. It changes no owner of an earlier finding.

@@T14@@

## 15. For the discussion with Rama

Every ISSUE goes to Rama in one combined issue sheet after ChatGPT's review of this AUDIT (Document 04, section 5.5). Nothing is preselected. A record with lettered parts is listed there part by part, so that Rama can choose a different treatment for each: XT-05 (A to H and the switch `--quick`) and XT-17 (a to h). Where a label stands for a named part only, the sheet says so at that part.

### 15.1 Questions about the intent

None is needed to classify a record. Two questions belong to the issue sheet: how each ISSUE is treated for the new system, and whether the conflicts of section 15.3 get entries of their own in the Open Issues Register.

### 15.2 Contested readings

None. The readings that were weighed stand in section 18.2, point 1.

### 15.3 Sources that differ

No side is chosen.

| No. | The two sides | Record |
|---|---|---|
| IC-01 | the full run is the whole folder `tests/` (IS-001, IS-003 to IS-006), against two of its folders and "NOT `run_tests.py`" (IS-007) | RU-01 |
| IC-02 | every test must pass (IS-005, IS-020, IS-023), against named failures that are carried and compared (IS-002, IS-012 to IS-014) | RU-03 |
| IC-03 | failure tests before real money (IS-044, IS-045, IS-047), against a start of real trading for which no such result was found (HISTORICAL) | EE-02 |
| IC-04 | scenario 4 answers DUPLICATE (IS-040), against two answers by two rules of the receiver (the test's own text) | EE-03 |
| IC-05 | the catalogue's scenario for a number, against the detailed scenario with the same number (IS-064) | XS-08 |
| IC-06 | "ANYTHING ELSE = fix and re-run before paper" (IS-070, IS-071), against a PASS with two failed invariants that the report explains (IS-079, IS-080) | XS-09 |

### 15.4 Open items that are not asked again

- The four entries of the Open Issues Register that name A19 stay OPEN: A03-11 (programs that call themselves read-only; TS-04 confirms the case of the replay), A03-46 (how long files in `data_store/` are kept), A04-06 (the proof with real money; TS-20) and A04-28 (one request limit for all programs). Nothing is answered or closed here.
- That the crash-test tools can no longer clean the live system was marked in July 2026 for Rama's decision (IS-075); no answer was found (XT-35). It concerns only the old system.

### 15.5 One file read on a weak reason: OPEN FOR RAMA

In `test_instrument_cache.py` one test (L360-383) was read although no point of the STUDY and no contradiction led there. Claude's own program had marked it for the pattern of EE-04 (a check inside a `try` that catches every error). The errors turned out to be collected and checked afterwards, so nothing was found, and no record, count or label rests on it. The reason is a possible material risk, the weakest of the three that D-80 (D2) allows. Whether that is enough is for Rama; the question goes to Rama with the issue sheet. The other six files of this kind have a documented contradiction as their reason (coverage ledger, section 2.2).

## 16. Proposal for the Audit Findings Register

One line for each ISSUE and UNKNOWN record. MATCH records have no entry. The fields on the treatment are filled only after the discussion with Rama. The register is not changed by this AUDIT.

@@T16@@

## 17. Totals and gaps

### 17.1 Totals

@@T17@@

### 17.2 Gaps

- No run of any test, tool, scenario or script is established, and so no occurrence of any finding (RU-20, XS-20, TS-20).
- Nothing was run. What pytest, SQLite, the shell and the service manager do is taken from their published rules or from Claude's own small models, and marked INTERPRETATION.
- 201 unit test files and one file in `tests/core/` were only listed by the STUDY; single places in some of them were read here. The numbers of UN-02 to UN-05 and UN-07 are lower limits (UN-20).
- The 103 rows of the comparison without code P, and the inherited items not marked in the ledger, were not read again.
- The documents and commit messages used as intent are those found by searches for the names of the examined files and for words on testing; a text that names none of them could have been missed.
- In the crash-test scripts and scenarios the texts were read; what a command would do on a machine of that time can only be inferred.

## 18. The check and points for ChatGPT

### 18.1 Claude's own check

This is no independent review: the writer checked the writer's own work. ChatGPT's review is the first look from outside.

@@CHECK@@

### 18.2 Points for ChatGPT's review

1. Are the @@NKD@@ provisional labels right? Readings that were weighed: at XT-02, that the class PASS_WITH_RISK was a choice of the tool's author, for which no source was found; at XT-09, that a file name of another time was meant; at XT-16, that the note in the file states the limit; at TS-01, that the function's note "0 on error" states the behaviour, though for the sale only; at XS-04 to XS-06, that a scenario file is data and not code; at XT-05 (G), that the framework means a list in the program's memory; at XT-07, that a check over all days is wider and not wrong; at XT-11, that the refusal is printed.
2. The strict test of the four conditions: two labels are new and two are widened by the second reading (section 1.4). Does each part named meet all four?
3. RU-01 and RU-03: the sources differ. Is ISSUE right, rather than a conflict that only section 15.3 names?
4. UN-05 and UN-06 speak of findings that other topics own. Do they stay inside A19?
5. XS-09 judges a report and a decision by people. Is it a finding, or an INTERPRETATION that belongs in the RECONCILED TOPIC RECORD only?
6. Single places in unit test files that the STUDY had only listed were read (section 1.1). Is that inside D-80 (D2, D3, A2)?
7. XT-05 and XT-17 now show their parts by letters, and section 15 says that the issue sheet lists them part by part. Is that enough?
8. TS-02: the sentence on the live system's emergency exit is given as HISTORICAL and left with the exits. Is that enough?
9. UN-07 is no longer minor. Is its impact now stated rightly?
10. Notes M-13 and M-14 are new. Do they, like M-01 to M-12, go to the RECONCILED TOPIC RECORD without a revision of the STUDY?
11. Section 1.4 states the deviation in the effort, the affected records and the second reading. Does it answer the required point?

## 19. Evidence index

- The A19 STUDY and its eight evidence files at `f472021b`.
- Made with this AUDIT: `evidence/A19_AUDIT_INTENT_SOURCES_2026-12-28.md` and `evidence/A19_AUDIT_COVERAGE_LEDGER_2026-12-28.md`.
- Baselines: trading-system-prod-snapshot at `970aabf3`; algocore_system at `f472021b`.
- Outside sources: the documentation of pytest 9.0 on its output (docs.pytest.org, "Managing pytest's output"), read on 28-Dec-2026.
- Drafts and scripts are not committed to `main` (D-17).
