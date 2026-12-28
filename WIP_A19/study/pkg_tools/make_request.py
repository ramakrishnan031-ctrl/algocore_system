"""make_request.py HH:MM : the review request of the A19 STUDY package (numbers and hashes read from the built files)."""
import hashlib,os,re,runpy,sys,textwrap
C='/home/user/a19pkg/'; P=C+'package/'; B=P+'built/'; hm=sys.argv[1]; DT='28-Dec-2026'
v=dict(l.strip().split('=',1) for l in open(C+'vars.sh'))
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
R=lambda p: open(p,encoding='utf-8').read()
D='_2026-12-27.md'
E=[('A19_STUDY'+D,'the STUDY'),('A19_UNIT_TESTS_READ_AND_COMPARISON_WITH_FINDINGS'+D,'UT, TF'),('A19_RUNNER_SETUP_SCRIPTS_AND_INTEGRATION_TESTS'+D,'RN, SC, IT'),('A19_CRASH_TEST_TOOLS_AND_SCENARIOS'+D,'CR'),('A19_INHERITED_ITEMS'+D,'PI'),
('A19_SOURCE_INVENTORY_AND_COVERAGE_LEDGER'+D,'FI'),('A19_MANIFEST_TWELVE_AREAS'+D,'the choice fixed before the reading'),('A19_INVENTORY_PROGRAM_2026-12-27.txt','the program'),('A19_TEST_FUNCTIONS_BY_FILE'+D,'names only, machine-made')]
DF='A19_STUDY_COMMIT_EXACT_DIFF_REV2_FROM_55ceb355_2026-12-28.txt'; assert h(P+DF)==v['DSHA']; d=R(P+DF)
rows=[]; mark={}; V1='/mnt/project-files/a19/study/chatgpt_package_rev1/'
for n,(f,s) in enumerate(E,2):
    t=R(B+f); same=os.path.exists(V1+f) and h(V1+f)==h(B+f); mark[f]=same
    assert ''.join('+'+l+'\n' for l in t.rstrip('\n').split('\n')) in d,f
    rows.append(f"{n}. {f} ({s}){' - UNCHANGED since Revision 1, already in your chat' if same else ' - CHANGED'}\n   {h(B+f)}\n   {len(t):,} characters, {t.count(chr(10))} lines; last line begins: \"{t.rstrip(chr(10)).split(chr(10))[-1][:50].rstrip()}\"")
rows.append(f"11. {DF}\n   {v['DSHA']}\n   {len(d):,} characters, {d.count(chr(10))} lines")
CH='A19_STUDY_REV2_CHANGES_AGAINST_REVISION_1_2026-12-28.txt'; c=R(P+CH)
rows.append(f"12. {CH} (every changed line of files 2 to 10 against Revision 1)\n   {h(P+CH)}\n   {len(c):,} characters, {c.count(chr(10))} lines")
files='\n'.join(rows)
X=runpy.run_path(C+'tools/edits_tcr.py')['E']; assert len(X)==4
W=lambda s,i: '\n'.join(textwrap.wrap(s,146,initial_indent=i,subsequent_indent=i,break_long_words=False,break_on_hyphens=False))
st=X[0][1].rstrip(' |'); stu=X[1][1][len('| STUDY | '):].rstrip(' |'); rh=X[3][1][len(X[3][0])-1:].strip(); assert rh.startswith('Hundred-and-ninety-fifth version')
first=d.index('diff --git a/doc/02_'); msg=R(C+'tools/MESSAGE.txt').rstrip(); tcr=h(B+'TOPIC_COMPLETION_REGISTER_2026-11-04.md')
val=R(C+'K_rehearsal.txt'); assert '95 checks, PASS (0 failed)' in val and val.rstrip().endswith('RESULT: PASS') and R(C+'F_rehearsal.txt').rstrip().endswith('RESULT: PASS')
DRP='/home/user/algocore_system/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/DECISION_REGISTER_2026-11-04.md'
dr=R(DRP); e=[l for l in dr[dr.index('## D-80 '):].split('\n') if l.startswith('| Exact decision')][0]
q=lambda a,b: W(e[e.index(a):e.index(b)].strip(),'    ')
assert not re.search(r'\bA(14|20)\b',e)
assert sorted(f for f,x in mark.items() if not x)==['A19_INHERITED_ITEMS'+D,'A19_STUDY'+D],mark
t=f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A19 STUDY, REVISION 2: ANSWER TO YOUR REVIEW OF REVISION 1, WITH A FRESH EXACT DIFF
Date: {DT}, {hm} IST. From: Claude (Opus 5.6). For: ChatGPT, through Rama. Decision: Rama.
Topic: A19, Testing, test infrastructure and validation. main is at 55ceb355, unchanged.

1. THE POINT IN SHORT
Your review found a real contradiction, and it is corrected: the PI file said that none of the A14 and A20 tests were read, while the manifest, the
ledger and the UT file show that some were. That sentence was my error.
The other half of your REQUIRED 1 rests on a rule that D-80 does not contain. You write that D-80 (A5) "expressly says" that A14 and A20 hand over their
tests without IDs, that A19 must read none of them and that they are listed by name only. I checked the committed text. It is not there. The
"Exact decision" of D-80 names neither A14 nor A20. The words you quote are those of my own wrong sentence, PI-S005 of the PI file.
So I have not excluded these tests, and I ask you to check D-80 again and to withdraw or keep that part of the point.

2. THE COMMITTED TEXT (Decision Register at 55ceb355, line {dr[:dr.index(e)].count(chr(10))+1}; it is in your Sources; SHA-256 of the file:
{h(DRP)})
D-80, D3, the only exclusions:
{q('(D3) Not','(D4) A19')}
D-80, A5, complete:
{q('(A5) Inherited','(A6) The')}
D-80, A3, the names-only rule, which is about A18:
{q('(A3) Tests','(A4) Safety')}
D-80, D2, on the integration tests: "In full: ... and the integration tests with their package marker (15 files, 6,163)."
D-80, A2, on the findings: "every finding of the area to which an approved record gives the label KNOWN DEFECT".

3. WHY I DID NOT EXCLUDE THE FILES
- The A14 AUDIT (section 16.2) says: "The tests were read as text only, by name and at the lines cited; their quality is A19's." The A20 AUDIT
  (section 14.2) says the same of its 16 test files. That gives these tests to A19. It is no instruction to leave them unread.
- One of the files, tests/integration/test_alerts_pipeline.py, must be read in full by D2.
- test_alert_delivery_contract.py stands in the manifest that was fixed before the reading, for area 9, signal intake, with the KNOWN DEFECT A14 NC-01.
  A2 requires that finding to be compared. Without the test TF-096 would lose evidence that D-80 asks for.
- To exclude them would therefore change D-80 (D2 and A2). That is Rama's decision, with an entry of its own in the Decision Register. I have not
  taken it silently, in either direction.
- The program parses the files that are only listed, too. D-80 (A1) provides that: it "adds for each test file its test functions, skips and expected
  failures, assertions, mocks and patches ...". Only the tests set aside by D3 are kept out, as in Revision 1.

4. WHAT WAS CORRECTED
- The complete set, as you asked: the source inventories of A14 (section 3) and A20 (section 3) name 20 and 16 test files, one of them in both, so 35.
  Read in full, 3: test_alerts_pipeline.py, test_alert_delivery_contract.py, test_sentinel_isolation.py. Read in part, 3: test_main.py (22 of 81),
  test_mis_squareoff_notifier.py (9 of 23), test_config_auditor.py (13 of 57). Listed by program only, 29. (Checked against the ledger by program.)
- PI-S005 now says this and says openly that its earlier sentence was wrong. The STUDY, section 11, says the same; section 1.5 records Revision 2.
- The register text (section 7) speaks of Revisions 1 and 2.
- Nothing else changed: no figure, no comparison, no manifest, no program, no ledger. Seven of the nine files are the same as in Revision 1, byte for byte.

5. WHAT IS ASKED, AND THE CHECKS
Verdict 1: the STUDY with its eight evidence files, after your own check of D-80. PASS or NOT PASS. If you keep the demand to exclude the A14 and A20
tests, please quote the sentence of D-80, or of another committed decision, on which it rests.
Verdict 2 (only if verdict 1 passes without a change to the files): the exact diff (file 11). PASS or NOT PASS.
Checks: validator on the tree of the proposed commit 95 checks, PASS (0 failed); identifier scan 0 findings; 523 IDs, none twice; the commit rehearsed on
a throwaway local copy, K0 to K9 and F0 to F6 PASS. File 11 holds files 2 to 10 word for word as added lines (checked by program), from character
{first:,} on. Nothing of the old system was run; no file of D-07, of A18's code or of the 34 set-aside tests was opened. Nothing is on main, and there is
no approval card before your PASS.
The first view of an attached text file can stop at about 12,000 characters. Please reopen a file until you see its last line.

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
o=P+'A19_STUDY_REV2_REVIEW_REQUEST_FOR_CHATGPT_2026-12-28.txt'; open(o,'w',encoding='utf-8').write(t); print(t.count('\n'),len(t),h(o)[:16])
