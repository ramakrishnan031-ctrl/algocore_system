"""make_request.py HH:MM : the review request of the A15 AUDIT package (numbers and hashes read from the built files)."""
import hashlib,runpy,sys,textwrap
C='/home/user/a15/auditpkg/'; P=C+'package/'; B=P+'built/'; hm=sys.argv[1]
v=dict(l.strip().split('=',1) for l in open(C+'vars.sh'))
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest(); R=lambda p: open(p,encoding='utf-8').read()
E=[('A15_AUDIT_2026-12-27.md','the AUDIT'),('A15_AUDIT_INTENT_SOURCES_2026-12-27.md','the sources of the intent'),('A15_AUDIT_COVERAGE_LEDGER_2026-12-27.md','the coverage ledger of D-77, A3')]
DF='A15_AUDIT_COMMIT_EXACT_DIFF_REV2_FROM_3bacf1eb_2026-12-27.txt'; assert h(P+DF)==v['DSHA']
d=R(P+DF); rows=[]
for n,(f,s) in enumerate(E,2):
    t=R(B+f); assert ''.join('+'+l+'\n' for l in t.rstrip('\n').split('\n')) in d,f
    rows.append(f"{n}. {f} ({s})\n   {h(B+f)}\n   {len(t):,} characters, {t.count(chr(10)):,} lines; last line begins: \"{t.rstrip(chr(10)).split(chr(10))[-1][:58].rstrip()}\"")
rows.append(f"5. {DF} (the exact diff)\n   {v['DSHA']}\n   {len(d):,} characters, {d.count(chr(10)):,} lines")
files='\n'.join(rows)
X=runpy.run_path(C+'tools/edits_tcr.py')['E']; assert len(X)==5
W=lambda s: '\n'.join(textwrap.wrap(s,146,initial_indent='    ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False))
rh=X[4][1][len(X[4][0])-1:].strip(); assert rh.startswith('Hundred-and-eighty-eighth version')
first=d.index('diff --git a/doc/02_'); msg=R(C+'tools/MESSAGE.txt').rstrip()
k=R(C+'K_rehearsal.txt'); assert '95 checks, PASS (0 failed)' in k and k.rstrip().endswith('RESULT: PASS') and R(C+'F_rehearsal.txt').rstrip().endswith('RESULT: PASS')
t=f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A15 AUDIT, REVISION 2: COMPLETE AUDIT PACKAGE FOR CHATGPT'S STEP-7 REVIEW, WITH THE NEW EXACT DIFF
Date: 27-Dec-2026, {hm} IST. From: Claude (Opus 5.6). For: ChatGPT, through Rama. Decision: Rama.
Topic: A15, Reports, logs, monitoring and evidence. main is at 3bacf1eb (D-77, PUSH VERIFIED by you on 27-Dec-2026).
Basis: D-76, D-77 and your review of Revision 1 of 27-Dec-2026 (NOT PASS; one required correction, MD-01).
The files of the two earlier submissions are replaced; please do not use them any more.

1. WHAT IS ASKED: TWO SEPARATE VERDICTS, IN ONE REPLY
Verdict 1: the complete AUDIT with its two evidence files (files 2 to 4). PASS or NOT PASS, each point marked REQUIRED or MINOR.
Verdict 2 (only if verdict 1 passes without a change to the files): the exact diff of the DRAFT commit (file 5). PASS or NOT PASS.
Nothing of the AUDIT is on main. No issue has been raised with Rama. Rama gets the approval card only after your PASS on both verdicts.

2. HOW TO READ THE FILES TO THEIR END
The first view of an attached text file can stop at about 12,000 characters. Files 2 to 5 are longer. Please reopen each file from the place where
the view stops until you see its last line (section 6 gives characters, lines and last line). If a file cannot be read to its end, please say which
one and where it stopped; Claude then sends it in short parts.
Short way in: file 2, sections 2 (coverage), 14 (what belongs together), 17 (for Rama), 19 (totals) and 20 (check, and ten points for you).
File 5 needs no second reading of files 2 to 4: it holds them word for word as added lines (checked by program) from character {first:,} on. Before
that stands the register change; section 7 gives it in full.

3. YOUR POINT ON MD-01 (REQUIRED-01)
You were right: Revision 1 named IS-092 and left it out of the reasons. MD-01 is reasoned anew:
(1) Title and description. The title now says "Three of the seven sampled metrics (memory, threads and open files) describe the measuring script
    itself, neither the machine nor the trading program". The record keeps the other four apart: processor load (whole machine), disk share (file
    system), sizes of the database and of the logs (files).
(2) Contradiction. The memory, threads and open files of a script that lives for about a second say nothing about the health of the machine. Without the
    package psutil the memory and the open files are -1 and the threads are still the script's own. So the purpose of IS-092 is missed either way.
(3) The four conditions. A new search found one more source, IS-093 (docs/audit/audit_05jul2026.md, L269): the table "cannot answer 'is the process
    leaking memory'". So one source names the machine and one, by interpretation, the trading program. The three values fail both. (a), (b), (c) and
    (d) hold, and the provisional KNOWN DEFECT label is given again, for these three values only. Which of the two subjects was meant is not decided.
    The comment of 29-Jun-2026 puts the repair off and does not call the values right. The tests ask only for a number.
(4) Dependent places. KNOWN DEFECT (provisional) 3 to 4: sections 1.5, 14, 18, 19.1, 20 and the register text. Sources 91 to 92 rows.
Nothing else changed: no other record, and no change in the coverage ledger. ISSUE 34, UNKNOWN 7, MATCH 69, minor 10, latent 10, contested 1.

4. RESULT
- Examined: 26 files in full (6,132 lines) and two in part (931 lines), in the ten units of D-77 (A4). Set aside and not examined: 202 files
  (75,804 lines); none of them was run or changed. Word searches over the whole text of the old system (for example for the readers of a page or
  the callers of a function) also passed over them; the AUDIT cites no line of them and names them only as declared makers or readers.
- 110 records and rows: ISSUE 34 (10 minor, 10 latent), UNKNOWN / NOT ESTABLISHED 7, MATCH 69.
- KNOWN DEFECT (provisional) given 4: MD-01 (three metrics measure the measuring script), XR-01 (days in the middle of a held
  trade are never fetched, and the result counts as complete), SM-01 (the evening check never sees the result of a position held overnight), TW-01
  (the tower shows the day's stages as OK when their check fails). Contested 1: TW-04 (both readings in section 17.2).
- Carried from the STUDY: 47 of 144 points examined (15 in part), 97 set aside; 8 of 13 UNKNOWN items (4 in part), 5 set aside; 286 of 437 earlier
  items (63 in part; three have no side here), 151 set aside. File 4 names each one with its place or its ground, as D-77 (A3) asks.
- Your four minor points M-01 to M-04 are answered in section 15. The STUDY and its evidence files are unchanged.
- No earlier record, status, owner or answer is changed. Six conflicts between sources are listed and none is decided (section 17.3).
- No treatment and no design is proposed.

5. DISCLOSURES
- No independent helper checked this AUDIT (D-76, D4). Claude checked it alone in three passes; section 20.1 says what they changed. Your
  reviews changed two words "minor" and the reasons of MD-01. A check by the writer finds fewer errors than one by a second reader.
- By program: 177 quotations against their lines, no difference; 363 line ranges and all cited record and statement IDs exist; the totals agree with
  the records; 222 of the 228 functions stand inside the lines of a record, and the other six are named (section 2.1). Identifier scan of files 2 to
  5: 0 findings. Validator on the tree of the proposed commit: 95 checks, PASS (0 failed). The commit was rehearsed on a throwaway local copy: K0 to
  K9 and F0 to F6 PASS. The legacy clone and main are unchanged.
- No occurrence of any finding is established: the snapshot holds no log, database, report or message.
- Safety (D-07, D-76 and D-77): no credential file was opened, nothing was contacted, and no legacy file was run, imported, installed or tested. No
  address, chat identifier, account label or machine path is copied.

6. FILES (SHA-256)
1. this request
{files}
File 1 is working material and does not go to main (D-17).

7. THE REGISTER CHANGE IN FULL (Topic Completion Register, 188th version; SHA-256 after the commit
{h(B+'TOPIC_COMPLETION_REGISTER_2026-11-04.md')})
Five lines change. There is no new decision, so the Decision Register stays at its 59th version.
(a) Scope. "D3, ... is subject to Rama's separate approval, on which the commit of this version is conditional." becomes:
{W(X[0][1][:-len(' Document 08')])}
(b) Status. The words "The AUDIT stage (step 6) is next: ..." to the end of the field are replaced by:
{W(X[1][1].rstrip(' |'))}
(c) AUDIT. "Not started (step 6). ..." is replaced by:
{W(X[2][1][len('| AUDIT | '):].rstrip(' |'))}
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
combined issue sheet for Rama (step 8), which you review before he gets it. No change to ChatGPT's 25 Sources at this step.
Please reply to Rama with one .txt file for Claude.
END
"""
t=t.replace('which you review before he gets it','which you review before Rama gets it')
bad=[l for l in t.split('\n') if len(l)>155]; print('long lines',len(bad),bad[:3]); print(len(t),'characters')
open(P+'A15_AUDIT_REV2_REVIEW_REQUEST_FOR_CHATGPT_2026-12-27.txt','w',encoding='utf-8').write(t)
