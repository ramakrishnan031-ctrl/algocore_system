"""readback.py ANSWERS_TXT HH:MM OUT : the one read-back of Rama's answers, in the words of Rama's file, for confirmation."""
import sys, textwrap, glob, hashlib
sys.path[:0] = ["/home/user/a20/audit/au/sheet"]
from data import G, KD, U, IC
F = open(sys.argv[1], encoding="utf-8").read(); N = " ".join(F.split()); W = 110; o = []; p = o.append
def w(t, i="  ", s=None): p(textwrap.fill(t, W, initial_indent=i, subsequent_indent=i if s is None else s, break_long_words=False, break_on_hyphens=False))
def H(t): p(""); p("=" * W); p(t); p("=" * W); p("")
def q(t):
    assert " ".join(t.split()) in N, t          # every quotation is in Rama's file, word for word
    return '"' + t + '"'
sha = lambda x: hashlib.sha256(open(x, "rb").read()).hexdigest()
SH = [sha(x)[:8] for x in sorted(glob.glob("/mnt/project-files/a20/issue_sheet/final/*PART_*"))]; assert len(SH) == 2
ids = {g: [r[0] for r in rows] for g, _, _, rows in G}; assert sum(map(len, ids.values())) == 19 and len(ids) == 6
assert list(U) == ["NT-03", "CH-10", "FX-04"] and [c for c, _ in IC.values()] == ["IC-02", "IC-03", "IC-06", "IC-08", "IC-09"] and len(KD) == 1
p("TRADING_SYSTEM-v2_redesign (algocore_system)")
p("A20 STEP 8 (D-72, M4): READ-BACK OF RAMA'S ANSWERS TO THE COMBINED ISSUE SHEET, FOR RAMA'S CONFIRMATION")
p(f"Date: 24-Dec-2026, {sys.argv[2]} IST"); p("Prepared by: Claude.")
p("Status: working material (D-17: not committed). Nothing is recorded in a register yet.")
w(f"What is read back: your file RAMA_A20_ANSWERS_AND_PHASE2_RECOMMENDATIONS_2026-12-24.txt (SHA-256 {sha(sys.argv[1])[:8]}...), sent by you in this chat on 24-Dec-2026 at 17:40 IST. It answers the two parts (final) of the A20 combined issue sheet (SHA-256 " + ", ".join(x + "..." for x in SH) + "). The words in quotation marks are the file's own.", "")
H("1. THE 19 FINDINGS: T1 FOR ALL SIX GROUPS")
w(q("T1 for all six groups: G1, G2, G3, G4, G5 and G6.")); p("")
for g, t, _, _ in G: w(f"{g}  T1  {t} ({len(ids[g])}): " + ", ".join(ids[g]), "  ", "          ")
p(""); w(q("I agree to carry the 19 findings forward as inputs for consideration in Phase 2. This is a treatment decision only. It does not mean that I have finally accepted every finding or its interpretation, and it does not approve a V2 design or make any recommendation an implementation requirement."))
H("2. THE THREE QUESTIONS: ALL OPEN")
for l in ["Q-01 (LG-02): OPEN. In short: what the check of 08:30 was meant to be, a look before the trading program starts, or a look at a machine on which it already runs.",
          "Q-02 (NT-01): OPEN. In short: whether the message of 09:20 was meant to hold the results of all three phases, or those of phase C only.",
          "Q-03 (CH-04): OPEN. In short: whether a delivery position carried overnight was meant to make the morning check critical, or the check was meant for intraday positions only."]: w(l, "  ", "        ")
for l in ("Q-01 (LG-02): OPEN", "Q-02 (NT-01): OPEN", "Q-03 (CH-04): OPEN", "KD-1: OPEN"): q(l)
p(""); w(q("I prefer to consider and answer these A01\u2013A20 legacy questions together in Phase 2. Do not infer or select an answer for any of them now. Keep each question OPEN."))
H("3. THE DISPUTED LABEL: OPEN")
w("KD-1 (TR-01): OPEN. " + q("Do not choose Reading 1 or Reading 2. Keep the label disputed and unresolved."))
H("4. CHATGPT'S RECOMMENDATIONS AND SUGGESTIONS: PHASE 2 INPUTS, NOT APPROVED REQUIREMENTS")
w(q("I accept ChatGPT's recommendations for all six groups and its suggestions under all three questions as Phase 2 inputs.")); p("")
w(q("Please retain the ChatGPT wording already present in the combined issue sheet, without changing its substance. These recommendations and suggestions are accepted for consideration in Phase 2 only. They are NOT approved requirements, final architecture, or permission to begin design or development during Phase 1."))
H("5. THE OTHER MATTERS")
for a, b in [("The five conflicts of the old texts: ", "Keep IC-02, IC-03, IC-06, IC-08 and IC-09 unresolved as stated in the sheet. Do not create separate Open Issues Register entries for these conflicts."),
             ("The three items that cannot be established: ", "Keep the three UNKNOWN / NOT ESTABLISHED items (NT-03, CH-10 and FX-04) in that status. They are not findings to be treated as T1/T2/T3."),
             ("The ten earlier entries: ", "Keep the ten inherited Open Issues Register entries, their IDs, owners and existing statuses unchanged."),
             ("The AUDIT: ", "Do not change any AUDIT result, finding wording, label, owner or count on the basis of these answers."),
             ("The topic: ", "Do not mark A20 approved or closed. The RECONCILED TOPIC RECORD and the remaining required topic-package review and approval steps are still outstanding.")]: w(a + q(b), "  - ", "    ")
H("6. ONE LINE TO CHECK WITH SPECIAL CARE")
w("On the screenshot, your own words to ChatGPT speak of two things: all questions OPEN, and ChatGPT's suggestions accepted for the future system. They do not name T1. The file, which ChatGPT wrote for you, says T1 for all six groups. Your confirmation covers that line too. If you meant another treatment, please say so.")
H("7. AFTER YOUR CONFIRMATION")
for l in ["Audit Findings Register: a new A20 section with 22 lines: the 19 findings as \"T1 AGREED \u2014 CARRIED FORWARD TO PHASE 2\", and NT-03, CH-10 and FX-04 without a treatment. ChatGPT's recommendation stands with each group, word for word, not approved.",
          "Open Issues Register: four new entries, all OPEN: A20-01 to A20-03 for Q-01 to Q-03, each with ChatGPT's suggestion word for word, not approved, and A20-04 for KD-1 with both readings.",
          "Topic Completion Register: A20's entry brought up to date; A20 stays IN PROGRESS.",
          "ChatGPT reviews the exact diff. Nothing is committed before that review and your separate approval. Main is unchanged at 2a64280b."]: w(l, "  - ", "    ")
p(""); p("END"); t = "\n".join(o) + "\n"; assert max(map(len, t.split("\n"))) <= W; open(sys.argv[3], "w", encoding="utf8").write(t)
