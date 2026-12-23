"""readback.py ANSWERS_FILE HH:MM OUT : the one read-back of Rama's answers for confirmation."""
import runpy, sys, textwrap
sys.path[:0] = ["/home/user/a16_work/registers/tools", "/home/user/a16_work/sheet"]
from data import G, KD, U
from split import split, join_ids
ANS = runpy.run_path(sys.argv[1]); W = 112; o = []; p = o.append
def w(t, i="  ", s=None): p(textwrap.fill(t, W, initial_indent=i, subsequent_indent=i if s is None else s, break_long_words=False, break_on_hyphens=False))
def H(t): p(""); p("=" * W); p(t); p("=" * W); p("")
ids = {g: [r[0] for r in rows] for g, _, _, rows in G}; assert sum(map(len, ids.values())) == 52
tr = {i: ANS["EXC"].get(i, ANS["TREAT"][g]) for g, v in ids.items() for i in v}
n1, n2 = (sum(x == t for x in tr.values()) for t in ("T1", "T2")); assert n1 + n2 == 52
p("TRADING_SYSTEM-v2_redesign (algocore_system)")
p("A16 STEP 8 (D-67, M4): READ-BACK OF RAMA'S ANSWERS TO THE COMBINED ISSUE SHEET, FOR RAMA'S CONFIRMATION")
p(f"Date: {ANS['DAY']}, {sys.argv[2]} IST"); p("Prepared by: Claude")
p("Status: working material (D-17: not committed). Nothing is recorded in a register yet.")
w("What you answered: the three FINAL parts of the A16 combined issue sheet of 23-Dec-2026 (SHA-256 71192751..., ceb220b9..., afe83d33...).", "")
H("1. YOUR TREATMENTS")
w(f"Your words: \"{ANS['RAMA_T']}\""); p("")
for g, t, _, _ in G:
    x = [i for i in ids[g] if tr[i] != ANS["TREAT"][g]]
    w(f"{g:<4} {ANS['TREAT'][g]}  {t} ({len(ids[g])}): " + ", ".join(i + (f" ({tr[i]})" if i in x else "") for i in ids[g]), "  ", "           ")
p(""); w(f"52 findings, each once: {split(ANS)}. All are agreed. T1 means: carried forward as an input to Phase 2, with ChatGPT's recommendation for the group as a consideration. "
         "It approves no requirement, no design and no work." + (" T2 means: agreed, but not carried forward." if n2 else ""))
H("2. THE FIVE QUESTIONS: ALL OPEN")
for l in ["Q-01 (what the mark `critical: true` was meant to do; SD-09, CW-02): OPEN", "Q-02 (whether two evening jobs were meant to run on a market holiday; JR-01): OPEN",
          "Q-03 (whether the design entry of 06-Aug-2026 on exit codes was meant for all jobs; JR-05): OPEN", "Q-04 (whether the weekend runs were meant to raise an alarm; CW-03): OPEN",
          "Q-05 (whether the officer's report of 01-Oct-2026 may count as evidence for that day; JR-17): OPEN"]: w(l, "  ", "        ")
p(""); w("Taken from your words to ChatGPT: \"Yes, For all questions mark as 'OPEN', But for future system you should add your recommendation for each such questions\". No answer, wish or "
         "legacy intent of yours is inferred. ChatGPT's suggestion for each question is recorded with it, not approved.")
H('3. THE ELEVEN CONTESTED "KNOWN DEFECT" READINGS: ALL OPEN')
for k in KD: p(f"  {k[0]:<6} ({k[1]}): OPEN")
p(""); w("Neither reading is chosen and no label is given; the eleven stay findings. ChatGPT's review of the sheet took your words above to cover them too.")
H("4. THE TWO ITEMS THAT CANNOT BE ESTABLISHED")
w(join_ids(list(U)) + " stay UNKNOWN / NOT ESTABLISHED, without a treatment.")
H("5. HOW IT WILL BE RECORDED, AFTER YOUR CONFIRMATION")
for l in ["Audit Findings Register: a new A16 section with 54 lines (52 findings with their treatment, status AGREED; 2 UNKNOWN / NOT ESTABLISHED), and ChatGPT's 10 recommendations word for word, "
          "not approved.", "Open Issues Register: 16 new entries, all OPEN: A16-01 to A16-05 for Q-01 to Q-05, A16-06 to A16-16 for KD-1 to KD-11.",
          "Topic Completion Register: A16's entry brought up to date; A16 stays IN PROGRESS.",
          "Not changed: every AUDIT result, label, owner and count, every earlier topic's record (A07's open question IC-009 included), and the Decision Register."]: w(l, "  - ", "    ")
H("6. WHAT HAPPENS NEXT")
w("After you confirm, ChatGPT reviews the exact register change. Nothing is committed before ChatGPT has passed it and you have separately approved the commit. Main is unchanged at 4e488a30.")
p(""); p("END"); t = "\n".join(o) + "\n"; assert max(map(len, t.split("\n"))) <= W; open(sys.argv[3], "w", encoding="utf8").write(t)
