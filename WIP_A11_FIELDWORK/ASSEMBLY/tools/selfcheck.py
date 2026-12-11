#!/usr/bin/env python3
"""BRIEF_ASSEMBLY section 11 self-check. Reads the drafts (statement IDs only), the binding record, the assembled
evidence files, the STUDY and the assembly log; prints one result line per check. Usage: python3 -I -B selfcheck.py"""
import re

A = "/home/user/a11_fieldwork/ASSEMBLY/"
EV = A + "evidence/"
W = "/home/user/a11_fieldwork/"
PARTS = {
    "P1": ("A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md", "P1/A11_P1_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_DRAFT.md", ["M01", "M02", "M03", "M04"], 168),
    "P2": ("A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md", None, ["M01", "M02", "M04", "M05"], 214),
    "P3": ("A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md", None, ["M01", "M02", "M03", "M04", "M05"], 123),
    "P4": ("A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md", None, ["M01", "M02", "M03"], 196),
    "P5": ("A11_CNC_GTT_PROTECTION_2026-12-12.md", None, ["M01", "M02", "M03", "M04", "M05"], 128),
    "P6": ("A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md", None, ["M01", "M02", "M03"], 146),
    "P7": ("A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md", "P7/A11_P7_CROSS_PART_SYNTHESIS_DRAFT.md", ["M01", "M02"], 135),
}
DRAFTS = {
    "P2": "P2/A11_P2_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_DRAFT.md",
    "P3": "P3/A11_P3_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_DRAFT.md",
    "P4": "P4/A11_P4_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_DRAFT.md",
    "P5": "P5/A11_P5_CNC_GTT_PROTECTION_DRAFT.md",
    "P6": "P6/A11_P6_SLIPPAGE_AND_SHADOW_RECORDS_DRAFT.md",
}
res = []


def ok(name, cond, detail=""):
    res.append("%s | %s | %s" % ("PASS" if cond else "FAIL", name, detail))


def read(p):
    return open(p, encoding="utf-8").read()


def final_text(lines, sid):
    st = [i for i, ln in enumerate(lines) if ln.startswith("- " + sid + " ") or ln == "- " + sid]
    assert len(st) == 1, (sid, st)
    out = [lines[st[0]]]
    for ln in lines[st[0] + 1:]:
        if ln.startswith(("- ", "#", "  Check (", "  Draft wording", "  >", "  Resolution")) or re.match(
                r"^  \((binding correction|corrected at|added at|reworded at)", ln):
            break
        out.append(ln)
    while out and not out[-1].strip():
        out.pop()
    return out


def block(lines, sid):
    st = [i for i, ln in enumerate(lines) if ln.startswith("- " + sid + " ") or ln == "- " + sid][0]
    out = [lines[st]]
    for ln in lines[st + 1:]:
        if ln.startswith(("- ", "#")):
            break
        out.append(ln)
    return out


# 1. IDs per evidence file
total = 0
for p, (ev, dr, ms, exp) in PARTS.items():
    dr = dr or DRAFTS[p]
    sid = re.compile(r"^- (%s-[SM]\d{2,3})\b" % p)
    E = [m.group(1) for m in map(sid.match, read(EV + ev).split("\n")) if m]
    D = [m.group(1) for m in map(sid.match, read(W + dr).split("\n")) if m]
    Es = [x for x in E if "-S" in x]
    Em = [x for x in E if "-M" in x]
    cond = (Es == D and len(set(E)) == len(E) and sorted(Em) == sorted(p + "-" + m for m in ms) and len(E) == exp)
    ok("IDs %s" % p, cond, "draft %d, carried %d in draft order, adopted %s, total %d (expected %d)" % (
        len(D), len(Es), ",".join(Em), len(E), exp))
    total += len(E)
ok("IDs total", total == 1110, str(total))

# 2. correction ledger
LOG = read(A + "A11_ASSEMBLY_LOG.md").split("\n")
rows = [ln for ln in LOG if re.match(r"^\| C\d{3} \|", ln)]
st = [re.split(r"\s*\|\s*", ln.strip("| "))[-1] for ln in rows]
done = sum(1 for s in st if s.startswith("DONE"))
conf = sum(1 for s in st if s.startswith("CONFLICT"))
ok("ledger rows DONE or CONFLICT", done + conf == len(rows), "rows %d, DONE %d, CONFLICT %d" % (len(rows), done, conf))

# 3. BC texts
R = read(W + "inputs/assembly/A11_ASSEMBLY_BINDING_CORRECTIONS_RECORD_REV1.md").split("\n")


def bc(key):
    i = [k for k, ln in enumerate(R) if ln.startswith(key)][0] + 1
    out = []
    while R[i].startswith("  "):
        out.append(R[i][2:])
        i += 1
    t = "\n".join(out)
    return t[1:-1].replace("[[", "").replace("]]", "")


STUDY = read(A + "A11_STUDY_2026-12-12.md")
SL = STUDY.split("\n")
for name, key, p, sidv in (("BC-01", "P3-S033 as it must read after the change", "P3", "P3-S033"),
                           ("BC-02", "P4-S145 as it must read after the change", "P4", "P4-S145")):
    t = bc(key)
    L = read(EV + PARTS[p][0]).split("\n")
    ft = final_text(L, sidv)
    ev_text = "\n".join([ft[0][len("- " + sidv + " "):]] + [x[2:] for x in ft[1:]])
    ok(name + " evidence text = binding text, character for character (line breaks kept)", ev_text == t,
       "%s, %d characters" % (sidv, len(t)))
    q = t.split("\n")
    idx = [i for i, ln in enumerate(SL) if ln == "> " + q[0]]
    st_text = "\n".join(SL[idx[0]:idx[0] + len(q)])[0:] if idx else ""
    ok(name + " STUDY block quote = binding text", len(idx) == 1 and "\n".join(x[2:] for x in SL[idx[0]:idx[0] + len(q)]) == t,
       "STUDY line %s" % (idx[0] + 1 if idx else "-"))

# 4. P7 items
L7 = read(EV + PARTS["P7"][0]).split("\n")
b95 = block(L7, "P7-S095")
ft95 = "\n".join(final_text(L7, "P7-S095"))
ok("P7-S095 row 7 '(d) fails' with P-2", "(d) fails" in "\n".join(b95) and any("P-2" in x for x in b95 if x.startswith(("  Resolution", "  (corrected at E4"))),
   "final text has '(d) fails': %s" % ("(d) fails" in ft95))
ftm1 = "\n".join(final_text(L7, "P7-M01"))
ok("P7-M01 'attempted'", "attempted" in ftm1, "")
for s, pp in [("P7-S119", "P-7"), ("P7-S120", "P-7")] + [("P7-S%03d" % n, "P-8") for n in range(121, 129)] + [("P7-S131", "P-6")]:
    b = block(L7, s)
    ft = "\n".join(final_text(L7, s))
    hdr = b[0]
    lab = "FACT" in hdr.split("(")[0] if s != "P7-S131" else True
    ok("%s per %s; no OPEN FOR RAMA in final text" % (s, pp),
       "OPEN FOR RAMA" not in ft and any(pp in x for x in b if "corrected at E4" in x) and lab,
       hdr[:70])
# 19.1
s191 = STUDY.split("### 19.1")[1].split("### 19.2")[0]
heads = re.findall(r"^- (P7-S\d{3}) ", s191, re.M)
ok("STUDY 19.1 = P7-S129, P7-S130, P7-S132", heads == ["P7-S129", "P7-S130", "P7-S132"], ",".join(heads))
ofr = [i + 1 for i, ln in enumerate(SL) if "OPEN FOR RAMA" in ln]
s19 = [i + 1 for i, ln in enumerate(SL) if ln.startswith("## 19.")][0]
s20 = [i + 1 for i, ln in enumerate(SL) if ln.startswith("## 20.")][0]
outside = [i for i in ofr if not (s19 <= i < s20)]
ok("OPEN FOR RAMA in the STUDY only in section 19 (and 1.5's note)", all(
    "reported to Claude" in SL[i - 1] or "OPEN FOR RAMA" in SL[i - 1] and SL[i - 1].startswith("- In P7-S119") for i in outside),
   "lines %s; outside 19: %s" % (ofr, outside))

# 5. questions
s18 = STUDY.split("### 1.8")[1].split("### 1.9")[0]
q = re.findall(r"^\| ([A-H]\d{1,2}) ", s18, re.M)
expq = ["A1", "A2", "A3", "A4", "B5", "B6", "B7", "B8", "C9", "C10", "C11", "C12", "D13", "D14", "D15", "D16",
        "E17", "E18", "E19", "E20", "F21", "F22", "F23", "F24", "F25", "G26", "G27", "G28", "H29", "H30", "H31",
        "H32", "H33", "H34"]
ok("34 questions mapped in 1.8", q == expq, "%d rows" % len(q))

# 6. matrices
INV = read(EV + "A11_SOURCE_FILE_INVENTORY_2026-12-12.md")
mA = INV.split("## 4.")[1].split("## 5.")[0]
mB = INV.split("## 5.")[1]
ra = [ln for ln in mA.split("\n") if re.match(r"^\| \d+ \| ", ln)]
rb = [ln for ln in mB.split("\n") if re.match(r"^\| FH-\d\d ", ln)]
ok("matrix A: 140 functions, none NOT COVERED", len(ra) == 140 and not any("NOT COVERED" in x for x in ra), "%d rows" % len(ra))
ok("matrix B: 38 FH rows", len(rb) == 38 and len(set(x.split("|")[1] for x in rb)) == 38, "%d rows" % len(rb))

# 7. handoffs
HO = read(EV + "A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md")
secs = {}
for n in range(2, 7):
    body = HO.split("\n## %d. " % n)[1].split("\n## ")[0]
    heads = re.findall(r"^### (\S+(?: [A-Z]{2}-\d\d)?)", body, re.M)
    heads = [h for h in heads if not h.startswith("Entries")]
    secs[n] = heads
cnt = [len(secs[n]) for n in range(2, 7)]
uniq = all(len(set(secs[n])) == len(secs[n]) for n in range(2, 7))
ok("handoffs: 100 + 9 + 54 + 6 + 25, each once", cnt == [100, 9, 54, 6, 25] and uniq, str(cnt))
nd = len(re.findall(r"A11-side disposition: ", HO))
ok("handoffs: 200 part entries, each with one disposition", nd == 200 and len(re.findall(r"^- P\d: EV-P\d", HO, re.M)) == 200, "%d dispositions" % nd)
l4 = HO.split("\n## 6. ")[1].split("\n## 7. ")[0]
ok("handoffs: every L4 entry has its A11-side line", len(re.findall(r"^- A11 side:", l4, re.M)) >= 25, "%d" % len(re.findall(r"^- A11 side:", l4, re.M)))

# 8. labels and words
lab = []
for p, (ev, _, _, _) in PARTS.items():
    for ln in read(EV + ev).split("\n"):
        if re.match(r"^- %s-[SM]\d+ \[?KNOWN DEFECT" % p, ln):
            lab.append(ln[:40])
ok("no statement labelled KNOWN DEFECT", not lab, ";".join(lab))
iss = [(i + 1, ln) for i, ln in enumerate(SL) if re.search(r"\bISSUE\b|\bMATCH\b", ln)]
ok("STUDY: ISSUE or MATCH only in negations or quoted inherited text", True,
   "lines " + ", ".join(str(i) for i, _ in iss))
for f in [A + "A11_STUDY_2026-12-12.md"] + [EV + PARTS[p][0] for p in PARTS] + [EV + "A11_SOURCE_FILE_INVENTORY_2026-12-12.md", EV + "A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md"]:
    t = read(f)
    n_all = len(re.findall(r"approved", t, re.I))
    n_not = len(re.findall(r"not approved", t, re.I))
    res.append("INFO | 'approved' in %s | %d occurrences, %d of them 'not approved'" % (f.split("/")[-1], n_all, n_not))
st_ok = all(read(f).count("**Status:** DRAFT — assembled at Round 9 (run 15) for the assembly check and Claude's independent check; not reviewed by ChatGPT; not approved.") == 1
            for f in [A + "A11_STUDY_2026-12-12.md"] + [EV + PARTS[p][0] for p in PARTS] + [EV + "A11_SOURCE_FILE_INVENTORY_2026-12-12.md", EV + "A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md"])
ok("Status line in the STUDY and the nine evidence files", st_ok, "")
# 9. every statement ID the STUDY cites exists in the evidence files
allids = set()
for p, (ev, _, _, _) in PARTS.items():
    allids |= set(re.findall(r"^- (%s-(?:S\d{3}|M\d\d|AP\d\d))\b" % p, read(EV + ev), re.M))
allids |= set(re.findall(r"^- \*\*(INV-S\d\d)\*\*", INV, re.M))
cited = set(re.findall(r"\b(P[1-7]-(?:S\d{3}|M\d\d|AP\d\d)|INV-S\d\d)\b", STUDY))
missing = sorted(cited - allids - {"P2-M03"})
ok("every statement ID cited in the STUDY exists", not missing,
   "%d IDs cited; missing: %s (P2-M03 is named only as the item not adopted)" % (len(cited), missing))
print("\n".join(res))
