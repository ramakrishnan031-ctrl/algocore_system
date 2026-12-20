#!/usr/bin/env python3
"""C06 STUDY refined by the AUDIT -- the step9-checker's own script (nothing imported, copied or adapted from
draft/work/).

Sources, all at 35a0516 through lib.show (pins checked): the AUDIT section 2.2 (the 197 points A-001 to A-197), the
parts' points tables (5.2.1 to 11.2.1), section 13.2 (records observations) and section 14.3 (coverage keys); the
STUDY's history (git log of the STUDY file; git diff between its last commit and 35a0516).
Kinds: section 14.3's own rule (line 12779): "the kind is the first of these words found in the entry, in this order:
disposition in AU<k>, cited only, not applicable, reference only, stays as recorded, allocation note, OPEN FOR RAMA,
CORRECTED, EXTENDED, NARROWED, CONFIRMED, pointer, read in full, answered, then a record outcome", with line 12793's
correction ("cited only" that describes how another record or item is cited, e.g. A-011's and A-130's "FH-37 cited
only", is not the entry's kind). Applied to 2.2's cell (the part's entry as section 2 gives it) and, separately, to
the part's own row in n.2.1.
Output: raw/V06_study_refined.txt
"""
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

ls = lib.lines(lib.AUDIT)
order = {p: k for k, p in enumerate(lib.PART_ORDER)}
WORDS4 = ("CONFIRMED", "NARROWED", "EXTENDED", "CORRECTED")
KIND_ORDER = ["disposition in AU", "cited only", "not applicable", "reference only", "stays as recorded",
              "allocation note", "OPEN FOR RAMA", "CORRECTED", "EXTENDED", "NARROWED", "CONFIRMED", "pointer",
              "read in full", "answered"]


def tokens_in(s):
    return sorted(set("%s-%s" % m for m in lib.ID_RE.findall(s or "")),
                  key=lambda x: (order[lib.PREFIX_PART[x[:2]]], x))


def kind_of(entry):
    t = entry
    # line 12793: "cited only" describing how another record or item is cited is not the entry's kind
    t2 = re.sub(r"\b[A-Z]{1,3}-\d{2,3}[a-z]?,? cited only", "", t)
    for w in KIND_ORDER:
        if w in t2:
            return w
    for w in ("ISSUE", "MATCH", "UNKNOWN"):
        if w in t2:
            return "record outcome: " + w
    return "none"


def words4_in(entry):
    """The four disposition words in their order of appearance (each once)."""
    found = []
    for m in re.finditer(r"\b(CONFIRMED|NARROWED|EXTENDED|CORRECTED)\b", entry):
        if m.group(1) not in found:
            found.append(m.group(1))
    return found


def short(s, n=110):
    s = lib.norm(s)
    return s if len(s) <= n else s[:n - 3] + "..."


out = []
out.append("V06 STUDY REFINED BY THE AUDIT (step9-checker, work/v06_study_refined.py; the checker's own script)")
out.append("Inputs at 35a0516 (git show, pins checked): AUDIT %s; STUDY %s" % (
    lib.sha8(lib.show_bytes(lib.AUDIT)), lib.sha8(lib.show_bytes(lib.STUDY))))
out.append("")

# ------------------------------------------------------------------ 2.2
s22 = next(i for i, l in enumerate(ls, 1) if l.startswith("### 2.2 "))
e22 = next(i for i, l in enumerate(ls, 1) if i > s22 and l.startswith("### ")) - 1
rows22 = []
for i in range(s22, e22 + 1):
    l = ls[i - 1]
    if l.startswith("| A-"):
        c = lib.split_row(l)
        rows22.append((i, c))

# parts' n.2.1 rows
part_rows = {}
for part, sec, _p in lib.PARTS:
    key = "%d.2.1" % sec
    s = next(i for i, l in enumerate(ls, 1) if l.startswith("#### " + key + " "))
    e = next(i for i, l in enumerate(ls, 1) if i > s and (l.startswith("#### ") or l.startswith("### "))) - 1
    hdr = None
    for i in range(s, e + 1):
        l = ls[i - 1]
        if not l.startswith("|") or l.startswith("|---"):
            continue
        if i < len(ls) and ls[i].startswith("|---"):
            hdr = lib.split_row(l)
            continue
        c = lib.split_row(l)
        m = re.match(r"^(A-\d{3})\b", c[0])
        if m:
            di = next((k for k, h in enumerate(hdr or []) if h.startswith("Disposition")), 2)
            ri = next((k for k, h in enumerate(hdr or []) if h.startswith("Record")), 3)
            merged = False
            if hdr and len(c) > len(hdr) and ri == len(hdr) - 1 and di == ri - 1:
                # an unescaped '|' inside the disposition text (e.g. `isfinite|isnan|isinf`): the last cell is the
                # records cell, the cells between the subject and it are the disposition
                c = c[:di] + ["|".join(c[di:len(c) - 1])] + [c[-1]]
                merged = True
            part_rows.setdefault(m.group(1), []).append((part, i, c, c[di] if di < len(c) else "",
                                                         c[ri] if ri < len(c) else "", merged))

out.append("A. AUDIT 2.2 (lines %d to %d): THE POINTS, EACH WITH ITS DISPOSITION AND RECORDS" % (s22, e22))
keys = [c[0] for _, c in rows22]
dup = sorted(set(k for k in keys if keys.count(k) > 1))
expected = ["A-%03d" % n for n in range(1, 198)]
missing = [k for k in expected if k not in keys]
extra = [k for k in keys if k not in expected]
kinds22, kindsP = {}, {}
n_one = n_multi = n_none = 0
n_part_found = n_text_found = n_rec_same = n_kind_same = n_rec_within = 0
lead_counts = {}
corrected_rows = []
odd = []
for i, c in rows22:
    key, place, manifest, disp, recs = c[0], c[1], c[2], c[3], c[4]
    pm = re.match(r"^(AU\d), (\d+\.\d+\.\d+)$", place)
    entry = disp
    k22 = kind_of(entry)
    kinds22[k22] = kinds22.get(k22, 0) + 1
    w = words4_in(re.sub(r"^AU\d: ", "", entry))
    lead = None
    m = re.match(r"^AU\d: (CONFIRMED|NARROWED|EXTENDED|CORRECTED)\b", entry)
    if m:
        lead = m.group(1)
    lead_counts[lead or "none at the start"] = lead_counts.get(lead or "none at the start", 0) + 1
    if len(w) == 1:
        n_one += 1
    elif len(w) > 1:
        n_multi += 1
    else:
        n_none += 1
    pr = part_rows.get(key, [])
    line = "%s (line %d) %s; 2.2 words %s; leading %s; kind by 14.3's rule %s; records %s" % (
        key, i, place, "/".join(w) or "none", lead or "none", k22, ", ".join(tokens_in(recs)) or short(recs, 40))
    out.append(line)
    if len(pr) == 1:
        n_part_found += 1
        part, pl, pc, pdisp, prec, merged = pr[0]
        kP = kind_of(pdisp)
        kindsP[kP] = kindsP.get(kP, 0) + 1
        core = lib.norm(re.sub(r"^AU\d: ", "", disp)).rstrip("…").strip()
        found = core in lib.norm(pdisp)
        n_text_found += 1 if found else 0
        # 2.2's records against the IDs written in the part row's records cell, then in its disposition too
        same_rec = tokens_in(prec) == tokens_in(recs)
        union = set(tokens_in(prec)) | set(tokens_in(pdisp))
        within = set(tokens_in(recs)) <= union and set(tokens_in(prec)) <= set(tokens_in(recs))
        n_rec_same += 1 if same_rec else 0
        n_rec_within += 1 if (same_rec or within) else 0
        n_kind_same += 1 if kP == k22 else 0
        if not found or not (same_rec or within) or kP != k22 or (pm and pm.group(1) != part) or merged:
            out.append("  part row %s line %d%s: disposition %r; kind %s; records %s -> 2.2 text found in it: %s; "
                       "records %s; kind %s" % (part, pl, " (a '|' inside its disposition text)" if merged else "",
                                                short(pdisp, 90), kP, ", ".join(tokens_in(prec)),
                                                "YES" if found else "NO", "SAME" if same_rec else
                                                ("2.2 = records cell + IDs of the disposition text" if within
                                                 else "DIFFERENT"), "SAME" if kP == k22 else "DIFFERENT"))
            odd.append(key)
        elif not same_rec:
            out.append("  part row %s line %d: records cell %s; 2.2 adds %s, written in the part's disposition "
                       "text" % (part, pl, ", ".join(tokens_in(prec)) or "none",
                                 ", ".join(sorted(set(tokens_in(recs)) - set(tokens_in(prec))))))
        if "CORRECTED" in w or "CORRECTED" in words4_in(pdisp):
            corrected_rows.append((key, i, pl, short(pdisp, 160)))
    else:
        out.append("  part row found %d times" % len(pr))
        odd.append(key)
out.append("")
out.append("keys: %d rows; A-001 to A-197 each once: %s (missing %s, extra %s, repeated %s)" % (
    len(rows22), "YES" if not (missing or extra or dup) else "NO", missing or "none", extra or "none",
    dup or "none"))
out.append("2.2 cells with exactly one of the four words %d, more than one %d, none %d (words counted anywhere in "
           "the cell)" % (n_one, n_multi, n_none))


def outside(t):
    """The text with parenthesised parts and quotations ("...", «...», `...`) removed."""
    t = re.sub(r"«[^»]*»", "", t)
    t = re.sub(r'"[^"]*"', "", t)
    t = re.sub(r"`[^`]*`", "", t)
    prev = None
    while prev != t:
        prev = t
        t = re.sub(r"\([^()]*\)", "", t)
    return t


o1 = om = o0 = 0
combos = {}
for i, c in rows22:
    w = words4_in(outside(re.sub(r"^AU\d: ", "", c[3])))
    if len(w) == 1:
        o1 += 1
    elif len(w) > 1:
        om += 1
        combos["+".join(w)] = combos.get("+".join(w), 0) + 1
    else:
        o0 += 1
out.append("2.2 cells, words counted outside parentheses and quotations: exactly one %d, more than one %d (%s), none "
           "%d" % (o1, om, "; ".join("%s %d" % (k, combos[k]) for k in sorted(combos)), o0))
all_ids = set()
for i, c in rows22:
    all_ids.update(tokens_in(c[4]))
sections_, subs_, blocks_, match_rows_ = lib.audit_structure(ls)
known = set(b.id for b in blocks_) | set(r[0] for r in match_rows_)
out.append("2.2 record cells: every cell names a record: %s; distinct record IDs %d; not an AUDIT block or MATCH row: "
           "%s" % ("YES" if all(tokens_in(c[4]) for _, c in rows22) else "NO", len(all_ids),
                   sorted(all_ids - known) or "none"))
out.append("2.2 leading word: " + "; ".join("%s %d" % (k, lead_counts[k]) for k in sorted(lead_counts)))
out.append("kinds by 14.3's rule on the 2.2 cells: " + "; ".join("%s %d" % (k, kinds22[k]) for k in sorted(kinds22)))
out.append("kinds by 14.3's rule on the parts' own rows: " + "; ".join("%s %d" % (k, kindsP[k]) for k in
                                                                         sorted(kindsP)))
out.append("part row found %d; 2.2 text found in the part row %d; records the same %d (the same, or 2.2 = the "
           "records cell plus IDs written in the part's disposition text: %d); kind the same %d" % (
               n_part_found, n_text_found, n_rec_same, n_rec_within, n_kind_same))
bykind = {}
for i, c in rows22:
    k = kind_of(c[3])
    if k not in ("CONFIRMED", "EXTENDED", "NARROWED"):
        bykind.setdefault(k, []).append(c[0])
out.append("keys of the other kinds (2.2 cells): " + "; ".join("%s: %s" % (k, ", ".join(v)) for k, v in
                                                                  sorted(bykind.items())))
out.append("keys with a remark above: %s" % (", ".join(odd) if odd else "none"))
# 14.3 row A as written
s143 = next(i for i, l in enumerate(ls, 1) if l.startswith("### 14.3 "))
rowA = next((i, l) for i, l in enumerate(ls, 1) if i > s143 and l.startswith("| A (points for the AUDIT)"))
out.append("14.3 row A (line %d): %s" % (rowA[0], short(rowA[1], 200)))
per_part = {}
for i, c in rows22:
    p = c[1].split(",")[0]
    per_part[p] = per_part.get(p, 0) + 1
out.append("2.2 keys per part: " + ", ".join("%s %d" % (p, per_part.get(p, 0)) for p in lib.PART_ORDER))
out.append("")

# ------------------------------------------------------------------ B. STUDY corrections the AUDIT names
out.append("B. STUDY CORRECTIONS THE AUDIT NAMES")
out.append("B1. points whose disposition (2.2 or the part's row) uses CORRECTED:")
for key, i, pl, pd in corrected_rows:
    out.append("  %s (2.2 line %d; part row line %d): %s" % (key, i, pl, pd))
s132 = next(i for i, l in enumerate(ls, 1) if l.startswith("### 13.2 "))
e132 = next(i for i, l in enumerate(ls, 1) if i > s132 and (l.startswith("## ") or l.startswith("### "))) - 1
out.append("B2. table rows of 13.2 (lines %d to %d) that name a STUDY statement (P<n>-S<nnn>, P<n>-M<nn>), an "
           "EV-P<n> file or the STUDY, each with the words it holds among: wrong, incomplete, not supported, "
           "omission, omits, does not index, differences, stale, outdated, CORRECTED:" % (s132, e132))
cur_part = None
KEYW = re.compile(r"[Ww]rong|[Ii]ncomplete|NOT SUPPORTED|not supported|[Oo]mission|\bomits\b|[Dd]oes not index|"
                  r"differences|[Ss]tale|[Oo]utdated|\bCORRECTED\b")
STUDYREF = re.compile(r"\bP\d-S\d{3}\b|\bEV-P\d\b|\bP\d-M\d{2}\b|\bSTUDY\b")
nB2 = nB2kw = 0
for i in range(s132, e132 + 1):
    l = ls[i - 1]
    m = re.match(r"^#### Part (AU\d)", l)
    if m:
        cur_part = m.group(1)
        continue
    t = l[2:] if l.startswith("> ") else l
    if not t.startswith("| ") or t.startswith("|---"):
        continue
    c = lib.split_row(t)
    if not c or c[0] in ("#", "Item", "ID") or len(c) < 3:
        continue
    row = " ".join(c[1:])
    if STUDYREF.search(" ".join(c)):
        nB2 += 1
        refs = sorted(set(re.findall(r"\bP\d-S\d{3}\b|\bP\d-M\d{2}\b", " ".join(c))))
        kw = sorted(set(m.group(0) for m in KEYW.finditer(row)))
        nB2kw += 1 if kw else 0
        out.append("  %s line %d %s: STUDY statements named %s; words %s; %s" % (
            cur_part, i, short(c[0], 40), ", ".join(refs) or "-", "/".join(kw) or "-", short(row, 150)))
out.append("table rows of 13.2 that name a STUDY statement, an EV-P<n> file or the STUDY: %d; of them with one of "
           "the words: %d (a word may be negated, e.g. 'none was found wrong': read each row)" % (nB2, nB2kw))
s10 = next(i for i, l in enumerate(ls, 1) if l.startswith("#### RESOLUTION section 10"))
out.append("B3. RESOLUTION section 10 as quoted in 13.2 (line %d onward), items naming the STUDY, an EV-P<n> statement"
           " or a STUDY statement:" % s10)
for i in range(s10, e132 + 1):
    l = ls[i - 1]
    m = re.match(r"^> (\d)\. (.*)$", l)
    if m:
        names = STUDYREF.search(m.group(2)) is not None
        out.append("  item %s (line %d): %s%s" % (m.group(1), i, "names the STUDY: " if names else
                                                  "names no STUDY statement: ", short(m.group(2), 150)))
out.append("")

# ------------------------------------------------------------------ C. the STUDY unchanged since its commit
out.append("C. THE STUDY'S HISTORY (git log at 35a0516 -- the STUDY file; then its nine evidence files)")
r = subprocess.run(["git", "-C", lib.REPO, "log", "--format=%h %ad %s", "--date=short", lib.COMMIT, "--",
                    lib.STUDY], capture_output=True)
log = r.stdout.decode("utf-8").strip().split("\n")
for ln in log:
    out.append("  " + short(ln, 150))
last = log[0].split(" ")[0] if log and log[0] else None
out.append("last commit touching the STUDY: %s; expected 5b97a5a: %s" % (last, "YES" if last and
                                                                         last.startswith("5b97a5a") else "NO"))
d = subprocess.run(["git", "-C", lib.REPO, "diff", "--stat", "5b97a5a", lib.COMMIT, "--", lib.STUDY],
                   capture_output=True)
out.append("git diff 5b97a5a 35a0516 -- STUDY: %s" % ("empty (no change)" if not d.stdout.strip() else
                                                      short(d.stdout.decode("utf-8"), 120)))
ev = sorted(p for p in lib.pins() if p.startswith(lib.TOPIC + "evidence/") and p.endswith("_2026-12-12.md"))
for p in ev:
    r = subprocess.run(["git", "-C", lib.REPO, "log", "--format=%h", lib.COMMIT, "--", p], capture_output=True)
    hs = r.stdout.decode("utf-8").split()
    d = subprocess.run(["git", "-C", lib.REPO, "diff", "--stat", "5b97a5a", lib.COMMIT, "--", p], capture_output=True)
    out.append("  evidence/%s: commits %s; diff 5b97a5a..35a0516 %s" % (p.split("/")[-1], " ".join(hs),
                                                                       "empty" if not d.stdout.strip() else "NOT EMPTY"))
out.append("evidence files of 2026-12-12 pinned: %d" % len(ev))
pin_last = None
with open(lib.F + "/inputs/COMMITTED_PINS.tsv", encoding="utf-8") as fh:
    for ln in fh.read().split("\n"):
        if ln.startswith(lib.STUDY + "\t"):
            pin_last = ln.split("\t")[3]
out.append("COMMITTED_PINS.tsv last commit for the STUDY: %s" % pin_last)
lib.write_raw("V06_study_refined.txt", out)
print("rows %d; one word %d multi %d none %d; kinds22 %s; part found %d text found %d rec same %d kind same %d; "
      "B2 %d; last %s" % (len(rows22), n_one, n_multi, n_none, kinds22, n_part_found, n_text_found, n_rec_same,
                          n_kind_same, nB2, last))
