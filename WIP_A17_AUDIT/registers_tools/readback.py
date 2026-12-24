"""readback.py ANSWERS_FILE HH:MM OUT : the one read-back of Rama's answers for confirmation."""
import runpy, sys, textwrap
sys.path[:0] = ["/home/user/a17/registers/tools", "/home/user/a17/sheet/tools"]
from data import G, KD, U
from split import split, join_ids
ANS = runpy.run_path(sys.argv[1]); W = 112; o = []; p = o.append
def w(t, i="  ", s=None): p(textwrap.fill(t, W, initial_indent=i, subsequent_indent=i if s is None else s, break_long_words=False, break_on_hyphens=False))
def H(t): p(""); p("=" * W); p(t); p("=" * W); p("")
ids = {g: [r[0] for r in rows] for g, _, _, rows in G}; assert sum(map(len, ids.values())) == 41
tr = {i: ANS["EXC"].get(i, ANS["TREAT"][g]) for g, v in ids.items() for i in v}
n1, n2 = (sum(x == t for x in tr.values()) for t in ("T1", "T2")); assert n1 + n2 == 41
p("TRADING_SYSTEM-v2_redesign (algocore_system)")
p("A17 STEP 8 (D-70, M4): READ-BACK OF RAMA'S ANSWERS TO THE COMBINED ISSUE SHEET, FOR RAMA'S CONFIRMATION")
p(f"Date: {ANS['DAY']}, {sys.argv[2]} IST"); w("Prepared by: Claude. Revision 1, with ChatGPT's two clarifications of 24-Dec-2026: section 1 (what T1 AGREED means) and section 6 (where each answer, reading, recommendation and suggestion is kept). No answer changed.", "")
p("Status: working material (D-17: not committed). Nothing is recorded in a register yet.")
import glob, hashlib
SH = [hashlib.sha256(open(x, "rb").read()).hexdigest()[:8] for x in sorted(glob.glob((sys.argv[4] if len(sys.argv) > 4 else "/mnt/project-files/a17/issue_sheet") + "/final/*PART_*"))]; assert len(SH) == 3
w("What you answered: the three parts (Revision 1) of the A17 combined issue sheet of 24-Dec-2026 (SHA-256 " + ", ".join(x + "..." for x in SH) + ").", "")
H("1. YOUR TREATMENTS")
w(f"Your words: \"{ANS['RAMA_T']}\""); p("")
for g, t, _, _ in G:
    x = [i for i in ids[g] if tr[i] != ANS["TREAT"][g]]
    w(f"{g:<4} {ANS['TREAT'][g]}  {t} ({len(ids[g])}): " + ", ".join(i + (f" ({tr[i]})" if i in x else "") for i in ids[g]), "  ", "           ")
p(""); w(f"41 findings, each once: {split(ANS)}.")
p(""); w("All 41 findings have the T1 treatment AGREED: they are carried forward as Phase 2 inputs for examination and resolution. This does not mean that the underlying findings, interpretations or proposed future-system treatments are finally accepted or approved.")
p(""); w("ChatGPT's recommendation for each group goes with it as a consideration for Phase 2, not approved. T1 approves no requirement, no design and no work, and it changes no result, classification, owner or evidence of the AUDIT.")
assert n2 == 0
H("2. THE FIVE QUESTIONS: ALL OPEN")
for l in ["Q-01 (whether a monitor outside the machine was meant to be part of the old system; UN-07): OPEN",
          "Q-02 (whether a program or your own discipline was meant to keep the rule against a push in market hours, and which closed time held in the end; DH-01, DH-02): OPEN",
          "Q-03 (whether the security watcher and the ban setting were meant to be put on a machine by a script or a written list of steps; UN-04, DH-08): OPEN",
          "Q-04 (whether, in the last months, a push was meant to bring the packages up to date, or that was to be done by hand; DD-01): OPEN",
          "Q-05 (which text was meant to be followed for a deploy in the last months; DD-05): OPEN"]: w(l, "  ", "        ")
p(""); w(f"This is option A, which you chose: \"{ANS['OPT_A']}\" It also follows your words to ChatGPT on the screenshot: \"{ANS['RAMA_Q']}\". No answer, wish or legacy intent of yours is inferred. ChatGPT's own suggestion for each of the five questions is kept in the same register entry as the question (section 6), not approved.")
H('3. THE FIVE CONTESTED "KNOWN DEFECT" READINGS: ALL OPEN')
for k in KD: p(f"  {k[0]:<6} ({k[1]}): OPEN")
p(""); w("Neither reading is chosen and no label is given; the five stay findings.")
H("4. THE FOUR ITEMS THAT CANNOT BE ESTABLISHED")
w(join_ids(list(U)) + " keep their status UNKNOWN / NOT ESTABLISHED. They get no treatment, because T1, T2 and T3 are for findings only, but they are not dropped: they stay on record for Phase 2 together with everything that is OPEN.")
p(""); w("They are: UN-10, which services, firewall rules and log clean-up were installed; DH-12, which hooks were installed and which commit was deployed; SE-13, which security controls were in force; DD-10, which packages, which Python version and which time settings the machine had. As the old machine no longer exists, Phase 2 can take them into account but may not be able to settle them.")
H("5. WHAT IS NOT DECIDED")
w("Nothing of the above is resolved, dropped or approved in Phase 1. ChatGPT's recommendations and suggestions stay inputs for the Phase 2 discussion; none of them is an approved requirement or a design decision. The final decisions in Phase 2 are yours.")
H("6. HOW IT WILL BE RECORDED, AFTER YOUR CONFIRMATION")
for l in ["Audit Findings Register: a new A17 section with 45 lines. The 41 findings get the status \"T1 AGREED \u2014 CARRIED FORWARD TO PHASE 2\"; the AUDIT's result, classification, owner and evidence stand unchanged beside it.",
          "In the same section, with each of the 11 groups: ChatGPT's recommendation for that group word for word, as a Phase 2 consideration, not approved.",
          "Also there: the 4 items UN-10, DH-12, SE-13 and DD-10 with their status UNKNOWN / NOT ESTABLISHED, without a treatment, kept for Phase 2; nothing says that they can be settled.",
          "Open Issues Register, A17-01 to A17-05 (Q-01 to Q-05, one entry each): the question word for word, its status OPEN, and ChatGPT's own suggestion for that question word for word, as a discussion input for Phase 2, not approved.",
          "Open Issues Register, A17-06 to A17-10 (KD-1 to KD-5, one entry each): both readings side by side and the status OPEN; neither is chosen.",
          "Topic Completion Register: A17's entry brought up to date; A17 stays IN PROGRESS.",
          "No recommendation or suggestion becomes an approved requirement or a design decision by being recorded.",
          "Not changed: every AUDIT result, label, owner and count, every earlier topic's record (A03 E-05 and A16 SD-07 included), and the Decision Register."]: w(l, "  - ", "    ")
H("7. WHAT HAPPENS NEXT")
w("After you confirm, ChatGPT reviews the exact register change. Nothing is committed before ChatGPT has passed it and you have separately approved the commit. Main is unchanged at 7b4de24b.")
p(""); p("END"); t = "\n".join(o) + "\n"; assert max(map(len, t.split("\n"))) <= W; open(sys.argv[3], "w", encoding="utf8").write(t)
