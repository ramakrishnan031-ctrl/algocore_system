"""readback.py ANSWERS_FILE HH:MM OUT : the one read-back of Rama's answers for confirmation (all T1/T2; questions and reading OPEN)."""
import runpy, sys, textwrap, glob, hashlib
sys.path[:0] = ["/home/user/a20/reg/tools", "/home/user/a20/audit/au/sheet"]
from data import G, KD, U, IC
from split import split, join_ids
ANS = runpy.run_path(sys.argv[1]); W = 112; o = []; p = o.append
def w(t, i="  ", s=None): p(textwrap.fill(t, W, initial_indent=i, subsequent_indent=i if s is None else s, break_long_words=False, break_on_hyphens=False))
def H(t): p(""); p("=" * W); p(t); p("=" * W); p("")
ids = {g: [r[0] for r in rows] for g, _, _, rows in G}; assert sum(map(len, ids.values())) == 19
tr = {i: ANS["EXC"].get(i, ANS["TREAT"][g]) for g, v in ids.items() for i in v}
n1, n2 = (sum(x == t for x in tr.values()) for t in ("T1", "T2")); assert n1 == 19 and n2 == 0, "write the text for a mix first"
SH = [hashlib.sha256(open(x, "rb").read()).hexdigest()[:8] for x in sorted(glob.glob("/mnt/project-files/a20/issue_sheet/final/*PART_*"))]; assert len(SH) == 2
p("TRADING_SYSTEM-v2_redesign (algocore_system)")
p("A20 STEP 8 (D-72, M4): READ-BACK OF RAMA'S ANSWERS TO THE COMBINED ISSUE SHEET, FOR RAMA'S CONFIRMATION")
p(f"Date: {ANS['DAY']}, {sys.argv[2]} IST"); p("Prepared by: Claude.")
p("Status: working material (D-17: not committed). Nothing is recorded in a register yet.")
w("What you answered: the two parts (final) of the A20 combined issue sheet of 24-Dec-2026 (SHA-256 " + ", ".join(x + "..." for x in SH) + ").", "")
H("1. YOUR TREATMENTS")
w(f"Your words: \"{ANS['RAMA_T']}\""); p("")
for g, t, _, _ in G: w(f"{g:<4} {ANS['TREAT'][g]}  {t} ({len(ids[g])}): " + ", ".join(ids[g]), "  ", "           ")
p(""); w(f"19 findings, each once: {split(ANS)}.")
p(""); w("All 19 findings have the T1 treatment AGREED: they are carried forward as Phase 2 inputs for examination and resolution. This does not mean that the underlying findings, interpretations or proposed future-system treatments are finally accepted or approved.")
p(""); w("ChatGPT's recommendation for each group goes with it as a consideration for Phase 2, not approved. T1 approves no requirement, no design and no work, and it changes no result, classification, owner or evidence of the AUDIT.")
H("2. THE THREE QUESTIONS: ALL OPEN")
for l in ["Q-01 (whether the 08:30 check was meant as the look before the trading program starts, or as a look at a machine on which it already runs; LG-02): OPEN",
          "Q-02 (whether the 09:20 message was meant to hold the results of all three phases, or those of the last one only; NT-01): OPEN",
          "Q-03 (whether a delivery position held overnight was meant to make the morning check critical, or the check was meant for intraday positions only; CH-04): OPEN"]: w(l, "  ", "        ")
p(""); w(ANS["RBQ"])
H('3. THE CONTESTED "KNOWN DEFECT" READING: OPEN')
for k in KD: p(f"  {k[0]:<6} ({k[1]}): OPEN")
p(""); w("Neither reading is chosen and no label is given; TR-01 stays a finding.")
H("4. WHAT STAYS AS IT IS")
w(join_ids(list(U)) + " keep their status UNKNOWN / NOT ESTABLISHED: whether and with what result the phases ran, which values the checks met, and whether the repairs could work. They get no treatment, because T1, T2 and T3 are for findings only, and stay on record for Phase 2. As the old machine no longer exists, Phase 2 can take them into account but may not be able to settle them.")
p(""); w("The five conflicts of the old texts (" + "; ".join(f"{c} with {i}" for i, (c, _) in IC.items()) + ") stay open. " + ANS["RBIC"])
p(""); w("Nothing of the above is resolved, dropped or approved in Phase 1. The final decisions in Phase 2 are yours.")
H("5. HOW IT WILL BE RECORDED, AFTER YOUR CONFIRMATION")
for l in ["Audit Findings Register: a new A20 section with 22 lines. The 19 findings get the status \"T1 AGREED \u2014 CARRIED FORWARD TO PHASE 2\"; NT-03, CH-10 and FX-04 stand there without a treatment. With each of the 6 groups: ChatGPT's recommendation word for word, not approved.",
          "Open Issues Register, A20-01 to A20-03 (Q-01 to Q-03): the question word for word, its status OPEN, and ChatGPT's suggestion for it word for word, not approved. A20-04 (KD-1): both readings side by side and the status OPEN.",
          "The five conflicts of the old texts get no entry; they go into the reconciled topic record.",
          "Topic Completion Register: A20's entry brought up to date; A20 stays IN PROGRESS.",
          "Not changed: every AUDIT result, label, owner and count, every earlier topic's record, and the Decision Register."]: w(l, "  - ", "    ")
H("6. WHAT HAPPENS NEXT")
w("After you confirm, ChatGPT reviews the exact register change. Nothing is committed before ChatGPT has passed it and you have separately approved the commit. Main is unchanged at 2a64280b.")
p(""); p("END"); t = "\n".join(o) + "\n"; assert max(map(len, t.split("\n"))) <= W; open(sys.argv[3], "w", encoding="utf8").write(t)
