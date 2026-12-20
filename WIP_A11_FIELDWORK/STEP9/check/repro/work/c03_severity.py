"""C03: KNOWN DEFECT classes and severity words, per record and per part, against AUDIT 14.2.

Reads (git show 35a0516): the AUDIT (every record block's 'Result and classification' and 'Severity or impact'
fields, kept draft wording removed; sections 1.6 and 14.2), the Audit Findings Register A11 rows, and the Open
Issues Register A11 entries. Writes raw/C03_severity.txt.

KNOWN DEFECT class (this script's reading of the rule stated in AUDIT 14.2, applied to the draft-stripped result
field), first match wins:
  given      - the field gives "KNOWN DEFECT (provisional)" for the record itself (an occurrence written as another
               record's, "<ID>'s KNOWN DEFECT (provisional)", is not the record's own);
  contested  - the field calls the KNOWN DEFECT itself contested ("contested, not given", "Contested; none given",
               "contested; none given", "no classification is given", "Both readings tenable"), or condition (d)
               is contested while no other condition (a)-(c) fails or is not established;
  not considered - the field says "not considered";
  considered, not given - the field says "considered", or states conditions "(a)" to "(e)", otherwise;
  not stated - none of these.
Severity words: "latent" / "minor" (any case) in the draft-stripped severity field after removing these negated
uses: "not minor", "not latent", "\"minor\" not used", "\"minor\" is not used", "\"minor\" not given",
"\"minor\" is not given", "not \"minor\"", "no severity word", "no latent word", "no minor word", quoted
"\"not minor...\"" and "\"Not minor...\"" (case ignored).
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

out = lib.Out("C03_severity.txt")
A = lib.show_lines(lib.AUDIT)
recs = lib.parse_audit_records(A)

CONT_ITSELF = re.compile(r"contested, not given|[Cc]ontested; none given|no classification is given|"
                         r"Both readings tenable")
COND = re.compile(r"\(([a-e])\)\s*(?::\s*)?(?:at most\s+)?(holds|fails|not established|contested)")


def kd_class(t):
    if re.search(r"(?<!'s )KNOWN DEFECT \(provisional\)", t):
        return "given?"
    conds = COND.findall(t)
    d_cont = any(c == "d" and s == "contested" for c, s in conds)
    other_bad = any(c != "d" and s in ("fails", "not established") for c, s in conds)
    if CONT_ITSELF.search(t) or (d_cont and not other_bad):
        return "contested"
    if re.search(r"\b[Nn]ot considered\b", t):
        return "not considered"
    if re.search(r"\bconsidered\b", t) or conds:
        return "considered, not given"
    return "not stated"


NEG = [r"not minor", r"not latent", r"\"minor\" (?:is )?not used", r"\"minor\" (?:is )?not given", r"not \"minor\"",
       r"no severity word",
       r"no latent word", r"no minor word", r"\"[Nn]ot minor[^\"]*\""]


def sev_words(s):
    t = s
    for n in NEG:
        t = re.sub(n, " ", t, flags=re.I)
    return (re.search(r"\blatent\b", t, re.I) is not None, re.search(r"\bminor\b", t, re.I) is not None)


rows = []
for r in recs:
    rf = r["fields"].get("Result and classification")
    sv = r["fields"].get("Severity or impact")
    t = lib.strip_draft(rf[1]) if rf else ""
    s = lib.strip_draft(sv[1]) if sv else ""
    lat, mnr = sev_words(s)
    rows.append({"id": r["id"], "part": r["part"], "result": r["result"], "kd": kd_class(t), "latent": lat,
                 "minor": mnr, "rline": rf[0] if rf else None, "sline": sv[0] if sv else None, "sev": s})

# AUDIT 14.2
s142, e142 = lib.section_range(A, "### 14.2 ")
t142 = {}
for i in range(s142, e142):
    c = lib.split_row(A[i])
    if c and c[0] in lib.PARTS + ["Total"]:
        def ids(cell):
            return [x for x in re.findall(lib.ID_RE, cell)]

        def num(cell):
            m = re.match(r"^(\d+)", cell)
            return int(m.group(1)) if m else len(ids(cell))
        t142[c[0]] = {"line": i + 1, "given": num(c[1]), "contested": ids(c[2]), "contested_n": num(c[2]),
                      "considered": num(c[3]), "notcons": num(c[4]), "notstated": ids(c[5]),
                      "notstated_n": num(c[5]), "latent": ids(c[6]), "latent_n": num(c[6]), "minor": ids(c[7]),
                      "minor_n": num(c[7])}
out.w("# C03 KNOWN DEFECT and severity words; AUDIT 14.2 table lines",
      min(v["line"] for v in t142.values()), "-", max(v["line"] for v in t142.values()))
out.w("## A. Per record (all 212 blocks): ID | part | result | KNOWN DEFECT class | latent | minor | result line |"
      " severity line")
for x in rows:
    out.w(x["id"], "|", x["part"], "|", x["result"], "|", x["kd"], "|", "latent" if x["latent"] else "-", "|",
          "minor" if x["minor"] else "-", "|", x["rline"], "|", x["sline"])

CATS = ["given?", "contested", "considered, not given", "not considered", "not stated"]
out.w("")
out.w("## B. Per part and category: IDs (ISSUE and UNKNOWN blocks; MATCH blocks listed apart)")
tot = {c: 0 for c in CATS}
tot_m = {c: 0 for c in CATS}
for p in lib.PARTS:
    T = t142[p]
    for c in CATS:
        iu = [x["id"] for x in rows if x["part"] == p and x["kd"] == c and x["result"] != "MATCH"]
        mb = [x["id"] for x in rows if x["part"] == p and x["kd"] == c and x["result"] == "MATCH"]
        tot[c] += len(iu)
        tot_m[c] += len(mb)
        stated = {"given?": T["given"], "contested": T["contested_n"], "considered, not given": T["considered"],
                  "not considered": T["notcons"], "not stated": T["notstated_n"]}[c]
        out.w(p, "|", c, "| ISSUE+UNKNOWN", len(iu), "| MATCH blocks", len(mb), mb or "", "| with MATCH blocks",
              len(iu) + len(mb), "| 14.2", stated, "|",
              "EQUAL (ISSUE+UNKNOWN)" if len(iu) == stated else (
                  "EQUAL (with MATCH blocks)" if len(iu) + len(mb) == stated else "DIFFERENT"))
        out.w("    IDs:", ", ".join(iu) or "-")
    for c, key in (("contested", "contested"), ("not stated", "notstated")):
        mine = sorted(x["id"] for x in rows if x["part"] == p and x["kd"] == c)
        out.w("   ", p, c, "IDs against 14.2 list:", "EQUAL" if mine == sorted(T[key]) else
              "DIFFERENT mine %s 14.2 %s" % (mine, T[key]))
out.w("Totals ISSUE+UNKNOWN:", tot, "; MATCH blocks:", tot_m)
out.w("14.2 Total row:", {k: t142["Total"][k] for k in ("given", "contested_n", "considered", "notcons",
                                                       "notstated_n", "latent_n", "minor_n")})
out.w("sum of the 14.2 category counts per part (given+contested+considered+not considered+not stated):",
      {p: t142[p]["given"] + t142[p]["contested_n"] + t142[p]["considered"] + t142[p]["notcons"] +
       t142[p]["notstated_n"] for p in lib.PARTS})

out.w("")
out.w("## C. Severity words per part against 14.2 (IDs)")
for w in ("latent", "minor"):
    allmine = 0
    for p in lib.PARTS:
        mine = [x["id"] for x in rows if x["part"] == p and x[w]]
        allmine += len(mine)
        st = t142[p][w]
        out.w(p, w, "| counted", len(mine), "| 14.2", t142[p][w + "_n"], "|",
              "EQUAL" if sorted(mine) == sorted(st) else "DIFFERENT: counted not in 14.2 %s; 14.2 not counted %s"
              % (sorted(set(mine) - set(st)), sorted(set(st) - set(mine))))
    out.w("total", w, "counted", allmine, "| 14.2 total", t142["Total"][w + "_n"])
out.w("severity words on MATCH blocks:", [(x["id"], x["latent"], x["minor"]) for x in rows if x["result"] == "MATCH"])

out.w("")
out.w("## D. Severity field text of the records that differ from 14.2 and of the held items XF-61, LC-25")
diff_ids = set()
for w in ("latent", "minor"):
    for p in lib.PARTS:
        mine = set(x["id"] for x in rows if x["part"] == p and x[w])
        diff_ids |= mine ^ set(t142[p][w])
for x in rows:
    if x["id"] in diff_ids | {"XF-61", "LC-25"}:
        out.w(x["id"], "severity line", x["sline"], ":", x["sev"][:700])

# registers for the contested readings
out.w("")
out.w("## E. Contested readings in the registers")
R = lib.show_lines(lib.AFR)
fs_, fe_ = lib.section_range(R, "### A11 findings")
reg = {}
for i in range(fs_, fe_):
    c = lib.split_row(R[i])
    if c and re.fullmatch(lib.ID_RE, c[0]):
        reg[c[0]] = (c, i + 1)
summary, entries = lib.parse_oir_a11()
for rid in [x["id"] for x in rows if x["kd"] == "contested"]:
    c, ln = reg[rid]
    out.w(rid, "| AFR line", ln, "| classification cell mentions 'contested':", "contested" in c[10],
          "| raised cell:", c[12][:260])
    hits = []
    for eid, E in sorted(entries.items()):
        q = E["fields"].get("Question or discrepancy", (0, ""))[1]
        if rid in E["title"] + " " + q and re.search(r"contested|reading", E["title"] + " " + q[:600]):
            st = E["fields"].get("Status", (0, ""))
            hits.append((eid, E["line"], E["title"][:110], st[1][:140]))
    for h in hits:
        out.w("    OIR", h[0], "line", h[1], "|", h[2], "| Status:", h[3])
    if not hits:
        out.w("    OIR: no entry found")
out.w("")
out.w("## F. Held items: Open Issues Register entries naming XF-61 or LC-25 in their title")
for eid, E in sorted(entries.items()):
    if "XF-61" in E["title"] or "LC-25" in E["title"]:
        st = E["fields"].get("Status", (0, ""))
        out.w(eid, "line", E["line"], "|", E["title"], "| Status:", st[1][:200])
out.w("")
out.w("## G. AUDIT section 1.6 (the KNOWN DEFECT rule): lines")
s16, e16 = lib.section_range(A, "### 1.6 ")
out.w("section 1.6 runs from line", s16 + 1, "to", e16)
out.close()
print("done")
