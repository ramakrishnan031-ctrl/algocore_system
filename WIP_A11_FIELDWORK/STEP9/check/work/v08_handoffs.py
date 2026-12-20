#!/usr/bin/env python3
"""C08 (step9-checker): cross-topic handoffs and the boundary map.

A. The rows of each part's handoff section (5.5, 6.5, ..., 11.5): the owner topics (A01 to A20) and parts of this
   AUDIT (AU1 to AU7) each row's first cell names; rows naming none.
B. Section 13.1: its groups ('#### Owner topic Ann', '#### Other part of this AUDIT: AUn') and rows; each 13.1 row
   matched to a part row (part, first cell, the other cells joined by ' ‖ '), each part row found under every topic or
   part its first cell names, and nowhere else.
C. Section 12 and the Open Issues Register entries A11-01 to A11-05: the three items P7-S129, P7-S130 and P7-S132
   (SQ1 to SQ3), their entries' titles, Status fields and summary rows.
Writes raw/V08_handoffs.txt.
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

A = lib.lines(lib.AUDIT)
out = []


def w(s=""):
    out.append(s)


def cut(s, n=110):
    s = lib.norm(s)
    return s if len(s) <= n else s[:n] + " [...]"


TOP_RE = re.compile(r"\bA(0[1-9]|1[0-9]|20)\b")
AU_RE = re.compile(r"\bAU([1-7])\b")


def names(cell):
    t = sorted(set("A" + m.group(1) for m in TOP_RE.finditer(cell)))
    u = sorted(set("AU" + m.group(1) for m in AU_RE.finditer(cell)))
    return t, u


def section(prefix):
    s = None
    for i, l in enumerate(A, 1):
        if s is None and l.startswith(prefix):
            s = i
        elif s is not None and (l.startswith("### ") or l.startswith("## ")):
            return s, i - 1
    return s, len(A)


def table_rows(s, e):
    """Data rows (line, cells) of the tables in lines s..e; a row followed by a '|---' line is a header."""
    rows, headers = [], []
    for i in range(s, e + 1):
        l = A[i - 1]
        if not l.startswith("|") or l.startswith("|---"):
            continue
        nxt = A[i] if i < len(A) else ""
        if nxt.startswith("|---"):
            headers.append((i, lib.split_row(l)))
            continue
        rows.append((i, lib.split_row(l)))
    return rows, headers


w("V08 cross-topic handoffs and the boundary map (step9-checker, own script work/v08_handoffs.py)")
w("")
w("A. THE PARTS' HANDOFF SECTIONS")
part_rows = []
per_part = collections.Counter()
for part, sec, _p in lib.PARTS:
    s, e = section("### %d.5 " % sec)
    rows, headers = table_rows(s, e)
    w("A.%s section %d.5 lines %d-%d: heading %r; table headers %d (%s); rows %d" % (
        part, sec, s, e, cut(A[s - 1], 60), len(headers),
        "; ".join("line %d: %d cells" % (hl, len(hc)) for hl, hc in headers), len(rows)))
    for ln, c in rows:
        t, u = names(c[0])
        per_part[part] += 1
        part_rows.append({"part": part, "sec": sec, "line": ln, "first": c[0], "carried": " ‖ ".join(c[1:]),
                          "topics": t, "aus": u, "ncells": len(c)})
w("A. rows: %d (%s)" % (len(part_rows), ", ".join("%s %d" % (p, per_part[p]) for p in lib.PART_ORDER)))
none_ = [r for r in part_rows if not r["topics"] and not r["aus"]]
w("A. rows whose first cell names no topic A01-A20 and no part AU1-AU7: %d" % len(none_))
for r in none_:
    w("  NONE %s line %d first cell %r" % (r["part"], r["line"], cut(r["first"], 80)))
both = [r for r in part_rows if r["topics"] and r["aus"]]
w("A. rows naming both a topic and a part of this AUDIT: %d" % len(both))
for r in both:
    w("  BOTH %s line %d first cell %r" % (r["part"], r["line"], cut(r["first"], 80)))
multi = [r for r in part_rows if len(r["topics"]) + len(r["aus"]) > 1]
w("A. rows naming two or more topics or parts: %d" % len(multi))
for r in multi:
    w("  MULTI %s line %d names %s ; first cell %r" % (r["part"], r["line"], "+".join(r["topics"] + r["aus"]),
                                                        cut(r["first"], 80)))
selfr = [r for r in part_rows if "A11" in r["topics"]]
w("A. rows whose first cell names A11: %d" % len(selfr))
for r in selfr:
    w("  A11 %s line %d first cell %r" % (r["part"], r["line"], cut(r["first"], 90)))
own_part = [r for r in part_rows if r["part"] in r["aus"]]
w("A. rows whose first cell names their own part: %d" % len(own_part))
w("")
w("A2. ROWS PER PART AND NAMED OWNER (a row naming two is counted under each)")
pt = collections.Counter()
for r in part_rows:
    for k in r["topics"] + r["aus"]:
        pt[(r["part"], k)] += 1
keys = sorted(set(k for _, k in pt), key=lambda k: (k.startswith("AU"), k))
for k in keys:
    w("  %-5s %s ; total %d" % (k, " ".join("%s=%d" % (p, pt[(p, k)]) for p in lib.PART_ORDER if pt[(p, k)]),
                                sum(pt[(p, k)] for p in lib.PART_ORDER)))
w("")

# ------------------------------------------------------------------ B. 13.1
s131, e131 = section("### 13.1 ")
# 13.1 holds '####' sub-headings: extend to the next '### '
for i in range(s131 + 1, len(A) + 1):
    if A[i - 1].startswith("### ") or A[i - 1].startswith("## "):
        e131 = i - 1
        break
w("B. SECTION 13.1 (lines %d-%d)" % (s131, e131))
groups = []
cur = None
g_rows = []
for i in range(s131, e131 + 1):
    l = A[i - 1]
    m = re.match(r"^#### (?:Owner topic (A\d{2})|Other part of this AUDIT: (AU\d))\s*$", l)
    if m:
        cur = m.group(1) or m.group(2)
        groups.append((cur, i))
        continue
    if l.startswith("#### "):
        cur = None
        w("  UNRECOGNISED sub-heading line %d: %s" % (i, cut(l, 80)))
        continue
    if cur and l.startswith("| ") and not l.startswith("|---"):
        c = lib.split_row(l)
        if c[0].startswith("Owner topic (row") or c[0] == "Part":
            continue
        g_rows.append({"group": cur, "line": i, "first": c[0], "place": c[1], "carried": " ‖ ".join(c[2:])})
gc = collections.Counter(r["group"] for r in g_rows)
w("B. groups: %d ; rows: %d" % (len(groups), len(g_rows)))
for g, ln in groups:
    w("  group %-4s (line %d): %d rows" % (g, ln, gc[g]))
# matching
idx = collections.defaultdict(list)
for k, r in enumerate(part_rows):
    idx[(r["part"], lib.norm(r["first"]), lib.norm(r["carried"]))].append(k)
found_under = collections.defaultdict(list)
unmatched = []
place_bad = []
for g in g_rows:
    pm = re.match(r"^(AU\d), (\d+)\.5$", g["place"])
    if not pm:
        place_bad.append(g)
        continue
    key = (pm.group(1), lib.norm(g["first"]), lib.norm(g["carried"]))
    if key in idx:
        for k in idx[key]:
            found_under[k].append(g["group"])
    else:
        unmatched.append(g)
w("B. 13.1 rows whose place is not 'AUn, n.5': %d" % len(place_bad))
for g in place_bad:
    w("  PLACE line %d: %r" % (g["line"], g["place"]))
w("B. 13.1 rows matching no part row (part, first cell, the other cells): %d" % len(unmatched))
for g in unmatched:
    # nearest: same part and first cell
    cand = [r for r in part_rows if r["part"] == g["place"][:3] and lib.norm(r["first"]) == lib.norm(g["first"])]
    w("  UNMATCHED line %d group %s place %s first %r; part rows with that first cell: %s" % (
        g["line"], g["group"], g["place"], cut(g["first"], 60), ", ".join(str(r["line"]) for r in cand) or "none"))
    for r in cand:
        a_, b_ = lib.norm(r["carried"]), lib.norm(g["carried"])
        k = 0
        while k < min(len(a_), len(b_)) and a_[k] == b_[k]:
            k += 1
        w("    part line %d: first difference at character %d: part %r / 13.1 %r" % (
            r["line"], k, a_[max(0, k - 30):k + 50], b_[max(0, k - 30):k + 50]))
        mk = re.compile(r" \(Claude's independent check, [^)]*\)")
        w("    equal once each '(Claude's independent check, ...)' marker is set aside: %s" % (
            "yes" if mk.sub("", a_) == mk.sub("", b_) else "no"))
        if mk.sub("", a_) == mk.sub("", b_):
            for k2, r2 in enumerate(part_rows):
                if r2 is r:
                    found_under[k2].append(g["group"] + "(marker)")
ok = bad = okm = 0
for k, r in enumerate(part_rows):
    exp = sorted(r["topics"] + r["aus"])
    got = sorted(found_under.get(k, []))
    if exp == got:
        ok += 1
    elif exp == sorted(x.replace("(marker)", "") for x in got):
        okm += 1
        w("  PLACEMENT %s line %d: named %s, found under %s (one copy differing only in the check marker)" % (
            r["part"], r["line"], "+".join(exp), "+".join(got)))
    else:
        bad += 1
        w("  PLACEMENT %s line %d: named %s, found under %s" % (r["part"], r["line"], "+".join(exp) or "-",
                                                               "+".join(got) or "-"))
w("B. part rows found under exactly the topics and parts their first cell names: %d identical, %d with a copy "
  "differing only in the check marker ; otherwise: %d" % (ok, okm, bad))
oth = [r for r in part_rows if [t for t in r["topics"] if t != "A11"]]
w("B. part rows naming a topic other than A11: %d ; naming only A11 or parts of this AUDIT: %d ; topics named "
  "(A11 aside): %d" % (len(oth), len(part_rows) - len(oth),
                       len(set(t for r in part_rows for t in r["topics"] if t != "A11"))))
w("B. 13.1 row count = sum over part rows of the names in the first cell: %d = %d" % (
    len(g_rows), sum(len(r["topics"]) + len(r["aus"]) for r in part_rows)))
w("")

# ------------------------------------------------------------------ C. section 12 and A11-01 to A11-05
w("C. THE THREE ITEMS OPEN FOR RAMA")
s12, e12 = None, None
for i, l in enumerate(A, 1):
    if l.startswith("## 12. "):
        s12 = i
    elif s12 and l.startswith("## 13. "):
        e12 = i - 1
        break
w("C. AUDIT section 12 lines %d-%d; heading: %s" % (s12, e12, cut(A[s12 - 1], 100)))
for i in range(s12, e12 + 1):
    l = A[i - 1]
    if "stay OPEN FOR RAMA" in l:
        k = l.find("P7-S129, P7-S130 and P7-S132 stay OPEN FOR RAMA")
        w("C. line %d: %s" % (i, cut(l[k:] if k >= 0 else l, 120)))
items = {}
for i in range(s12, e12 + 1):
    for m in re.finditer(r"P7-S1(29|30|31|32)", A[i - 1]):
        items.setdefault("P7-S1" + m.group(1), []).append(i)
for k in sorted(items):
    w("C. %s named on %d lines of section 12 (first %d)" % (k, len(items[k]), items[k][0]))
s121, e121 = section("### 12.1 ")
for i in range(s121, e121 + 1):
    m = re.match(r"^> - (P7-S1\d\d) OPEN QUESTION", A[i - 1])
    if m:
        w("C. 12.1 line %d: %s quotation holds 'OPEN FOR RAMA': %s" % (
            i, m.group(1), "yes" if "OPEN FOR RAMA" in A[i - 1] else "NO"))
FULL = ("OPEN FOR RAMA (Rama answered OPEN, 17-Dec-2026); Phase 2 consideration: carried forward, not approved. "
        "Not a V2 design decision.")
ents, summ, (so, eo) = lib.oir_a11_entries(lib.lines(lib.OIR))
want = [("A11-01", "P7-S129"), ("A11-02", "P7-S130"), ("A11-03", "P7-S132 SQ1"), ("A11-04", "P7-S132 SQ2"),
        ("A11-05", "P7-S132 SQ3")]
for oid, item in want:
    e = ents.get(oid)
    if not e:
        w("C. %s MISSING" % oid)
        continue
    st = e["fields"].get("Status", (None, ""))[1]
    rs = e["fields"].get("Resolution", (None, ""))[1]
    sm = summ.get(oid, (None, []))
    scell = sm[1][3] if len(sm[1]) > 3 else ""
    w("C. %s (OIR line %d): title names %s: %s; Status begins 'OPEN FOR RAMA (Rama answered OPEN, 17-Dec-2026)': "
      "%s; summary row line %s status cell begins the same: %s; summary cell 2 names %s: %s; Resolution names "
      "OPEN: %s" % (
          oid, e["line"], item, "yes" if "(" + item + ")" in e["title"] else "NO",
          "yes" if st.startswith("OPEN FOR RAMA (Rama answered OPEN, 17-Dec-2026)") else "NO (%s)" % cut(st, 60),
          sm[0], "yes" if scell.startswith("OPEN FOR RAMA (Rama answered OPEN, 17-Dec-2026)") else "NO",
          item, "yes" if ("STUDY item " + item) in (sm[1][1] if len(sm[1]) > 1 else "") else "NO",
          "yes" if "OPEN" in rs else "NO"))
    w("    fields: %s" % ", ".join(sorted(e["fields"])))
    w("    Status field line %s; equal to the full text 'OPEN FOR RAMA (... 17-Dec-2026); Phase 2 consideration: "
      "carried forward, not approved. Not a V2 design decision.': %s; summary status cell equal to it: %s" % (
          e["fields"].get("Status", (None, ""))[0], "yes" if st == FULL else "NO",
          "yes" if scell == FULL else "NO"))
other_ofr = [k for k in sorted(ents) if k not in dict(want) and
             ents[k]["fields"].get("Status", (None, ""))[1].startswith("OPEN FOR RAMA")]
w("C. other A11 entries whose Status begins 'OPEN FOR RAMA': %d (%s)" % (len(other_ofr), ", ".join(other_ofr) or "-"))

lib.write_raw("V08_handoffs.txt", out)
print("V08: part rows %d; 13.1 rows %d; unmatched %d; placement mismatches %d" % (
    len(part_rows), len(g_rows), len(unmatched), bad))
