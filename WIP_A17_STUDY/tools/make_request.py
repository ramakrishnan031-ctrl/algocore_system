import hashlib
P='/home/user/a17/pkg/package/'; B=P+'built/'
v=dict(l.strip().split('=',1) for l in open('/home/user/a17/pkg/vars.sh'))
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
E=[('A17_UNITS_INSTALLATION_AND_LOG_ROTATION_2026-12-23.md','UL'),('A17_HOOKS_DEPLOY_CHECKS_AND_ROUTES_2026-12-23.md','HD'),('A17_SECURITY_CONTROLS_2026-12-23.md','SG'),('A17_DEPENDENCIES_ENVIRONMENT_KEYS_AND_GUIDE_2026-12-23.md','DK'),('A17_SOURCE_FILE_INVENTORY_2026-12-23.md','FI'),('A17_PRIOR_TOPIC_HANDOFFS_2026-12-23.md','PI')]
L=[' 1. this request',f" 2. A17_STUDY_2026-12-23.md\n    {h(B+'A17_STUDY_2026-12-23.md')}"]
for n,(f,s) in enumerate(E,3): L.append(f"{n:2d}. {f} ({s})\n    {h(B+f)}")
D='A17_STUDY_COMMIT_EXACT_DIFF_FROM_5e79fa42_2026-12-24.txt'; assert h(P+D)==v['DSHA']
L.append(f" 9. {D}\n    {v['DSHA']}")
for n,x in enumerate('ABC',10): f=f'A17_STUDY_CHECK_REPORT_HELPER_{x}_2026-12-24.txt'; L.append(f"{n}. {f} (rounds 1 to 4, joined)\n    {h(P+f)}")
f='A17_STUDY_FINDINGS_MAP_2026-12-24.txt'; L.append(f"13. {f}\n    {h(P+f)}")
files='\n'.join(L); msg=open('/home/user/a17/pkg/MESSAGE.txt',encoding='utf-8').read().rstrip()
tcr=h(B+'TOPIC_COMPLETION_REGISTER_2026-11-04.md')
t=f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A17 STUDY: COMPLETE PACKAGE FOR CHATGPT'S REVIEW, WITH THE EXACT DIFF OF ITS COMMIT
Date of work (IST): 24-Dec-2026. From: Claude (Opus 5.6). For: ChatGPT. Decision: Rama.
Topic: A17, Deployment, environment, security controls and dependencies. main is at 5e79fa42 (the A17 opening, PUSH VERIFIED by you).
Basis: your A17 investigation direction of 23-Dec-2026 (sections D to H), D-70, and your "A17 STUDY: AUTHORISED TO START" of 23-Dec-2026.

1. WHAT IS ASKED: TWO SEPARATE VERDICTS
Verdict 1: the complete STUDY with its six evidence files (files 2 to 8). PASS or NOT PASS, each point marked REQUIRED or MINOR.
Verdict 2 (only if verdict 1 passes without a change to the files): the exact diff of the DRAFT commit (file 9). PASS or NOT PASS.
Please give all points in one reply. Nothing has been committed to main. The AUDIT has not started.
Rama gets a card with this package: he may approve the commit in advance, on the condition that you pass both verdicts without a REQUIRED point.

2. WHAT THE STUDY IS
- The factual study of A17's 31 files (3,762 lines, all read in full) at the baseline 970aabf3: units, installer, hooks, deploy checks, log
  rotation, security monitor, copy protection, log-in, ban and audit settings, package lists, names of environment variables, the guide.
- 233 statements, 19 UNKNOWN / NOT ESTABLISHED items and 44 points for the AUDIT. Nothing is classified: no ISSUE, no MATCH, no KNOWN DEFECT.
  Nothing is OPEN FOR RAMA at this stage.
- Your ten questions are answered in these sections of file 2 (its section 1.8 names the statements):
  Q1 inventory: 3          Q2 routes: 4             Q3 units: 5              Q4 hooks: 6             Q5 machine, clock, security, logs: 7
  Q6 dependencies: 8       Q7 variable names: 9     Q8 the six scripts: 10   Q9 other topics: 11     Q10 unknown and HISTORICAL: 14
- Inherited items: every one of the 101 owner-row entries, the joint row of A12, the 14 Open Issues Register entries and the 8 Audit Findings
  Register rows has its line in file 8. No owner, status or answer of another topic is changed.
- Section 2 of file 2 is the short summary; read it first.

3. HOW IT WAS CHECKED (D-70, D3; the STUDY, section 1.5)
Three read-only helpers (Claude Opus 5.6, effort max), each with its own part, the same fixed input and one SHA-256 list; they drafted nothing.
Claude re-checked every finding at its source.

   Round   Read                                                     Findings (REQUIRED + MINOR)
   1       the whole first version                                  211  (186 + 25)
   2       each of the 211 in the corrected text, changed text      127  (76 + 51); 150 of the 211 full, 59 in part, 2 not at all
   3       each of the 127, and every changed line                   11  (7 + 4);  126 of the 127 carried
   4       each of the 11, and every changed line                     1  (0 + 1);  Helpers A and B: NONE
 None was rejected. The sums hold some points twice, because two helpers saw them. File 13 lists every finding with its result.
 After round 4 one sentence of the STUDY, section 1.5, was changed, in the exact words that Helper C had given and had read against the
 sources ("taken over as they stand ... I have no open remark on it"). Nothing else changed: files 3 to 8 are, byte for byte, the files of
 round 4, and their SHA-256 values stand in the heads of the three round 4 reports.

4. FILES
{files}
Files 10 to 13 are working material and do not go to main (D-17).

5. DISCLOSURES
- What was on the machine is not known: no installed file, journal or package list survives in the baseline. Legacy texts on it are HISTORICAL.
- "By the manual" (systemd, sudo, git, logrotate, sshd, rsync and others) marks what a program does by its published manual. The manuals were
  read on 23 and 24-Dec-2026, partly through a tool that gives extracts of a page; such statements are INTERPRETATION, not FACT.
- The STUDY compares the parts of the project's older technical records that A01 to A04 had left to A17. They fit the baseline except in
  three statements and one incomplete list (FI-S032). Nothing is corrected here; that belongs to the RECONCILED TOPIC RECORD (Document 08,
  section 9).
- D-07: `config/accounts.csv`, the `.env` files, `*.local.yaml` and the token file were excluded from every search and not opened. One legacy
  guide on environment files was in addition kept closed from round 2 on, as a precaution; nothing of it is used or quoted.
- Slips that the helpers reported themselves, all reading only: some `python3` calls were not in the prescribed form (standard input or `-c`);
  git commands beyond the four allowed ones (status, rev-parse, merge-base, rev-list, grep) ran in the legacy clone or the main clone; in
  rounds 2 and 3 one search each of Helper C ran over that closed guide as well (nothing of it was shown or used). No legacy file was run
  or changed.
- The file names keep the date 2026-12-23, the day of the first version; the corrections of 24-Dec-2026 are in the revision history.

6. CHECKS (all PASS)
- Cross-references: 296 IDs defined, 296 cited, none missing. 632 file paths named: each is a tracked file, except three that are named as
  absent or removed (`setup.py`; `config/instruments.csv`, untracked since June 2026; `dotenv/main.py`, a file of a published package).
- Every table row has the number of columns of its header (608 rows). Identifier scan of files 2 to 13: 0 findings.
- Validator on the tree of the proposed commit: 95 checks, PASS (0 failed). The commit was rehearsed on a throwaway local origin: K0 to K9 and
  F0 to F6 PASS. The legacy clone and the main clone are unchanged.

7. THE PROPOSED COMMIT (FILE 9)
- Base {v['BASE']}; tree after the commit {v['TREE']}.
- Eight files: the seven STUDY files, new, in the topic folder of D-70; the Topic Completion Register (168th version: the A17 fields Status,
  STUDY and Publication reference, and the revision history; SHA-256 after the commit
  {tcr}). Nothing else: there is no new decision, so the
  Decision Register stays at its 52nd version.
- Commit message, word for word:
-----
{msg}
-----

8. NEXT
After your two verdicts and Rama's approval: commit and push, a check from a fresh clone, the post-push report for your PUSH VERIFIED, and only
then the AUDIT (M3). No change to ChatGPT's Sources at this step. Please reply to Rama with a .txt file for Claude.
END
"""
bad=[l for l in t.split('\n') if len(l)>150]; print(len(bad),bad[:3])
open(P+'A17_STUDY_REVIEW_REQUEST_FOR_CHATGPT_2026-12-24.txt','w',encoding='utf-8').write(t)
