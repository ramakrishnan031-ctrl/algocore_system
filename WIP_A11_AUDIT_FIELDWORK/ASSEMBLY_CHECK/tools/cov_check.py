"""Section F: coverage matrix. (1) every KEYS key in exactly one row of AUDIT 2.2 to 2.9 (first cell), no other first
cell, no empty cell; (2) parts named in the place cell against the KEYS part field; (3) each ';;'-separated disposition
segment ('AUk: <quote>') found in the named part subsection (n.2.j) of the assembled AUDIT; (4) the record-ID cell
against the IDs of the matched part rows, with the text inside 'Draft wording: «...»' left out; (5) FH-36..FH-38
'cited only (D-49, D-52 D1)'. Writes tools/out/cov_auto.tsv; prints the summary and exceptions.
Usage: python3 -I -B cov_check.py"""
import re
FW = "/home/user/a11_audit_fieldwork"
A = open(FW + "/ASSEMBLY/A11_AUDIT_2026-12-16.md", encoding="utf-8").read().split("\n")
K = [l.rstrip("\n") for l in open(FW + "/inputs/assembly/A11_AUDIT_COVERAGE_KEYS_2026-12-16.txt", encoding="utf-8") if l.strip() and not l.startswith("#")]
keys = []
kpart = {}
ident = {}
for l in K:
    f = [x.strip() for x in l.split(" | ")]
    keys.append(f[0])
    kpart[f[0]] = set(re.findall(r"AU\d", f[2]))
    sec = f[1]
    ident[f[0]] = (f[4] if sec == "B" else (re.findall(r"`([^`(]+)", f[4]) or [f[4]])[0].split(".")[-1] if sec == "E" else (f[0] if sec == "F" else f[3]))
N = lambda s: re.sub(r"\s+", " ", s).strip()
IDRE = r"(?<![A-Za-z0-9-])((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2})(?!\d)"
# section 2 rows
s22 = next(i for i, l in enumerate(A) if l.startswith("### 2.2 "))
s210 = next(i for i, l in enumerate(A) if l.startswith("### 2.10 "))
rows = {}
first = []
empty = []
for i in range(s22, s210):
    l = A[i]
    if not l.startswith("| ") or l.startswith("| Key ") or l.startswith("|---"):
        continue
    c = l.split(" | ")
    c[0] = c[0][2:]
    c[-1] = c[-1].rstrip(" |").rstrip("|").strip()
    first.append(c[0])
    if any(x.strip() == "" for x in c):
        empty.append(c[0])
    rows.setdefault(c[0], []).append((i + 1, c))
# subsections of parts: map "n.2.j" -> (start, end) line indexes
subs = {}
heads = [(i, l) for i, l in enumerate(A) if re.match(r"^#{2,5} ", l)]
for idx, (i, l) in enumerate(heads):
    m = re.match(r"^#### (\d+\.2\.\d+) ", l)
    if m:
        j = next((h for h, hl in heads[idx + 1:] if re.match(r"^#{2,4} ", hl)), len(A))
        subs[m.group(1)] = (i, j)
out = []
exc = []
for k in keys:
    if k not in rows:
        out.append((k, "MISSING", "", "", "", ""))
        exc.append((k, ["no row"]))
        continue
    ln, c = rows[k][0]
    flags = []
    if len(rows[k]) > 1:
        flags.append("row twice")
    places = c[1]
    disp = " | ".join(c[3:-1])
    rec = c[-1]
    pp = re.findall(r"(AU\d), (\d+\.2\.\d+)", places)
    parts = set(p for p, _ in pp)
    if kpart[k] and parts != kpart[k]:
        flags.append("parts %s vs KEYS %s" % (sorted(parts), sorted(kpart[k])))
    segs = [s.strip() for s in disp.split(" ;; ")]
    matched = []
    for si, s in enumerate(segs):
        m = re.match(r"^(AU\d): (.*)$", s, re.S)
        if not m:
            if s not in ("-",) and not s.startswith("not a part item") and not s.startswith("reference only"):
                flags.append("segment %d without part label" % (si + 1))
            continue
        au, q = m.group(1), m.group(2)
        q = q[:-1] if q.endswith("…") else q
        qn = N(q)
        cand = [sub for (p, sub) in pp if p == au]
        found = None
        hits = []
        for sub in dict.fromkeys(cand):
            if sub not in subs:
                continue
            a, b = subs[sub]
            pieces = [N(x) for x in re.split(r" ; ", re.sub(r"^.{0,120}?A11's side: ", "", q)) if len(N(x)) >= 3]
            for j in range(a, b):
                lj = N(A[j].replace("\\|", "/"))
                if qn and (qn in lj or (pieces and all(p in lj for p in pieces))):
                    hits.append(j)
        if hits:
            idn = N(ident.get(k, ""))
            pref = [j for j in hits if idn and idn in N(A[j])]
            found = pref[0] if pref else hits[0]
            if not pref and len(hits) > 1:
                flags.append("segment %d matched %d lines, none naming %s" % (si + 1, len(hits), idn))
        if found is None:
            flags.append("segment %d (%s) quote not found in %s" % (si + 1, au, ",".join(dict.fromkeys(cand))))
        else:
            matched.append(found)
    # IDs
    ids_rec = set(re.findall(IDRE, rec))
    ids_part = set()
    for j in dict.fromkeys(matched):
        t = re.sub(r"[Dd]raft wording: «.*?»", " ", A[j])
        ids_part |= set(re.findall(IDRE, t))
    extra = sorted(ids_rec - ids_part)
    missing = sorted(ids_part - ids_rec)
    if matched and extra:
        flags.append("record cell has IDs not in the part rows (outside draft wording): %s" % extra)
    if matched and missing:
        flags.append("part rows name IDs not in the record cell: %s" % missing)
    if k in ("FH-36", "FH-37", "FH-38") and "cited only (D-49, D-52 D1)" not in disp:
        flags.append("FH cited-only wording missing")
    out.append((k, "L%d" % ln, places[:60], "matched %d/%d" % (len(matched), len(segs)), ",".join(sorted(ids_rec)), "; ".join(flags)))
    if flags:
        exc.append((k, flags))
extra_first = [f for f in first if f not in kpart]
with open(FW + "/ASSEMBLY_CHECK/tools/out/cov_auto.tsv", "w", encoding="utf-8") as f:
    for o in out:
        f.write("\t".join(o) + "\n")
print("KEYS", len(keys), "| rows", len(first), "| distinct first cells", len(set(first)), "| first cells not keys:", extra_first, "| rows with an empty cell:", empty)
print("exceptions", len(exc))
for k, fl in exc:
    print(" ", k, "|", " ; ".join(fl)[:330])
