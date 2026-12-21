#!/usr/bin/env python3
"""V07 (check R7): Document 05, section 11.2: each OPEN item of the record points to an Open Issues Register entry
that carries the five fields (question, impact, evidence, owner, next action); a missing field is listed as a point,
not filled in.

Own code. Inputs: the record (SHA-256 checked), the OIR and Document 05 (lib.load, SHA-256 checked), my R2 parser
(v02_entries.parse_oir). Output: check/raw/V07_fields.txt.
A. each OIR A11 entry: the five fields and the Status present and not empty (my parse);
B. the record's closure table (section 24) row by row against A: the entry, the line of each field, the Status opening;
C. every A11 entry the record's Part D names, and the Part D items the record says have no entry;
D. the record's statement on missing fields and its points.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402
import v02_entries as V2  # noqa: E402

OUT = []


def out(s=""):
    OUT.append(lib.safe(s))


R = lib.record_lines()
TABLES = lib.tables(R)
FIVE = ["Question or discrepancy", "Impact", "Evidence", "Owner", "Next action"]


def first_sentence(s):
    s = s.replace("**", "").strip()
    m = re.search(r"(?<=[.;])\s|(?<=\))\s(?=[A-Z])", s)
    return s


def main():
    out("V07 DOCUMENT 05 SECTION 11.2 - check R7 (step10-checker, own scripts); record SHA-256 %s" % lib.RECORD_SHA)
    d05 = lib.lines("D05")
    k = [i for i, x in enumerate(d05, 1) if x.startswith("### 11.2")][0]
    rule = [x for x in d05[k - 1:k + 10] if "question, impact, evidence, owner and next action" in x]
    out("Document 05 section 11.2 (line %d): the rule names the five fields: %s" % (k, "yes" if rule else "NO"))
    out("")
    L, st, en, summary, sdup, detail, ddup = V2.parse_oir()
    ids = sorted(detail)
    out("A. OIR A11 ENTRIES (lines %d to %d): %d entries (%s to %s); duplicates: %s" % (st, en, len(ids), ids[0],
                                                                                    ids[-1], ddup))
    miss = []
    for e in ids:
        f = detail[e]["fields"]
        for name in FIVE + ["Status"]:
            if name not in f or not f[name][1].strip() or f[name][1].strip() in ("-", "\u2014"):
                miss.append((e, name))
    out("A entries with all five fields and the Status present and not empty: %d of %d; missing or empty: %s" % (
        len(ids) - len(set(m[0] for m in miss)), len(ids), miss))
    expect = ["A11-%02d" % n for n in range(1, 86)]
    out("A the entries are A11-01 to A11-85, each once: %s" % ("yes" if ids == expect else "NO"))
    out("")
    # B ---------------------------------------------------------------------------------------------------------
    out("B. THE RECORD'S CLOSURE TABLE (header 'Entry | Question or discrepancy (OIR line) | ...') against A")
    t = [x for x in TABLES if x["header"] and x["header"][0] == "Entry" and "Question or discrepancy" in x["header"][1]]
    if not t:
        out("B (table not found)")
    else:
        t = t[0]
        out("B table at record lines %d to %d; header: %s; rows %d" % (t["start"], t["end"], " | ".join(t["header"]),
                                                                       len(t["rows"])))
        seen = [c[0] for _, c in t["rows"]]
        out("B rows name A11-01 to A11-85, each once: %s" % ("yes" if seen == expect else "NO (%s)" % seen[:5]))
        bad = []
        n_cells = 0
        for ln, c in t["rows"]:
            e = c[0]
            f = detail.get(e, {}).get("fields", {})
            for j, name in enumerate(FIVE, 1):
                n_cells += 1
                cell = c[j]
                m = re.search(r"(\d+)", cell)
                if not m or name not in f or int(m.group(1)) != f[name][0]:
                    bad.append((ln, e, name, cell[:40], f.get(name, (None,))[0]))
            n_cells += 1
            stat = c[6].replace("**", "").strip()
            mine = f.get("Status", (None, ""))[1].replace("**", "").strip()
            stat_c = re.sub(r"\s*\(\u2026\)\s*$", "", stat)
            if not mine.startswith(stat_c.rstrip(".")):
                bad.append((ln, e, "Status", stat[:60], mine[:60]))
        out("B cells compared (5 field lines and the Status opening per row): %d; differing: %d" % (n_cells, len(bad)))
        for b in bad:
            out("B-\t%d\t%s\t%s\trecord %r\tmine %r" % b)
    out("")
    # C ---------------------------------------------------------------------------------------------------------
    out("C. PART D: THE A11 ENTRIES IT NAMES, AND ITS ITEMS WITHOUT AN ENTRY")
    pd = [i for i, x in enumerate(R, 1) if x.startswith("# PART D")][0]
    named = set()
    for x in R[pd - 1:]:
        named |= set(re.findall(r"\bA11-(\d\d)\b", x))
    named = sorted("A11-" + n for n in named)
    out("C A11 entries named in Part D: %d; all in the OIR: %s; OIR A11 entries not named in Part D: %s" % (
        len(named), all(n in detail for n in named), [e for e in expect if e not in named]))
    for i in range(pd, len(R) + 1):
        x = R[i - 1]
        if re.search(r"not (?:an? )?Open Issues Register entr|no Open Issues Register entry|named by no entry|"
                     r"by no entry", x):
            out("C-noentry\t%d\t%s" % (i, lib.excerpt(x, 0, 230)[:230]))
    out("")
    # D ---------------------------------------------------------------------------------------------------------
    out("D. MISSING FIELDS AND POINTS")
    for i, x in enumerate(R, 1):
        if re.search(r"no field is missing|P-01 onward|POINT \(P-nn", x):
            out("D\t%d\t%s" % (i, lib.excerpt(x, 0, 230)[:230]))
    h = lib.write_raw("V07_fields.txt", OUT)
    print("V07: written; SHA-256 %s" % h)


if __name__ == "__main__":
    main()
