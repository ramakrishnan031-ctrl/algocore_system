"""Lists, per AUDIT, the records whose own Owner text names a topic: record bullets and table rows with an Owner column.
Usage: python3 -I -B owners.py CLONE TOPIC"""
import glob, re, sys
root, T = sys.argv[1:3]
TW = root + "/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
cells = lambda l: [x.strip() for x in re.split(r"(?<!\\)\|", l.rstrip("\n"))[1:-1]]
pat = re.compile(rf"\b{T}\b")
ID = re.compile(r"^[`*]*((?:[A-Z]{1,3}-?\d+[a-z]?|IS-9\.14))\b")
def owners(path):
    out = {}; cur = None; inown = False; ow = None
    for n, l in enumerate(open(path, encoding="utf-8"), 1):
        h = re.match(r"#{3,6} +(?:\d[\d.]* +)?[`*]*([A-Z]{1,3}-?\d+[a-z]?)\b", l)
        if h: cur = h.group(1)
        elif l.startswith("#"): cur = None
        if cur and re.match(r"\s*- \*\*Owner[^*]*\*\*", l): inown = True
        elif not l.strip() or re.match(r"\s*- \*\*", l) or l.startswith("#"): inown = False
        if cur and inown and pat.search(l): out.setdefault(cur, []).append((n, "bullet", l.strip()[:400]))
        if l.startswith("|"):
            c = cells(l)
            if any(re.fullmatch(r":?-+:?", x) for x in c): continue
            low = [x.lower().strip("*") for x in c]
            k = [i for i, x in enumerate(low) if x.startswith("owner") or x == "topics" or x.startswith("receiving")]
            if k and not ID.match(c[0]) and len(c) > 2: ow = k[0]; hdr = c; continue
            if ow is not None and len(c) > ow and ID.match(c[0]) and pat.search(c[ow]):
                out.setdefault(ID.match(c[0]).group(1), []).append((n, "table[" + hdr[ow][:20] + "]", c[ow][:300]))
            elif ow is None and ID.match(c[0]) and re.search(r"Owner[^.]*" + pat.pattern, l):
                out.setdefault(ID.match(c[0]).group(1), []).append((n, "row text", re.search(r"Owner[^.]*" + pat.pattern + ".{0,60}", l).group(0)[:300]))
        else: ow = None
    return out
if __name__ == "__main__":
    for f in sorted(glob.glob(TW + "*/A*_AUDIT_20*.md")):
        o = owners(f); print("==", f.split("/")[-1], len(o))
        for k, v in o.items():
            print("  ", k, "|", " ; ".join(f"L{a} {b}: {c[:170]}" for a, b, c in v)[:420])
