"""Section F aid: for each coverage row, the record-cell IDs whose every mention in the row's disposition cell (the
part's quoted words plus the matched part row, outside 'Draft wording: «...»') is negative or retired ('not', 'does
not', 'is not supported', "'s finding", 'retired', 'not adopted'), or which appear only inside draft wording.
Usage: python3 -I -B cov_neg.py"""
import re
FW = "/home/user/a11_audit_fieldwork"
A = open(FW + "/ASSEMBLY/A11_AUDIT_2026-12-16.md", encoding="utf-8").read().split("\n")
IDRE = r"(?<![A-Za-z0-9-])((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2})(?!\d)"
s22 = next(i for i, l in enumerate(A) if l.startswith("### 2.2 "))
s210 = next(i for i, l in enumerate(A) if l.startswith("### 2.10 "))
NEG = [r"\bnot {id}\b", r"\bnot \w+ {id}\b", r"{id}(?:'s)? (?:does not|do not|dependency is not|is not|was not|not adopted|retired)",
       r"{id}'s (?:finding|evidence)", r"\bno {id}\b", r"\bnor {id}\b", r"{id} \(not\b"]
for i in range(s22, s210):
    l = A[i]
    if not l.startswith("| ") or l.startswith("| Key ") or l.startswith("|---"):
        continue
    c = l.split(" | ")
    key = c[0][2:]
    rec = c[-1]
    disp = " | ".join(c[3:-1])
    ids = re.findall(IDRE, rec)
    full = disp
    # add the part rows: for each 'AUk: <quote>' segment, the line of the named subsection holding its opening words
    for seg in disp.split(" ;; "):
        m = re.match(r"^(AU\d): (.{20,60})", seg.strip())
        if not m:
            continue
        head = re.sub(r"\s+", " ", m.group(2).split(" ; ")[0])[:40]
        for sub in re.findall(m.group(1) + r", (\d+\.2\.\d+)", c[1]):
            st = next((j for j, x in enumerate(A) if x.startswith("#### " + sub + " ")), None)
            if st is None:
                continue
            for j in range(st + 1, min(st + 400, len(A))):
                if re.match(r"^#{2,4} ", A[j]):
                    break
                lj = re.sub(r"\s+", " ", A[j].replace("\\|", "/"))
                if head in lj and key.split("-")[0] in ("A", "B", "C", "D", "E", "FH", "G", "H"):
                    full += " " + A[j]
                    break
    outside = re.sub(r"[Dd]raft wording: «.*?»", " ", full)
    for idv in dict.fromkeys(ids):
        occ = [m.start() for m in re.finditer(r"(?<![A-Za-z0-9-])" + re.escape(idv) + r"(?!\d)", outside)]
        if not occ:
            where = "only in draft wording" if idv in full else "not in the quoted cell (from the part row)"
            print(key, idv, where)
            continue
        negs = 0
        for p in occ:
            ctx = outside[max(0, p - 40):p + 60]
            if any(re.search(n.format(id=re.escape(idv)), ctx) for n in NEG):
                negs += 1
        if negs == len(occ):
            p = occ[0]
            print(key, idv, "every mention negative/retired:", repr(outside[max(0, p - 70):p + 70]))
