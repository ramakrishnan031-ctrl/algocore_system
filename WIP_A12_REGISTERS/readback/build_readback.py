"""Build the literal read-back of Rama's answers to the A12 combined issue sheet (working material, not committed)."""
import sys, textwrap
sys.path.insert(0, "/home/user/a12_work/issue_sheet")
import data
import ex
HHMM, OUT = sys.argv[1], sys.argv[2]
W = 112
L = []
def p(s="", ind=0, sub=None):
    if not s: L.append(""); return
    L.extend(textwrap.wrap(s, W, initial_indent=" " * ind, subsequent_indent=" " * (ind if sub is None else sub), break_long_words=False, break_on_hyphens=False))
def h(t):
    L.extend(["", "=" * W, t, "=" * W, ""])
L += ["TRADING_SYSTEM-v2_redesign (algocore_system)",
      "A12 STEP 8 (D-61, M4): READ-BACK OF RAMA'S ANSWERS TO THE COMBINED ISSUE SHEET, FOR RAMA'S CONFIRMATION",
      f"Date: 22-Dec-2026, {HHMM} IST (checked)", "Prepared by: Claude",
      "Status: working material (D-17: not committed). Nothing is recorded in a register yet."]
p("The sheet you answered: A12_COMBINED_ISSUE_SHEET_FOR_RAMA_REV1_2026-12-22.txt (SHA-256 6051db76...), Revision 1, ChatGPT's review PASS.")
h("1. YOUR WORDS (literal)")
p('14:35 IST, 22-Dec-2026: "Option A", sent with a screenshot of ChatGPT\'s advice on the sheet, whose "Option A" is T1 for TG1 to TG13 and T2 for TG14. It answers Claude\'s card on the treatments, whose first option is the same.', 2, 4)
p('14:38 IST, 22-Dec-2026: "Agreed", sent with a screenshot of ChatGPT\'s advice "to select Option A on both cards". It answers Claude\'s two cards on the questions and the labels: "Leave all five OPEN" and "Agree with the four; nine OPEN".', 2, 4)
h("2. THE FIVE QUESTIONS: ALL OPEN")
qs = [("Q-01", "a position the system did not open: (a) whether the account also holds your own positions, (b) what to do at the close, (c) what to do during the day", "AM-03, AR-10; the sweep's side in EQ-18", "A12-01"),
      ("Q-02", "whether the 15:03 / 15:06 / 15:09 schedule is still what you intend", "AM-10", "A12-02"),
      ("Q-03", "an exit left without a working limit order: (i) no usable price, (ii) the limit order not filled in time", "EQ-08, AR-16", "A12-03"),
      ("Q-04", "a trade found without a stop-loss: (a) the level of the new stop, (b) the order of the steps", "AR-17", "A12-04"),
      ("Q-05", "stop new trades or only alert: (a) more shares at the broker than recorded, (b) a capital difference above the allowed amount", "AR-13, AR-42", "A12-05")]
for q, t, r, o in qs:
    p(f"{q}: OPEN, every part. {t[0].upper()+t[1:]}. Records: {r}. New Open Issues Register entry {o}.", 2, 8)
p()
p("No choice, wish or legacy intent of yours is recorded or inferred for any of them.", 2)
h("3. THE LABEL \"KNOWN DEFECT\"")
p("KD-0: agreed. AM-02, AM-06, EQ-13 and EQ-21 keep the label that the AUDIT gives.", 2, 8)
p("KD-1 to KD-9: OPEN. Neither reading is chosen; the nine stay contested, with no label given:", 2, 8)
rec = {}
for i, k in enumerate(["AM-08", "EQ-02", "EQ-19", "EQ-09", "AR-28", "AR-29", "AR-44", "EQ-28", "AR-46"], 1): rec[f"KD-{i}"] = k
items = list(rec.items())
for j in range(0, 9, 3):
    L.append("        " + "   ".join(f"{k} {v} (A12-{int(k[3:])+5:02d})" for k, v in items[j:j+3]))
p()
p("The number in brackets is the new Open Issues Register entry. All 13 stay findings.", 2)
h("4. THE TREATMENTS OF THE 92 FINDINGS")
p("T1 (agree, and carry forward as an input to Phase 2) for TG1 to TG13: 87 findings.", 2)
p("T2 (agree, but do not carry forward) for TG14: 5 findings.", 2)
p("No finding is treated differently from its group, and none is left T3.", 2)
p()
n = 0; seen = []
for g, title, q, rows in data.G:
    ids = [r[0] for r in rows]; n += len(ids); seen += ids
    t = "T2" if g == "TG14" else "T1"
    p(f"{g:<5} {t}  {title} ({len(ids)})", 2, 12)
    p(", ".join(ids), 12)
iss = [i for i in ex.R if ex.R[i][1]["Result and classification"].startswith("ISSUE")]
assert n == 92 and sorted(seen) == sorted(iss) and len(set(seen)) == 92, (n, len(iss))
unk = [i for i in ex.R if i not in iss]
assert sorted(unk) == ["AM-10", "AM-12", "AR-24", "EJ-13", "EQ-22"], unk
p()
p(f"Checked by script: the 14 groups hold {n} findings, each once, and they are exactly the AUDIT's 92 ISSUE records.", 2)
h("5. THE FIVE ITEMS THAT CANNOT BE ESTABLISHED")
p("AM-10, AM-12, EQ-22, AR-24 and EJ-13 stay UNKNOWN / NOT ESTABLISHED, with no treatment. You gave no recollection and none is recorded.", 2)
h("6. HOW IT WILL BE RECORDED (please confirm or correct)")
p("(a) Audit Findings Register: a new A12 section with 97 lines. 87 findings T1 and 5 findings T2, status AGREED; 5 lines UNKNOWN / NOT ESTABLISHED, no treatment. Where a question or a reading of a finding stays OPEN, its line names the Open Issues Register entry.", 2, 6)
p("(b) With each T1 group, ChatGPT's recommendation from the sheet is recorded word for word, marked \"CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only\", as for A11. Claude's own recommendations on the sheet are not recorded as yours. For TG14 (T2) nothing is carried forward.", 2, 6)
p("(c) Open Issues Register: 15 new entries. A12-01 to A12-05 are the five questions and A12-06 to A12-14 the nine readings, all OPEN. A12-15 is one that you were not asked: whether the broker's \"realised\" figure is before or after charges (EJ-07). The AUDIT leaves it an OPEN QUESTION for the broker's documentation, and the entry keeps it visible.", 2, 6)
p("(d) KD-0: the AUDIT calls the four labels provisional until this discussion. The register adds your agreement; the word \"provisional\" itself is settled in the reconciled topic record.", 2, 6)
p("(e) Not changed: every AUDIT result, label, count and owner; Open Issues Register A11-03, which stays OPEN; all earlier topics' records; the STUDY and the AUDIT files. No Decision Register entry is needed, because no open item is closed.", 2, 6)
p("(f) T1 is not a design decision, and nothing here approves a requirement or a design for the new system.", 2, 6)
h("7. WHAT HAPPENS NEXT")
p("After you confirm, Claude sends the exact register change to ChatGPT for review. Nothing is committed until ChatGPT has passed it and you have separately approved the commit. Main is unchanged at b5fb9a17.", 2)
L += ["", "END"]
open(OUT, "w", encoding="utf-8").write("\n".join(L) + "\n")
print(len(L), "lines; widest", max(map(len, L)))
