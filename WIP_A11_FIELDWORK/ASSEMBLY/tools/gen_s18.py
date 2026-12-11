#!/usr/bin/env python3
"""Write tools/blocks/study_s18.md: the AUDIT points of every part's index and P7-S118, copied from the evidence
files' final text (as corrected), each point once, in order, under its own ID. Prints the point counts.
Usage: python3 -I -B gen_s18.py"""
import os
import re

A = "/home/user/a11_fieldwork/ASSEMBLY"
EV = A + "/evidence/"
F = {
    "P1": EV + "A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md",
    "P2": EV + "A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md",
    "P3": EV + "A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md",
    "P4": EV + "A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md",
    "P5": EV + "A11_CNC_GTT_PROTECTION_2026-12-12.md",
    "P6": EV + "A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md",
    "P7": EV + "A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md",
}
STOP = ("  Check (", "  Draft wording", "  (corrected at", "  (added at", "  (reworded at", "  >", "  Resolution")


def final_text(part, sid):
    lines = open(F[part], encoding="utf-8").read().splitlines()
    st = next(i for i, ln in enumerate(lines) if ln.startswith("- " + sid + " ") or ln == "- " + sid)
    out = [lines[st][2:]]
    for ln in lines[st + 1:]:
        if ln.startswith("- ") or ln.startswith("#") or not ln.strip() or ln.startswith(STOP):
            break
        out.append(ln)
    return out


def join(lines):
    return re.sub(r"\s+", " ", " ".join(x.strip() for x in lines)).strip()


def split_lines(body, pat):
    """Split a list of lines into points that start where pat matches at the start of a line."""
    pts, cur = [], None
    for ln in body:
        m = re.match(pat, ln)
        if m:
            if cur:
                pts.append(cur)
            cur = [ln]
        elif cur is not None:
            cur.append(ln)
    if cur:
        pts.append(cur)
    return [join(p) for p in pts]


out = []
counts = {}
out.append("## 18. Points for the AUDIT (consolidated; no classification)\n")
out.append("Each point describes a fact pattern for the AUDIT to compare with intent; the facts are at the statements "
           "each point names. No point is classified here: no ISSUE, MATCH or KNOWN DEFECT (section 1.7). The points "
           "are copied from the parts' indexes and from P7-S118 in their final form (as corrected at check and at E4), "
           "each once, in the parts' order and under their own IDs; none is merged, dropped or renumbered. Where a "
           "part's point and a cross-part point of P7-S118 meet the same code, both stand, each with its own "
           "statements.\n")

# 18.1 P7-S118
t = final_text("P7", "P7-S118")
head = join([t[0]] + [x for x in t[1:] if not re.match(r"^\s+\d+\. ", x)][:1]) if False else None
pts = split_lines(t, r"^\s+\d+\. ")
counts["P7-S118"] = len(pts)
out.append("### 18.1 Cross-part points (P7-S118, as corrected at check; label OPEN QUESTION)\n")
out.append("P7-S118 names, for each point, the P7 statements it rests on; the parts' own indexes stand as well "
           "(sections 18.2 to 18.7).\n")
for p in pts:
    m = re.match(r"(\d+)\. (.*)", p)
    out.append("- **P7-S118 point %s** — %s" % (m.group(1), m.group(2)))
out.append("")

# 18.2 P1-S159 (a) to (q)
t = join(final_text("P1", "P1-S159"))
letters = "abcdefghijklmnopq"
pos = []
start = 0
for L in letters:
    i = t.find("(%s) " % L, start)
    pos.append(i)
    start = i + 1
pts1 = []
for k, L in enumerate(letters):
    a = pos[k]
    b = pos[k + 1] if k + 1 < len(letters) else len(t)
    seg = t[a + 4:b].strip()
    seg = re.sub(r";$", "", seg)
    pts1.append((L, seg))
counts["P1-S159"] = len(pts1)
out.append("### 18.2 P1: handoff receipt and first protection (P1-S159, as corrected; label OPEN QUESTION)\n")
for L, seg in pts1:
    out.append("- **P1-S159 (%s)** — %s" % (L, seg))
out.append("")

# 18.3 P2-S208 points 1 to 29
t = final_text("P2", "P2-S208")
pts = split_lines(t, r"^\s+\d+\. ")
counts["P2-S208"] = len(pts)
out.append("### 18.3 P2: protection failure, retries and the emergency exit (P2-S208, as corrected; label FACT, an "
           "index without classification)\n")
for p in pts:
    m = re.match(r"(\d+)\. (.*)", p)
    out.append("- **P2-S208 point %s** — %s" % (m.group(1), m.group(2)))
out.append("")

# 18.4 P3-AP01 to P3-AP29
out.append("### 18.4 P3: smart target, breakeven and SL breach (EV-P3 section 11.2, P3-AP01 onward)\n")
lines = open(F["P3"], encoding="utf-8").read().splitlines()
ids = [re.match(r"- (P3-AP\d\d) ", ln).group(1) for ln in lines if re.match(r"- P3-AP\d\d ", ln)]
counts["P3-AP"] = len(ids)
for sid in ids:
    txt = join(final_text("P3", sid))
    out.append("- **%s** — %s" % (sid, txt[len(sid) + 1:]))
out.append("")

# 18.5 to 18.7: AP-nn lists
for sec, part, sids, title in (
        ("18.5", "P4", ["P4-S186", "P4-S187", "P4-S188"], "P4: structure exits, exit fills and position close"),
        ("18.6", "P5", ["P5-S118"], "P5: CNC GTT protection"),
        ("18.7", "P6", ["P6-S138", "P6-S139"], "P6: slippage and shadow records")):
    out.append("### %s %s (%s)\n" % (sec, title, ", ".join(sids)))
    for sid in sids:
        t = final_text(part, sid)
        first = [x for x in t if not re.match(r"^\s+AP-\d\d ", x)]
        # header: the lines before the first AP point
        hdr = []
        for x in t:
            if re.match(r"^\s+AP-\d\d ", x):
                break
            hdr.append(x)
        pts = split_lines(t, r"^\s+AP-\d\d ")
        counts[sid] = len(pts)
        out.append("%s — %s\n" % (sid, join(hdr)[len(sid) + 1:]))
        for p in pts:
            m = re.match(r"(AP-\d\d) (.*)", p)
            body = re.sub(r";$", "", m.group(2).strip())
            out.append("- **%s %s** — %s" % (part, m.group(1), body))
        out.append("")

open(A + "/tools/blocks/study_s18.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
tot = sum(counts.values())
for k, v in counts.items():
    print(k, v)
print("TOTAL", tot)
