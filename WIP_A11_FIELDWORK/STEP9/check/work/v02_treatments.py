#!/usr/bin/env python3
"""C2 (step9-checker): ISSUE treatments.
Sources: AFR A11 section at 35a0516 (treatment decisions: batch paragraphs, group bullets / per-record bullets; rows'
"Raised with Rama", treatment and status cells); provenance (inputs/provenance/step8): the batch answer sheets
(Revision 1) and Rama's answer files, B01 to B21. Output: check/raw/V02_treatments.txt."""
import os
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

out = []
P = out.append
PROV = lib.F + "/inputs/provenance/step8"
GID = re.compile(r"\bB(\d\d)-TG(\d+)\b")
RID = re.compile(r"\b(?:FP|RQ|SB|XF|GT|SH|LC)-\d{2}\b")

als = lib.lines(lib.AUDIT)
_, _, blocks, _ = lib.audit_structure(als)
res = {b.id: lib.result_word(b) for b in blocks}
part_of = {b.id: b.part for b in blocks}

rls = lib.lines(lib.AFR)
s_td = [i for i, l in enumerate(rls, 1) if l.startswith("### A11 treatment decisions")][0]
s_fi = [i for i, l in enumerate(rls, 1) if l.startswith("### A11 findings")][0]
P("V02 C2 - ISSUE treatments (step9-checker)")
P("AFR 'A11 treatment decisions' lines %d to %d; findings table from line %d" % (s_td, s_fi - 1, s_fi))

# ---------------------------------------------------------------- A. the register's treatment decisions
G1 = re.compile(r"^- \*\*Group (B\d\d-TG\d+) — (.*?) \((\d+) findings?: ([^)]*)\)\.\*\* Rama's choice: (T\d)")
G2 = re.compile(r"^- \*\*((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2}) \(item (\d+); group (B\d\d-TG\d+) — (.*?)\)\.\*\* "
                r"Rama's choice for the group: (T\d)")
groups = {}           # gid -> dict
batch_par = {}        # batch -> line
labels = Counter()
label_by_group = defaultdict(set)
odd = []
for i in range(s_td, s_fi):
    l = rls[i - 1]
    m = re.match(r"^(Batch|Part) (B\d\d|AU\d) of A11's issue discussion", l)
    if m:
        batch_par[m.group(2)] = i
        continue
    m1 = G1.match(l)
    m2 = G2.match(l)
    if not (m1 or m2) and l.startswith("- **"):
        odd.append((i, l[:120]))
        continue
    if not (m1 or m2):
        continue
    if m1:
        gid, title, n, ids, t = m1.group(1), m1.group(2), int(m1.group(3)), m1.group(4), m1.group(5)
        idl = RID.findall(ids)
        g = groups.setdefault(gid, {"title": title, "ids": [], "t": set(), "lines": [], "stated_n": n})
        g["ids"] += idl
        g["t"].add(t)
        g["lines"].append(i)
        if len(idl) != n:
            odd.append((i, "%s: stated %d findings, %d IDs listed" % (gid, n, len(idl))))
    else:
        rid, item, gid, title, t = m2.group(1), int(m2.group(2)), m2.group(3), m2.group(4), m2.group(5)
        g = groups.setdefault(gid, {"title": title, "ids": [], "t": set(), "lines": [], "stated_n": None})
        if g["title"] != title:
            odd.append((i, "%s: group title differs between its lines" % gid))
        g["ids"].append(rid)
        g["t"].add(t)
        g["lines"].append(i)
    # the label of the accepted consideration
    m = re.search(r"Future-system consideration accepted by Rama \((.*?)\): \"", l)
    if m:
        par = m.group(1)
        lab = re.split(r"word for word(?:, the same on each line of the group)?; ", par)
        labtxt = lab[-1] if len(lab) > 1 else "(no 'word for word;' in: %s)" % par[:120]
        labels[labtxt] += 1
        label_by_group[gid].add(labtxt)
    else:
        labels["(no 'Future-system consideration accepted by Rama (...)' phrase)"] += 1
        label_by_group[gid].add("(none)")

P("batch / part paragraphs: %s" % ", ".join("%s L%d" % (k, v) for k, v in sorted(batch_par.items())))
P("bullets not of the two group forms: %s" % (odd or "none"))
P("")
P("== A. Group table from the register (group | part | batch | record IDs | treatment | label of the accepted "
  "consideration) ==")
per_part = Counter()
per_batch = Counter()
all_ids = []
for gid in sorted(groups, key=lambda g: (int(g[1:3]), int(g.split("TG")[1]))):
    g = groups[gid]
    parts = sorted(set(part_of.get(x, "?") for x in g["ids"]))
    per_part[",".join(parts)] += 1
    per_batch[gid[:3]] += 1
    all_ids += g["ids"]
    P("%s | %s | %s | %s | %s | %s | AFR L%s" % (gid, ",".join(parts), gid[:3], ", ".join(g["ids"]),
                                                 "/".join(sorted(g["t"])), " / ".join(sorted(label_by_group[gid])),
                                                 ",".join(str(x) for x in g["lines"])))
P("")
P("groups: %d; per part: %s; per batch: %s" % (len(groups), dict(sorted(per_part.items())),
                                              dict(sorted(per_batch.items()))))
exp = {"AU1": 9, "AU2": 13, "AU3": 13, "AU4": 13, "AU5": 12, "AU6": 12, "AU7": 8}
P("per part against the plan's expected counts (AU1 9, AU2 13, AU3 13, AU4 13, AU5 12, AU6 12, AU7 8 = 80): %s" % (
    "EQUAL" if dict(per_part) == exp else "DIFFERENT"))
ic = Counter(all_ids)
issue_ids = sorted(k for k, v in res.items() if v == "ISSUE")
P("record IDs named in groups: %d; distinct: %d; named in more than one group line set: %s" % (
    len(all_ids), len(ic), sorted(k for k, v in ic.items() if v > 1) or "none"))
P("ISSUE records not in any group: %s" % (sorted(set(issue_ids) - set(ic)) or "none"))
P("group IDs that are not ISSUE records: %s" % (sorted(k for k in ic if res.get(k) != "ISSUE") or "none"))
P("treatment values: %s" % dict(Counter("/".join(sorted(g["t"])) for g in groups.values())))
P("labels of the accepted considerations (bullets): %s" % dict(labels))

# ---------------------------------------------------------------- B. the rows' cells
P("")
P("== B. AFR rows: 'Raised with Rama', treatment and status cells ==")
rows, _, _ = lib.afr_a11_rows(rls)
row_group = {}
bad = []
tcells = Counter()
ucells = Counter()
for ln, c in rows:
    rid = c[0]
    if res.get(rid) == "ISSUE":
        m = re.match(r"^A11 batch (B\d\d), group (B\d\d-TG\d+), (T\d)(?: \(its ISSUE part\))?: carried forward as a "
                     r"Phase 2 input \(\"A11 treatment decisions\", above\)$", c[13])
        tcells[re.sub(r"B\d\d-TG\d+|B\d\d", "<id>", c[13])] += 1
        m2 = re.search(r"batch (B\d\d) \(treatment decision, group (B\d\d-TG\d+)\)", c[12])
        if not m:
            bad.append("%s L%d treatment cell not of the common form: %s" % (rid, ln, c[13][:200]))
            continue
        b, g, t = m.groups()
        row_group[rid] = g
        if not g.startswith(b):
            bad.append("%s L%d batch %s and group %s differ" % (rid, ln, b, g))
        if not m2 or m2.group(2) != g or m2.group(1) != b:
            bad.append("%s L%d 'Raised with Rama' batch/group %s against the treatment cell's %s/%s" % (
                rid, ln, m2.groups() if m2 else None, b, g))
        if c[14] != "AGREED" or t != "T1":
            bad.append("%s L%d treatment %s status %s" % (rid, ln, t, c[14]))
        if rid not in groups.get(g, {"ids": []})["ids"]:
            bad.append("%s L%d group %s does not list it in the treatment decisions" % (rid, ln, g))
        if "read-back confirmed by Rama on" not in c[12]:
            bad.append("%s L%d 'Raised with Rama' without 'read-back confirmed by Rama on'" % (rid, ln))
    else:
        ucells[(c[13], c[14])] += 1
P("ISSUE rows: %d; treatment cells of the form 'A11 batch <B>, group <G>, T1: carried forward as a Phase 2 input "
  "(\"A11 treatment decisions\", above)': %d" % (sum(1 for k in res.values() if k == "ISSUE"), len(row_group)))
P("treatment cell forms (IDs masked): %s" % dict(tcells))
P("UNKNOWN rows' (treatment cell, status cell): %s" % {"%s | %s" % k: v for k, v in ucells.items()})
P("row problems: %s" % ("none" if not bad else ""))
for x in bad:
    P("  " + x)
# group lists against the rows naming them
for gid, g in sorted(groups.items()):
    named = sorted(k for k, v in row_group.items() if v == gid)
    if sorted(g["ids"]) != named:
        P("group %s lists %s, rows naming it: %s" % (gid, sorted(g["ids"]), named))
P("every group's IDs = the rows that name the group: %s" % all(
    sorted(g["ids"]) == sorted(k for k, v in row_group.items() if v == gid) for gid, g in groups.items()))

# ---------------------------------------------------------------- C. provenance: sheets and Rama's answers
P("")
P("== C. Provenance (inputs/provenance/step8; relied on only to confirm Rama's answers as the register records "
  "them) ==")
sheet_files = {}
ans_files = defaultdict(list)
for d in sorted(os.listdir(PROV)):
    for fn in sorted(os.listdir(os.path.join(PROV, d))):
        p = os.path.join(PROV, d, fn)
        if os.path.isfile(p) and "REV1" in fn and ("SHEET" in fn or "_FOR_RAMA_" in fn) and "READBACK" not in fn:
            sheet_files[d] = p
    rd = os.path.join(PROV, d, "rama")
    if os.path.isdir(rd):
        for fn in sorted(os.listdir(rd)):
            if re.search(r"ANSWERS_FOR_CLAUDE|ANSWERS_AND_INSTRUCTIONS|RAMA_DECISIONS|RAMA_ANSWERS_FOR", fn) and \
                    "PROPOSED" not in fn:
                ans_files[d].append(os.path.join(rd, fn))
sheet_map = {}
for d, p in sorted(sheet_files.items()):
    ls = open(p, encoding="utf-8").read().split("\n")
    cur = None
    n = 0
    for l in ls:
        m = re.match(r"^ITEM (\d+) - ((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2})\b", l)
        if m:
            cur = m.group(2)
            continue
        m = re.match(r"^Treatment: in group (B\d\d-TG\d+)", l)
        if m and cur:
            sheet_map[cur] = (m.group(1), d)
            n += 1
            cur = None
    P("sheet %s: %d items with 'Treatment: in group'" % (os.path.relpath(p, lib.F + "/inputs"), n))
ans_map = defaultdict(lambda: {"ids": set(), "t": set(), "files": set()})
for d, fl in sorted(ans_files.items()):
    for p in fl:
        ls = open(p, encoding="utf-8").read().split("\n")
        for k, l in enumerate(ls):
            gids = ["B%s-TG%s" % x for x in GID.findall(l)]
            if len(set(gids)) != 1 or "through" in l:
                continue
            gid = gids[0]
            chunk = [l]
            for l2 in ls[k + 1:k + 4]:
                if not l2.strip() or GID.search(l2):
                    break
                chunk.append(l2)
            txt = " ".join(chunk)
            ids = set(RID.findall(txt))
            ts = set(re.findall(r"\bT[123]\b", txt))
            if ids or ts:
                ans_map[gid]["ids"] |= ids
                ans_map[gid]["t"] |= ts
                ans_map[gid]["files"].add(os.path.relpath(p, lib.F + "/inputs"))
P("Rama's answer files read: %s" % "; ".join(os.path.relpath(p, lib.F + "/inputs") for d in sorted(ans_files)
                                             for p in ans_files[d]))
prob = []
for rid in issue_ids:
    g = row_group.get(rid)
    sg = sheet_map.get(rid, (None, None))[0]
    if sg != g:
        prob.append("%s: register group %s, sheet group %s" % (rid, g, sg))
n_groups_ans_t1 = 0
for gid in sorted(groups):
    a = ans_map.get(gid)
    if not a:
        prob.append("%s: not found in Rama's answer files" % gid)
        continue
    if a["t"] == {"T1"}:
        n_groups_ans_t1 += 1
    else:
        prob.append("%s: Rama's answer T values %s" % (gid, sorted(a["t"])))
    if a["ids"] and a["ids"] != set(groups[gid]["ids"]):
        prob.append("%s: Rama's answer IDs %s against the register's %s" % (gid, sorted(a["ids"]),
                                                                         sorted(groups[gid]["ids"])))
P("ISSUE records whose sheet group equals the register's group: %d of %d" % (
    sum(1 for r in issue_ids if sheet_map.get(r, (None,))[0] == row_group.get(r)), len(issue_ids)))
P("groups answered T1 in Rama's answer files: %d of %d; groups whose answer lists record IDs: %d (IDs equal to the "
  "register's for all of them unless listed below)" % (n_groups_ans_t1, len(groups),
                                                       sum(1 for g in groups if ans_map.get(g, {}).get("ids"))))
P("groups answered without record IDs in Rama's file (IDs from the sheet only): %s" % (
    ", ".join(g for g in sorted(groups) if not ans_map.get(g, {}).get("ids")) or "none"))
for x in prob:
    P("  PROBLEM " + x)
if not prob:
    P("provenance problems: none")
# split-out statements in the answer files
for d, fl in sorted(ans_files.items()):
    for p in fl:
        t = open(p, encoding="utf-8").read()
        sp = re.findall(r"[^\n]*(?:split out|split:|splits:|to split out)[^\n]*", t, flags=re.I)
        P("split wording in %s: %s" % (os.path.relpath(p, lib.F + "/inputs"), " | ".join(s.strip()[:90]
                                                                                       for s in sp[:4]) or "none"))
        lab = re.findall(r"[^\n]*(?:NOT APPROVED|not approved|Phase 2 consideration)[^\n]*", t)
        P("  label wording in it: %s" % (" | ".join(s.strip()[:140] for s in lab[:3]) or "none"))
# ---------------------------------------------------------------- C2. quoted considerations against the sheets
P("")
P("== C2. Each bullet's quoted consideration found in its batch's Revision 1 sheet (whitespace normalised) ==")
sheet_text = {d: lib.norm(open(p, encoding="utf-8").read()) for d, p in sheet_files.items()}
batch_dir = {}
for d in sheet_files:
    m = re.match(r"b(\d\d)$", d)
    if m:
        batch_dir["B" + m.group(1)] = d
for b in ("B09", "B10", "B11", "B12"):
    batch_dir[b] = "au4"
for b in ("B13", "B14", "B15"):
    batch_dir[b] = "au5"
for b in ("B16", "B17", "B18", "B19"):
    batch_dir[b] = "au6"
for b in ("B20", "B21"):
    batch_dir[b] = "au7"
n_q = n_found = 0
notf = []
for i in range(s_td, s_fi):
    l = rls[i - 1]
    if not (G1.match(l) or G2.match(l)):
        continue
    m = re.search(r"Future-system consideration accepted by Rama \(.*?\): \"(.*)\"\s*$", l)
    if not m:
        notf.append("L%d: no quoted consideration at the end of the bullet" % i)
        continue
    gid = (G1.match(l) or G2.match(l)).group(1 if G1.match(l) else 3)
    q = lib.norm(m.group(1))
    n_q += 1
    st = sheet_text.get(batch_dir.get(gid[:3]), "")
    if q in st:
        n_found += 1
    else:
        notf.append("L%d %s: quoted text not found in the %s sheet: %s" % (i, gid, batch_dir.get(gid[:3]), q[:100]))
P("bullets with a quoted consideration: %d; found word for word in the batch's sheet: %d" % (n_q, n_found))
for x in notf:
    P("  " + x)

# ---------------------------------------------------------------- D. against the drafting helper's group table
P("")
P("== D. Against the drafting helper's group table (draft/A11_STEP9_RESULTS_2026-12-19.txt, C02) ==")
dl = open(lib.DRAFT + "/A11_STEP9_RESULTS_2026-12-19.txt", encoding="utf-8").read().split("\n")
dt = {}
for k, l in enumerate(dl, 1):
    m = re.match(r"^  (B\d\d-TG\d+)\s+(AU\d) (B\d\d)\s+(.*) \((\d+)\)$", l)
    if m:
        dt[m.group(1)] = (m.group(2), m.group(3), [x.strip() for x in m.group(4).split(",")], int(m.group(5)), k)
P("drafting helper's table rows: %d (results lines %s to %s)" % (len(dt), min(v[4] for v in dt.values()),
                                                                 max(v[4] for v in dt.values())))
diff = []
for gid, g in groups.items():
    d = dt.get(gid)
    parts = sorted(set(part_of.get(x, "?") for x in g["ids"]))
    if not d:
        diff.append("%s missing in its table" % gid)
    elif d[0] != ",".join(parts) or d[1] != gid[:3] or d[2] != g["ids"] or d[3] != len(g["ids"]):
        diff.append("%s: its %s against mine %s %s %s" % (gid, d[:4], parts, gid[:3], g["ids"]))
for gid in dt:
    if gid not in groups:
        diff.append("%s only in its table" % gid)
P("groups equal (part, batch, IDs in order, count): %d of %d; differences: %s" % (
    len(groups) - len([x for x in diff if not x.endswith("only in its table")]), len(groups), diff or "none"))
lib.write_raw("V02_treatments.txt", out)
print("\n".join(out[-40:]))
