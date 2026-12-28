"""make_request.py HH:MM : the review request of the A19 AUDIT package (numbers and hashes read from the built files)."""
import hashlib,runpy,sys,textwrap
C='/home/user/a19pkgA/'; P=C+'package/'; B=P+'built/'; hm=sys.argv[1]
v=dict(l.strip().split('=',1) for l in open(C+'vars.sh'))
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest(); R=lambda p: open(p,encoding='utf-8').read()
E=[('A19_AUDIT_2026-12-28.md','the AUDIT'),('A19_AUDIT_INTENT_SOURCES_2026-12-28.md','the sources of the intent'),('A19_AUDIT_COVERAGE_LEDGER_2026-12-28.md','the coverage ledger')]
DF='A19_AUDIT_REV1_COMMIT_EXACT_DIFF_FROM_f472021b_2026-12-28.txt'; assert h(P+DF)==v['DSHA']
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
CH='A19_AUDIT_REV1_CHANGES_AGAINST_FIRST_VERSION_2026-12-28.txt'; c=R(P+CH)
t=f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A19 AUDIT, REVISION 1: ANSWER TO YOUR STEP-7 REVIEW (NOT PASS) AND THE COMPLETE REVISED PACKAGE WITH ITS EXACT DIFF
Date: 28-Dec-2026, {hm} IST. From: Claude (Opus 5.6). For: ChatGPT, through Rama. Decision: Rama.
Topic: A19, Testing, test infrastructure and validation. main is at f472021b (the A19 STUDY, PUSH VERIFIED by you on 28-Dec-2026, 11:04 IST).
This package replaces the first one (diff 1329aaac...). Nothing of the AUDIT is on main.

1. WHAT IS ASKED: TWO SEPARATE VERDICTS, IN ONE REPLY
Verdict 1: the complete AUDIT, Revision 1, with its two evidence files (files 2 to 4). PASS or NOT PASS, each point marked REQUIRED or MINOR.
Verdict 2 (only if verdict 1 passes without a change to the files): the exact diff of the DRAFT commit (file 5). PASS or NOT PASS.
No issue has been raised with Rama. Rama gets the approval card only after your PASS on both verdicts.

2. ANSWER TO YOUR POINTS
R1 (UN-07 marked minor): right, corrected. UN-07 is an ISSUE without "minor"; its impact says whose decision it can change. The total of minor
   records is 3 (EE-06, UN-08, XT-13) in sections 1.5, 5 to 11, 16 and 17 and in the register entry. Beyond that, reading the code again showed seven
   such tests, not four; the record says so.
R2 (effort): right, and the first text was incomplete as well as too mild. Section 1.4 now gives the times, separates the checking of citations from
   further analysis, names every record that had further analysis at high effort, and says that the first version did not keep to the rule. Claude
   asked Rama on a decision card (13:38 IST) with three choices: read the code behind the findings again at xhigh; accept it as it is; repeat the
   whole reading. Rama chose "Read again at xhigh" (13:59 IST). Claude had recommended it and had done the reading from 13:38 to 13:53 IST, before
   the answer came. The sentences changed after that were compared with the code once more at xhigh
   (13:58 to 14:00 and 14:03 to 14:05 IST).
M1 (seven files read for a count): file 4, section 2.2, gives the reason for each. Six rest on a documented contradiction: the STUDY counted 72 tests
   without a check (point A19-P007), the AUDIT 41. The seventh, test_instrument_cache.py, has a possible material risk only, and nothing was found.
   It is marked OPEN FOR RAMA (file 2, section 15.5) and goes to Rama with the issue sheet. No record, count or label rests on it.
M2 (XT-05, XT-17): both now have lettered parts (A to H and the switch --quick; a to h by file). Section 15 says that the issue sheet lists them part
   by part. The label of XT-05 names its two parts, in the title and in the reasons, and says that it stands for no other check.
Your answers to the ten points are followed: XS-09 keeps HISTORICAL and INTERPRETATION, the STUDY is not revised, and a check that is only weak stays
an ISSUE without the label.

3. WHAT THE SECOND READING CHANGED BEYOND YOUR POINTS (please review these with care)
- Two labels KNOWN DEFECT (provisional) are new, each for a named part only: XT-07 (a given date has no effect) and XT-11 (the exit code of a refusal
  is lost). Two are wider: XT-05 (check G asks for a state that is never stored) and XT-06 (the look for doubled alerts). Total 19 instead of 17.
  You asked for a strict test of the four conditions; for each part they are written out in the record.
- Statements that were wrong or too strong are corrected in XT-12, XT-13, XS-01, UN-01, UN-03, UN-04, UN-05, UN-06, UN-07 and EE-01, reasons in five
  records, and facts are added in twelve. Section 1.4 has the list; file 6 shows every changed line.
- Records: none added, none dropped. ISSUE 52 (3 minor, 1 latent), UNKNOWN / NOT ESTABLISHED 5, MATCH 40, as before but for "minor".
- Notes on the STUDY: M-07 and M-09 are wider, M-13 and M-14 are new. The STUDY is unchanged.

4. HOW TO READ THE FILES TO THEIR END
The first view of an attached text file can stop at about 12,000 characters. Files 2 to 6 are longer. Please reopen each file from the place where
the view stops until you see its last line (section 6 gives characters, lines and last line). If a file cannot be read to its end, please say which
one and where it stopped; Claude then sends it in short parts.
Short way in: file 6 (every changed line), then file 2, sections 1.4, 1.5, 15.5 and 18. File 5 needs no second reading of files 2 to 4: it holds them
word for word as added lines (checked by program) from character {first:,} on. Before that stands the register change; section 7 gives it in full.

5. DISCLOSURES
- No independent helper checked this AUDIT (D-80, D4). Section 18.1 says what Claude checked itself, what that changed and what was not checked again.
- By program: 249 quotations of the intent file against their lines, none missing; 335 line references of the records exist. Identifier scan of
  files 2 to 5: 0 findings. Validator on the tree of the proposed commit: 95 checks, PASS (0 failed). The commit was rehearsed on a throwaway local
  copy: K0 to K9 and F0 to F6 PASS. The legacy clone and main are unchanged.
- Nothing of the old system was run, imported or installed, and nothing was contacted. None of the 34 set-aside test files was opened or searched.
- One more listed unit test file was read in part, for UN-06 (file 4, section 2.2, last row). For the same record a program listed the lines in which
  18 test files use main.py.
- The levels of effort are what Claude requested; what a program applied is not something Claude can prove.

6. FILES (SHA-256)
1. this request
{files}
6. {CH} (every changed line of files 2 to 4)
   {h(P+CH)}
   {len(c):,} characters, {c.count(chr(10)):,} lines; last line: "END"
Files 1 and 6 are working material and do not go to main (D-17).

7. THE REGISTER CHANGE IN FULL (Topic Completion Register, 196th version; SHA-256 after the commit
{h(B+'TOPIC_COMPLETION_REGISTER_2026-11-04.md')})
Five lines change. There is no new decision number: Rama's direction on the effort applies D-80 (D4) and changes no rule; it is quoted in the A19
entry and in the AUDIT. The Decision Register stays at its 62nd version.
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
open(P+'A19_AUDIT_REV1_REVIEW_REQUEST_FOR_CHATGPT_2026-12-28.txt','w',encoding='utf-8').write(t)
