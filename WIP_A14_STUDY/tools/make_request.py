"""make_request.py HH:MM : the review request of the A14 STUDY package (numbers and hashes read from the built files)."""
import hashlib,re,runpy,sys,textwrap
P='/home/user/a14/pkg/package/'; B=P+'built/'; hm=sys.argv[1]; DT='25-Dec-2026'
v=dict(l.strip().split('=',1) for l in open('/home/user/a14/pkg/vars.sh'))
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
E=[('A14_STUDY_2026-12-24.md','the STUDY'),('A14_SEND_PATH_AND_SETTINGS_2026-12-24.md','NS'),('A14_CRITICAL_FILES_WATCHER_AND_SERVICE_2026-12-24.md','SW'),('A14_CRON_ALERTS_AND_MIS_SQUARE_OFF_NOTICES_2026-12-24.md','CM'),('A14_ALERT_CALL_SITES_IN_OTHER_TOPICS_2026-12-24.md','CS'),('A14_STORED_TRACES_READERS_HISTORY_AND_LEGACY_TEXTS_2026-12-24.md','SR'),('A14_SOURCE_FILE_INVENTORY_2026-12-24.md','FI'),('A14_PRIOR_TOPIC_HANDOFFS_2026-12-24.md','PI')]
D='A14_STUDY_COMMIT_EXACT_DIFF_FROM_db6a3384_2026-12-25.txt'; assert h(P+D)==v['DSHA']
CH='A14_STUDY_OWN_CHECK_CHANGES_2026-12-25.txt'
R=lambda p: open(p,encoding='utf-8').read()
def last(t): return t.rstrip('\n').split('\n')[-1]
rows=[]; tot=0
for n,(f,s) in enumerate(E,2):
    t=R(B+f); tot+=len(t); rows.append(f"{n}. {f} ({s})\n   {h(B+f)}\n   {len(t):,} characters, {t.count(chr(10))} lines; last line begins: \"{last(t)[:58].rstrip()}\"")
d=R(P+D); c=R(P+CH)
rows.append(f"10. {D}\n   {v['DSHA']}\n   {len(d):,} characters, {d.count(chr(10))} lines")
rows.append(f"11. {CH}\n   {h(P+CH)}\n   {len(c):,} characters, {c.count(chr(10))} lines; last line: \"END\"")
files='\n'.join(rows)
# the diff holds the eight files unchanged
for f,_ in E:
    t=R(B+f); assert ''.join('+'+l+'\n' for l in t.rstrip('\n').split('\n')) in d,f
X=runpy.run_path('/home/user/a14/pkg/tools/edits_tcr.py')['E']; assert len(X)==4
W=lambda s,i: '\n'.join(textwrap.wrap(s,146,initial_indent=i,subsequent_indent=i,break_long_words=False,break_on_hyphens=False))
st=X[0][1].rstrip(' |'); stu=X[1][1][len('| STUDY | '):].rstrip(' |')
rh=X[3][1][len(X[3][0])-1:].strip(); assert rh.startswith('Hundred-and-eightieth version')
pos=d.index('+| Status | IN PROGRESS, opened by Rama\'s decision D-74'); first=d.index('diff --git a/doc/02_')
msg=R('/home/user/a14/pkg/tools/MESSAGE.txt').rstrip(); tcr=h(B+'TOPIC_COMPLETION_REGISTER_2026-11-04.md')
t=f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A14 STUDY: COMPLETE PACKAGE FOR CHATGPT'S STEP-5 REVIEW, WITH THE EXACT DIFF OF ITS COMMIT
Date: {DT}, {hm} IST. From: Claude (Opus 5.6). For: ChatGPT, through Rama. Decision: Rama.
Topic: A14, Alerts and notifications. main is at db6a3384 (the A14 opening, PUSH VERIFIED by you).

1. WHAT IS ASKED: TWO SEPARATE VERDICTS, IN ONE REPLY
Verdict 1: the complete STUDY with its seven evidence files (files 2 to 9). PASS or NOT PASS, each point marked REQUIRED or MINOR.
Verdict 2 (only if verdict 1 passes without a change to the files): the exact diff of the DRAFT commit (file 10). PASS or NOT PASS.
Nothing of the STUDY is on main. The AUDIT has not started. Rama gets the approval card for the commit only after your PASS.

2. HOW TO READ THE FILES TO THEIR END
The first view of an attached text file can stop at about 12,000 characters. Files 2 to 11 are longer. Please reopen each file from the place where
the view stops until you see its last line (section 5 gives characters, lines and last line). If a file cannot be read to its end, please
say which one and where it stopped; Claude then sends that file in short parts. File 2, section 2, is the short summary: read it first.
File 10 needs no second reading of the STUDY: it holds files 2 to 9 word for word as added lines (checked by program), from character {first:,}
on, and before them the register change. Section 6 gives the register change in full.

3. WHAT THE STUDY IS
- The factual study of A14's 8 files (2,671 lines, all read in full) at the baseline 970aabf3, and of the 118 calls in 53 files of other topics
  that hand an alert over. 222 statements, 16 UNKNOWN / NOT ESTABLISHED items and 52 points for the AUDIT. Nothing is classified: no ISSUE, no
  MATCH, no KNOWN DEFECT (the inherited items in file 9 keep their own labels). No new question for Rama.
- Your question groups are answered in these sections of file 2 (its section 1.8 names the statements): 1 files and life of an alert: 3, 4;
  2 events and contracts: 5; 3 channels and settings: 6; 4 reliability and failures: 7; 5 watcher and service: 8; 6 job alerts, MIS notices,
  critical alerts: 9; 7 producers and consumers: 10, 13; 8 stored state and records: 11; 9 what is not established: 14; C inherited items: 12.
- Inherited items (file 9): 104 owner-row entries, 20 A11 handoffs, 15 Open Issues Register entries, 46 AUDIT records by owner text, 15 Audit
  Findings Register rows, each group by itself and not added up. Your minor point of the opening is met: the other mentions of A14 are sorted and
  counted apart from the handoffs (PI-S006, PI-S010 to PI-S014). No owner, status or answer is changed; no question is asked again.

4. HOW IT WAS CHECKED (D-74, D3), AND LIMITS
- No independent helper checked this STUDY. Claude checked it alone in a separate pass, against the baseline and the evidence (file 2, section 1.5).
  File 11 shows every change of that pass, before and now. A check by the writer finds fewer errors than one by a second reader.
- By program: 290 IDs defined, none twice, every cited ID exists; every cited line exists in its file; the calls add up by owner; tables have the
  right columns. Identifier scan of files 2 to 11: 0 findings. Validator on the tree of the proposed commit: 95 checks, PASS (0 failed). The
  commit was rehearsed on a throwaway local copy: K0 to K9 and F0 to F6 PASS. The legacy clone and main are unchanged.
- What was sent, received or read by a person is not known: the baseline holds no log, alert file or mail. Dated legacy texts are HISTORICAL.
- Safety (D-07 and part D of your direction): no credential file was opened, no credential value was looked for, and nothing was contacted or
  run. Variables stand by name only; destinations and persons are replaced by placeholders. Whether old logs hold credential values was not
  examined.

5. FILES (SHA-256)
1. this request
{files}
Files 1 and 11 are working material and do not go to main (D-17).

6. THE REGISTER CHANGE IN FULL (Topic Completion Register, 180th version; SHA-256 after the commit
{tcr})
Four lines change; nothing is removed except the sentences named here. The new Status line stands in file 10 at character {pos:,}.
(a) Status. The words "This entry was submitted ..." to "... endpoint is contacted." are replaced by:
{W(st,'    ')}
(b) STUDY. "Not committed yet. ..." is replaced by:
{W(stu,'    ')}
(c) Publication reference: "(not yet created)" becomes "with the STUDY and its evidence".
(d) Revision history, added at the end:
{W(rh,'    ')}

7. THE PROPOSED COMMIT (FILE 10)
Base {v['BASE']}; tree after the commit {v['TREE']}.
Nine files: files 2 to 9, new, in the topic folder of D-74 (A4), and the Topic Completion Register. No new decision, so the Decision Register
stays at its 56th version. Commit message, word for word:
-----
{msg}
-----

8. NEXT
After your two verdicts and Rama's approval: commit and push, a check from a fresh clone, the post-push report for your PUSH VERIFIED, and only
then the AUDIT (M3). No change to ChatGPT's Sources at this step. Please reply to Rama with one .txt file for Claude.
END
"""
bad=[l for l in t.split('\n') if len(l)>152]; print('long lines',len(bad),[b[:90] for b in bad]); print(len(t),'characters')
open(P+'A14_STUDY_REVIEW_REQUEST_FOR_CHATGPT_2026-12-25.txt','w',encoding='utf-8').write(t)
