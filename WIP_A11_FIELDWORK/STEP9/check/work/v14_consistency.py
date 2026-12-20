#!/usr/bin/env python3
"""C14 Consistency across registers (step9-checker's own script, written before reading the drafting helper's C14
section; its heading line was seen when its C13 section was read, and the subject of its S9-D04 is known from its list
of items).

Sources (35a0516): the A11 parts of the Audit Findings Register (header, treatment decisions, findings table, counts),
the Open Issues Register (Source, Discussion, summary table, entries) and the Topic Completion Register (entry A11).
A. Inventory: the items named in more than one of the three registers (records, questions and readings, Open Issues
   Register entries, deviation numbers), with the registers that name each.
B. Records: each record named in two or more registers, with each register's description: AFR row (status, batch,
   group, treatment, entries cited), AFR treatment-decision lines (batch, group, role), OIR summary rows naming it
   (entry, kind, batch, status), TCR mentions. Checks: B1 one batch per ISSUE record in the AFR (row, treatment cell,
   decision lines); B2 each OIR question or reading entry naming an ISSUE record is in that record's batch; B3 every
   "treatment of <IDs>: T1, agreed" of the OIR against the AFR status and treatment; B4 the UNKNOWN records' "no
   treatment" in all three; B5 the OIR entries that the AFR row cites against the OIR entries that name the record.
C. Questions and readings (OIR A11-06 to A11-61): each mention in the AFR and the TCR with the kind word attached to it
   (intent, recall, confirmation) and its batch, against the OIR entry's kind and batch.
D. OIR entries cited in the AFR (rows, decision lines) and the TCR: the batch of the citing place against the entry's
   batch; "answered OPEN" against the entry's status.
E. Readings R-1 to R-5 with their records, and the deviation numbers C-19 to C-39, in each register.
F. Every difference found.
Output: raw/V14_consistency.txt.
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

OUT = []
DIFFS = []


def w(s=""):
    OUT.append(s)


def diff(s):
    DIFFS.append(s)


PART_BATCHES = {"AU1": ["B01", "B02"], "AU2": ["B03", "B04", "B05"], "AU3": ["B06", "B07", "B08"],
                "AU4": ["B09", "B10", "B11", "B12"], "AU5": ["B13", "B14", "B15"],
                "AU6": ["B16", "B17", "B18", "B19"], "AU7": ["B20", "B21"]}
BATCH_PART = {b: p for p, bs in PART_BATCHES.items() for b in bs}
KIND_RX = re.compile(r"\b(intent|recall|confirmation) questions?\b|\b(contested KNOWN DEFECT readings?)\b")


def strip_parens(s):
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"\([^()]*\)", "", s)
    return s


def kind_at(text, a, b):
    """The kind word attached to a mention at text[a:b]: from an apposition or parenthesis right after it, else from the
    clause before it (parenthetical groups removed)."""
    after = text[b:b + 160]
    m = re.match(r"^\s*(?:\(([^()]*)\)|, an? (intent|recall|confirmation) question\b)", after)
    if m:
        if m.group(2):
            return m.group(2), "after"
        mm = re.search(r"\ban? (intent|recall|confirmation) question\b", m.group(1) or "")
        if mm:
            return mm.group(1), "after (parenthesis)"
    before = text[max(0, a - 260):a]
    cut = max(before.rfind(";"), before.rfind(". "), before.rfind(": "))
    if cut >= 0 and not re.search(r"(?:questions?|labelled|readings?)\s*:\s*$", before[:cut + 2]):
        before = before[cut + 1:]
    before = strip_parens(before)
    ks = list(KIND_RX.finditer(before))
    if ks:
        k = ks[-1]
        return ("reading" if k.group(2) else k.group(1)), "before"
    return "-", "-"


def ctx(t, a, b, n1=90, n2=90):
    return lib.norm(t[max(0, a - n1):a]) + " [" + t[a:b] + "] " + lib.norm(t[b:b + n2])


def main():
    afr = lib.lines(lib.AFR)
    rows, f0, f1 = lib.afr_a11_rows(afr)
    a0, a1 = lib.section_bounds(afr, "## A11 — ")
    d0 = next(i for i in range(a0, a1) if afr[i - 1].startswith("### A11 treatment decisions"))
    oir = lib.lines(lib.OIR)
    ent, summ, (o0, o1) = lib.oir_a11_entries(oir)
    tcr = lib.lines(lib.TCR)
    t0, t1 = lib.section_bounds(tcr, "## A11 — ")
    als = lib.lines(lib.AUDIT)
    _s, _subs, blocks, mrows = lib.audit_structure(als)
    result = {b.id: lib.result_word(b) for b in blocks if b.part}
    for rid, _ln, _c, _sb in mrows:
        result[rid] = "MATCH"

    # ---------------------------------------------------------------- OIR summary rows
    okind, obatch, ostatus, orecs = {}, {}, {}, {}
    oprim = {}
    for k, (ln, c) in summ.items():
        a = c[1]
        okind[k] = ("routing" if "routing question" in a else "intent" if "intent question" in a else
                    "confirmation" if "confirmation question" in a else "reading" if "contested KNOWN DEFECT reading"
                    in a else "recall" if "recall question" in a else "records" if a.startswith("Records observation")
                    else "row154" if a.startswith("AUDIT 15.4 row") else "deviations" if "process deviations" in a
                    else "control" if "stronger control" in a else "other")
        mb = re.search(r"batch (B\d\d)", c[2])
        obatch[k] = mb.group(1) if mb else "-"
        ostatus[k] = c[3]
        mr = re.search(r"records?: (.*)$", a)
        orecs[k] = re.findall(r"\b[A-Z]{2}-\d{2}\b", mr.group(1)) if mr else []
        mp = re.match(r"^AUDIT (?:intent|confirmation|recall) question (\S+)|^AUDIT contested KNOWN DEFECT reading "
                      r"(R-\d)", a)
        if mp:
            oprim[k] = mp.group(1) or mp.group(2)

    # ---------------------------------------------------------------- AFR rows
    arow = {}
    for ln, c in rows:
        raised, treat, status = c[12], c[13], c[14]
        bs = sorted(set(re.findall(r"batch (B\d\d)", raised + " " + treat)))
        gs = sorted(set(re.findall(r"group (B\d\d-TG\d+)", raised + " " + treat)))
        tr = re.search(r"\b(T[1-4])\b", treat)
        arow[c[0]] = {"line": ln, "status": status, "batches": bs, "groups": gs, "T": tr.group(1) if tr else "-",
                      "entries": sorted(set(re.findall(r"\bA11-\d\d\b", raised + " " + treat))), "raised": raised}

    # ---------------------------------------------------------------- AFR treatment-decision lines
    dec = []   # (line, batch context, group, text)
    cur_b, cur_p = None, None
    for i in range(d0 + 1, f0):
        t = afr[i - 1]
        mb = re.match(r"^Batch (B\d\d) of A11's issue discussion", t)
        mp = re.match(r"^Part (AU\d) of A11's issue discussion", t)
        if mb:
            cur_b, cur_p = mb.group(1), None
        elif mp:
            cur_b, cur_p = None, mp.group(1)
        if not t.strip():
            continue
        g = re.search(r"\bgroup (B\d\d-TG\d+)\b|^- \*\*Group (B\d\d-TG\d+)\b", t)
        grp = (g.group(1) or g.group(2)) if g else None
        bctx = grp[:3] if grp else (cur_b or (",".join(PART_BATCHES[cur_p]) if cur_p else None))
        dec.append((i, bctx, grp, t))
    dec_role = collections.defaultdict(list)   # record -> [(line, batch, group, role)]
    for i, bctx, grp, t in dec:
        head = re.match(r"^- \*\*((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2}) \(item \d+; group (B\d\d-TG\d+)", t)
        gh = re.match(r"^- \*\*Group (B\d\d-TG\d+) — .*?\((\d+) findings?: ([^)]*)\)", t)
        lst = re.match(r"^Batch (B\d\d) of A11's issue discussion \([^;]*?;(?: [^;]*?;)?\s*(\d+) ISSUE findings?, ([^;]*?)"
                       r",? in (\w+) treatment groups?", t)
        findings = {}
        if head:
            findings[head.group(1)] = "finding line (group %s)" % head.group(2)
        if gh:
            for x in re.findall(r"\b[A-Z]{2}-\d{2}\b", gh.group(3)):
                findings[x] = "group line (group %s)" % gh.group(1)
        if lst:
            for x in re.findall(r"\b[A-Z]{2}-\d{2}\b", lst.group(3)):
                findings.setdefault(x, "batch list (%s)" % lst.group(1))
        for x in sorted(set(lib.ID_RE.findall(t) and [m.group(0) for m in lib.ID_RE.finditer(t)])):
            dec_role[x].append((i, bctx, grp, findings.get(x, "other mention")))

    # ---------------------------------------------------------------- TCR mentions
    tment = collections.defaultdict(list)
    for i in range(t0, t1 + 1):
        t = tcr[i - 1]
        for m in lib.ID_RE.finditer(t):
            bb = re.findall(r"batch (B\d\d)", t[max(0, m.start() - 600):m.start()])
            tment[m.group(0)].append((i, bb[-1] if bb else "-", ctx(t, m.start(), m.end(), 70, 60)))

    # ---------------------------------------------------------------- A. inventory
    oir_text_ids = collections.defaultdict(set)
    for k, (ln, c) in summ.items():
        for x in lib.ID_RE.finditer(" ".join(c)):
            oir_text_ids[x.group(0)].add(k)
    for k, e in ent.items():
        for _f, (ln, v) in e["fields"].items():
            for x in lib.ID_RE.finditer(v):
                oir_text_ids[x.group(0)].add(k)
    oir_other = set()
    for i in range(o0, o1 + 1):
        if oir[i - 1].startswith("**"):
            for x in lib.ID_RE.finditer(oir[i - 1]):
                oir_other.add(x.group(0))
    afr_ids = set(arow) | set(dec_role)
    for i in range(a0, d0):
        for x in lib.ID_RE.finditer(afr[i - 1]):
            afr_ids.add(x.group(0))
    oir_ids = set(oir_text_ids) | oir_other
    tcr_ids = set(tment)
    allids = sorted(afr_ids | oir_ids | tcr_ids)
    multi = [x for x in allids if (x in afr_ids) + (x in oir_ids) + (x in tcr_ids) >= 2]
    w("V14 — C14 consistency across registers (step9-checker, own script, 35a0516)")
    w("")
    w("A. INVENTORY")
    w("  record IDs named: AFR %d, OIR %d, TCR %d; in two or more registers: %d (all three: %d)" % (
        len(afr_ids), len(oir_ids), len(tcr_ids), len(multi),
        sum(1 for x in multi if x in afr_ids and x in oir_ids and x in tcr_ids)))
    w("  by result (in two or more): %s" % dict(collections.Counter(result.get(x, "not an A11 record") for x in multi)))
    only = collections.Counter(("AFR" if x in afr_ids else "") + ("+OIR" if x in oir_ids else "") +
                               ("+TCR" if x in tcr_ids else "") for x in allids)
    w("  record IDs by registers naming them: %s" % ", ".join("%s %d" % (k.strip("+"), v) for k, v in sorted(only.items())))

    # ---------------------------------------------------------------- B. records
    w("")
    w("B. RECORDS NAMED IN TWO OR MORE REGISTERS (one block per record)")
    b1 = b2 = b3 = b4 = b5 = 0
    for x in multi:
        res = result.get(x, "not an A11 record")
        r = arow.get(x)
        w("  %s (%s)" % (x, res))
        if r:
            w("    AFR row L%d: status %s; batch %s; group %s; treatment %s; entries cited %s" % (
                r["line"], r["status"], "/".join(r["batches"]) or "-", "/".join(r["groups"]) or "-", r["T"],
                ", ".join(r["entries"]) or "-"))
        else:
            w("    AFR row: none")
        dl = dec_role.get(x, [])
        roles = [d for d in dl if d[3] != "other mention"]
        w("    AFR decision lines: %d (as a finding: %s; other mentions at %s)" % (
            len(dl), "; ".join("L%d %s batch %s" % (d[0], d[3], d[1]) for d in roles) or "none",
            ", ".join("L%d" % d[0] for d in dl if d[3] == "other mention") or "none"))
        oe = sorted(k for k in summ if x in orecs[k])
        oe_any = sorted(oir_text_ids.get(x, set()) - set(oe))
        w("    OIR summary rows naming it as a record: %s" % ("; ".join("%s %s %s [%s]" % (
            k, okind[k], obatch[k], lib.norm(ostatus[k])[:70]) for k in oe) or "none"))
        if oe_any:
            w("    OIR other mentions (entries' fields or summary text): %s" % ", ".join(oe_any))
        for (i, bb, c) in tment.get(x, []):
            w("    TCR L%d (batch before it: %s): %s" % (i, bb, c))
        # B1
        if res == "ISSUE" and r:
            fb = sorted(set(d[1] for d in roles if d[1] and "," not in d[1]))
            allb = sorted(set(r["batches"]) | set(fb))
            if len(allb) != 1:
                b1 += 1
                diff("B1 %s: batches in the AFR differ: row %s, decision lines %s" % (x, r["batches"], fb))
        # B2
        if res == "ISSUE" and r:
            for k in oe:
                if okind[k] in ("intent", "confirmation", "recall", "reading") and r["batches"] and \
                        obatch[k] not in r["batches"]:
                    b2 += 1
                    diff("B2 %s: OIR %s (%s, batch %s) names it; its AFR batch is %s" % (
                        x, k, okind[k], obatch[k], "/".join(r["batches"])))
        # B5
        if r:
            qe = set(k for k in oe if okind[k] in ("intent", "confirmation", "recall", "reading"))
            if set(r["entries"]) != qe:
                b5 += 1
                diff("B5 %s: OIR question or reading entries cited by its AFR row %s; OIR question or reading entries "
                     "naming it as a record %s" % (x, sorted(r["entries"]) or "none", sorted(qe) or "none"))
    # B3
    w("")
    w("B3. 'treatment of <IDs>: T1, agreed' IN THE OIR SUMMARY ROWS AND ENTRIES, AGAINST THE AFR")
    n3 = 0
    texts = [(k, "summary", " ".join(c)) for k, (ln, c) in summ.items()] + \
            [(k, f, v) for k, e in ent.items() for f, (ln, v) in e["fields"].items()]
    for k, f, v in sorted(texts):
        for m in re.finditer(r"treatments? of ([A-Z]{2}-\d{2}(?:(?:, | and )[A-Z]{2}-\d{2})*): (T\d), agreed", v):
            for x in re.findall(r"[A-Z]{2}-\d{2}", m.group(1)):
                n3 += 1
                r = arow.get(x)
                ok = r and r["status"] == "AGREED" and r["T"] == m.group(2)
                if not ok:
                    b3 += 1
                    diff("B3 %s %s: 'treatment of %s: %s, agreed'; AFR: %s" % (
                        k, f, x, m.group(2), ("status %s, %s" % (r["status"], r["T"])) if r else "no row"))
    w("  statements checked (record by record): %d; differences: %d" % (n3, b3))
    # B4
    w("")
    w("B4. THE UNKNOWN / NOT ESTABLISHED RECORDS")
    for x in sorted(k for k, v in result.items() if v == "UNKNOWN"):
        r = arow.get(x)
        oe = sorted(k for k in summ if x in orecs[k])
        osay = sorted(set(re.sub(r"\s+", " ", m.group(0)) for k in oe for m in re.finditer(
            r"%s(?: \(|: )UNKNOWN / NOT ESTABLISHED[;,][^|)]*" % x, " ".join(summ[k][1]))))
        tsay = sorted(set(m.group(0) for (i, bb, c) in tment.get(x, []) for m in re.finditer(
            r"(?:stays UNKNOWN / NOT ESTABLISHED[^;)]*|with no treatment|no treatment)", c)))
        w("  %s: AFR %s | OIR %s: %s | TCR: %s" % (x, r["status"] if r else "no row", ", ".join(oe) or "none",
                                                 "; ".join(osay) or "-", "; ".join(tsay) or "-"))
        if r and r["status"] != "UNKNOWN / NOT ESTABLISHED (no treatment)":
            b4 += 1
            diff("B4 %s: AFR status %s" % (x, r["status"]))
        for s in osay:
            if "no treatment" not in s:
                b4 += 1
                diff("B4 %s: OIR says %s" % (x, s))
    w("")
    w("B. CHECKS: B1 batch in the AFR %d differences; B2 question entry batch %d; B3 'treatment of' %d; B4 UNKNOWN %d;"
      " B5 entries cited %d" % (b1, b2, b3, b4, b5))

    # ---------------------------------------------------------------- C. questions and readings
    w("")
    w("C. QUESTIONS AND READINGS (OIR A11-06 to A11-61): MENTIONS IN THE AFR AND THE TCR")
    places = []
    for i in range(a0, a1 + 1):
        t = afr[i - 1]
        if i >= f0 and i in [ln for ln, _c in rows]:
            c = lib.split_row(t)
            places.append(("AFR", i, "row %s" % c[0], c[12] + " | " + c[13], arow[c[0]]["batches"]))
        elif i < f0:
            dd = [d for d in dec if d[0] == i]
            bctx = dd[0][1].split(",") if dd and dd[0][1] else []
            places.append(("AFR", i, "line", t, bctx))
    for i in range(t0, t1 + 1):
        places.append(("TCR", i, "line", tcr[i - 1], None))
    nq = collections.Counter()
    for k in sorted(oprim):
        q = oprim[k]
        if okind[k] == "reading":
            rx = r"(?<![\w-])%s\b" % re.escape(q)
        elif re.fullmatch(r"Q-0\d[ab]?", q):
            rx = r"(?<![\w-])%s(?![\w-])" % re.escape(q)
        else:
            rx = r"(?<![\w-])%s(?![\w-])" % re.escape(q)
        ms = []
        for reg, i, what, t, bctx in places:
            for m in re.finditer(rx, t):
                pre = t[max(0, m.start() - 60):m.start()]
                if re.fullmatch(r"Q-0\d[ab]?", q):
                    if re.search(r"AU7|section 11\.8|AU1's recall", pre) and k != "A11-57":
                        continue
                kd, how = kind_at(t, m.start(), m.end())
                if reg == "TCR":
                    bb = re.findall(r"batch (B\d\d)", t[max(0, m.start() - 600):m.start()])
                    bc = [bb[-1]] if bb else []
                else:
                    bc = bctx or []
                ms.append((reg, i, what, kd, how, bc, ctx(t, m.start(), m.end(), 60, 40)))
        w("  %s %s: OIR kind %s, batch %s, records %s; mentions %d" % (k, q, okind[k], obatch[k],
                                                                      ", ".join(orecs[k]) or "-", len(ms)))
        for reg, i, what, kd, how, bc, c in ms:
            nq[reg] += 1
            flag = ""
            okk = "reading" if okind[k] == "reading" else okind[k]
            if kd not in ("-", okk):
                flag += " KIND DIFFERS"
                diff("C %s %s: OIR kind %s; %s L%d %s says %s (%s)" % (k, q, okind[k], reg, i, what, kd, c))
            if bc and obatch[k] not in bc and not (k == "A11-57" and reg == "AFR" and "row FP-16" in what):
                flag += " BATCH DIFFERS"
                diff("C %s %s: OIR batch %s; %s L%d %s in batch context %s (%s)" % (
                    k, q, obatch[k], reg, i, what, "/".join(bc), c))
            w("    %s L%d %s | kind %s (%s) | batch context %s |%s %s" % (reg, i, what, kd, how, "/".join(bc) or "-",
                                                                         flag, c))
    w("  mentions: %s" % dict(nq))

    # ---------------------------------------------------------------- D. OIR entries cited
    w("")
    w("D. OIR ENTRIES CITED IN THE AFR AND THE TCR (single IDs and ranges): BATCH OF THE CITING PLACE, STATUS WORDS")
    nd = 0
    for reg, i, what, t, bctx in places:
        for m in re.finditer(r"\bA11-(\d\d)(?: to A11-(\d\d))?\b", t):
            lo, hi = int(m.group(1)), int(m.group(2) or m.group(1))
            ids = ["A11-%02d" % n for n in range(lo, hi + 1)]
            if reg == "TCR":
                win = t[max(0, m.start() - 700):m.end() + 200]
                bb = re.findall(r"batch(?:es)? ((?:B\d\d(?:, | and )?)+)", win[:700 + (m.end() - m.start()) + 200])
                pp = re.findall(r"part (AU\d)", t[max(0, m.start() - 700):m.start()])
                after = t[m.end():m.end() + 200]
                ba = re.match(r"^ \((?:step 8, )?(?:part (AU\d), )?batch(?:es)? ((?:B\d\d(?:, | and )?)+)", after)
                if ba:
                    bc = re.findall(r"B\d\d", ba.group(2))
                elif pp:
                    bc = PART_BATCHES[pp[-1]]
                else:
                    bc = []
            else:
                bc = bctx or []
            nd += 1
            bad = [x for x in ids if x in obatch and bc and obatch[x] not in bc and okind.get(x) not in ("records",)]
            opn = re.search(r"answered OPEN", t[max(0, m.start() - 160):m.end() + 40])
            notopen = [x for x in ids if opn and x in ostatus and "OPEN" not in ostatus[x]]
            if bad and reg == "AFR" and "B22" not in "".join(bc):
                diff("D %s L%d %s: cites %s in batch context %s; OIR batches %s" % (
                    reg, i, what, m.group(0), "/".join(bc), ", ".join("%s %s" % (x, obatch[x]) for x in bad)))
            if notopen:
                diff("D %s L%d: cites %s as answered OPEN; OIR status of %s does not say OPEN" % (
                    reg, i, m.group(0), ", ".join(notopen)))
            if bad or notopen:
                w("  %s L%d %s: %s | context batches %s | OIR %s%s" % (
                    reg, i, what, m.group(0), "/".join(bc) or "-", ", ".join("%s %s" % (x, obatch.get(x, "?"))
                                                                             for x in ids), " | CHECK" if bad else ""))
    w("  citations read: %d (only those outside their batch context or not OPEN are printed above; TCR citations "
      "outside the context are printed for reading, not counted as differences unless listed in F)" % nd)

    # ---------------------------------------------------------------- E. readings and deviation numbers
    w("")
    w("E. READINGS R-1 TO R-5 WITH THEIR RECORDS; DEVIATION NUMBERS C-19 TO C-39")
    rrec = {oprim[k]: orecs[k] for k in oprim if okind[k] == "reading"}
    for rd in sorted(rrec):
        found = []
        for reg, i, what, t, bctx in places + [("OIR", i, "line", oir[i - 1], None) for i in range(o0, o1 + 1)]:
            for m in re.finditer(r"(?<![\w-])%s(?: of| \(|, )\s*([A-Z]{2}-\d{2})" % re.escape(rd), t):
                found.append((reg, i, m.group(1)))
        recs = sorted(set(x for _r, _i, x in found))
        w("  %s: OIR records %s; named with %s in: %s" % (rd, ", ".join(rrec[rd]), ", ".join(recs) or "-",
                                                         ", ".join("%s L%d" % (r_, i_) for r_, i_, _x in found)))
        if recs and recs != sorted(rrec[rd]):
            diff("E %s: OIR records %s; the registers pair it with %s" % (rd, rrec[rd], recs))
    for rng, ek in (("C-19 to C-37", "A11-82"), ("C-38 and C-39", "A11-84")):
        st = ostatus.get(ek, "")
        places_c = []
        for reg, i, what, t, bctx in places:
            for m in re.finditer(re.escape(rng), t):
                tail = t[m.end():m.end() + 140]
                places_c.append("%s L%d%s" % (reg, i, " (neither accepted nor rejected)" if "neither accepted nor "
                                                                                          "rejected" in tail else ""))
        w("  %s: OIR %s status: %s | other places: %s" % (rng, ek, lib.norm(st)[:150], "; ".join(places_c) or "none"))

    # ---------------------------------------------------------------- F
    w("")
    w("F. DIFFERENCES FOUND: %d" % len(DIFFS))
    for d in DIFFS:
        w("  " + d)
    lib.write_raw("V14_consistency.txt", OUT)


if __name__ == "__main__":
    main()
