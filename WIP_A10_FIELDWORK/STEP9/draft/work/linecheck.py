# Line-reference check (read-only): a quotation next to "line N" must be on line N of the source named.
import sys, re
sys.path.insert(0, "/home/claude/a10_fieldwork/STEP9/draft/work")
from lib import *
D = "/home/claude/a10_fieldwork/STEP9/draft/"
SRCL = {k: lines(k) for k in ("AUDIT", "AFR", "OIR", "TCR", "DR", "STUDY", "IS")}
ELL = re.compile(r"\s*(?:\(…\)|\(\.\.\.\)|\.\.\.|…)\s*")
def units(path, joined):
    L = open(path).read().split("\n")
    if not joined:
        for i, l in enumerate(L, 1): yield i, l
        return
    cur = None; st = 0
    for i, l in enumerate(L + [""], 1):
        new = (not l.strip()) or l.startswith("- ") or not l.startswith("  ")
        if new and cur is not None: yield st, cur; cur = None
        if not l.strip(): continue
        if cur is None: cur = l.strip(); st = i
        else: cur += " " + l.strip()
REF = re.compile(r"(?:(AUDIT|STUDY|Audit Findings Register|Open Issues Register|Topic Completion Register|register's header|register)[ ,A-Za-z0-9.]{0,12}?)?\blines? (\d{1,4})((?:(?:, | and | to )\d{1,4})*)")
tot = 0; bad = []
for name, path, joined in [("RECORD", D + "A10_RECONCILED_TOPIC_RECORD_2026-12-10.md", False), ("STEP9", D + "A10_STEP9_RECONCILIATION_RESULTS_2026-12-10.txt", True)]:
    for i, u in units(path, joined):
        masked = re.sub(r"`[^`]*`", lambda m: m.group(0).replace('"', "\x00"), u)
        qs = [(m.start(), m.end(), m.group(1).replace("\x00", '"')) for m in re.finditer(r'"([^"]{3,})"', masked)]
        for m in REF.finditer(u):
            who = m.group(1) or ""
            key = "AFR" if ("Findings" in who or "register" in who) else "OIR" if "Open Issues" in who else "TCR" if "Completion" in who else "STUDY" if who == "STUDY" else "AUDIT"
            ctx = u[max(0, m.start() - 80):m.start()]
            if key == "AUDIT" and re.search(r"Audit Findings Register[^()]*$", ctx): key = "AFR"
            nums = [int(m.group(2))] + [int(x) for x in re.findall(r"\d+", m.group(3) or "")]
            if " to " in (m.group(3) or ""): nums = list(range(nums[0], nums[-1] + 1))
            before = [q for q in qs if q[1] <= m.start() and m.start() - q[1] <= 120 and '"' not in masked[q[1]:m.start()]]
            after = [q for q in qs if q[0] >= m.end() and q[0] - m.end() <= 6]
            cand = before[-1:] + after[:1]
            if not cand: continue
            keys = [key] if m.group(1) else ["AUDIT", "AFR", "OIR", "TCR", "STUDY", "IS"]
            tot += 1; okk = None
            for c in cand:
                frags = sorted([f for f in ELL.split(c[2]) if f.strip()], key=len, reverse=True)
                for k in keys:
                    Ls = SRCL[k]
                    if frags and any(frags[0] in Ls[n - 1] for n in nums if 0 < n <= len(Ls)): okk = (k, c[2]); break
                if okk: break
            if okk is None:
                q = cand[0][2]; frags = sorted([f for f in ELL.split(q) if f.strip()], key=len, reverse=True)
                where = {k: [n for n, l in enumerate(SRCL[k], 1) if frags and frags[0] in l][:4] for k in keys}
                where = {k: v for k, v in where.items() if v}
                bad.append((name, i, "/".join(keys), nums, " | ".join(c[2][:60] for c in cand), where))
print("line references next to a quotation checked:", tot, "; not on the line named:", len(bad))
for b in bad: print("  %s line %d: %s lines %s: %r found at %s" % b)
