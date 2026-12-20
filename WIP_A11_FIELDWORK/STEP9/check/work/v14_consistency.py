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
   decision lines; the routing batch B00 set apart when an OIR routing entry names the record); B2 each OIR question or
   reading entry naming an ISSUE record is in that record's batch; B3 every "treatment of <IDs>: T1, agreed" of the OIR
   against the AFR status and treatment; B4 the UNKNOWN records' "no treatment" in all three; B5 the OIR routing,
   question and reading entries that the AFR row cites against the OIR entries of those kinds that name the record.
C. Questions and readings (OIR A11-06 to A11-61): each mention in the AFR and the TCR with the kind word attached to it
   (intent, recall, confirmation) and its batch, against the OIR entry's kind and batch. Mentions of another topic's
   question (A03 Q-06) and of part AU7's draft question numbers (Q-01 to Q-08 beside AU7-Q1 to AU7-Q8) are set apart.
C2. Every "intent / recall / confirmation question" phrase of the three registers that names records with a batch
   ("FP-16 in B20") or a question ID or a record after "on": against the OIR entries' kinds.
D. OIR entries cited in the AFR (rows, decision lines) and the TCR: the batch of the citing place against the entry's
   batch (a citation outside the batch is read with the records named just before it); "answered OPEN" against the
   entry's status. D2: each single citation of a routing entry (A11-01 to A11-05) with the STUDY item and
   sub-question named beside it, against the OIR summary row.
E. Readings R-1 to R-5 with their records, and the deviation numbers C-19 to C-39, in each register.
F. Every difference found.
G. Mentions and citations set apart, with the reason (read, not counted as differences).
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
APART = []


def w(s=""):
    OUT.append(s)


def diff(s):
    DIFFS.append(s)


def apart(s):
    APART.append(s)


PART_BATCHES = {"AU1": ["B01", "B02"], "AU2": ["B03", "B04", "B05"], "AU3": ["B06", "B07", "B08"],
                "AU4": ["B09", "B10", "B11", "B12"], "AU5": ["B13", "B14", "B15"],
                "AU6": ["B16", "B17", "B18", "B19"], "AU7": ["B20", "B21"]}
BATCH_PART = {b: p for p, bs in PART_BATCHES.items() for b in bs}
KIND_RX = re.compile(r"\b(intent|recall|confirmation) questions?\b|\b(contested KNOWN DEFECT readings?)\b")
QKINDS = ("intent", "confirmation", "recall", "reading")
REC_RX = re.compile(r"\b(?:FP|RQ|SB|XF|GT|SH|LC)-\d{2}\b")


def strip_parens(s):
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"\([^()]*\)", "", s)
    return s


def kind_at(text, a, b):
    """The kind word attached to a mention at text[a:b]: from an apposition or parenthesis right after it, else from the
    clause before it (parenthetical groups removed). A kind word in apposition to another question ID ("Q3a, a
    confirmation question, and Q3b") belongs to that ID and is not attached to the mention."""
    after = text[b:b + 160]
    m = re.match(r"^\s*(?:\(([^()]*)\)|,? an? (intent|recall|confirmation) question\b)", after)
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
        if re.search(r"\b(?:Q[\w-]*\d[\w-]*|R-\d)\s*,?\s+an?\s+$", before[:k.start()]):
            return "-", "kind word in apposition to another ID"
        return ("reading" if k.group(2) else k.group(1)), "before"
    return "-", "-"


def ctx(t, a, b, n1=90, n2=90):
    return lib.norm(t[max(0, a - n1):a]) + " [" + t[a:b] + "] " + lib.norm(t[b:b + n2])


def ctx_s(t, a, b, n1=110, n2=50):
    """Context that starts no earlier than the sentence holding the mention."""
    s0 = max(a - n1, t.rfind(". ", 0, a) + 2, 0)
    return lib.norm(t[s0:a]) + " [" + t[a:b] + "] " + lib.norm(t[b:b + n2])


def tcr_batches(t, pos):
    """Batch context of a TCR position: the later of the last "batch Bnn" and the last "part AUn" (not "part AUn's")
    before it."""
    win = t[max(0, pos - 600):pos]
    cands = [(mm.start(), [mm.group(1)]) for mm in re.finditer(r"\bbatch (B\d\d)\b", win)] + \
            [(mm.start(), PART_BATCHES[mm.group(1)]) for mm in re.finditer(r"\bpart (AU\d)\b(?!')", win)]
    return max(cands)[1] if cands else []


STUDY_OF = {"A11-01": ("P7-S129", ""), "A11-02": ("P7-S130", ""), "A11-03": ("P7-S132", "1"),
            "A11-04": ("P7-S132", "2"), "A11-05": ("P7-S132", "3")}
ORD = {"first": "1", "second": "2", "third": "3"}


def study_named(t, a, b):
    """The STUDY item (and sub-question) that the text names for a routing-entry citation at t[a:b]: in a parenthesis
    right after it, else just before it; None if it names none."""
    m = re.match(r"^\s*\((?:batch B00, )?(P7-S\d+)(?: (SQ(\d))|'s (first|second|third) sub-question)?", t[b:b + 70])
    if not m:
        m = re.match(r"^\s*\((?:batch B00, )?P7-S132's (first|second|third) sub-question", t[b:b + 70])
        if m:
            return "P7-S132", ORD[m.group(1)], "after"
    if m:
        return m.group(1), m.group(3) or ORD.get(m.group(4) or "", ""), "after"
    before = t[max(0, a - 160):a]
    ms = list(re.finditer(r"(P7-S\d+)(?: SQ(\d)(?: and SQ(\d))?)?", before))
    if not ms:
        return None
    mm = ms[-1]
    between = before[mm.end():]
    if not (re.fullmatch(r"\s*(?::|\()?\s*(?:Open Issues Register:? )?(?:A11-\d\d, )*", between) or
            re.fullmatch(r", was raised in batch B00 on \d{2}-[A-Z][a-z]{2}-\d{4} and answered OPEN "
                         r"\(Open Issues Register ", between)):
        return None
    sqs = [x for x in (mm.group(2), mm.group(3)) if x]
    idx = len(re.findall(r"A11-\d\d", between))
    return mm.group(1), (sqs[idx] if idx < len(sqs) else (sqs[-1] if sqs else "")), "before"


DATE_RX = re.compile(r"\b\d{2}-[A-Z][a-z]{2}-\d{4}\b")


def expand(rx_single, text, width=2):
    """IDs of one kind in a text, with 'X to Y' ranges expanded (prefix kept; numbers with the given width)."""
    out = []
    for m in re.finditer(r"(%s)(\d+)(?: to (?:%s)?(\d+))?" % (rx_single, rx_single), text):
        a = int(m.group(2))
        b = int(m.group(3)) if m.group(3) else a
        for n in range(a, b + 1) if b >= a and b - a < 60 else [a]:
            out.append("%s%0*d" % (m.group(1), width, n))
    return out


def row154(text):
    """AUDIT 15.4 row numbers named in a text: in each sentence holding '15.4', every 'row(s) n, n to m and n' list."""
    out = set()
    for sent in re.split(r"(?<=\.)\s+(?=[A-Z])", text):
        if "15.4" not in sent:
            continue
        for m in re.finditer(r"\brows? (\d+(?:(?:, | to | and |, and )\d+)*)", sent[sent.find("15.4"):]):
            parts = re.split(r"(, and |, | and )", m.group(1))
            for p in parts:
                mm = re.fullmatch(r"(\d+) to (\d+)", p)
                if mm:
                    out.update(range(int(mm.group(1)), int(mm.group(2)) + 1))
                elif p.isdigit():
                    out.add(int(p))
    return set(x for x in out if 1 <= x <= 18)


def section_h(afr, a0, a1, f0, rows, arow, oir, ent, summ, o0, o1, tcr, t0, t1, result, okind, obatch, ostatus, orecs,
              places):
    w("")
    w("H. CHECKS OF THE DRAFTING HELPER'S C14 NUMBERS AND STATEMENTS (section added after reading its C14 section)")
    parts = {"AFR": [afr[i - 1] for i in range(a0, a1 + 1)], "OIR": [oir[i - 1] for i in range(o0, o1 + 1)],
             "TCR": [tcr[i - 1] for i in range(t0, t1 + 1)]}
    # H1 inventory by kind
    w("  H1. Items named in each A11 part, by kind (every line of each part; ranges expanded)")
    kinds = collections.OrderedDict()
    item_mask = re.compile(r"\bitems? [A-F]\d{1,2}(?:(?:, | and | to )[A-F]?\d{1,2})*")
    for reg, ls in parts.items():
        txt = "\n".join(ls)
        txt_b = item_mask.sub(" ", txt)
        kinds.setdefault("entry", {})[reg] = set(expand(r"A11-", txt))
        kinds.setdefault("batch", {})[reg] = set(x for x in expand(r"B", txt_b) if re.fullmatch(r"B(0\d|1\d|2[0-2])", x)
                                                 and re.search(r"(?<![\w-])%s(?![\w-])" % x, txt_b))
        kinds.setdefault("deviation", {})[reg] = set(
            "C-%d" % int(m.group(1)) for m in re.finditer(r"(?<![\w-])C-([1-9]\d?)(?![\w-])", txt)) | set(
            "C-%d" % n for m in re.finditer(r"(?<![\w-])C-([1-9]\d?) to C-([1-9]\d?)(?![\w-])", txt)
            for n in range(int(m.group(1)), int(m.group(2)) + 1))
        kinds.setdefault("study", {})[reg] = set(re.findall(r"\bP7-S13[02]\b|\bP7-S129\b", txt))
        kinds.setdefault("earlier", {})[reg] = set(x for x in expand(r"A(?:0[1-9]|10)-", txt))
        kinds.setdefault("ro", {})[reg] = set(re.findall(r"\b(?:RO|CI)-\d{2}\b", txt))
        kinds.setdefault("row154", {})[reg] = row154(txt)
    for kd, per in kinds.items():
        allx = set().union(*per.values())
        multi = sorted(x for x in allx if sum(1 for r in per if x in per[r]) >= 2)
        three = [x for x in multi if all(x in per[r] for r in per)]
        w("    %s: AFR %d, OIR %d, TCR %d; in two or more: %d; in all three: %d%s" % (
            kd, len(per["AFR"]), len(per["OIR"]), len(per["TCR"]), len(multi), len(three),
            (" (%s)" % ", ".join(str(x) for x in three)) if 0 < len(three) <= 5 else ""))
        if kd == "entry":
            w("      entries in all three: %s; in the OIR and the TCR only: %s; AFR-only or other combinations: %s" % (
                rng(three), rng([x for x in multi if x not in per["AFR"]]),
                rng([x for x in multi if x in per["AFR"] and x not in three])))
        if kd == "deviation":
            w("      deviation numbers by register: AFR %s; OIR %s; TCR %s" % tuple(
                rngc(per[r]) for r in ("AFR", "OIR", "TCR")))
        if kd in ("ro", "row154", "study", "batch"):
            w("      by register: AFR %s; OIR %s; TCR %s" % tuple(
                ", ".join(str(x) for x in sorted(per[r])) or "-" for r in ("AFR", "OIR", "TCR")))
    # H2 entries: summary row, heading and fields
    w("  H2. The 84 OIR A11 entries: summary row, heading and fields (batch, raised date, status label, answer date,")
    w("      records against the entry's 'Record IDs covered by this answer')")
    nh2 = 0
    for k in sorted(summ):
        e = ent[k]
        c = summ[k][1]
        f = {n: v for n, (_l, v) in e["fields"].items()}
        sb = obatch[k]
        hb = re.match(r"^Batch (B\d\d)\b", e["title"])
        hb = hb.group(1) if hb else ("after B22" if e["title"].startswith("After batch B22") else "-")
        rb = re.search(r"\(A11 (?:part AU\d, )?batch (B\d\d)", f.get("Raised with Rama", ""))
        rb = rb.group(1) if rb else "-"
        sd = DATE_RX.search(c[2])
        fd = DATE_RX.search(f.get("Raised with Rama", ""))
        sl = re.match(r"^(OPEN FOR RAMA|History: OPEN QUESTION|OPEN)\b", c[3])
        fl = re.match(r"^(OPEN FOR RAMA|History: OPEN QUESTION|OPEN)\b", f.get("Status", ""))
        sa = re.search(r"Rama answered OPEN, (\d{2}-[A-Z][a-z]{2}-\d{4})", c[3])
        fa = re.search(r"Rama answered OPEN, (\d{2}-[A-Z][a-z]{2}-\d{4})", f.get("Status", ""))
        mr = re.search(r"records?: (.*)$", c[1])
        srec = set(lib.ID_RE.findall(mr.group(1))) if mr else set()
        srec = set("%s-%s" % x for x in srec) | set(re.findall(r"\bC-\d+\b", mr.group(1) if mr else ""))
        cov = " ".join(f.values())
        mc = re.search(r"Record IDs covered(?: by this answer)?: ([^|]*?)(?:\.\s*$|\.\s+[A-Z]|$)", cov)
        crec = set(m.group(0) for m in lib.ID_RE.finditer(mc.group(1))) | set(re.findall(r"\bC-\d+\b", mc.group(1))) \
            if mc else None
        probs = []
        if sb != "-" and (hb != sb or (rb != "-" and rb != sb)):
            probs.append("batch: summary %s, heading %s, Raised field %s" % (sb, hb, rb))
        if sd and fd and sd.group(0) != fd.group(0):
            probs.append("raised date: summary %s, field %s" % (sd.group(0), fd.group(0)))
        if (sl.group(1) if sl else "-") != (fl.group(1) if fl else "-"):
            probs.append("status label: summary %s, Status field %s" % (sl.group(1) if sl else "-",
                                                                       fl.group(1) if fl else "-"))
        if (sa.group(1) if sa else "-") != (fa.group(1) if fa else "-"):
            probs.append("answer date: summary %s, Status field %s" % (sa.group(1) if sa else "-",
                                                                      fa.group(1) if fa else "-"))
        if crec is None:
            probs.append("no 'Record IDs covered by this answer'")
        elif crec != srec:
            probs.append("records: summary %s; covered %s" % (", ".join(sorted(srec)) or "-",
                                                               ", ".join(sorted(crec)) or "-"))
        nh2 += 1
        w("    %s: batch %s/%s/%s; raised %s/%s; status %s/%s; answered %s/%s; records %d/%s%s" % (
            k, sb, hb, rb, sd.group(0) if sd else "-", fd.group(0) if fd else "-", sl.group(1) if sl else "-",
            fl.group(1) if fl else "-", sa.group(1) if sa else "-", fa.group(1) if fa else "-", len(srec),
            len(crec) if crec is not None else "-", (" | DIFFERS: " + "; ".join(probs)) if probs else ""))
        for p in probs:
            diff("H2 %s: %s" % (k, p))
    w("    entries read: %d (summary/heading/Raised field; summary/field; summary/Status field; records: summary/covered)"
      % nh2)
    # H3 TCR sentence-and-entry pairs
    w("  H3. TCR sentences naming A11 entries (ranges expanded): the entry's batch named in the sentence; an OPEN word")
    npairs = nbad = 0
    for i in range(t0, t1 + 1):
        t = tcr[i - 1]
        for sent in re.split(r"(?<=[.])\s+(?=[A-Z(])", t):
            ids = expand(r"A11-", sent)
            if not ids:
                continue
            bs = set(re.findall(r"\bB\d\d\b", item_mask.sub(" ", sent)))
            for mm in re.finditer(r"\bB(\d\d) to B(\d\d)\b", sent):
                bs.update("B%02d" % n for n in range(int(mm.group(1)), int(mm.group(2)) + 1))
            for mm in re.finditer(r"\bpart (AU\d)\b", sent):
                bs.update(PART_BATCHES[mm.group(1)])
            has_open = bool(re.search(r"\bOPEN\b", sent))
            for x in ids:
                if x not in summ:
                    continue
                npairs += 1
                ok_b = obatch[x] in bs or (obatch[x] == "-" and "B22" in bs)
                ok_o = has_open or (x == "A11-84" and "neither accepted nor rejected" in sent)
                if not (ok_b and ok_o):
                    nbad += 1
                    w("    TCR L%d %s: batch %s named: %s; OPEN word: %s | %s" % (
                        i, x, obatch[x], "yes" if ok_b else "no", "yes" if ok_o else "no", lib.norm(sent)[:220]))
    w("    sentence-and-entry pairs: %d; without the entry's batch or an OPEN word: %d (listed above)" % (npairs, nbad))
    # H4 records pairs of A11-01 to A11-61
    w("  H4. Entry and record pairs of A11-01 to A11-61 (summary records lists) against the AFR rows")
    pairs = [(k, x) for k in sorted(summ) if int(k[4:]) <= 61 for x in orecs[k]]
    with_row = [(k, x) for k, x in pairs if x in arow]
    cited = [(k, x) for k, x in with_row if k in arow[x]["entries"]]
    norow = [(k, x) for k, x in pairs if x not in arow]
    w("    pairs: %d; record with an AFR row: %d (the row cites the entry: %d); no AFR row: %d (%s)" % (
        len(pairs), len(with_row), len(cited), len(norow), ", ".join("%s %s (%s)" % (x, k, result.get(x, "?"))
                                                                    for k, x in norow)))
    rev = sorted((x, k) for x in arow for k in arow[x]["entries"] if k in summ and int(k[4:]) <= 61 and
                 x not in orecs[k])
    w("    AFR rows citing an entry of A11-01 to A11-61 that does not list the record: %s" % (
        ", ".join("%s cites %s" % p for p in rev) or "none"))
    # H5 UNKNOWN rows
    w("  H5. The UNKNOWN rows and their entries")
    for x in sorted(k for k, v in result.items() if v == "UNKNOWN"):
        r = arow.get(x)
        es = sorted(k for k in summ if x in orecs[k] and int(k[4:]) <= 61)
        if not es and not (r and r["entries"]):
            continue
        rb = re.findall(r"asked in batch (B\d\d)", r["raised"]) if r else []
        w("    %s: row cites %s; entries listing it %s (batches %s); the row's 'asked in batch' %s" % (
            x, ", ".join(r["entries"]) if r else "-", ", ".join(es) or "none",
            ", ".join(obatch[k] for k in es) or "-", ", ".join(rb) or "-"))
        if r and (set(r["entries"]) != set(es) or any(obatch[k] not in rb for k in es)):
            diff("H5 %s: row cites %s, asked in %s; entries %s" % (x, r["entries"], rb, es))
    # H6 groups in the OIR Status fields
    w("  H6. 'Treatment of <records>: T1, AGREED (group G)' in the OIR Status fields against the AFR rows")
    n6 = 0
    for k in sorted(ent):
        st = ent[k]["fields"].get("Status", (0, ""))[1]
        for m in re.finditer(r"Treatments? of ((?:[A-Z]{2}-\d{2})(?:(?:, | and )[A-Z]{2}-\d{2})*): (T\d), AGREED"
                             r"(?: \(groups? ([^)]*)\))?", st):
            for x in re.findall(r"[A-Z]{2}-\d{2}", m.group(1)):
                n6 += 1
                r = arow.get(x)
                g = re.findall(r"B\d\d-TG\d+", m.group(3) or "")
                ok = r and r["status"] == "AGREED" and r["T"] == m.group(2) and (not g or set(r["groups"]) & set(g))
                if not ok:
                    diff("H6 %s: Status gives %s %s group %s; AFR row: %s" % (
                        k, x, m.group(2), "/".join(g) or "-", ("%s %s %s" % (r["status"], r["T"], "/".join(
                            r["groups"]))) if r else "none"))
    w("    record statements read: %d" % n6)
    # H7 UNKNOWN label in the OIR entries
    w("  H7. The UNKNOWN records in the OIR entries: where the label 'UNKNOWN / NOT ESTABLISHED' stands beside the ID")
    for x in sorted(k for k, v in result.items() if v == "UNKNOWN"):
        es = sorted(k for k in ent if any(re.search(r"\b%s\b" % x, v) for _n, (_l, v) in ent[k]["fields"].items()))
        if not es:
            continue
        out = []
        for k in es:
            lab = [n for n, (_l, v) in sorted(ent[k]["fields"].items()) if re.search(
                r"\b%s(?::| \(|,| is| stays)? ?UNKNOWN / NOT ESTABLISHED|UNKNOWN / NOT ESTABLISHED (?:record )?%s\b" % (
                    x, x), v)]
            srow = bool(re.search(r"\b%s(?::| \()? ?UNKNOWN / NOT ESTABLISHED" % x, " ".join(summ[k][1])))
            out.append("%s [fields: %s; summary row: %s]" % (k, ", ".join(lab) or "none", "yes" if srow else "no"))
        w("    %s: %s" % (x, "; ".join(out)))
    # H8 B22 entries naming records with an AFR row
    w("  H8. B22 entries (A11-62 to A11-84) and the records they list that have an AFR row")
    b22 = [k for k in sorted(summ) if int(k[4:]) >= 62]
    pr = [(k, x) for k in b22 for x in orecs[k] if x in arow]
    cov = []
    for k in b22:
        allf = " ".join(v for _n, (_l, v) in ent[k]["fields"].items())
        mc = re.search(r"Record IDs covered(?: by this answer)?: ([^|]*?)(?:\.\s*$|\.\s+[A-Z]|$)", allf)
        if mc:
            cov.extend((k, m.group(0)) for m in lib.ID_RE.finditer(mc.group(1)) if m.group(0) in arow)
    w("    from the summary records lists: %d pairs in %s; from 'Record IDs covered by this answer': %d pairs" % (
        len(pr), rng(sorted(set(k for k, _x in pr))), len(set(cov))))
    w("      pairs (summary): %s" % ", ".join("%s %s" % p for p in pr))
    if set(pr) != set(cov):
        w("      pairs only in the summary lists: %s; only in 'covered': %s" % (
            ", ".join("%s %s" % p for p in sorted(set(pr) - set(cov))) or "none",
            ", ".join("%s %s" % p for p in sorted(set(cov) - set(pr))) or "none"))
    w("      the AFR rows cite none of them: %s" % ("yes" if not any(k in arow[x]["entries"] for k, x in pr)
                                                    else "no"))
    m_named = sorted(set(x for k in b22 for x in orecs[k] if result.get(x) == "MATCH"))
    w("      MATCH records listed by B22 entries: %s" % (", ".join(m_named) or "none"))
    # H9 A11-01 to A11-05
    w("  H9. A11-01 to A11-05: no treatment in their Status and Resolution fields")
    iss = 0
    for k in ("A11-01", "A11-02", "A11-03", "A11-04", "A11-05"):
        st = ent[k]["fields"]["Status"][1]
        rs = ent[k]["fields"]["Resolution"][1]
        n_iss = sum(1 for x in orecs[k] if result.get(x) == "ISSUE")
        iss += n_iss
        w("    %s: records %d (ISSUE %d); Status names a treatment: %s; Resolution: %s" % (
            k, len(orecs[k]), n_iss, "yes" if re.search(r"Treatment of|\bT[1-4]\b", st) else "no",
            "'No treatment: batch B00 treats no finding.'" if "No treatment: batch B00 treats no finding" in rs else
            "other"))
    w("    ISSUE records of A11-01 to A11-05: %d" % iss)
    # H10 batch annotations
    w("  H10. Batch annotations '<record> (Bnn)', '<record> in Bnn', '<record>, already treated in Bnn' against the AFR"
      " row's batch")
    n10 = 0
    bad10 = []
    for reg, ls in parts.items():
        for t in ls:
            for m in re.finditer(r"\b((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2})(?: \((B\d\d)\)| in (B\d\d)\b|, already treated in "
                                 r"(B\d\d)\b)", t):
                b = m.group(2) or m.group(3) or m.group(4)
                n10 += 1
                r = arow.get(m.group(1))
                if not r or b not in r["batches"]:
                    bad10.append("%s %s %s (row: %s)" % (reg, m.group(1), b, "/".join(r["batches"]) if r else "none"))
    w("    annotations: %d; not equal to the AFR row's batch: %d%s" % (n10, len(bad10), (" (" + "; ".join(bad10) + ")")
                                                                       if bad10 else ""))
    for s in bad10:
        diff("H10 " + s)
    # H11 batches: dates and parts
    w("  H11. Batches B00 to B22: dates and parts in the AFR paragraphs and rows, the OIR summary rows and TCR line 210")
    bd = collections.defaultdict(lambda: collections.defaultdict(set))
    bp = collections.defaultdict(lambda: collections.defaultdict(set))
    part_date = {}
    for i in range(a0, a1 + 1):
        t = afr[i - 1]
        mp = re.match(r"^Part (AU\d) of A11's issue discussion", t)
        if mp:
            d = DATE_RX.search(t)
            part_date[mp.group(1)] = d.group(0) if d else None
    for i in range(a0, a1 + 1):
        t = afr[i - 1]
        mb = re.match(r"^Batch (B\d\d) of A11's issue discussion", t)
        if mb:
            b = mb.group(1)
            p = re.search(r"\bpart (AU\d)\b", t)
            d = DATE_RX.search(t)
            if p:
                bp[b]["AFR para"].add(p.group(1))
            dd = d.group(0) if d else (part_date.get(p.group(1)) if p else None)
            if dd:
                bd[b]["AFR para"].add(dd)
    for x, r in arow.items():
        d = DATE_RX.search(r["raised"])
        for mm in re.finditer(r"(?:(\d{2}-[A-Z][a-z]{2}-\d{4}), )?A11 issue discussion (?:part (AU\d), )?batch (B\d\d)",
                              r["raised"]):
            if mm.group(1):
                bd[mm.group(3)]["AFR rows"].add(mm.group(1))
            if mm.group(2):
                bp[mm.group(3)]["AFR rows"].add(mm.group(2))
    for k, (ln, c) in summ.items():
        mm = re.match(r"^(\d{2}-[A-Z][a-z]{2}-\d{4}), (?:part (AU\d), )?batch (B\d\d)", c[2])
        if mm:
            bd[mm.group(3)]["OIR"].add(mm.group(1))
            if mm.group(2):
                bp[mm.group(3)]["OIR"].add(mm.group(2))
    t210 = tcr[209]
    for seg in re.split(r"(?=Step 8, )", t210):
        mm = re.match(r"^Step 8, (?:part (AU\d), |batch (B\d\d), )(\d{2}-[A-Z][a-z]{2}-\d{4})", seg)
        if not mm:
            continue
        bs = set(re.findall(r"\bbatch (B\d\d)\b", seg))
        for b in bs:
            bd[b]["TCR 210"].add(mm.group(3))
            if mm.group(1):
                bp[b]["TCR 210"].add(mm.group(1))
    n11 = 0
    for b in ["B%02d" % n for n in range(23)]:
        ds = set().union(*bd[b].values()) if bd[b] else set()
        ps = set().union(*bp[b].values()) if bp[b] else set()
        want_p = {BATCH_PART[b]} if b in BATCH_PART else set()
        flag = ""
        if len(ds) != 1 or (ps and ps != want_p):
            flag = " | DIFFERS"
            diff("H11 %s: dates %s; parts %s" % (b, dict((k2, sorted(v)) for k2, v in bd[b].items()),
                                                 dict((k2, sorted(v)) for k2, v in bp[b].items())))
        n11 += 1
        w("    %s: dates %s; parts %s%s" % (b, "; ".join("%s %s" % (k2, "/".join(sorted(v))) for k2, v in
                                                       sorted(bd[b].items())) or "-",
                                         "; ".join("%s %s" % (k2, "/".join(sorted(v))) for k2, v in
                                                   sorted(bp[b].items())) or "-", flag))
    # H12 earlier topics' entries: status words against their own Status fields
    w("  H12. Earlier topics' entries named in the A11 parts with status words: each word against the entry's own"
      " Status field")
    est = {}
    cur = None
    for i in range(1, len(oir) + 1):
        t = oir[i - 1]
        mh = re.match(r"^### (A(?:0[1-9]|10)-\d\d) — ", t)
        if mh:
            cur = mh.group(1)
            continue
        if t.startswith("### "):
            cur = None
            continue
        if cur and t.startswith("| Status |"):
            est[cur] = lib.split_row(t)[1] if len(lib.split_row(t)) > 1 else ""
    n12 = nw = 0
    miss = []
    for reg, ls in parts.items():
        for t in ls:
            for m in re.finditer(r"\b(A(?:0[1-9]|10)-\d\d)(?:: [^;()]{0,80}?)? \(([^()]*)\)", t):
                words = re.findall(r"\b(?:(?:history|treatment|History|Treatment):? )?(?:OPEN FOR RAMA|OPEN QUESTION|"
                                   r"OPEN|AGREED(?: in part)?|CLOSED|RESOLVED|PARTIAL)\b", m.group(2))
                if not words:
                    continue
                n12 += 1
                st = est.get(m.group(1))
                st_n = re.sub(r"\s+", " ", re.sub(r"[:;,.()]", " ", st)).lower() if st is not None else None
                for wd in words:
                    nw += 1
                    wd_n = re.sub(r"\s+", " ", wd.replace(":", " ")).lower()
                    if st_n is None or wd_n not in st_n:
                        miss.append((reg, m.group(1), wd, "no Status field found" if st is None else "not in it"))
    w("    mentions with status words: %d; words: %d; words not found in the entry's own Status field: %d" % (
        n12, nw, len(miss)))
    for reg, x, wd, why in miss:
        w("      %s %s: a status word given beside it is %s" % (reg, x, why))
        diff("H12 %s %s: a status word given beside it is %s" % (reg, x, why))
    # H13 AFR citations of entries: an OPEN word nearby
    w("  H13. AFR citations of A11 entries: an OPEN word in the same sentence, else in the passage the citation closes")
    n13 = 0
    no_open = []
    via_quote = []
    for reg, i, what, t, _b in places:
        if reg != "AFR":
            continue
        for m in re.finditer(r"\bA11-\d\d(?: to A11-\d\d)?\b", t):
            n13 += 1
            s0 = t.rfind(". ", 0, m.start())
            s1 = t.find(". ", m.end())
            sent = t[s0 + 1 if s0 >= 0 else 0:s1 if s1 >= 0 else len(t)]
            if re.search(r"\bOPEN\b", sent):
                continue
            prev = [mm.end() for mm in re.finditer(r"\bA11-\d\d\b", t[:m.start()])
                    if not re.match(r"^(?:, | and | to )", t[mm.end():mm.end() + 5])]
            passage = t[prev[-1] if prev else 0:m.start()]
            if re.search(r"\bOPEN\b", passage):
                via_quote.append("L%d %s %s" % (i, what, m.group(0)))
                continue
            no_open.append("L%d %s %s: %s" % (i, what, m.group(0), ctx_s(t, m.start(), m.end(), 100, 60)))
    w("    citations: %d; OPEN word not in the sentence but in the passage the citation closes (since the previous "
      "citation; Rama's quoted words come between): %d (%s); without an OPEN word: %d" % (
          n13, len(via_quote), ", ".join(via_quote) or "none", len(no_open)))
    for s in no_open:
        w("      " + s)


def rng(ids):
    """A list of A11 entries as ranges."""
    ns = sorted(int(x[4:]) for x in ids)
    out = []
    for n in ns:
        if out and n == out[-1][1] + 1:
            out[-1][1] = n
        else:
            out.append([n, n])
    return ", ".join(("A11-%02d" % a) if a == b else ("A11-%02d to A11-%02d" % (a, b)) for a, b in out) or "none"


def rngc(ids):
    ns = sorted(int(x[2:]) for x in ids)
    out = []
    for n in ns:
        if out and n == out[-1][1] + 1:
            out[-1][1] = n
        else:
            out.append([n, n])
    return ", ".join(("C-%d" % a) if a == b else ("C-%d to C-%d" % (a, b)) for a, b in out) or "none"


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
    routing_of = collections.defaultdict(list)
    for k in sorted(summ):
        if okind[k] == "routing":
            for x in orecs[k]:
                routing_of[x].append(k)

    # ---------------------------------------------------------------- AFR rows
    arow = {}
    for ln, c in rows:
        raised, treat, status = c[12], c[13], c[14]
        bs = sorted(set(re.findall(r"batch (B\d\d)", raised + " " + treat)))
        gs = sorted(set(re.findall(r"group (B\d\d-TG\d+)", raised + " " + treat)))
        tr = re.search(r"\b(T[1-4])\b", treat)
        arow[c[0]] = {"line": ln, "status": status, "batches": bs, "groups": gs, "T": tr.group(1) if tr else "-",
                      "entries": sorted(set(re.findall(r"\bA11-\d\d\b", raised + " " + treat))), "raised": raised,
                      "text": raised + " | " + treat}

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
        for x in sorted(set(m.group(0) for m in lib.ID_RE.finditer(t))):
            dec_role[x].append((i, bctx, grp, findings.get(x, "other mention")))

    # ---------------------------------------------------------------- TCR mentions
    tment = collections.defaultdict(list)
    for i in range(t0, t1 + 1):
        t = tcr[i - 1]
        for m in lib.ID_RE.finditer(t):
            bb = tcr_batches(t, m.start())
            tment[m.group(0)].append((i, "/".join(bb) or "-", ctx(t, m.start(), m.end(), 70, 60)))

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
    w("  by result (in two or more): %s" % dict(sorted(collections.Counter(
        result.get(x, "not an A11 record") for x in multi).items())))
    only = collections.Counter(("AFR" if x in afr_ids else "") + ("+OIR" if x in oir_ids else "") +
                               ("+TCR" if x in tcr_ids else "") for x in allids)
    w("  record IDs by registers naming them: %s" % ", ".join("%s %d" % (k.strip("+"), v) for k, v in sorted(only.items())))
    w("  OIR A11 entries by kind: %s" % dict(sorted(collections.Counter(okind.values()).items())))
    afr_any = set(m.group(0) for i in range(a0, a1 + 1) for m in lib.ID_RE.finditer(afr[i - 1]))
    oir_any = set(m.group(0) for i in range(o0, o1 + 1) for m in lib.ID_RE.finditer(oir[i - 1]))
    multi_any = sorted(x for x in afr_any | oir_any | tcr_ids if (x in afr_any) + (x in oir_any) + (x in tcr_ids) >= 2)
    w("  counted over every line of each A11 part (all cells of the AFR rows, the AFR counts lines, every OIR line):"
      " AFR %d, OIR %d, TCR %d; in two or more registers: %d (all three: %d)" % (
          len(afr_any), len(oir_any), len(tcr_ids), len(multi_any),
          sum(1 for x in multi_any if x in afr_any and x in oir_any and x in tcr_ids)))
    w("  in two or more registers by this count but not by the first: %s" % (
        ", ".join("%s (%s)" % (x, result.get(x, "not an A11 record")) for x in sorted(set(multi_any) - set(multi)))
        or "none"))
    w("  in two or more registers by the first count but not by this one: %s" % (
        ", ".join(sorted(set(multi) - set(multi_any))) or "none"))

    # ---------------------------------------------------------------- B. records
    w("")
    w("B. RECORDS NAMED IN TWO OR MORE REGISTERS (one block per record)")
    b1 = b2 = b3 = b4 = b5 = 0
    n_b1 = n_b2 = n_b5 = 0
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
            w("    TCR L%d (batch context: %s): %s" % (i, bb, c))
        # B1
        if res == "ISSUE" and r:
            n_b1 += 1
            fb = sorted(set(d[1] for d in roles if d[1] and "," not in d[1]))
            rb = set(r["batches"])
            if "B00" in rb and routing_of.get(x):
                rb.discard("B00")
                apart("B1 %s: AFR row L%d names batch B00 beside %s: the routing batch (OIR %s, kind routing, names "
                      "the record)" % (x, r["line"], "/".join(sorted(rb)) or "-", ", ".join(routing_of[x])))
            allb = sorted(rb | set(fb))
            if len(allb) != 1:
                b1 += 1
                diff("B1 %s: batches in the AFR differ: row %s, decision lines %s" % (x, r["batches"], fb))
        # B2
        if res == "ISSUE" and r:
            rb = [b for b in r["batches"] if b != "B00"]
            for k in oe:
                if okind[k] in QKINDS:
                    n_b2 += 1
                    if rb and obatch[k] not in rb:
                        b2 += 1
                        diff("B2 %s: OIR %s (%s, batch %s) names it; its AFR batch is %s" % (
                            x, k, okind[k], obatch[k], "/".join(rb)))
        # B5
        if r:
            n_b5 += 1
            kinds5 = QKINDS + ("routing",)
            row_q = set(k for k in r["entries"] if okind.get(k) in kinds5)
            oir_q = set(k for k in oe if okind[k] in kinds5)
            for k in sorted(oir_q - row_q):
                b5 += 1
                diff("B5 %s: OIR %s (%s, batch %s) names it as a record; its AFR row L%d does not cite %s" % (
                    x, k, okind[k], obatch[k], r["line"], k))
            for k in sorted(row_q - oir_q):
                tx = r["text"]
                pos = tx.find(k)
                if k in oir_text_ids.get(x, set()):
                    apart("B5 %s: AFR row L%d cites %s (%s, batch %s), which does not name it as a record; the "
                          "entry's own text names %s; row text: %s" % (x, r["line"], k, okind[k], obatch[k], x,
                                                                      ctx(tx, pos, pos + len(k), 110, 30)))
                else:
                    b5 += 1
                    diff("B5 %s: AFR row L%d cites %s (%s, batch %s); the OIR entry does not name %s (row text: %s)" % (
                        x, r["line"], k, okind[k], obatch[k], x, ctx(tx, pos, pos + len(k), 110, 30)))
            other = sorted(k for k in r["entries"] if okind.get(k) not in kinds5)
            if other:
                apart("B5 %s: AFR row L%d also cites %s (kinds %s)" % (x, r["line"], ", ".join(other), ", ".join(
                    okind.get(k, "?") for k in other)))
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
        for k in oe:
            if re.search(r"treatment of [^|;]*\b%s\b" % x, " ".join(summ[k][1])):
                b4 += 1
                diff("B4 %s: OIR %s gives a treatment for it" % (x, k))
    w("")
    w("B. CHECKS: B1 one batch per ISSUE record in the AFR: %d records, %d differences; B2 question or reading entry in "
      "the record's batch: %d pairs, %d differences; B3 'treatment of': %d, %d differences; B4 UNKNOWN: %d differences; "
      "B5 entries cited by the AFR row: %d rows, %d differences" % (n_b1, b1, n_b2, b2, n3, b3, b4, n_b5, b5))

    # ---------------------------------------------------------------- C. questions and readings
    w("")
    w("C. QUESTIONS AND READINGS (OIR A11-06 to A11-61): MENTIONS IN THE AFR AND THE TCR")
    places = []
    rowlines = set(ln for ln, _c in rows)
    for i in range(a0, a1 + 1):
        t = afr[i - 1]
        if i >= f0 and i in rowlines:
            c = lib.split_row(t)
            places.append(("AFR", i, "row %s" % c[0], c[12] + " | " + c[13], arow[c[0]]["batches"]))
        elif i < f0:
            dd = [d for d in dec if d[0] == i]
            bctx = dd[0][1].split(",") if dd and dd[0][1] else []
            places.append(("AFR", i, "line", t, bctx))
    for i in range(t0, t1 + 1):
        places.append(("TCR", i, "line", tcr[i - 1], None))
    nq = collections.Counter()
    nkd = collections.Counter()
    nent = [0]
    for k in sorted(oprim):
        q = oprim[k]
        rx = r"(?<![\w-])%s\b" % re.escape(q) if okind[k] == "reading" else r"(?<![\w-])%s(?![\w-])" % re.escape(q)
        ms = []
        for reg, i, what, t, bctx in places:
            for m in re.finditer(rx, t):
                pre = t[max(0, m.start() - 120):m.start()]
                post = t[m.end():m.end() + 60]
                if re.fullmatch(r"Q-0\d[ab]?", q):
                    if re.search(r"\bA\d\d\s*$", pre):
                        apart("C %s %s: %s L%d %s: another topic's question (%s)" % (
                            k, q, reg, i, what, ctx(t, m.start(), m.end(), 60, 40)))
                        continue
                    if re.match(r"^[^;()]*\(AU7-Q", post) or re.search(r"AU7|section 11\.8", pre[-60:]):
                        apart("C %s %s: %s L%d %s: part AU7's draft question number (%s)" % (
                            k, q, reg, i, what, ctx(t, m.start(), m.end(), 60, 40)))
                        continue
                kd, how = kind_at(t, m.start(), m.end())
                eb = re.search(r"batch (B\d\d)'s\s*$", pre)
                if eb:
                    bc, bhow = [eb.group(1)], "stated beside it"
                elif reg == "TCR":
                    bc, bhow = tcr_batches(t, m.start()), "TCR context"
                else:
                    bc, bhow = bctx or [], "AFR context"
                ms.append((reg, i, what, kd, how, bc, bhow, ctx(t, m.start(), m.end(), 60, 40)))
        w("  %s %s: OIR kind %s, batch %s, records %s; mentions %d" % (k, q, okind[k], obatch[k],
                                                                      ", ".join(orecs[k]) or "-", len(ms)))
        e = ent.get(k)
        if e:
            etxt = e["title"] + " | " + " | ".join(v for _f, (_l, v) in sorted(e["fields"].items()))
            ek = sorted(set(("reading" if mm.group(2) else mm.group(1)) for mm in re.finditer(
                r"\b(intent|recall|confirmation)(?: questions?\b|:)|\b(contested KNOWN DEFECT reading)", etxt)))
            mb2 = re.search(r"^Batch (B\d\d)\b", e["title"])
            w("    OIR entry L%d: kind words in its heading and fields: %s; batch in its heading: %s" % (
                e["line"], ", ".join(ek) or "none", mb2.group(1) if mb2 else "-"))
            nent[0] += 1
            if (ek and okind[k] not in ek) or (mb2 and mb2.group(1) != obatch[k]):
                diff("C %s %s: OIR summary row kind %s, batch %s; OIR entry L%d kind words %s, batch %s" % (
                    k, q, okind[k], obatch[k], e["line"], ", ".join(ek) or "none", mb2.group(1) if mb2 else "-"))
            if len(ek) > 1:
                apart("C %s %s: OIR entry L%d uses more than one kind word (%s); the summary row: %s" % (
                    k, q, e["line"], ", ".join(ek), okind[k]))
        for reg, i, what, kd, how, bc, bhow, c in ms:
            nq[reg] += 1
            flag = ""
            if kd != "-":
                nkd[reg] += 1
            if kd not in ("-", okind[k]):
                flag += " KIND DIFFERS"
                diff("C %s %s: OIR kind %s; %s L%d %s says %s (%s)" % (k, q, okind[k], reg, i, what, kd, c))
            if bc and obatch[k] not in bc and not (k == "A11-57" and reg == "AFR" and "row FP-16" in what):
                flag += " BATCH DIFFERS"
                diff("C %s %s: OIR batch %s; %s L%d %s in batch context %s (%s)" % (
                    k, q, obatch[k], reg, i, what, "/".join(bc), c))
            w("    %s L%d %s | kind %s (%s) | batch %s (%s) |%s %s" % (reg, i, what, kd, how, "/".join(bc) or "-",
                                                                     bhow, flag, c))
    w("  mentions: %s; with a kind word attached: %s; OIR entries read against their summary rows: %d" % (
        dict(sorted(nq.items())), dict(sorted(nkd.items())), nent[0]))

    # ---------------------------------------------------------------- C2. kind phrases naming records
    w("")
    w("C2. 'INTENT / RECALL / CONFIRMATION QUESTION' PHRASES THAT NAME RECORDS WITH A BATCH, A QUESTION ID OR 'ON <record>'")
    qid_kind = {oprim[k]: (k, okind[k]) for k in oprim}
    regtexts = [(reg, i, what, t) for reg, i, what, t, _b in places]
    for i in range(o0, o1 + 1):
        regtexts.append(("OIR", i, "line", oir[i - 1]))
    nc2 = 0
    for reg, i, what, t in regtexts:
        for m in re.finditer(r"\b(intent|recall|confirmation) questions?\b", t):
            kd = m.group(1)
            win = t[m.end():m.end() + 140]
            stop = re.search(r"[;.]\s|\)\s*[;,.]", win)
            win2 = win[:stop.start() + 1] if stop else win
            pairs = re.findall(r"\b((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2}) in (B\d\d)\b", win2)
            ons = re.findall(r"^\s*on ((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2})\b", win2)
            qm = re.match(r"^\s*((?:Q[\w-]*\d[\w-]*)|(?:AU\d-Q\w+))", win2)
            for rec, bt in pairs:
                nc2 += 1
                ks = sorted(k for k in summ if rec in orecs[k] and obatch[k] == bt and okind[k] in QKINDS)
                kinds = sorted(set(okind[k] for k in ks))
                line = "  %s L%d %s: '%s question' with %s in %s; OIR entries naming %s in %s: %s" % (
                    reg, i, what, kd, rec, bt, rec, bt, ", ".join("%s (%s %s)" % (k, okind[k], oprim.get(k, "-"))
                                                                for k in ks) or "none")
                w(line)
                if kd not in kinds:
                    diff("C2 %s L%d %s: '%s question' with %s in %s; the OIR entries naming %s in %s are %s" % (
                        reg, i, what, kd, rec, bt, rec, bt, ", ".join("%s (%s question %s)" % (
                            k, okind[k], oprim.get(k, "-")) for k in ks) or "none"))
            for rec in ons:
                nc2 += 1
                ks = sorted(k for k in summ if rec in orecs[k] and okind[k] == kd)
                w("  %s L%d %s: '%s question(s) on %s'; OIR %s entries naming %s: %s" % (
                    reg, i, what, kd, rec, kd, rec, ", ".join(ks) or "none"))
                if not ks:
                    diff("C2 %s L%d %s: '%s question on %s'; no OIR %s entry names %s" % (reg, i, what, kd, rec, kd,
                                                                                      rec))
            if qm and qm.group(1) in qid_kind:
                nc2 += 1
                k, ok_ = qid_kind[qm.group(1)]
                w("  %s L%d %s: '%s question %s'; OIR %s kind %s" % (reg, i, what, kd, qm.group(1), k, ok_))
                if ok_ != kd:
                    diff("C2 %s L%d %s: '%s question %s'; OIR %s records it as %s question %s (%s)" % (
                        reg, i, what, kd, qm.group(1), k, ok_, qm.group(1), ctx(t, m.start(), m.end(), 50, 90)))
    w("  phrases checked: %d" % nc2)

    # ---------------------------------------------------------------- D. OIR entries cited
    w("")
    w("D. OIR ENTRIES CITED IN THE AFR AND THE TCR (single IDs and ranges): BATCH OF THE CITING PLACE, STATUS WORDS;")
    w("   D2: each single citation of a routing entry (A11-01 to A11-05) with the STUDY item named beside it")
    nd = nd_out = 0
    nstudy = [0]
    for reg, i, what, t, bctx in places:
        for m in re.finditer(r"\bA11-(\d\d)(?: to A11-(\d\d))?\b", t):
            lo, hi = int(m.group(1)), int(m.group(2) or m.group(1))
            ids = ["A11-%02d" % n for n in range(lo, hi + 1)]
            if reg == "TCR":
                pp = re.findall(r"part (AU\d)\b(?!')", t[max(0, m.start() - 700):m.start()])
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
            sn_ok = False
            if len(ids) == 1 and ids[0] in STUDY_OF:
                sn = study_named(t, m.start(), m.end())
                if sn is not None:
                    want = STUDY_OF[ids[0]]
                    sn_ok = sn[0] == want[0] and (not want[1] or not sn[1] or sn[1] == want[1])
                nstudy[0] += 1
                if sn is None:
                    apart("D2 %s L%d %s: cites %s without naming the STUDY item beside it: %s" % (
                        reg, i, what, ids[0], ctx_s(t, m.start(), m.end(), 90, 40)))
                else:
                    want = STUDY_OF[ids[0]]
                    w("  D2 %s L%d %s: %s named with %s%s (%s it); OIR: %s%s" % (
                        reg, i, what, ids[0], sn[0], " SQ" + sn[1] if sn[1] else "", sn[2], want[0],
                        " SQ" + want[1] if want[1] else ""))
                    if sn[0] != want[0] or (want[1] and sn[1] and sn[1] != want[1]):
                        diff("D2 %s L%d %s: %s named with %s%s; the OIR entry is %s%s (%s)" % (
                            reg, i, what, ids[0], sn[0], " SQ" + sn[1] if sn[1] else "", want[0],
                            " SQ" + want[1] if want[1] else "", ctx_s(t, m.start(), m.end(), 90, 40)))
            nob = [x for x in ids if obatch.get(x) == "-"]
            if nob:
                apart("D %s L%d %s: cites %s, an entry with no batch (OIR %s): %s" % (
                    reg, i, what, m.group(0), ", ".join("%s %s" % (x, lib.norm(summ[x][1][2])[:40]) for x in nob),
                    ctx_s(t, m.start(), m.end(), 60, 60)))
            bad = [x for x in ids if x in obatch and obatch[x] != "-" and bc and obatch[x] not in bc and
                   okind.get(x) != "records"]
            opn = re.search(r"answered OPEN|stays? OPEN", t[max(0, m.start() - 160):m.end() + 40])
            notopen = [x for x in ids if opn and x in ostatus and "OPEN" not in ostatus[x]]
            if notopen:
                diff("D %s L%d: cites %s as answered OPEN; OIR status of %s does not say OPEN" % (
                    reg, i, m.group(0), ", ".join(notopen)))
            if not bad or "B22" in "".join(bc):
                continue
            nd_out += 1
            pre = t[max(0, m.start() - 220):m.start()]
            near = [mm.group(0) for mm in REC_RX.finditer(pre)][-4:]
            lead = re.match(r"^- \*\*((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2}) \(item", t)
            if lead and lead.group(1) not in near:
                near.append(lead.group(1))
            if what.startswith("row "):
                near.append(what[4:])
            sb = re.match(r"^ \(batch (B\d\d)(?:'s |, )", t[m.end():m.end() + 30])
            named = sorted(set((x, rr) for x in bad for rr in near if rr in orecs.get(x, []) or
                               x in oir_text_ids.get(rr, set())))
            c = ctx_s(t, m.start(), m.end(), 110, 50)
            if sb and all(obatch[x] == sb.group(1) for x in bad):
                apart("D %s L%d %s: cites %s in batch context %s, with its own batch stated beside it (%s): %s" % (
                    reg, i, what, m.group(0), "/".join(bc), sb.group(1), c))
            elif sn_ok:
                apart("D %s L%d %s: cites the routing entry %s (OIR batch B00) in batch context %s by its STUDY item "
                      "%s, as the OIR summary row names it (D2): %s" % (reg, i, what, m.group(0), "/".join(bc),
                                                                         STUDY_OF[ids[0]][0], c))
            elif named and set(x for x, _r in named) == set(bad):
                apart("D %s L%d %s: cites %s (OIR batch %s) in batch context %s as an entry of record %s, which "
                      "the entry names: %s" % (reg, i, what, m.group(0), ", ".join(sorted(set(obatch[x] for x in
                                                                                              bad))),
                                               "/".join(bc), ", ".join(sorted(set(r_ for _x, r_ in named))), c))
            else:
                diff("D %s L%d %s: cites %s in batch context %s; OIR batches %s; records named before it %s (%s)" % (
                    reg, i, what, m.group(0), "/".join(bc), ", ".join("%s %s" % (x, obatch[x]) for x in bad),
                    ", ".join(near) or "none", c))
    w("  citations read: %d; outside the batch context of the citing place (B22 places and records entries aside): %d"
      " (each listed in F or in G); single routing-entry citations: %d" % (nd, nd_out, nstudy[0]))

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

    # ---------------------------------------------------------------- H. the drafting helper's C14 numbers
    section_h(afr, a0, a1, f0, rows, arow, oir, ent, summ, o0, o1, tcr, t0, t1, result, okind, obatch, ostatus, orecs,
              places)

    # ---------------------------------------------------------------- F and G
    w("")
    w("F. DIFFERENCES FOUND: %d" % len(DIFFS))
    for d in DIFFS:
        w("  " + d)
    w("")
    w("G. SET APART WITH THE REASON (read; not differences): %d" % len(APART))
    for d in APART:
        w("  " + d)
    lib.write_raw("V14_consistency.txt", OUT)


if __name__ == "__main__":
    main()
