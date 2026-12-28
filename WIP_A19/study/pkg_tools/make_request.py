"""make_request.py HH:MM : the review request of the A19 STUDY package (numbers and hashes read from the built files)."""
import hashlib,re,runpy,sys,textwrap
C='/home/user/a19pkg/'; P=C+'package/'; B=P+'built/'; hm=sys.argv[1]; DT='28-Dec-2026'
v=dict(l.strip().split('=',1) for l in open(C+'vars.sh'))
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
R=lambda p: open(p,encoding='utf-8').read()
D='_2026-12-27.md'
E=[('A19_STUDY'+D,'the STUDY'),('A19_UNIT_TESTS_READ_AND_COMPARISON_WITH_FINDINGS'+D,'UT, TF'),('A19_RUNNER_SETUP_SCRIPTS_AND_INTEGRATION_TESTS'+D,'RN, SC, IT'),('A19_CRASH_TEST_TOOLS_AND_SCENARIOS'+D,'CR'),('A19_INHERITED_ITEMS'+D,'PI'),
('A19_SOURCE_INVENTORY_AND_COVERAGE_LEDGER'+D,'FI'),('A19_MANIFEST_TWELVE_AREAS'+D,'the choice fixed before the reading'),('A19_INVENTORY_PROGRAM_2026-12-27.txt','the program'),('A19_TEST_FUNCTIONS_BY_FILE'+D,'names only, machine-made')]
DF='A19_STUDY_COMMIT_EXACT_DIFF_REV1_FROM_55ceb355_2026-12-28.txt'; assert h(P+DF)==v['DSHA']; d=R(P+DF)
rows=[]
for n,(f,s) in enumerate(E,2):
    t=R(B+f); assert ''.join('+'+l+'\n' for l in t.rstrip('\n').split('\n')) in d,f
    rows.append(f"{n}. {f} ({s})\n   {h(B+f)}\n   {len(t):,} characters, {t.count(chr(10))} lines; last line begins: \"{t.rstrip(chr(10)).split(chr(10))[-1][:50].rstrip()}\"")
rows.append(f"11. {DF}\n   {v['DSHA']}\n   {len(d):,} characters, {d.count(chr(10))} lines")
CH='A19_STUDY_REV1_CHANGES_AGAINST_FIRST_VERSION_2026-12-28.txt'; c=R(P+CH)
rows.append(f"12. {CH} (every changed line of files 2 to 10, old and new)\n   {h(P+CH)}\n   {len(c):,} characters, {c.count(chr(10))} lines")
files='\n'.join(rows)
X=runpy.run_path(C+'tools/edits_tcr.py')['E']; assert len(X)==4
W=lambda s,i: '\n'.join(textwrap.wrap(s,146,initial_indent=i,subsequent_indent=i,break_long_words=False,break_on_hyphens=False))
st=X[0][1].rstrip(' |'); stu=X[1][1][len('| STUDY | '):].rstrip(' |'); rh=X[3][1][len(X[3][0])-1:].strip(); assert rh.startswith('Hundred-and-ninety-fifth version')
first=d.index('diff --git a/doc/02_'); msg=R(C+'tools/MESSAGE.txt').rstrip(); tcr=h(B+'TOPIC_COMPLETION_REGISTER_2026-11-04.md')
val=R(C+'K_rehearsal.txt'); assert '95 checks, PASS (0 failed)' in val and val.rstrip().endswith('RESULT: PASS') and R(C+'F_rehearsal.txt').rstrip().endswith('RESULT: PASS')
t=f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A19 STUDY, REVISION 1: COMPLETE CORRECTED PACKAGE FOR CHATGPT'S STEP-5 REVIEW, WITH A FRESH EXACT DIFF
Date: {DT}, {hm} IST. From: Claude (Opus 5.6). For: ChatGPT, through Rama. Decision: Rama.
Topic: A19, Testing, test infrastructure and validation. main is at 55ceb355, unchanged. Your review: NOT PASS, 2 REQUIRED, 1 MINOR. All three are applied.

1. WHAT IS ASKED: TWO SEPARATE VERDICTS, IN ONE REPLY
Verdict 1: the complete STUDY with its eight evidence files (files 2 to 10). PASS or NOT PASS, each point marked REQUIRED or MINOR.
Verdict 2 (only if verdict 1 passes without a change to the files): the exact diff of the DRAFT commit (file 11). PASS or NOT PASS.
Nothing of the STUDY is on main. The AUDIT has not started. Rama gets the approval card for the commit only after your PASS.

2. YOUR POINTS AND WHAT WAS DONE
REQUIRED 1, tests of A18 and of the D-77 parts by name only. APPLIED.
- 34 unit test files are set aside: 14 of A18, 20 of D-77 (601 test functions, 11,122 lines). They stand as a fixed list in the program (file 9,
  SET_ASIDE). Taken from them: file name, number of lines, names of the tests with their lines, by a search of git for the lines that begin a test.
  Their text is no longer loaded or parsed. No import, patch, mock, assertion, helper, parameter list, skip or mark of them is recorded or used.
- The old output is discarded and all figures were made again without these files. The ledger shows them as "names only" with dashes (file 7, sections
  3 to 5); the name list carries no production files for them (file 10).
- Stated openly as a second deviation from D-80 (D3): file 2, section 1.5; file 7, FI-S005 and FI-S007.
- How the list was made: from the first version's result, that is from the production files that the test files named. I use nothing else of that result.
  I added test_gemini_data_integrity_check.py, because D-77 sets a part of the tested program aside.
- Two files that name a file of reports/ are NOT on the list: tests/integration/test_full_signal_flow.py and tests/unit/test_reconciler_product_filter.py.
  They test the signal flow and the reconciler; D-80 (D2) and the fixed manifest have them read. If you want them treated otherwise, please say so.
- The program now also opens no production file of D-77 (the first version had looked up names in some of them, though in none of A18 or ops_dashboard/).
- The two files that you accepted as disclosed (test_fix133_trade_journal.py, test_gemini_premarket_brief.py) are among the 34; the texts say that
  nothing of their contents is used.
REQUIRED 2, the filter of D-07 before any file is loaded. APPLIED.
- The program takes the list of paths from git (names only), removes the prohibited paths, and only then loads a file. The patterns are written as D-07 has
  them: config/accounts.csv; .env*, *.local.yaml and *token*.json as patterns for the file name in every folder; and the step2 text file by its path.
- One function loads every text; it stops the program for a file of D-07, of A18, of D-77 or of the 34 set-aside tests.
- Checked by path only: of the 1,438 paths three are prohibited (.env.example, config/accounts.csv, the step2 text file); none is among A19's 448. The
  first version therefore had loaded none of them. No prohibited file was opened or searched for this correction.
MINOR, the naming rule. APPLIED: FI-S002 now names both forms, test_*.py and *_test.py, and says that no file of the second form is among the 448.

3. WHAT CHANGED IN THE FIGURES, AND WHAT DID NOT
Old -> new, the new ones without the set-aside files:
  cases by literal parameter lists             6,156 -> 5,482 (of 5,295 test functions)
  parameter lists that are calculated          29 -> 28
  tests without a check in their own body      114 -> 111; without any check 75 -> 72
  calls of pytest.skip                         8 in 4 files -> 7 in 3 files
  pairs of tests with the same body            4 -> 3
  uses of the real data store                  446 in 127 files -> 400 in 114
  Mock or MagicMock objects                    1,454 in 113 files -> 1,409 in 102; with a spec 155 -> 153
  files with hand-made stand-in classes        95 -> 86
  checks on the text of a source file          67 in 34 files -> 51 in 26 (now called uses, which they are, no longer tests)
  another process started                      37 in 21 files -> 36 in 20
  production files that no test names          28 of 232 -> 24 of 197 (A18 and D-77 left out on both sides)
Read status: 158 in full, 30 in part, 24 at single places, 202 listed by program (before: 236), 34 names only.
Unchanged: 448 files, 145,134 lines, 5,896 test functions; every name and line of the name list (compared by program); the files read; the 121 findings
compared and their codes; the 98 inherited items; the 22 points for the AUDIT; the manifest (file 8, same SHA-256 as before). No set-aside file had been
used for the comparison. Four of its rows rest on a search for a name over the test files (TF-029, TF-082, TF-113, TF-117); the searches were repeated
without the set-aside files, with the same result.
Files changed: 2, 3 (three statements), 4 (one figure), 6 (two rows), 7, 9, 10, 11. File 5 differs in its revision line only. File 12 shows every changed line.

4. HOW TO READ THE FILES
- The first view of an attached text file can stop at about 12,000 characters. Please reopen each file until you see its last line (section 6 gives it).
  If a file cannot be read to its end, please name it and the place; I then send that part in short pieces.
- For a second reading, file 12 with file 9 and file 7, sections 1 to 3 and 5, covers the corrections. The file names keep the date of the first version.
- File 11 needs no second reading: it holds files 2 to 10 word for word as added lines (checked by program) from character {first:,} on, and before
  them the register change, which section 7 gives in full.

5. HOW IT WAS CHECKED (D-80, D4), AND LIMITS
- No independent helper checked it. For Revision 1 I compared the old and the new inventory by program: for the 414 files that are not set aside every
  record is the same; for the 34 only names, lines and test names remain.
- All counts are my own programs' results; you have not reproduced them, and the files say so.
- By program: 523 IDs defined, none twice; every cited ID and every line cited in the comparison exists. Identifier scan: 0 findings. Validator on the tree of
  the proposed commit: 95 checks, PASS (0 failed). The commit was rehearsed on a throwaway local copy: K0 to K9 and F0 to F6 PASS.
- Safety: nothing of the old system was run, imported or installed, no credential file was opened, no outside service was contacted; the legacy
  clone and main are unchanged. No A18 production code and no file of ops_dashboard/tests/ was opened.

6. FILES (SHA-256)
1. this request
{files}
Files 1 and 12 are working material and do not go to main (D-17).

7. THE REGISTER CHANGE IN FULL (Topic Completion Register, 195th version; SHA-256 after the commit
{tcr})
Four lines change; nothing is removed except the sentences named here.
(a) Status. The words "This entry was submitted ..." to "... (D-80, A4)." are replaced by:
{W(st,'    ')}
(b) STUDY. "Not committed yet. ..." is replaced by:
{W(stu,'    ')}
(c) Publication reference: "(not yet created)" becomes "with the STUDY and its evidence".
(d) Revision history, added at the end:
{W(rh,'    ')}

8. THE PROPOSED COMMIT (FILE 11)
Base {v['BASE']}; tree after the commit {v['TREE']}.
Ten files: files 2 to 10, new, in the topic folder of D-28, and the Topic Completion Register. No new decision, so the Decision Register stays at its
62nd version. Commit message, word for word:
-----
{msg}
-----

9. NEXT
1. Your two verdicts. 2. Rama's approval of the commit. 3. Commit, push, your PUSH VERIFIED. 4. Only then the AUDIT (step 6): the 22 points of file 2,
section 14, against the sources of intent of section 15.1. If you want an order or a limit for the AUDIT, please put it into the same reply.
No change to ChatGPT's Sources at this step. Please reply to Rama with one .txt file for Claude.
END
"""
bad=[l for l in t.split('\n') if len(l)>160]; assert not bad,bad
o=P+'A19_STUDY_REV1_REVIEW_REQUEST_FOR_CHATGPT_2026-12-28.txt'; open(o,'w',encoding='utf-8').write(t); print(t.count('\n'),len(t),h(o)[:16])
