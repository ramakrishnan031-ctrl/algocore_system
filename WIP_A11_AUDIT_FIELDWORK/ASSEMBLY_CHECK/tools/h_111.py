"""Compare AUDIT 1.11 with RESOLUTION section 11 and the C-8 / C-9 entries of BRIEF_AUDIT_ASSEMBLY section 4.
Usage: python3 -I -B h_111.py
"""
import re

F = "/home/user/a11_audit_fieldwork"
A = open(F + "/ASSEMBLY/A11_AUDIT_2026-12-16.md", encoding="utf-8").read().split("\n")
R = open(F + "/inputs/assembly/A11_AUDIT_CONSOLIDATED_RESOLUTION_AU1_TO_AU7_REV1_2026-12-16.txt", encoding="utf-8").read().split("\n")
B = open(F + "/briefs/BRIEF_AUDIT_ASSEMBLY.md", encoding="utf-8").read()


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def main():
    s = next(i for i, l in enumerate(A) if l.startswith("### 1.11 "))
    e = next(i for i, l in enumerate(A) if l.startswith("## 2. "))
    sec = A[s:e]
    text = norm(" ".join(sec))
    r0 = next(i for i, l in enumerate(R) if l.startswith("11. PROCESS DEVIATION LEDGER"))
    r1 = next(i for i, l in enumerate(R) if l.startswith("12. WHAT THE ASSEMBLER"))
    body = [l for l in R[r0 + 1:r1] if not re.match(r"^=+$", l.strip())]
    rtext = norm(" ".join(body))
    print("AUDIT 1.11 lines L%d-L%d; RESOLUTION 11 lines L%d-L%d" % (s + 1, e, r0 + 1, r1))
    print("RESOLUTION 11 body (normalised) is a substring of AUDIT 1.11:", rtext in text)
    if rtext not in text:
        # sentence-level comparison
        sents = re.split(r"(?<=[.;:])\s+", rtext)
        miss = [x for x in sents if x and x not in text]
        print("RESOLUTION 11 pieces not found verbatim:", len(miss), "of", len(sents))
        for x in miss[:40]:
            print("   MISSING:", x[:200])
    # C-8 and C-9 from the brief
    m8 = re.search(r"\"(C-8, about 09:15 IST.*?)\"\n", B, re.S)
    m9 = re.search(r"\"(C-9, about 09:05 to 09:15 IST.*?)\"\n", B, re.S)
    for name, m in (("C-8", m8), ("C-9", m9)):
        t = norm(m.group(1))
        print(name, "word for word in 1.11:", t in text)
    print("final line present:", "Round 9 assembler run and Round 10: to be completed by Claude" in text)
    print("subheading present:", any(l.strip().lstrip("#*- ").startswith("Round 9 preparation (Claude, before the assembler run)") for l in sec))
    # what follows the final line
    k = [i for i, l in enumerate(sec) if "Round 9 assembler run and Round 10: to be completed by Claude" in l]
    if k:
        print("lines after the final line:", [x for x in sec[k[-1] + 1:] if x.strip()][:3])
        print("the final line itself:", sec[k[-1]][:200])
    # anything in 1.11 that is neither RESOLUTION 11, C-8, C-9 nor the two fixed lines
    extra = []
    for l in sec[1:]:
        n = norm(l)
        if not n:
            continue
        if n in rtext or n in norm(m8.group(1)) or n in norm(m9.group(1)):
            continue
        extra.append(n)
    print("lines of 1.11 not found in RESOLUTION 11 or C-8/C-9 (verbatim):", len(extra))
    for x in extra[:30]:
        print("   EXTRA:", x[:220])


if __name__ == "__main__":
    main()
