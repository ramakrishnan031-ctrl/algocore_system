"""Section F: table rows (one per KEYS key) from tools/out/cov_auto.tsv (cov_check.py), the operations that correct
the key's slice line, and the special verdicts of tools/F_special.tsv (key TAB verdict TAB note); plus the 2.1 table
recomputed from the KEYS. Writes tools/body/F_rows.md and prints the 2.1 comparison. Usage: python3 -I -B make_F.py"""
import json, re
FW = "/home/user/a11_audit_fieldwork"
T = FW + "/ASSEMBLY_CHECK/tools"
K = [l.rstrip("\n") for l in open(FW + "/inputs/assembly/A11_AUDIT_COVERAGE_KEYS_2026-12-16.txt", encoding="utf-8") if l.strip() and not l.startswith("#")]
auto = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open(T + "/out/cov_auto.tsv", encoding="utf-8")}
ops = [json.loads(l) for l in open(FW + "/ASSEMBLY/ASSEMBLY_OPERATIONS.jsonl", encoding="utf-8")]
spec = {}
for l in open(T + "/F_special.tsv", encoding="utf-8"):
    if l.strip() and not l.startswith("#"):
        a, v, n = l.rstrip("\n").split("\t")
        spec[a] = (v, n)
rows, cnt = [], {}
per = {}
for l in K:
    f = [x.strip() for x in l.split(" | ")]
    k, sec = f[0], f[1]
    parts = sorted(set(re.findall(r"AU\d", f[2])))
    for p in parts:
        per.setdefault(p, {}).setdefault(sec, 0)
        per[p][sec] += 1
    ident = f[4] if sec == "B" else (f[0] if sec == "F" else f[3])
    a = auto.get(k)
    if not a or a[1] == "MISSING":
        v, note = "MISSED", "no row in AUDIT 2.2 to 2.9"
    else:
        tg = []
        for o in ops:
            t = o["target"]
            if t == k or t.startswith(k + " ") or (sec == "G" and t in (ident, "STUDY " + ident.replace("STUDY ", ""))):
                tg.append(o["op_id"])
        note = "%s (%s): first cell the key, once; no empty cell; parts as KEYS; each disposition segment found in the named part subsection (%s); record IDs %s all named in the part row(s)" % (
            a[1], a[2].replace("|", "/"), a[3], ("(" + a[4] + ")") if a[4] else "none")
        if tg:
            note += "; slice line corrected at check, applied by %s and carried in the quote" % ", ".join(tg)
        if k in ("FH-36", "FH-37", "FH-38"):
            note += "; outcome cited only (D-49, D-52 D1)"
        v = "CONFIRMED"
        if a[5] and k not in spec:
            note += " [script flags read: %s]" % a[5].replace("|", "/")
    if k in spec:
        v, extra = spec[k]
        note += " " + extra
    cnt[v] = cnt.get(v, 0) + 1
    rows.append("| %s | %s | %s |" % (k, v, note.replace("|", "/")))
open(T + "/body/F_rows.md", "w", encoding="utf-8").write("\n".join(rows) + "\n")
print(len(rows), cnt)
for p in sorted(per):
    print(p, [per[p].get(s, 0) for s in "ABCDEFGH"], sum(per[p].values()))
