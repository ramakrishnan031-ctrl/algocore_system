"""make_request.py HH:MM : the review request of the A19 AUDIT package (numbers and hashes read from the built files)."""
import hashlib,runpy,sys,textwrap
C='/home/user/a19pkgA/'; P=C+'package/'; B=P+'built/'; hm=sys.argv[1]
v=dict(l.strip().split('=',1) for l in open(C+'vars.sh'))
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest(); R=lambda p: open(p,encoding='utf-8').read()
E=[('A19_AUDIT_2026-12-28.md','the AUDIT'),('A19_AUDIT_INTENT_SOURCES_2026-12-28.md','the sources of the intent'),('A19_AUDIT_COVERAGE_LEDGER_2026-12-28.md','the coverage ledger')]
DF='A19_AUDIT_COMMIT_EXACT_DIFF_FROM_f472021b_2026-12-28.txt'; assert h(P+DF)==v['DSHA']
d=R(P+DF); rows=[]
for n,(f,s) in enumerate(E,2):
    t=R(B+f); assert ''.join('+'+l+'\n' for l in t.rstrip('\n').split('\n')) in d,f
    rows.append(f"{n}. {f} ({s})\n   {h(B+f)}\n   {len(t):,} characters, {t.count(chr(10)):,} lines; last line begins: \"{t.rstrip(chr(10)).split(chr(10))[-1][:58].rstrip()}\"")
rows.append(f"5. {DF} (the exact diff)\n   {v['DSHA']}\n   {len(d):,} characters, {d.count(chr(10)):,} lines")
files='\n'.join(rows)
X=runpy.run_path(C+'tools/edits_tcr.py')['E']; assert len(X)==4
W=lambda s: '\n'.join(textwrap.wrap(s,146,initial_indent='    ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False))
rh=X[3][1][len(X[3][0])-1:].strip(); assert rh.startswith('Hundred-and-ninety-sixth version')
st=X[0][1]; st=st[st.index('The AUDIT stage'):].rstrip(' |'); note,au=X[1][1].split('\n'); note=note[note.index('The AUDIT, section 13'):].rstrip(' |'); au=au[len('| AUDIT | '):].rstrip(' |')
first=d.index('diff --git a/doc/02_'); msg=R(C+'tools/MESSAGE.txt').rstrip()
k=R(C+'K_rehearsal.txt'); assert '95 checks, PASS (0 failed)' in k and k.rstrip().endswith('RESULT: PASS') and R(C+'F_rehearsal.txt').rstrip().endswith('RESULT: PASS')
t=f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A19 AUDIT: COMPLETE AUDIT PACKAGE FOR CHATGPT'S STEP-7 REVIEW, WITH THE EXACT DIFF OF THE DRAFT COMMIT
Date: 28-Dec-2026, {hm} IST. From: Claude (Opus 5.6). For: ChatGPT, through Rama. Decision: Rama.
Topic: A19, Testing, test infrastructure and validation. main is at f472021b (the A19 STUDY, PUSH VERIFIED by you on 28-Dec-2026, 11:04 IST).
Basis: D-80 and your reply of that time: the AUDIT from the fixed baseline 970aabf3, read-only and alone, checking the STUDY's claims independently,
the 22 points of its section 14 included.

1. WHAT IS ASKED: TWO SEPARATE VERDICTS, IN ONE REPLY
Verdict 1: the complete AUDIT with its two evidence files (files 2 to 4). PASS or NOT PASS, each point marked REQUIRED or MINOR.
Verdict 2 (only if verdict 1 passes without a change to the files): the exact diff of the DRAFT commit (file 5). PASS or NOT PASS.
Nothing of the AUDIT is on main. No issue has been raised with Rama. Rama gets the approval card only after your PASS on both verdicts.

2. HOW TO READ THE FILES TO THEIR END
The first view of an attached text file can stop at about 12,000 characters. Files 2 to 5 are longer. Please reopen each file from the place where
the view stops until you see its last line (section 6 gives characters, lines and last line). If a file cannot be read to its end, please say which
one and where it stopped; Claude then sends it in short parts.
Short way in: file 2, sections 1.5 (labels), 2 (coverage), 12 (what belongs together), 13 (notes on the STUDY), 17 (totals and gaps) and 18 (Claude's
check, and ten points for you). File 5 needs no second reading of files 2 to 4: it holds them word for word as added lines (checked by program) from
character {first:,} on. Before that stands the register change; section 7 gives it in full.

3. RESULT
- 97 records and rows in eight units: ISSUE 52 (4 minor, 1 latent), UNKNOWN / NOT ESTABLISHED 5, MATCH 40.
- KNOWN DEFECT (provisional) given 17: GU-01, EE-05, XT-02, XT-03, XT-04, XT-05 (check A only), XT-06 (time window only), XT-09 (source "logs"
  only), XT-14, XT-15, XT-16, XS-01, XS-04, XS-05, XS-06, TS-01 (failed question about the position only) and TS-03. Contested: none.
  In A19 the label means that a test, tool or script does not do its own job. It never says that the trading program is wrong (section 1.5; point 2
  of section 18.2 asks you whether this use of the rule is right).
- The main lines: (1) many checks cannot fail or pass without having looked, above all in the crash-test tools; (2) their PASS shows that commands ran,
  not that the wanted behaviour was seen; (3) two texts name two different runs as the check before a change goes live, and at least nine tests fail
  at the baseline by reading; (4) the planned tests of failures, a condition for real money in the old plan, were not built; (5) the real-order
  script can delete the protection of a share that is still held.
- What it means for the closed topics: no record changes. A passing test or a PASS of a scenario is no evidence against a finding.
- All 22 points of the STUDY are answered (file 4, section 3.1). Its 7 UNKNOWN items stay UNKNOWN (section 3.2). Of the 98 items of other topics 30
  were looked at again and found right; the others are taken as the STUDY left them.
- The independent check of the STUDY found errors in it. They are listed as M-01 to M-12 (file 2, section 13). The STUDY is not changed; whether the
  notes suffice, as with A15, is point 10 for you.
- Six conflicts between sources are listed and none is decided (section 15.3). No treatment and no design is proposed.

4. WHERE THE AUDIT WENT DEEPER THAN THE STUDY
Where a point, a count or a doubt led to a unit test file that the STUDY had only listed, the test in question was read, and no more of the file: 24
files, each with its reason in file 4, section 2.2. Claude reads D-80 (D2, D3 and A2) as allowing this for a contradiction, a critical path or a
material risk. For seven of the 24 the reason is only a count (does this test check anything?). Please say if you read D-80 otherwise (point 6 of
section 18.2).

5. DISCLOSURES
- No independent helper checked this AUDIT (D-80, D4). Claude checked it alone in four passes; section 18.1 says what they changed and what was not
  checked again. A check by the writer finds fewer errors than one by a second reader.
- By program: 248 quotations of the intent file against their lines, none missing; 292 line references of the records exist; all cited records of
  closed topics and statements of the STUDY exist. Identifier scan of files 2 to 5: 0 findings. Validator on the tree of the proposed commit: 95
  checks, PASS (0 failed). The commit was rehearsed on a throwaway local copy: K0 to K9 and F0 to F6 PASS. The legacy clone and main are unchanged.
- Nothing of the old system was run, imported or installed. Three small models of Claude's own show how the shell, Python and pytest behave
  (section 2.4). One outside source was read: the documentation of pytest on its output (section 19).
- Safety (D-07, D-80): no credential file was opened, nothing was contacted, and none of the 34 set-aside test files was opened or searched. No
  account number, address or machine path is copied.
- No occurrence of any finding is established: the snapshot holds no result of a run.

6. FILES (SHA-256)
1. this request
{files}
File 1 is working material and does not go to main (D-17).

7. THE REGISTER CHANGE IN FULL (Topic Completion Register, 196th version; SHA-256 after the commit
{h(B+'TOPIC_COMPLETION_REGISTER_2026-11-04.md')})
Five lines change. There is no new decision, so the Decision Register stays at its 62nd version.
(a) Status. "is committed as DRAFT only after that review has passed it and Rama has approved the commit" becomes "committed as DRAFT on 2026-12-28
(`f472021b`), after that review had passed it and Rama had approved the commit; ChatGPT verified it (PUSH VERIFIED, 28-Dec-2026)". The words
"the AUDIT stage (step 6) is next ..." to the end of the field are replaced by:
{W(st)}
(b) STUDY. The last sentence, "No point has been raised with Rama yet.", is replaced by:
{W(note)}
(c) AUDIT. "Not started (step 6)." is replaced by:
{W(au)}
(d) Publication reference: "with the STUDY and its evidence" becomes "with the STUDY, the AUDIT and their evidence".
(e) Revision history, added at the end:
{W(rh)}

8. THE PROPOSED COMMIT (FILE 5)
Base {v['BASE']}; tree after the commit {v['TREE']}.
Four files: files 2 to 4, new, and the Topic Completion Register. Commit message, word for word:
-----
{msg}
-----

9. NEXT
After your two verdicts and Rama's approval: commit and push, a check from a fresh clone, the post-push report for your PUSH VERIFIED, then the one
combined issue sheet for Rama (step 8), which you review before Rama gets it. No change to ChatGPT's 25 Sources at this step.
Please reply to Rama with one .txt file for Claude.
END
"""
bad=[l for l in t.split('\n') if len(l)>155]; print('long lines',len(bad),bad[:3]); print(len(t),'characters')
open(P+'A19_AUDIT_REVIEW_REQUEST_FOR_CHATGPT_2026-12-28.txt','w',encoding='utf-8').write(t)
