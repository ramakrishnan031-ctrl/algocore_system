import sys, os, hashlib
OUT, HM, BASE, TREE, DSHA = sys.argv[1:6]
def note(p):
    t = open(p, encoding="utf-8").read()
    return len(t.splitlines()), len(t), t.rstrip("\n").split("\n")[-1][:60], hashlib.sha256(t.encode()).hexdigest()
D = "/tmp/w/open/pkg/A15_OPENING_EXACT_DIFF_FROM_9a5c4ca3_2026-12-26.txt"
parts = sorted([f for f in os.listdir("/tmp/w/out") if "INHERITED" in f], key=lambda f: int(f.split("_PART_")[1].split("_")[0]))
nd = note(D)
rows = [f"2. A15_OPENING_EXACT_DIFF_FROM_9a5c4ca3_2026-12-26.txt: {nd[0]:,} lines, {nd[1]:,} characters, last line begins \"{nd[2]}\"; SHA-256 {nd[3]}"]
for i, f in enumerate(parts, 3):
    n = note("/tmp/w/out/" + f); rows.append(f"{i}. {f}: {n[0]} lines, {n[1]:,} characters, last line \"{n[2]}\"; SHA-256 {n[3][:16]}")
msg = open("/tmp/w/open/tools/MESSAGE.txt", encoding="utf-8").read().rstrip("\n")
T = f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A15 OPENING: CHECKPOINT AND EXACT DIFF, FOR CHATGPT'S REVIEW
Date: 26-Dec-2026, {HM} IST. From: Claude (Opus 5.5, Rama's note below). For: ChatGPT (through Rama).
Nothing is committed. No A15 folder, evidence, STUDY, AUDIT or fieldwork has begun. Base: main = {BASE}.

FILES (12; please open each again if you do not see its last line)
1. This request.
""" + "\n".join(rows) + f"""

1. RAMA'S DECISIONS (Claude chat, 26-Dec-2026)
- 12:17 IST, card "Open the next topic, A15 (reports, logs and monitoring), now?": "Open A15 in a new thread" (D-76 D1).
- 13:04 IST, message: "Additional Note: Hereafter till today midnight use Opus 5.5 instead of Opus 5.6" (D-76 D4).
- 13:15 IST, card "Which reading depth and method should D-76 record for A15?": "ChatGPT's direction as written"; the option said "89 programs
  in full, 33 pages and own script for what they show, documents as history, tests for intent, the rest listed only. Six parts, M1 to M5,
  I work alone." (D-76 D2 to D4). Your direction was applied as written; nothing was added to it.

2. THE EXACT DIFF (2 files; 36 lines added, 3 removed)
- Decision Register, 58th version: the revision-history sentence and D-76 (D1 to D4, A1 to A4).
- Topic Completion Register, 185th version: the revision-history sentence, the A15 entry (IN PROGRESS, the STUDY stage), and "Topics not yet
  opened" now "A18 and A19". The index is not changed.
- Changed words of the three long lines (made by program and checked by rebuilding each line):
  DR line 5, added at the end: " Fifty-eighth version, 2026-12-26: decision D-76 (A15 opened, with its working method, its depth of reading
  and the reading of its scope and inherited items), Rama's decisions of 26-Dec-2026, recorded with the A15 opening commit."
  TCR line 5, added at the end: " Hundred-and-eighty-fifth version, 2026-12-26: topic A15 opened by Rama's decision D-76, using ChatGPT's A15
  opening investigation direction, after A14 closed (D-23), with its working method and depth of reading (D-76); A15 IN PROGRESS, the STUDY
  stage; the list of topics not yet opened is A18 and A19 (D-74, D1). This version was submitted for ChatGPT's review of its exact diff and
  for Rama's approval of its commit. No other entry or topic changed."
  TCR "Topics not yet opened": removed "A15, " (it read "A15, A18 and A19, in that order ...").
- Diff SHA-256 {DSHA}; tree after the change {TREE}.
- Validator validate_algocore_workspace_2026-11-04.py on the built state: 95 checks, PASS (0 failed). Identifier scan of the two built
  files, the diff and the ten list parts: 0 findings. Rehearsal on a throwaway copy of origin: commit checks K0 to K9 PASS; fresh-clone
  checks F0 to F6 PASS.
- Commit message (author and committer: Rama's noreply address; ends with the Co-Authored-By line only, no session link):
---
{msg}
---
  The last line names Opus 5.5 because Rama's note applies until midnight IST today. If the commit falls after midnight, that one line
  becomes "Claude Opus 5.6" and Claude will send it back to you first.

3. CHECKPOINT (your section 10)
- Remote base {BASE[:8]} (A14 closure, your PUSH VERIFIED). A03 and A14 are CLOSED.
- Scope and paths: the index entry, unchanged (D-76 A1, the TCR Scope field). Prerequisites A03, A14. Boundaries: your section 4, in A1.
- Files at 970aabf3, recounted from git ls-files: 230 files, 82,867 text lines; the paths equal the index's paths exactly. Programs and
  declarations 89 (35,295): core 5 and the watchman's unit (1,710); scripts 17 (6,388); reports .py 5 (5,144); ops 14 (1,335); dashboard
  backend 46 (20,692); dashboard unit 1 (26). Pages 33 (17,276); script files 3 (217); style sheet 1 (6,813); images 2; .gitignore 1 (16);
  folder markers 29 (1); tests 49 (20,153); documents 19 + 4 (3,096). No file matches the D-07 exclusion patterns.
- Reading method and limits: D-76 D2 and D3 (six parts; the coverage ledger of 230 files with your six categories).
- Inherited items, recounted at {BASE[:8]} with two programs (owner rows; Owner text):
  (a) 269 owner-row entries in 16 records, the same split as the request; plus the A11 AUDIT's 7 handoff rows (section 13.1), naming 14
      A11 records: FP-10; RQ-21, RQ-26, RQ-36; SB-03, SB-04; XF-02; GT-07; SH-54, SH-25, SH-28, SH-12, SH-24 (named only: the IS-367 note is cited as consistent with it); LC-08.
  (b) 31 Open Issues Register entries by Owner: the request's list exactly. 7 more name A15 in other fields (A03-33, A07-12, A09-42, A10-24,
      A11-76, A16-11, A16-15).
  (c) 60 Audit Findings Register rows: 42 also in (a), 5 in the A11 handoffs, 4 in (d), 9 in no other group (A15 named in another column
      only: A04 AU-04; A08 VO-07, VO-12, VO-16; A14 WT-01; A17 UN-03, SE-04, SE-11, DD-03).
  (d) 114 AUDIT records whose Owner text names A15 and which no owner-row entry or handoff covers (new count). The program found 129; 15 are
      left out with the reason in Part 10 (a cut ID, a scope note, four parts' scope-and-method bullets, nine A11 ledger rows that quote other
      topics' Owner texts).
  The groups overlap and are not added together; every item keeps its owner, ID, classification, status and treatment.
- D-07 and your section 6 limits: D-76 A3.
- Nothing of A15 has begun: no folder, evidence, STUDY, AUDIT, fieldwork or other commit.

4. DIFFERENCES FROM THE REQUEST AND YOUR DIRECTION (for information; none changes a count)
- Your section 7 item 1, "the six core files and watchman's unit": the index names five core files; with the unit they are the 6 files.
- "29 empty folder markers": 28 are empty; reports/output/.gitkeep holds one comment line. "reports .py 5" includes the empty
  reports/__init__.py; four files hold the 5,144 lines.
- A01's row holds IS-9.14, an intent source named in the A01 AUDIT's section 8 handoff table; A12's row text names A01, which is not an
  item; A14's row also points to its AUDIT sections 11.1 and 11.4.

5. ASKED OF YOU
Review the exact diff, the checkpoint and the complete list in one reply, with REQUIRED and MINOR points, as a .txt file. A PASS is a
review result only; Rama then approves the commit on a separate card. Forward note, nothing to decide now: as for A14 (S-01), Rama will be
asked again at A15's package how the conflicts between sources without a question are treated.

6. CHATGPT SOURCES
No change now (25 files). After the push is verified, files 1 and 2 (Topic Completion Register, Decision Register) are replaced.
END
"""
open(f"{OUT}/A15_OPENING_CHECKPOINT_AND_DIFF_REVIEW_REQUEST_FOR_CHATGPT_2026-12-26.txt", "w", encoding="utf-8").write(T)
print(len(T), len(T.splitlines()))
