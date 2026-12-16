"""Section F: AUDIT 2.10 rows against the parts' n.1.4 subsections: every record ID of a row occurs in that part's
n.1.4 text; and the IDs of the n.1.4 lines between the question's label and the next question label equal the row.
Usage: python3 -I -B q210.py"""
import re
FW = "/home/user/a11_audit_fieldwork"
A = open(FW + "/ASSEMBLY/A11_AUDIT_2026-12-16.md", encoding="utf-8").read().split("\n")
IDRE = r"(?<![A-Za-z0-9-])((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2})(?!\d)"
s = next(i for i, l in enumerate(A) if l.startswith("### 2.10 "))
e = next(i for i, l in enumerate(A) if l.startswith("## 3. "))
for l in A[s:e]:
    m = re.match(r"^\| (Q\d) [^|]* \| (AU\d), section (\d+\.1\.4) \| (.*) \|$", l)
    if not m:
        continue
    q, au, sub, ids = m.groups()
    ids = re.findall(IDRE, ids)
    st = next(i for i, x in enumerate(A) if x.startswith("#### " + sub + " "))
    en = next(i for i in range(st + 1, len(A)) if re.match(r"^#{2,4} ", A[i]))
    text = "\n".join(A[st:en])
    missing = [x for x in ids if x not in text]
    # question block: lines from the first line naming the question to the next line naming another question
    qn = q[1:]
    lines = A[st:en]
    blk, on = [], False
    for x in lines:
        lab = re.search(r"(?:^\| ?|^[-*] ?|^\*\*|^)(?:Q|Question |FOCUSED AUDIT QUESTION )(\d)\b", x.strip())
        if lab:
            on = lab.group(1) == qn
        if on:
            blk.append(x)
    bids = list(dict.fromkeys(re.findall(IDRE, re.sub(r"[Dd]raft wording: «.*?»", " ", "\n".join(blk)))))
    diff1 = [x for x in ids if x not in bids]
    diff2 = [x for x in bids if x not in ids]
    print(q, au, "ids %d" % len(ids), "not in n.1.4: %s" % (missing or "none"), "| block ids %d; in row not block: %s; in block not row: %s" % (len(bids), diff1 or "none", diff2 or "none"))
