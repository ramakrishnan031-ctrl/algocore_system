import subprocess, re, hashlib, sys
S = sys.argv[1]; g = lambda *a: subprocess.run(["git", "-C", S, *a], check=True, capture_output=True).stdout
B = "df114131"; names = g("diff", "--cached", "--name-only", B).decode().split(); bad = 0
def ck(n, c, w=""):
    global bad; bad += not c; print("PASS" if c else "FAIL", n, w if not c else "")
old = lambda n: g("show", f"{B}:{n}").decode().split("\n"); new = lambda n: open(f"{S}/{n}", encoding="utf-8").read().split("\n")
T = [n for n in names if "/A19_" in n and "RECONCILED" not in n]; Rg = [n for n in names if "REGISTERS" in n]; RR = [n for n in names if "RECONCILED" in n][0]
ck("15 files: 10 topic files, the record, 4 registers", len(names) == 15 and len(T) == 10 and len(Rg) == 4)
rec = "\n".join(new(RR))
for n in T:
    a, b = old(n), new(n); d = [i for i in range(len(a)) if a[i] != b[i]]
    ck("only lines 3 and 5 differ, history only added to: " + n.split("/")[-1], len(a) == len(b) and d == [2, 4] and b[4].startswith(a[4]) and b[2].startswith("**Status:** APPROVED") and "D-81" in b[2])
    h0 = hashlib.sha256("\n".join(a).encode()).hexdigest(); h1 = hashlib.sha256("\n".join(b).encode()).hexdigest()
    ck("  both hashes in the record's section 24", re.search(re.escape(n.split("A19_TESTING_TEST_INFRASTRUCTURE_AND_VALIDATION/")[1]) + r"` \| [\d,]+ \| `" + h0 + "` \\| `" + h1 + "` \\|", rec) is not None)
exp = {"AUDIT_F": 3, "OPEN_IS": 2, "TOPIC_C": 7}
for n in Rg:
    f = n.split("/")[-1]; a, b = old(n), new(n)
    if f.startswith("DECISION"):
        ck("DR: old text kept, D-81 added before the last line", b[4].startswith(a[4]) and b[:4] == a[:4] and b[5:len(a) - 3] == a[5:-3] and a[-3:] == b[-3:] or (print(a[-4:], b[-4:]) or False))
        ck("DR: D-81 has the nine fields", re.findall(r"(?m)^\| ([A-Z][A-Za-z ]+) \| ", "\n".join(b)[(k := "\n".join(b).index("## D-81")):])[1:] == ["Decision ID", "Date", "Subject", "Exact decision", "Rationale", "Evidence", "Rama approval", "Affected documents", "Status"])
        continue
    d = [i for i in range(len(a)) if a[i] != b[i]]
    ck(f"{f}: same number of lines, {exp[f[:7]]} lines differ, history only added to", len(a) == len(b) and len(d) == exp[f[:7]] and b[4].startswith(a[4]), d)
    if f[:7] == "AUDIT_F": ck("AFR: no table row changed", not any(a[i].startswith("|") for i in d))
    if f[:7] == "OPEN_IS": ck("OIR: no table row or entry changed", not any(a[i].startswith("|") for i in d))
    if f[:7] == "TOPIC_C":
        i0 = next(i for i, l in enumerate(a) if l.startswith("## A19")); i1 = next(i for i, l in enumerate(a) if l.startswith("## Topics not"))
        ck("TCR: only the A19 entry", all(i0 < i < i1 for i in d if i != 4)); ent = "\n".join(b[i0:i1]); ck("TCR: no stale status in the entry", "not started" not in ent.lower() and "None yet" not in ent and "Not closed." in ent)
ck("record: status APPROVED, nothing left as OPEN FOR RAMA besides the label's explanation and R-2 (A19-30)", rec.count("OPEN FOR RAMA") == 2 and "no decision made (OPEN FOR RAMA)" in next(l for l in rec.split("\n") if l.startswith("| A19-30 |")) and "**Status:** APPROVED" in rec and "not approved." not in rec.split("\n")[2])
ck("record: 30 entries, T3, still open", all(f"| A19-{i:02d} |" in rec for i in range(1, 31)) and "T3 for all nine groups, with no exception" in rec)
r0 = open("/home/user/a19m5/package_rev1/A19_RECONCILED_TOPIC_RECORD_2026-12-28_REV1.md").read().split("\n"); import difflib
d = [l for l in difflib.ndiff(r0, rec.split("\n")) if l[:2] in ("- ", "+ ")]; print("record lines -/+:", sum(l[0] == "-" for l in d), sum(l[0] == "+" for l in d))
k = [l for l in rec.split("\n") if l.startswith("| `") and l.endswith(" unchanged |")]
ck("manifest and inventory program: not in the diff, marked unchanged in section 24", len(k) == 2 and not any("MANIFEST" in n or "INVENTORY_PROGRAM" in n for n in names))
ck("record: no DRAFT left as a present status", all("committed" in l for l in rec.split("\n") if "DRAFT" in l and "carry no DRAFT mark" not in l))
print("BAD", bad)
