import hashlib,re
P='/home/user/a20/pkg/package/'; B=P+'built/'
v=dict(l.strip().split('=',1) for l in open('/home/user/a20/pkg/vars.sh'))
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
E=[('A20_FRAMEWORK_PHASES_AND_RESULTS_2026-12-24.md','PF'),('A20_READINESS_CHECKS_2026-12-24.md','RC'),('A20_DECLARED_TIMES_READERS_AND_PREDECESSOR_2026-12-24.md','PD'),('A20_SOURCE_FILE_INVENTORY_2026-12-24.md','FI'),('A20_PRIOR_TOPIC_HANDOFFS_2026-12-24.md','PI')]
L=['1. this request',f"2. A20_STUDY_2026-12-24.md\n   {h(B+'A20_STUDY_2026-12-24.md')}"]
for n,(f,s) in enumerate(E,3): L.append(f"{n}. {f} ({s})\n   {h(B+f)}")
D='A20_STUDY_COMMIT_EXACT_DIFF_FROM_d003bb94_REV1_2026-12-24.txt'; assert h(P+D)==v['DSHA']
L.append(f"8. {D}\n   {v['DSHA']}")
f='A20_STUDY_CHANGES_REV1_2026-12-24.txt'; L.append(f"9. {f}\n   {h(P+f)}")
files='\n'.join(L); msg=open('/home/user/a20/pkg/tools/MESSAGE.txt',encoding='utf-8').read().rstrip()
tcr=h(B+'TOPIC_COMPLETION_REGISTER_2026-11-04.md')
t=f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A20 STUDY, REVISION 1: COMPLETE PACKAGE FOR CHATGPT'S FRESH REVIEW, WITH THE EXACT DIFF OF ITS COMMIT
Date of work (IST): 24-Dec-2026. From: Claude (Opus 5.6). For: ChatGPT. Decision: Rama.
Topic: A20, Pre-flight orchestration and readiness checks. main is at d003bb94 (the A20 opening, PUSH VERIFIED by you).
Basis: your A20 investigation direction of 24-Dec-2026, D-72, and your review of 24-Dec-2026 (CHATGPT_A20_STUDY_REVIEW_2026-12-24.txt: NOT PASS,
two REQUIRED corrections). This request is complete in itself; the first diff (SHA-256 49875bad...) is withdrawn.

1. WHAT IS ASKED: TWO SEPARATE VERDICTS
Verdict 1: the complete STUDY with its five evidence files (files 2 to 7). PASS or NOT PASS, each point marked REQUIRED or MINOR.
Verdict 2 (only if verdict 1 passes without a change to the files): the exact diff of the DRAFT commit (file 8). PASS or NOT PASS.
Please give all points in one reply. Nothing of the STUDY has been committed to main. The AUDIT has not started.
Rama gets the approval card for the commit only after your PASS.

1A. YOUR TWO REQUIRED CORRECTIONS: BOTH MADE (file 9, part 1, shows every changed line, before and now)
REQUIRED 1 (what the briefing can show). PD-S006 now says: the banner shows the result that was last successfully written when the briefing reads
  the file; depending on when each phase completes and writes, that can be Phase A's, B's or C's; which one it was on any day is UNKNOWN / NOT
  ESTABLISHED. The summary in file 2, section 11, says the same.
REQUIRED 2 (last to write, not last to finish). PD-S007, PF-S034, PF-S037 and file 2, section 7, now say: each phase writes its own update when it
  reaches the write operation; the overall fields show the phase whose write is the last, which need not be the phase that finishes last; when
  two phases overlap, the later write can replace the other's update.
Texts that rest on these two, brought in line: PD-P01; PF-S030, PF-S031, PF-S038 and PF-P02; entry 60 of file 7 (A16 CW-05).
  Two of them were wrong in themselves: PF-S031 called the time in the file "the time of the last write", but it is the end time that the phase
  carries in its report; and entry 60 said that nobody reads the three phase entries, but the start-up hook reads those of A and B (PF-S048), so
  it now says only that the briefing does not read them.
Records: the revision history of files 2, 3, 5 and 7, and one sentence in the STUDY field of the Topic Completion Register. Files 4 and 6 are
  unchanged, byte for byte. No finding, no recommendation and no other text was added.

2. WHAT THE STUDY IS
- The factual study of A20's 21 files (3,648 lines, all read in full) at the baseline 970aabf3: the program and its three phases, the 64 checks,
  the automatic repairs, the result file, the messages, the start-up hook, the declared times and the older script.
- 155 statements, 9 UNKNOWN / NOT ESTABLISHED items and 25 points for the AUDIT. Nothing is classified: no ISSUE, no MATCH, no KNOWN DEFECT.
  Nothing is OPEN FOR RAMA at this stage.
- Your twelve questions are answered in these sections of file 2 (its section 1.8 names the statements):
  Q1 files: 3             Q2 phases: 4            Q3 checks: 5            Q4 combining results: 6    Q5 result file, readers: 7
  Q6 repair: 8            Q7 start-up hook: 9     Q8 reports: 10          Q9 declared times: 11      Q10 predecessor: 12
  Q11 inherited: 13       Q12 unknown: 15
- Inherited items: each of the 65 owner-row entries, the ten Open Issues Register entries and the 19 AUDIT owner texts without an owner row has
  its line in file 7. The categories are kept apart and not added up (your M1 at the opening). No owner, status or answer is changed, and no
  question that Rama has answered or left open is asked again.
- Section 2 of file 2 is the short summary; read it first.
- The checkpoint of the opening planned six evidence files; there are five. The repair and the hook are in file 3 with the program they belong
  to, and the readers of the result file are with the declared times in file 5. Nothing of the plan is left out.

3. HOW IT WAS CHECKED (D-72, D3; the STUDY, section 1.5)
- No independent helper checked this STUDY. Rama named none for it in the Claude chat of 24-Dec-2026, 12:59 IST: "No helpers, please do it
  independently". The register entry records it.
- Claude checked it alone, in a separate pass after the first assembled text: all 21 files and the cited places of the other files read a second
  time against the statements. 19 statements and two points were changed, two statements and one point added. File 9, part 2, shows each of them,
  before and now.
- A check by the writer finds fewer errors than one by a second reader. Your first review was the first by another reader.

4. FILES
{files}
File 9 is working material and does not go to main (D-17).

5. DISCLOSURES
- What happened on the machine is not known: the baseline holds no log, result file, marker or alert file of a real morning. Dated legacy texts
  on runs are HISTORICAL.
- Four statements rest in part on small tests of Python and its database library with files of Claude's own (PF-S018, PF-S019, PF-S045, RC-S008).
  No code of the legacy system was run, imported or tested.
- D-07: `config/accounts.csv`, the `.env` files, `*.local.yaml` and the token file were excluded from every search and not opened; the legacy
  guide on environment files that you put out of scope for A17 stayed closed. Statements about credentials name type and place only.
- A search of the closed records found no earlier entry for thirteen of A20's points (PI-P02). The AUDIT repeats that search before it opens a
  finding.

6. CHECKS (from tool output)
- Run again on Revision 1: 189 IDs defined, none twice; every cited ID exists. 299 line citations of the evidence files:
  each cited line exists in its file.
- Every table row has the number of columns of its header (357 table lines). Identifier scan of files 2 to 9: 0 findings.
- Validator on the tree of the proposed commit: 95 checks, PASS (0 failed). The commit was rehearsed on a throwaway local origin: K0 to K9 and
  F0 to F6 PASS. The legacy clone and the main clone are unchanged.

7. THE PROPOSED COMMIT (FILE 8)
- Base {v['BASE']}; tree after the commit {v['TREE']}.
- Seven files: the six STUDY files, new, in the topic folder of D-72 (A4); the Topic Completion Register (174th version: the A20 fields Status,
  STUDY and Publication reference, and the revision history; SHA-256 after the commit
  {tcr}). Nothing else: there is no new decision, so the
  Decision Register stays at its 54th version.
- Commit message, word for word:
-----
{msg}
-----

8. NEXT
After your two verdicts and Rama's approval: commit and push, a check from a fresh clone, the post-push report for your PUSH VERIFIED, and only
then the AUDIT (M3). Before the AUDIT's check Rama names the number of helpers, or none, again. No change to ChatGPT's Sources at this step.
Please reply to Rama with a .txt file for Claude.
END
"""
bad=[l for l in t.split('\n') if len(l)>152]; print(len(bad),bad[:3])
open(P+'A20_STUDY_REVIEW_REQUEST_FOR_CHATGPT_REV1_2026-12-24.txt','w',encoding='utf-8').write(t)
