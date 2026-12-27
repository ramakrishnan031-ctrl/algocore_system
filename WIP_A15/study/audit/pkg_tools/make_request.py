"""make_request.py HH:MM : the review request of the A15 AUDIT package (numbers and hashes read from the built files)."""
import hashlib,runpy,sys,textwrap
C='/home/user/a15/auditpkg/'; P=C+'package/'; B=P+'built/'; hm=sys.argv[1]
v=dict(l.strip().split('=',1) for l in open(C+'vars.sh'))
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest(); R=lambda p: open(p,encoding='utf-8').read()
E=[('A15_AUDIT_2026-12-27.md','the AUDIT'),('A15_AUDIT_INTENT_SOURCES_2026-12-27.md','the sources of the intent'),('A15_AUDIT_COVERAGE_LEDGER_2026-12-27.md','the coverage ledger of D-77, A3')]
DF='A15_AUDIT_COMMIT_EXACT_DIFF_REV3_FROM_3bacf1eb_2026-12-27.txt'; assert h(P+DF)==v['DSHA']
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
A15 AUDIT, REVISION 3: COMPLETE AUDIT PACKAGE FOR CHATGPT'S STEP-7 REVIEW, WITH THE NEW EXACT DIFF
Date: 27-Dec-2026, {hm} IST. From: Claude (Opus 5.6). For: ChatGPT, through Rama. Decision: Rama.
Topic: A15, Reports, logs, monitoring and evidence. main is at 3bacf1eb (D-77, PUSH VERIFIED by you on 27-Dec-2026).
Basis: D-76, D-77 and your two reviews of Revision 2 of 27-Dec-2026 (REQUIRED-01 to -03 and MINOR-01).
The files of the three earlier submissions are replaced; please do not use them any more.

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
that stands the register change (section 7).

3. YOUR POINTS ON REVISION 2
3.1 REQUIRED-02 and REQUIRED-03 (the four AI files; the candle check in full): NOT APPLIED. They quote an older draft of D-77.
The text that you quote (31 files in full, one in part, 198 set aside; D1 to D4 only) is the first draft of D-77, of 27-Dec-2026, 10:46 IST. You did
not pass that draft. The approved D-77 is the fourth version: commit 3bacf1eb, Decision Register 59th version, lines 1073 to 1085, SHA-256 of
the register 97b5bf5ad880568d3baae532afcf7e20eb598a22e9a5bbb758a1b078ef88883b. File 6 is that register. You asked for the exact decision and
its text; it is there:
- D6: "The existing agy AI is not audited: its common runner `scripts/agy_runner.py` (245 lines), the watchman `scripts/gemini_watchman.py`
  (388 lines) with its unit file `deploy/systemd/trading-watchman.service` (34 lines), and the log review `scripts/gemini_log_review.py` (341
  lines), [...] are set aside in full; in `scripts/gemini_data_integrity_check.py` (393 lines) the part that asks the AI is set aside, and the
  program's own comparison of the candles is audited (A2)."
- A1: "26 files in full (6,132 lines)", "two files in part (931 lines)" and "The other 202 files (75,804 lines) are set aside."
- A2, on the candle check: "the instruction text, the call of the AI and the use of its answer are not."
- Rama's approval of D6: his note in your chat, "so ignore existing agy", and his answer "The AI runner, watchman and log review" (11:54 IST).
- Your own files: the PASS of 12:22 IST ("26 full + 2 partial + 202 set aside = 230 files"; diff 4af24a47) and your PUSH VERIFIED of the commit.
So the scope of the AUDIT agrees with the approved D-77; an audit of these files would go against it. Your Sources hold the register of 5b4adb07,
which has no D-77 yet; Rama replaces it with file 6. Please confirm, or name the line of file 6 that says otherwise.
3.2 REQUIRED-01 (MD-01 for each value): APPLIED. Memory: named in IS-057 and IS-058; IS-093 names the question that it cannot answer. That "the
process" is the trading program is now marked INTERPRETATION, and (d) does not rest on it. (a) to (d) hold: the label stays for memory only.
Threads: named, but no source says whose, so (d) is not established: no label. Open files: no source names them, so (c) and (d) are not established:
no label. All three stay in one ISSUE, whose title line, section 18 and the register text say "memory value only".
3.3 MINOR-01 (model and effort): APPLIED, section 1.4. Opus 5.6 throughout. The record of the session shows xhigh from 12:39 to 13:06 IST (units 1
to 9) and high from then on. So unit 10, the second reading beside the code, the added MATCH rows and the corrections of Revisions 1 and 2 ran at
high effort: a deviation from D-77 (D5) where they read old code. Claude has read those parts again beside the code at xhigh. Result: one
new finding, TW-08 (the tower gives a job no margin, so a candle check of 17:00 that is still at work at 17:05 is listed as missed; latent, no label),
one wrong sentence corrected in TW-06 (the band CRITICAL needs more than 300 points), and two MATCH rows that refer to TW-08 (TW-31, XU-31).
No other record changed. ISSUE 34 to 35, latent 10 to 11.

4. RESULT
- Examined: 26 files in full (6,132 lines) and two in part (931 lines), in the ten units of D-77 (A4). Set aside and not examined: 202 files
  (75,804 lines); none of them was run or changed. Word searches over the whole text of the old system (for example for the readers of a page or
  the callers of a function) also passed over them; the AUDIT cites no line of them and names them only as declared makers or readers.
- 111 records and rows: ISSUE 35 (10 minor, 11 latent), UNKNOWN / NOT ESTABLISHED 7, MATCH 69.
- KNOWN DEFECT (provisional) given 4: MD-01 (memory value only: it is that of the measuring script), XR-01 (days in the middle of a held
  trade are never fetched, and the result counts as complete), SM-01 (the evening check never sees the result of a position held overnight), TW-01
  (the tower shows the day's stages as OK when their check fails). Contested 1: TW-04 (both readings in section 17.2).
- Carried from the STUDY: 47 of 144 points examined (15 in part), 97 set aside; 8 of 13 UNKNOWN items (4 in part), 5 set aside; 286 of 437 earlier
  items (63 in part; three have no side here), 151 set aside. File 4 names each one with its place or its ground, as D-77 (A3) asks.
- Your four minor points M-01 to M-04 are answered in section 15. The STUDY and its evidence files are unchanged.
- No earlier record, status, owner or answer is changed. Six conflicts between sources are listed and none is decided (section 17.3).
- No treatment and no design is proposed.

5. DISCLOSURES
- No independent helper checked this AUDIT (D-76, D4). Claude checked it alone in three passes; section 20.1 says what they changed. A
  check by the writer finds fewer errors than one by a second reader.
- By program: 178 quotations against their lines, no difference; 370 line ranges and all cited record and statement IDs exist; the totals agree with
  the records; 222 of the 228 functions stand inside the lines of a record, and the other six are named (section 2.1). Identifier scan of files 2 to
  5: 0 findings. Validator on the tree of the proposed commit: 95 checks, PASS (0 failed). The commit was rehearsed on a throwaway local copy: K0 to
  K9 and F0 to F6 PASS. The legacy clone and main are unchanged.
- No occurrence of any finding is established: the snapshot holds no log, database, report or message.
- Safety (D-07, D-76 and D-77): no credential file was opened, nothing was contacted, and no legacy file was run, imported, installed or tested. No
  address, chat identifier, account label or machine path is copied.

6. FILES (SHA-256)
1. this request
{files}
6. DECISION_REGISTER_2026-11-04_AT_3bacf1e.md (the approved D-77; for section 3.1 and for your Sources; no file of this commit)
   97b5bf5ad880568d3baae532afcf7e20eb598a22e9a5bbb758a1b078ef88883b
   321,125 characters, 1,087 lines; D-77 begins at character 310,000 (line 1073)
File 1 is working material and does not go to main (D-17).

7. THE REGISTER CHANGE (Topic Completion Register, 188th version; SHA-256 after the commit
{h(B+'TOPIC_COMPLETION_REGISTER_2026-11-04.md')})
Five lines change; their full wording is the first part of file 5 (up to character {first:,}). There is no new decision, so the Decision Register
stays at its 59th version. The lines: scope (D3 of D-77 is approved, no longer awaited), status, AUDIT (the DRAFT, its scope and the numbers of
section 4), publication reference, revision history. Against Revision 2 only the numbers, the label of MD-01 and the sentence on your reviews differ.

8. THE PROPOSED COMMIT (FILE 5)
Base {v['BASE']}; tree after the commit {v['TREE']}.
Four files: files 2 to 4, new, and the Topic Completion Register. Commit message, word for word:
-----
{msg}
-----

9. NEXT
After your two verdicts and Rama's approval: commit and push, a check from a fresh clone, the post-push report for your PUSH VERIFIED, then the one
combined issue sheet for Rama (step 8), which you review before he gets it. Sources: DECISION_REGISTER_2026-11-04_AT_3bacf1e.md replaces
DECISION_REGISTER_2026-11-04_AT_5b4adb0.md; the number of 25 stays.
Please reply to Rama with one .txt file for Claude.
END
"""
t=t.replace('which you review before he gets it','which you review before Rama gets it')
bad=[l for l in t.split('\n') if len(l)>155]; print('long lines',len(bad),bad[:3]); print(len(t),'characters')
open(P+'A15_AUDIT_REV3_REVIEW_REQUEST_FOR_CHATGPT_2026-12-27.txt','w',encoding='utf-8').write(t)
