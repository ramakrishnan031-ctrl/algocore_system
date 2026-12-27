"""pitab.py: the ledger's table rows, made from the registers, the approved records, the AUDITs and Claude's side texts. Read-only."""
import sys, re, os, glob
sys.argv = ["x"]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lists15 as L, owners15 as O, rows_a15 as R
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
def rd(f): return [l.split("|") for l in open(HERE + f, encoding="utf-8").read().split("\n") if l.strip()]
def cut(s, n):
    s = re.sub(r"\s+", " ", s).strip().replace("\\|", "/").replace("|", "/")
    if len(s) <= n: return s
    s = s[:n]; s = s[:s.rfind(" ")].rstrip(" ,;:(")
    if s.count("`") % 2: s = s[:s.rfind("`")].rstrip(" ,;:(")
    if s.count("(") > s.count(")"): s = s[:s.rfind("(")].rstrip(" ,;:(")
    if s.count('"') % 2: s = s[:s.rfind('"')].rstrip(" ,;:(")
    return s + " …"
# register lines
LINE = {}; sec = None
for n, l in enumerate(open(R.REG + "AUDIT_FINDINGS_REGISTER_2026-11-06.md", encoding="utf-8"), 1):
    m = re.match(r"## (A\d\d) ", l); sec = m.group(1) if m else sec
    if l.startswith("|"):
        c = R.cells(l)
        if len(c) == 15 and (sec, c[0]) in L.A: LINE[(sec, c[0])] = n
def klass(s):
    head = re.split(r"\bFACT[;,.) ]|\bFACT$|HISTORICAL|INTERPRETATION|Basis|KNOWN DEFECT|Settling|OPEN QUESTION|Both legacy|It stays|The registry's|The sources differ|The levy", s)[0]
    m = re.match(r"(ISSUE|UNKNOWN / NOT ESTABLISHED)", s); k = m.group(1); h = head[len(k):]
    q = []
    if re.search(r"\(minor\b", h): q.append("minor")
    if re.search(r"\(latent\b|, latent\b|latent part", h): q.append("latent in part" if re.search(r"latent in part|latent part|latent, apart", h) else "latent")
    if "without an established intent" in h: q.append("without an established intent")
    out = k + (f" ({', '.join(q)})" if q else "")
    p = []
    for w in ("MATCH", "UNKNOWN", "FACT"):
        x = re.search(rf"with (?:a |an )?{w} parts?", s[:120])
        if x: p.append(x.group(0))
    if p: out += ", " + " and ".join(p)
    kd = re.search(r"KNOWN DEFECT (contested|\(provisional\))", s)
    if kd: out += "; KNOWN DEFECT " + kd.group(1)
    return out
def group(t, s):
    """the treatment group, in a short form"""
    if t == "A01":
        g = re.match(r"Group ([A-Z])", s).group(1); x = re.findall(r"A01-\d+", s); return f"group {g}" + (f", {', '.join(x)}" if x else "")
    if t == "A02":
        m = re.match(r"Batch (T\d) group (G\d)", s); return f"{m.group(1)} {m.group(2)}" if m else "A02-12"
    m = re.match(r"A0[3-6] treatment group (TG\d+)", s)
    if m: return m.group(1)
    m = re.match(r"A07 batch (\d)", s)
    if m: return f"batch {m.group(1)}"
    m = re.match(r"A0[89] batch \d+, group ([A-Z]+(?:-[A-Z])?)", s)
    if m:
        x = re.search(r"Open Issues Register (A09-\d+)", s); return m.group(1) + (f", {x.group(1)}" if x else "")
    m = re.match(r"A10 batch.*?Open Issues Register (A10-\d+)", s)
    if m: return m.group(1)
    m = re.match(r"A1[1-7] (?:batch B\d+, )?group ([A-Z0-9-]+)", s) or re.match(r"A20 group (G\d+)", s)
    if m: return m.group(1)
    if s == "OPEN": x = None; return ""
    if s.startswith(("None", "Not applicable", "No A07 treatment", "Decided with")): return "A02-12" if s.startswith("Decided") else ""
    raise AssertionError((t, s))
def stat(t, s, g):
    b = f" ({g})" if g else ""
    if s.startswith("AGREED in part"): return "AGREED in part; OPEN QUESTION in part" + b
    if s.startswith("T1 AGREED"): return "T1 AGREED, Phase 2" + b
    if s.startswith("UNKNOWN"): return "no treatment"
    if s.startswith("Covered by A06 EV-02"): return "covered by the treatment of A06 EV-02"
    assert s in ("AGREED", "OPEN QUESTION"), s
    return s + b
RES = r"\**(NO MATCH PART[^|;]*|MATCH|ISSUE|UNKNOWN|MERGED[^|;]*|NARROWED|WITHDRAWN|SUPERSEDED)"
def audit_row(t, x):
    A = O.txt(t, "audit")
    for n, l in enumerate(A, 1):
        if l.startswith("|"):
            c = R.cells(l)
            if c and len(c) >= 4:
                c0 = c[0].strip("`* ")
                if c0 == x or c0.startswith(x + " "): return n, c
        m = re.match(rf"#+ +(?:\d[\d.]* +)?[`*]*{re.escape(x)}\b[`*]*[^A-Za-z(`]*(.*)", l)
        if m: return n, [x, m.group(1)]
    return None
def norow(t, x):
    """(title, class, AUDIT line) of an item without a register row"""
    if (t, x) == ("A01", "IS-9.14"): return "the kill routes in the April operations documents (a source named in the AUDIT's section 8 hand-off table)", "hand-off row without a result", 2234
    n, c = audit_row(t, x)
    if len(c) == 2:
        A = O.txt(t, "audit"); res = ""
        for l in A[n:n + 60]:
            if l.startswith("#"): break
            m = re.search(r"\*\*(?:Result|Classification)[^*]*\*\*:?\s*" + RES, l) or re.match(r"- Result and classification:\s*" + RES, l)
            if m: res = m.group(1); break
        ti = c[1]
    else:
        cc = [y for y in c[1:] if re.match(RES, y)]; res = re.match(RES, cc[0]).group(1).strip() if cc else ""
        ti = c[1] if (not re.match(r"\d", c[1]) or len(c) < 4) else c[2]
    res = re.sub(r" \(the same finding.*", "", res); assert res, (t, x)
    return re.sub(r" \((?:MATCH|ISSUE)[^)]*\)?$", "", re.sub(r" \(MATCH \(.*", "", ti)), res, n
def item(t, x, n=112):
    """finding, owner, class+status, source"""
    ow = O.topics(t, x); own = ", ".join(ow)
    r = L.A.get((t, x))
    if r:
        f = re.sub(r"^UNKNOWN: ", "", r[3]); f = re.sub(r" \((?:ISSUE|MATCH|UNKNOWN)[^)]*\)?$", "", f)
        return cut(f, n), own, klass(r[10]) + "; " + stat(t, r[14], group(t, r[13])), f"AFR L{LINE[(t, x)]}", klass(r[10]).split(" ")[0]
    ti, res, ln = norow(t, x)
    return cut(ti, n), own, res + "; no register row", f"AUDIT L{ln}", res.split(" ")[0]
def table(files, want, start=1):
    m = [r for f in files for r in rd(f)]
    m = [r for r in m if (r[0], r[1]) in set(want)]
    assert [(r[0], r[1]) for r in m] == list(want), "order"
    T = []; D = {}; K = {}
    for k, r in enumerate(m, start):
        t, x, d, side, s = r; a = item(t, x); D[d] = D.get(d, 0) + 1; K[(t, x)] = re.match(r"ISSUE|UNKNOWN|MATCH", a[2] + "MATCH").group(0) if a[2].startswith(("ISSUE", "UNKNOWN", "MATCH")) else "OTHER"
        T.append(f"| {k} | {t} {x} | {a[0]} | {a[1]} | {a[2]} | {a[3]} | {side} | {s} | {d} |")
    return T, D, K
if __name__ == "__main__":
    tot = 0
    for nm, fs, w in (("OWNER", ["side_owner_1.txt", "side_owner_2.txt", "side_owner_3.txt"], L.OWNER), ("A11", ["side_a11.txt"], L.A11), ("TEXT", ["side_text.txt"], L.TEXT)):
        T, D, K = table(fs, w); n = sum(map(len, T)); tot += n; print(nm, len(T), D, n)
        from collections import Counter
        print(Counter(K.values()))
        open(f"/tmp/pitab_{nm}.txt", "w").write("\n".join(T))
    print(tot)
