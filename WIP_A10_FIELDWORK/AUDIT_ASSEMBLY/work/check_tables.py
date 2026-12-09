import sys, re
sys.dont_write_bytecode = True
def cells(line):
    s = line.strip()
    if s.startswith("|"): s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"): s = s[:-1]
    return re.split(r"(?<!\\)\|", s)
bad = 0
for fn in sys.argv[1:]:
    L = open(fn, encoding="utf-8").read().split("\n")
    i = 0
    while i < len(L):
        if L[i].startswith("|") and i + 1 < len(L) and re.match(r"^\|[-:| ]+\|\s*$", L[i+1]):
            n = len(cells(L[i])); j = i + 2
            while j < len(L) and L[j].startswith("|"):
                k = len(cells(L[j]))
                if k != n:
                    bad += 1; print(f"{fn.split('/')[-1]}:{j+1}: {k} cells, header {n}: {L[j][:90]}")
                j += 1
            i = j
        else:
            i += 1
print("TABLE ROWS WITH WRONG CELL COUNT:", bad)
