#!/usr/bin/env python3
"""C3 (step9-checker): KNOWN DEFECT and severity words.
The reading is set from the AUDIT's own text: 14.2's rule (AUDIT line 12764) and 1.6 (lines 52 to 56).
For each of the 212 record blocks: the KNOWN DEFECT class of its "Result and classification" field and the
"latent" / "minor" uses of its "Severity or impact" field (draft wording and assembly markers removed, as 14 says
the tests do). Compared per part with the 14.2 table; contested readings against the registers.
Output: check/raw/V03_severity.txt."""
import os
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

out = []
P = out.append
als = lib.lines(lib.AUDIT)
_, _, blocks, _ = lib.audit_structure(als)


def clean(t):
    return lib.norm(lib.strip_markers(lib.strip_draft(t or "")))


def kd_sentences(t):
    """Sentences / clauses of the result field that carry the KNOWN DEFECT reading."""
    i = t.find("KNOWN DEFECT")
    return t[i:] if i >= 0 else ""


# ---------------------------------------------------------------- KNOWN DEFECT class (14.2 rule)
NOTCONS = re.compile(r"KNOWN DEFECT[^.;]{0,40}?not considered|not considered[^.;]{0,20}KNOWN DEFECT|"
                     r"\b[Nn]ot considered[:,] \(a\) fails")
CONTESTED_KD = re.compile(r"(?<!not )(?<!Not )\bcontested")
D_CONTESTED = re.compile(r"\(d\)[^;.]{0,30}?(?<!not )contested")
FAIL_OTHER = re.compile(r"\((a|b|c)\)[^;]{0,20}?(fails|not established)")
GIVEN = re.compile(r"KNOWN DEFECT \(provisional\)")
OTHER_TOPIC = re.compile(r"\bA\d\d [A-Z]{2}-\d{2}'s $")


def kd_class(t):
    """Return (class, reason) for a cleaned result field text."""
    if NOTCONS.search(t):
        return "not considered", NOTCONS.search(t).group(0)
    if "KNOWN DEFECT" not in t:
        return "not stated", "no 'KNOWN DEFECT' and no 'not considered' in the field"
    k = kd_sentences(t)
    m = CONTESTED_KD.search(k)
    if m and ("KNOWN DEFECT" in k[max(0, m.start() - 80):m.end() + 60]):
        return "contested", k[max(0, m.start() - 60):m.end() + 20]
    if D_CONTESTED.search(k) and not FAIL_OTHER.search(k):
        return "contested", "(d) contested; no other condition fails or is not established"
    for g in GIVEN.finditer(t):
        if not OTHER_TOPIC.search(t[max(0, g.start() - 20):g.start()]):
            return "given", t[max(0, g.start() - 80):g.end() + 40]
    return "considered, not given", "otherwise (the field considers the conditions)"


def negated(st, m):
    """A use of 'latent' / 'minor' that the field itself negates or only mentions (14.2: 'not minor', '"minor" not
    used', 'not latent', 'no severity word'; the fields' own further forms: 'no latent word', 'no "latent" word',
    '"minor" not given', '"minor" is not given', 'the severity word "minor" is not used', '"latent" is not supported',
    '... latent kinds')."""
    pre = st[max(0, m.start() - 14):m.start()]
    post = st[m.end():m.end() + 24]
    if re.search(r"\b(not|no|nor|neither)\s+[\"“]?$", pre, re.I):
        return "preceded by not/no/nor/neither"
    if re.match(r"[\"”]?\s+(is\s+)?not\s+(used|given|supported)", post):
        return "followed by 'not used / not given / not supported'"
    if re.match(r"[\"”]?\s+(word|kinds)\b", post):
        return "a mention of the word ('... word' / '... kinds')"
    return ""


rows = []
for b in blocks:
    _, rtxt = b.field("Result and classification")
    _, stxt = b.field("Severity or impact")
    rt = clean(rtxt)
    st = clean(stxt)
    cls, why = kd_class(rt)
    # severity words
    uses = []
    for m in re.finditer(r"\b(latent|minor)\b", st, re.I):
        w = m.group(1).lower()
        neg = negated(st, m)
        uses.append((w, neg, st[max(0, m.start() - 40):m.end() + 30]))
    lat = any(w == "latent" and not n for w, n, _ in uses)
    mino = any(w == "minor" and not n for w, n, _ in uses)
    rows.append({"b": b, "cls": cls, "why": why, "uses": uses, "latent": lat, "minor": mino,
                 "res": lib.result_word(b), "kd": kd_sentences(rt)[:260], "sev": st[:200]})

P("V03 C3 - KNOWN DEFECT and severity words (step9-checker)")
P("Reading (set from the AUDIT's own text, 14.2 at line 12764): given = the field gives 'KNOWN DEFECT (provisional)'"
  " for the record itself; contested = the KNOWN DEFECT itself called contested, or (d) contested while no other "
  "condition fails or is not established; not considered = the field says so ((a) fails); considered, not given = "
  "otherwise where the field considers the conditions; not stated = no KNOWN DEFECT wording in the result field. "
  "Severity: a non-negated 'latent' / 'minor' in the Severity or impact field ('not minor', '\"minor\" not used', "
  "'not latent' not counted). Draft wording and assembly markers removed first (14, line 12735).")
P("")
P("== A. Every block: ID | part | place | result | KD class | latent | minor | KD wording (opening) || severity uses ==")
for r in rows:
    b = r["b"]
    P("%s | %s | %s | %s | %s | %s | %s | %s || %s" % (
        b.id, b.part, b.sub, r["res"], r["cls"], "latent" if r["latent"] else "-", "minor" if r["minor"] else "-",
        r["kd"][:200], "; ".join("%s%s: ...%s..." % (w, " (negated)" if n else "", c) for w, n, c in r["uses"])))

# ---------------------------------------------------------------- B. per part against 14.2
s142 = [i for i, l in enumerate(als, 1) if l.startswith("### 14.2 ")][0]
t142 = {}
for i in range(s142, s142 + 20):
    c = lib.split_row(als[i - 1]) if als[i - 1].startswith("| AU") or als[i - 1].startswith("| Total") else None
    if c:
        t142[c[0]] = (c, i)


def ids_in(cell):
    return sorted(lib.ID_RE.findall(cell) and ["%s-%s" % x for x in lib.ID_RE.findall(cell)])


def num_in(cell):
    m = re.match(r"^(\d+)", cell)
    return int(m.group(1)) if m else len(ids_in(cell))


P("")
P("== B. Per part against the 14.2 table (AUDIT lines %d to %d) ==" % (min(v[1] for v in t142.values()),
                                                                     max(v[1] for v in t142.values())))
classes = ["given", "contested", "considered, not given", "not considered", "not stated"]
tot = Counter()
alleq = True
for part in lib.PART_ORDER:
    rs = [r for r in rows if r["b"].part == part]
    c142, ln = t142[part]
    mine = {k: sorted(r["b"].id for r in rs if r["cls"] == k) for k in classes}
    lat = sorted(r["b"].id for r in rs if r["latent"])
    mi = sorted(r["b"].id for r in rs if r["minor"])
    for k in classes:
        tot[k] += len(mine[k])
    tot["latent"] += len(lat)
    tot["minor"] += len(mi)
    tot["blocks"] += len(rs)
    st = {"given": num_in(c142[1]), "contested": ids_in(c142[2]), "considered, not given": num_in(c142[3]),
          "not considered": num_in(c142[4]), "not stated": ids_in(c142[5]), "latent": ids_in(c142[6]),
          "minor": ids_in(c142[7])}
    eq = {"given": len(mine["given"]) == st["given"], "contested": mine["contested"] == st["contested"],
          "considered": len(mine["considered, not given"]) == st["considered, not given"],
          "not considered": len(mine["not considered"]) == st["not considered"],
          "not stated": mine["not stated"] == st["not stated"], "latent": lat == st["latent"],
          "minor": mi == st["minor"]}
    alleq = alleq and all(eq.values())
    P("%s (14.2 line %d): blocks %d (%s) | given %d/%d | contested %s/%s | considered %d/%d | not considered %d/%d | "
      "not stated %s/%s | latent %d/%d | minor %d/%d | %s" % (
          part, ln, len(rs), dict(Counter(r["res"] for r in rs)), len(mine["given"]), st["given"],
          mine["contested"], st["contested"], len(mine["considered, not given"]), st["considered, not given"],
          len(mine["not considered"]), st["not considered"], mine["not stated"], st["not stated"], len(lat),
          len(st["latent"]), len(mi), len(st["minor"]),
          "ALL EQUAL" if all(eq.values()) else "DIFFERENT: " + ", ".join(k for k, v in eq.items() if not v)))
    if lat != st["latent"]:
        P("   latent only in 14.2: %s; only in my reading: %s" % (sorted(set(st["latent"]) - set(lat)),
                                                                 sorted(set(lat) - set(st["latent"]))))
    if mi != st["minor"]:
        P("   minor only in 14.2: %s; only in my reading: %s" % (sorted(set(st["minor"]) - set(mi)),
                                                                sorted(set(mi) - set(st["minor"]))))
    P("   considered, not given: %s" % ", ".join(mine["considered, not given"]))
    P("   not considered: %s" % ", ".join(mine["not considered"]))
P("Totals: blocks %d; given %d; contested %d; considered, not given %d; not considered %d; not stated %d; "
  "latent %d; minor %d (14.2 Total row: %s)" % (
      tot["blocks"], tot["given"], tot["contested"], tot["considered, not given"], tot["not considered"],
      tot["not stated"], tot["latent"], tot["minor"], " | ".join(t142["Total"][0][1:])))
P("blocks by result in each class: %s" % {k: dict(Counter(r["res"] for r in rows if r["cls"] == k)) for k in classes})
P("the MATCH blocks: %s" % "; ".join("%s %s latent=%s minor=%s" % (r["b"].id, r["cls"], r["latent"], r["minor"])
                                     for r in rows if r["res"] == "MATCH"))

# ---------------------------------------------------------------- C. the held items and the contested readings
P("")
P("== C. Held items XF-61 and LC-25 (B22 items B4, B5) and the contested readings in the registers ==")
for rid in ("XF-61", "LC-25"):
    r = [x for x in rows if x["b"].id == rid][0]
    ln, _ = r["b"].field("Severity or impact")
    P("%s Severity or impact (AUDIT L%s): %s" % (rid, ln, r["sev"]))
    P("   latent/minor uses: %s" % (r["uses"] or "none"))
oe, osum, _ = lib.oir_a11_entries()
for eid in ("A11-72", "A11-73", "A11-16", "A11-17", "A11-36", "A11-44", "A11-45"):
    e = oe[eid]
    stt = e["fields"].get("Status", (None, ""))
    P("OIR %s (L%d) %s | Status L%s: %s | summary status: %s" % (eid, e["line"], e["title"][:110], stt[0],
                                                                stt[1][:160], osum.get(eid, (0, ["", "", "", ""]))[1][3][:120]))
rls = lib.lines(lib.AFR)
arows, _, _ = lib.afr_a11_rows(rls)
for ln, c in arows:
    if c[0] in ("RQ-06", "RQ-26", "XF-22", "GT-13", "GT-18"):
        m = re.search(r"[^.;]*contested[^.;]*", c[10])
        P("AFR %s L%d classification cell, contested clause: %s" % (c[0], ln, m.group(0).strip()[:200] if m else
                                                                    "(no 'contested' in the cell)"))
# ---------------------------------------------------------------- D. the drafting helper's three later readings
P("")
P("== D. The lines the drafting helper cites for the three readings it set after its first run (its results lines "
  "205-212; draft/work/c03_severity.py docstring lines 7-20) ==")
for n in (54, 56, 9991, 5805, 5806, 5807, 5808, 5809, 5810, 11490, 11491, 9794, 9934, 7590, 11630, 12764):
    P("AUDIT L%d: %s" % (n, als[n - 1][:400]))
by_id = {r["b"].id: r for r in rows}
for rid in ("SH-17", "SB-46", "LC-14", "SH-03", "SH-13", "XF-61", "LC-25"):
    r = by_id[rid]
    P("%s: my class %s (%s); latent %s; minor %s; severity uses: %s" % (
        rid, r["cls"], r["why"][:120], r["latent"], r["minor"],
        "; ".join("%s%s" % (w, " [%s]" % n if n else " [counted]") for w, n, _ in r["uses"]) or "none"))
# the drafting helper's per-record raw lines against mine
dl = open(lib.DRAFT + "/raw/C03_severity.txt", encoding="utf-8").read().split("\n")
dmap = {}
for l in dl:
    m = re.match(r"^((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2}) \| (AU\d) \| (\w+(?: / NOT ESTABLISHED)?) \| ([^|]+?) \| "
                 r"(latent|-) \| (minor|-) \|", l)
    if m:
        dmap[m.group(1)] = (m.group(4).strip(), m.group(5) == "latent", m.group(6) == "minor")
P("")
P("== E. Record by record against the drafting helper's raw/C03_severity.txt (class, latent, minor) ==")
P("its per-record lines: %d" % len(dmap))
nd = 0
for r in rows:
    d = dmap.get(r["b"].id)
    mine = (r["cls"], r["latent"], r["minor"])
    if d is None:
        P("%s: not in its raw file" % r["b"].id)
        nd += 1
    elif (d[0].replace("given?", "given"), d[1], d[2]) != mine:
        P("%s: its %s against mine %s" % (r["b"].id, d, mine))
        nd += 1
P("records with a different class, latent or minor: %d" % nd)
lib.write_raw("V03_severity.txt", out)
print("\n".join(out[-45:]))
