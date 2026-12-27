"""make_request.py HH:MM : the review request of the A19 STUDY package (numbers and hashes read from the built files)."""
import hashlib,re,runpy,sys,textwrap
C='/home/user/a19pkg/'; P=C+'package/'; B=P+'built/'; hm=sys.argv[1]; DT='27-Dec-2026'
v=dict(l.strip().split('=',1) for l in open(C+'vars.sh'))
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
R=lambda p: open(p,encoding='utf-8').read()
D='_2026-12-27.md'
E=[('A19_STUDY'+D,'the STUDY'),('A19_UNIT_TESTS_READ_AND_COMPARISON_WITH_FINDINGS'+D,'UT, TF'),('A19_RUNNER_SETUP_SCRIPTS_AND_INTEGRATION_TESTS'+D,'RN, SC, IT'),('A19_CRASH_TEST_TOOLS_AND_SCENARIOS'+D,'CR'),('A19_INHERITED_ITEMS'+D,'PI'),
('A19_SOURCE_INVENTORY_AND_COVERAGE_LEDGER'+D,'FI'),('A19_MANIFEST_TWELVE_AREAS'+D,'the choice fixed before the reading'),('A19_INVENTORY_PROGRAM_2026-12-27.txt','the program'),('A19_TEST_FUNCTIONS_BY_FILE'+D,'names only, machine-made')]
DF='A19_STUDY_COMMIT_EXACT_DIFF_FROM_55ceb355_2026-12-27.txt'; assert h(P+DF)==v['DSHA']; d=R(P+DF)
rows=[]
for n,(f,s) in enumerate(E,2):
    t=R(B+f); assert ''.join('+'+l+'\n' for l in t.rstrip('\n').split('\n')) in d,f
    rows.append(f"{n}. {f} ({s})\n   {h(B+f)}\n   {len(t):,} characters, {t.count(chr(10))} lines; last line begins: \"{t.rstrip(chr(10)).split(chr(10))[-1][:50].rstrip()}\"")
rows.append(f"11. {DF}\n   {v['DSHA']}\n   {len(d):,} characters, {d.count(chr(10))} lines")
files='\n'.join(rows)
X=runpy.run_path(C+'tools/edits_tcr.py')['E']; assert len(X)==4
W=lambda s,i: '\n'.join(textwrap.wrap(s,146,initial_indent=i,subsequent_indent=i,break_long_words=False,break_on_hyphens=False))
st=X[0][1].rstrip(' |'); stu=X[1][1][len('| STUDY | '):].rstrip(' |'); rh=X[3][1][len(X[3][0])-1:].strip(); assert rh.startswith('Hundred-and-ninety-fifth version')
first=d.index('diff --git a/doc/02_'); msg=R(C+'tools/MESSAGE.txt').rstrip(); tcr=h(B+'TOPIC_COMPLETION_REGISTER_2026-11-04.md')
val=R(C+'K_rehearsal.txt'); assert '95 checks, PASS (0 failed)' in val and val.rstrip().endswith('RESULT: PASS') and R(C+'F_rehearsal.txt').rstrip().endswith('RESULT: PASS')
t=f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A19 STUDY: COMPLETE PACKAGE FOR CHATGPT'S STEP-5 REVIEW, WITH THE EXACT DIFF OF ITS COMMIT
Date: {DT}, {hm} IST. From: Claude (Opus 5.6). For: ChatGPT, through Rama. Decision: Rama.
Topic: A19, Testing, test infrastructure and validation. main is at 55ceb355 (the A19 opening, PUSH VERIFIED by you).

1. WHAT IS ASKED: TWO SEPARATE VERDICTS, IN ONE REPLY
Verdict 1: the complete STUDY with its eight evidence files (files 2 to 10). PASS or NOT PASS, each point marked REQUIRED or MINOR.
Verdict 2 (only if verdict 1 passes without a change to the files): the exact diff of the DRAFT commit (file 11). PASS or NOT PASS.
Nothing of the STUDY is on main. The AUDIT has not started. Rama gets the approval card for the commit only after your PASS.

2. HOW TO READ THE FILES
- The first view of an attached text file can stop at about 12,000 characters. Please reopen each file until you see its last line (section 6 gives it).
  If a file cannot be read to its end, please name it and the place; I then send that part in short pieces.
- Start with file 2: section 2 is the short summary, section 1.8 says where the six questions of your direction are answered.
- File 10 is a machine-made list of 5,896 test names; a sample of it is enough. File 9 is the program that made it.
- File 11 needs no second reading: it holds files 2 to 10 word for word as added lines (checked by program) from character {first:,} on, and before
  them the register change, which section 7 gives in full.

3. WHAT THE STUDY SAYS, IN SHORT
- All 448 files are listed (145,134 lines, 5,896 test functions). Read: 158 in full, 30 in part, 24 at single places; 236 are listed by name only.
- 121 recorded findings (66 of the 99 KNOWN DEFECT findings, 55 ISSUE findings) are compared with 1,162 tests in 94 unit test files. By reading, none of
  them would have made one of the read tests fail. For 18 a test asserts the reported behaviour as right; for 54 the case was not built.
- The limit of five ISSUE findings an area leaves out 104; they are named by ID, area by area (file 2, section 9). So are the 33 KNOWN DEFECT
  findings not compared.
- The crash scenarios print their 82 assertions and never evaluate them; no job or hook runs the tests; no measurement of coverage exists.
- 98 inherited items keep owner, class and status. 22 points go to the AUDIT. Nothing is classified as ISSUE, MATCH or KNOWN DEFECT.

4. ONE DEVIATION FROM D-80, STATED OPENLY
Two test files of parts that D-77 sets aside (test_fix133_trade_journal.py, 5 tests; test_gemini_premarket_brief.py, 25 tests) had come into the list
of files to read by my mistake and were read. D-80 (D3) allows their names only. They are taken out: they count as listed, and nothing rests on them
(file 2, section 1.5; file 3, UT-S020). The list of file 8 is unchanged and still names them. Please say whether you want more than this statement.

5. HOW IT WAS CHECKED (D-80, D4), AND LIMITS
- No independent helper checked it. I opened the sources again in a separate pass; file 2, section 1.5, says what was opened twice, what was not and
  what the pass changed. The largest change: nine findings lost the mark "a test asserts it as right", because the test would not in fact fail.
- All counts are my own programs' results; you have not reproduced them, and the files say so.
- By program: 520 IDs defined, none twice; every cited ID and every line cited in the comparison exists. Identifier scan: 0 findings. Validator on the tree of
  the proposed commit: 95 checks, PASS (0 failed). The commit was rehearsed on a throwaway local copy: K0 to K9 and F0 to F6 PASS.
- File 8 was fixed before the reading (commit 48438138 of wip/a19-topic, SHA-256 c15794f3...). The copy here differs from it by one hyphen in each of three
  class names, because the validator takes a word of 32 or more letters and digits for a key; without them the hash is the old one (checked by
  program; file 2, section 1.4). For the same kind of reason crash scenarios are written with a hyphen between CT and the number.
- Safety: nothing of the old system was run, imported or installed, no credential file was opened, no outside service was contacted; the legacy
  clone and main are unchanged. No A18 production code and no file of ops_dashboard/tests/ was opened; of A18's tests only names and the program's
  counts were used.

6. FILES (SHA-256)
1. this request
{files}
File 1 is working material and does not go to main (D-17).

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
o=P+'A19_STUDY_REVIEW_REQUEST_FOR_CHATGPT_2026-12-27.txt'; open(o,'w',encoding='utf-8').write(t); print(t.count('\n'),len(t),h(o)[:16])
