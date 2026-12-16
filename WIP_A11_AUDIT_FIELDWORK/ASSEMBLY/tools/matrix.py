"""Build AUDIT section 2 (the audit coverage matrix) by script from the KEYS file and the assembled part sections.
Usage: python3 -I -B matrix.py [probe]
For each key of inputs/assembly/A11_AUDIT_COVERAGE_KEYS_2026-12-16.txt the rows of the named part(s)' section n.2 whose
first cell begins with the key (A to F keys), or, for G and H keys, whose first cell names the manifest item (overrides
below), are found; the row's disposition cells and record IDs are carried (the part sections already hold the checks'
corrections). Writes ASSEMBLY/tools/frag/sec2.md; 'probe' prints the unmatched keys only.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

AUDIT = os.path.join(C.ASM, "A11_AUDIT_2026-12-16.md")
KEYS = os.path.join(C.ROOT, "inputs", "assembly", "A11_AUDIT_COVERAGE_KEYS_2026-12-16.txt")
RID = re.compile(r"\b(?:FP|RQ|SB|XF|GT|SH|LC)-\d{2}\b")


def part_n2(audit, part):
    n = C.SECTION_NO[part]
    m = re.search(r"^### %d\.2 .*$" % n, audit, re.M)
    nxt = re.search(r"^### %d\.3 " % n, audit[m.end():], re.M)
    return n, audit[m.start(): m.end() + nxt.start()]


def rows_of(txt):
    out = []
    sub = None
    for ln in txt.split("\n"):
        h = re.match(r"^#{3,5} (\d+\.\d+(?:\.\d+)*(?: \(\d\))?) ", ln)
        if h:
            sub = h.group(1)
        if ln.startswith("| ") and not ln.startswith("|---"):
            cells = [c.strip() for c in re.split(r"(?<!\\)\|", ln)[1:-1]]
            out.append((sub, cells, ln))
    return out


def load_keys():
    keys = []
    for ln in C.read(KEYS).split("\n"):
        if not ln or ln.startswith("#"):
            continue
        f = [x.strip() for x in ln.split(" | ")]
        keys.append({"key": f[0], "sec": f[1], "parts": f[2], "id": f[3] if len(f) > 3 else "", "line": ln})
    return keys


def clean(s, n=420):
    s = re.sub(r"\s+", " ", s).strip()
    s = s.replace("|", "/")
    return s if len(s) <= n else s[:n].rstrip() + " …"


def norm(c):
    c = re.sub(r"[*`]", "", c).strip()
    c = re.sub(r"^G (?=STUDY|P\d-S|statement)", "", c)
    return re.sub(r"^STUDY ", "", c)


def first_cell_match(key, cells):
    c0 = re.sub(r"[*`]", "", cells[0]).strip()
    return re.match(r"^%s(?=$|[ :;,(])" % re.escape(key), c0) is not None


# G and H keys: the first-cell patterns of each part's own row (the parts name these lines in different forms)
GH = {
    "G-91": (r"^P1-S001",), "G-92": (r"^P2-S001", r"statement", r"^G P2"), "G-93": (r"^P3-S001", r"statement"),
    "G-94": (r"^Statement line: P4-S001", r"^P4-S001"), "G-95": (r"^P5-S001", r"statement"),
    "G-96": (r"^P6-S001", r"^G statement", r"statement"), "G-97": (r"^P7-S001", r"statement"),
    "G-99": (r"^EV-HO",),
    "H-1": (r"^H P7-S129", r"^P7-S129", r"^H \(STUDY section 19\)", r"^H STUDY section 19", r"^H \(section 19 line\)",
            r"^H$", r"^H "),
    "H-2": (r"^P7-S131",), "H-3": (r"^P7-S119",), "H-4": (r"^P4-S191", r"^H P4-S191", r"^P5-S121", r"^H "),
}


def main():
    probe = len(sys.argv) > 1 and sys.argv[1] == "probe"
    audit = C.read(AUDIT)
    prow = {}
    for p in sorted(C.DRAFTS):
        n, t = part_n2(audit, p)
        prow[p] = (n, rows_of(t))
    keys = load_keys()
    res = []
    unmatched = []
    for k in keys:
        parts = re.findall(r"AU[1-7]", k["parts"])
        found = []
        for p in parts:
            n, rows = prow[p]
            hits = [r for r in rows if first_cell_match(k["key"], r[1])]
            if not hits and k["sec"] == "G" and k["key"] not in GH:
                num = re.sub(r"^STUDY ", "", k["id"])
                hits = [r for r in rows if re.match(r"^%s(?![0-9.])" % re.escape(num), norm(r[1][0]))]
            if not hits and k["key"] in GH:
                for pat in GH[k["key"]]:
                    hits = [r for r in rows if re.search(pat, re.sub(r"[*`]", "", r[1][0]).strip(), re.I)]
                    if hits:
                        break
            for h in hits:
                found.append((p, n, h))
        if not found:
            unmatched.append(k)
        res.append((k, found))
    if probe:
        print("keys %d; unmatched %d" % (len(keys), len(unmatched)))
        for k in unmatched[:60]:
            print("  " + k["line"][:150])
        return
    with open(os.path.join(C.TOOLS, "frag", "sec2_rows.tsv"), "w", encoding="utf-8") as f:
        for k, found in res:
            f.write("%s\t%d\t%s\n" % (k["key"], len(found), ";".join("%s:%s" % (p, h[0]) for p, n, h in found)))
    print("keys %d; unmatched %d" % (len(keys), len(unmatched)))


if __name__ == "__main__":
    main()
