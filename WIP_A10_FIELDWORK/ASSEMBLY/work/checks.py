import re
F = "/home/claude/a10_fieldwork/"
CHECKS = {"P1": F+"P1/A10_P1_CHECK.md", "P2": F+"P2/A10_P2_CHECK.md", "P3": F+"P3/A10_P3_CHECK.md", "P5": F+"P5/A10_P5_CHECK.md"}
def verdicts():
    V = {}
    for p, f in CHECKS.items():
        for l in open(f).read().split("\n"):
            m = re.match(r'^\| (P[0-9]A?-S\d{3}) \| ([^|]+?) \|(.*)\|\s*$', l)
            if m:
                V[m.group(1)] = (p, m.group(2).strip(), m.group(3).strip())
    return V
def missed():
    """Return dict id -> (checkpart, block text) for P?-Mnn items in section B of each check."""
    M = {}
    for p, f in CHECKS.items():
        L = open(f).read().split("\n")
        s = next(i for i, l in enumerate(L) if re.match(r'^## (Section )?B\b', l))
        e = next(i for i in range(s+1, len(L)) if L[i].startswith("## "))
        i = s
        while i < e:
            m = re.match(r'^(- )?(P[0-9]A?-M\d{2})\b', L[i])
            if m:
                blk = [L[i]]; i += 1
                while i < e and L[i].strip() and not re.match(r'^(- )?P[0-9]A?-M\d{2}\b', L[i]) and not L[i].startswith(("STATUS", "Carve-out", "P3 draft")):
                    blk.append(L[i]); i += 1
                M[m.group(2)] = (p, blk)
            else:
                i += 1
    return M
