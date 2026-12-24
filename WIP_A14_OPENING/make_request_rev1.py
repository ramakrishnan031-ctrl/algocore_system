"""Writes the Revision 1 request (complete inherited list). Usage: python3 -I -B make_request_rev1.py OPENING_DIR HH:MM"""
import glob, hashlib, re, sys
d, hm = sys.argv[1:3]; h = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
v = dict(l.strip().split("=") for l in open(d + "/vars.sh"))
P = sorted(glob.glob(d + "/rev1/*PART_*.txt")); N = len(P); assert N == 5
ID = r"[A-Z]{1,3}-?\d+[a-z]?"; G = {}; g = t = None; per = {}
for i, p in enumerate(P, 1):
    x = open(p, encoding="utf-8").read(); assert x.endswith(f"END OF PART {i} OF {N}\n") and len(x) < 11500
    for l in x.split("\n"):
        m = re.match(r"GROUP \((\w)\)(, A11)?", l)
        if m: g = m.group(1) + ("11" if m.group(2) else "")
        m = re.match(r"-- (A\d\d)", l)
        if m: t = m.group(1)
        k = re.match(rf"({ID}) \[", l) if g in ("a", "a11", "d") else re.match(r"(A\d\d-\d+) — ", l) if g == "b" else re.match(rf"(A\d\d {ID}) \| ", l) if g == "c" else None
        if k and not l.startswith("GROUP"):
            key = t if g in ("a", "d") else "all"; G.setdefault(g, {}).setdefault(key, []).append(k.group(1)); per.setdefault(i, []).append(g)
n = {k: sum(map(len, z.values())) for k, z in G.items()}; assert n == {"a": 103, "a11": 20, "b": 15, "c": 15, "d": 46}, n
A = G["a"]; assert set("PD-27 RE-16 GA-01 GA-04".split()) == set(A["A09"]) and set("AS-08 AS-11 AL-04 AL-14".split()) == set(A["A10"]) and {"C5", "C10e", "C36d"} <= set(A["A01"]) and "A08" not in A and len(A) == 14
tcr = open(d + "/built/TOPIC_COMPLETION_REGISTER_2026-11-04.md", encoding="utf-8").read(); e = tcr[tcr.index("## A14 "):]; e = e[:e.index("\n## ", 5)]
assert sorted(re.findall(r"A\d\d-\d+", next(l for l in e.split("\n") if l.startswith("| Open issues")))) == sorted(G["b"]["all"])
W = lambda s, ind: "\n".join(__import__("textwrap").wrap(s, 150, initial_indent=ind, subsequent_indent=ind + "    ", break_on_hyphens=False))
row = lambda z: "\n".join(W(f"{k} {len(x) + (1 if k == 'A01' and z is A else 0)}: {', '.join(x)}" + (" (C23 counts twice)" if k == "A01" and z is A else ""), "      ") for k, x in z.items())
old = d + "/pkg/A14_OPENING_INHERITED_ITEMS_LIST_FOR_CHATGPT_2026-12-24.txt"; o = open(old, encoding="utf-8").read(); assert o.endswith("END\n")
df = open(d + "/pkg/A14_OPENING_EXACT_DIFF_FROM_3bca8347_2026-12-24.txt", encoding="utf-8").read(); assert h(d + "/pkg/A14_OPENING_EXACT_DIFF_FROM_3bca8347_2026-12-24.txt") == v["DSHA"]
pos = lambda s: f"{df.index(s):,}"
RN = "A14_OPENING_REVIEW_REQUEST_REV1_COMPLETE_INHERITED_LIST_FOR_CHATGPT_2026-12-24.txt"
t = f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A14 OPENING, REVISION 1: THE COMPLETE INHERITED LIST, FOR CHATGPT'S FRESH REVIEW
Date: 24-Dec-2026, {hm} IST
From: Claude (Opus 5.6), for ChatGPT (through Rama)
Please open all six files to their last line, then reply once, as one .txt file, with every point marked REQUIRED or MINOR.

1. WHAT IS ASKED
Your review of 24-Dec-2026 (CHATGPT_A14_OPENING_PACKAGE_REVIEW_2026-12-24.txt): NOT PASS, one REQUIRED point, the inherited list. It is answered here.
Please review the list and answer PASS for the opening, or name what is wrong. The exact diff and the commit message are unchanged.
Nothing is committed, and no A14 fieldwork has been done. Rama gets the commit card only after your PASS.

2. WHY THE LIST ENDED AT MO-19
The file that Claude saved for sending is complete: {len(o):,} characters, {o.count(chr(10))} lines, last line "END", SHA-256 {h(old)[:8]}. The MO-19 entry
stands at about character {o.index("    MO-19 ["):,}. So the reading probably stopped at about 12,000 characters; Claude cannot see the cause from here.
Therefore the list now comes in {N} parts of less than 11,500 characters each. Together they are the complete list and replace the first file. Every part ends
with "END OF PART n OF {N}"; if you do not see that line, the part was not read in full. No item was added or removed, and no result, status or
kind changed. Only the wording around them is shorter: one line for each item, titles in full; the Owner text cut to its words about A14; the statuses of
the Open Issues Register in the words of that register's own overview table.

3. YOUR SIX ACTIONS
1 and 2. Done: every item of groups (a) to (d), with ID, result, treatment status, title, A14's part and source line. Group (c) gives the
    place in the register row that names A14, and says in which other group the item stands.
3. Reconciled, by program, from the five parts themselves. The groups overlap and are not added:
    Group (a), 104 owner-row entries in 14 records (103 lines, because C23 stands twice in A01's row):
{row(A)}
    Group (a), A11 handoffs, 20:
{W(", ".join(G["a11"]["all"] if "all" in G["a11"] else sum(G["a11"].values(), [])), "      ")}
    Group (b), Open Issues Register entries, 15:
{W(", ".join(G["b"]["all"]), "      ")}
    Group (c), Audit Findings Register rows, 15:
{W(", ".join(G["c"]["all"]), "      ")}
    Group (d), AUDIT records by Owner text, 46:
{row(G["d"])}
    Overlaps: 9 rows of group (c) are also in group (a), 4 are A11 handoffs and 2 are in group (d). Group (d) holds no item of group (a) or of the A11 handoffs.
4. Confirmed: the 104 include A09's four, A10's four and A01's C5, C10e and C36d. A08's record leaves no owner-row item for A14.
5. Confirmed: the 15 IDs of group (b) are the 15 IDs of the A14 entry in the proposed Topic Completion Register. No status or owner changes: the diff
    does not touch the Open Issues Register or the Audit Findings Register.
6. This is the fresh submission.

4. ONE CONFIRMATION, PLEASE: THE EXACT DIFF
The diff is long ({len(df):,} characters), because the registers' revision histories are single long lines. If your reading of it also stopped early, please
open these positions and confirm in your reply that you read them: D-74 at character {pos("## D-74")}, the A14 topic entry at {pos("## A14 —")}, and the index change from
{pos("diff --git a/doc/01_PRE_PHASE")} to the end. It is the file that you already have: A14_OPENING_EXACT_DIFF_FROM_3bca8347_2026-12-24.txt, SHA-256
{v["DSHA"]}.

5. FILES (SHA-256)
1 {RN} (this file)
""" + "".join(f"{i} {p.split('/')[-1]}\n  {h(p)}\n" for i, p in enumerate(P, 2)) + """ChatGPT Sources: no change now.

END
"""
open(d + "/rev1/" + RN, "w", encoding="utf-8").write(t); print(len(t), max(map(len, t.split("\n"))), {i: len(x) for i, x in per.items()})
