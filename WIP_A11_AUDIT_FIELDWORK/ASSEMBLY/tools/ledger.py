"""Build ASSEMBLY/ASSEMBLY_LEDGER.tsv by script: one row per ANNEX A row (ANNEX A order; part, id, row and
claude_resolution copied), then one row per item of RESOLUTION sections 2 to 12 (part "RES").
Usage: python3 -I -B ledger.py [probe]
op_ids: the operations of the row's part whose target is the row's ID, or whose reference names the row's check row
("check A, <ID>", "proposed <ID>", "A.2 ... <ID>"); for RES items, the operations whose reference names
"RESOLUTION <item>". audit_place: the AUDIT section holding the record (from the assembled AUDIT) or the item.
status: DONE, NOT APPLICABLE or CONFLICT (the POINT FOR CLAUDE markers of AUDIT section 15.4, rows 1 to 4).
'probe' prints the rows whose resolution asks for a change and for which no operation is found.
"""
import csv
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import counts as K  # noqa: E402

ANNEX = os.path.join(C.ROOT, "inputs", "assembly", "A11_AUDIT_RESOLUTION_ANNEX_A_VERDICT_INDEX_2026-12-15.tsv")
ANNEX_SHA = "16f734c1ca3e5dc4a6b1f6c5418f1b83d4922081542340347aa1f0f56b344177"
AUDIT = os.path.join(C.ASM, "A11_AUDIT_2026-12-16.md")
OPS = os.path.join(C.ASM, "ASSEMBLY_OPERATIONS.jsonl")
OUT = os.path.join(C.ASM, "ASSEMBLY_LEDGER.tsv")
HEADER = "part\tid\trow\tclaude_resolution\tstatus\top_ids\taudit_place\tnote"

# CONFLICT rows: the POINT FOR CLAUDE markers (AUDIT 15.4 rows 1 to 4)
CONFLICT_ANNEX = {("AU4", "XF-60", "proposed"): "POINT FOR CLAUDE (15.4 row 1): XF-60's latent basis under RESOLUTION 7.2 "
                  "(ANNEX A: 'switch only'); the quote-value clause kept as a separate input condition",
                  ("AU5", "GT-03", "main"): "POINT FOR CLAUDE (15.4 row 2): the kind of GT-03's P7-S129 dependency under "
                  "rule 8.1 is not stated by RESOLUTION 9.1; field carried as written"}
CONFLICT_RES = {"8.1": "POINT FOR CLAUDE (15.4 rows 2 and 3): rule 8.1 wording applied to the AU5 records RESOLUTION 9.1 "
                       "names and to LC-06; GT-03 and nine further fields (FP-02, RQ-27, RQ-29, XF-18, XF-32, XF-48, LC-03, "
                       "LC-07, LC-11) carried in their own words, none dropped (AUDIT 12.2 (b))",
                "9.1": "POINT FOR CLAUDE (15.4 row 2): GT-03 listed under P7-S129 without the rule 8.1 kind; every record "
                       "9.1 names is in AUDIT 12.2 or 12.3 (script comparison: no difference)",
                "6 (AU7)": "POINT FOR CLAUDE (15.4 row 4): the five 2.6 (k) headings of the tables these corrections touch "
                           "(NOTE operations AU7-OP-068 to AU7-OP-072); the field corrections themselves are applied",
                "7.2": "POINT FOR CLAUDE (15.4 row 1): XF-60's quote-value clause (see the AU4 XF-60 row)"}


def load_ops():
    return C.load_jsonl(OPS)


def rec_places(audit):
    pl = {}
    for part in sorted(C.DRAFTS):
        n = C.SECTION_NO[part]
        txt = K.part_text(audit, part)
        for j in (3, 4):
            s = K.subsec(txt, n, j)
            for rid, head, body in K.blocks(s, K.PREFIX[part]):
                pl[rid] = "%d.%d" % (n, j)
            if j == 4:
                for m in re.finditer(r"^\| (%s-\d{2}) \|" % K.PREFIX[part], s, re.M):
                    pl[m.group(1)] = "%d.4" % n
    return pl


def ops_for_row(ops, part, rid, row):
    out = []
    for op in ops:
        if op["part"] != part:
            continue
        ref = op["reference"]
        tgt = op["target"]
        tgts = [t.strip() for t in tgt.split(",")]
        hit = False
        if row == "proposed":
            hit = bool(re.search(r"proposed (?:[A-Z][A-Z]-\d\d, )*%s\b" % re.escape(rid), ref)) or rid in tgts
        elif row == "addendum":
            hit = bool(re.search(r"A\.2", ref)) and (rid in tgts or re.search(r"\b%s\b" % re.escape(rid), ref))
        else:
            hit = (rid in tgts or bool(re.search(r"check A, %s\b" % re.escape(rid), ref))) and not (
                re.search(r"A\.2", ref) and not re.search(r"check A, %s\b" % re.escape(rid), ref))
        if hit:
            out.append(op["op_id"])
    return out


def res_items(res):
    """The items of RESOLUTION sections 2 to 12, in order: 'n.m' paragraphs; section 4 as one item; section 6 by part;
    section 10 and 12 by their numbered lines (10.1 ... 12.7); section 11 as one item."""
    items = []
    sec = None
    lines = res.split("\n")
    for i, ln in enumerate(lines):
        h = re.match(r"^(\d+)\. [A-Z]", ln) if (i > 0 and lines[i - 1].startswith("=====") and i + 1 < len(lines) and lines[i + 1].startswith("=====")) else None
        pass
        if h:
            sec = int(h.group(1))
            if sec in (4, 11):
                items.append((str(sec), ln.strip()))
            continue
        if sec is None or not 2 <= sec <= 12:
            continue
        m = re.match(r"^(\d+\.\d+) (.*)$", ln)
        if m and m.group(1).split(".")[0] == str(sec):
            items.append((m.group(1), m.group(2).strip()))
            continue
        if sec == 6:
            m = re.match(r"^(AU\d) \(", ln)
            if m:
                items.append(("6 (%s)" % m.group(1), ln.strip()))
            continue
        if sec in (10, 12):
            m = re.match(r"^(\d)\. (.*)$", ln)
            if m:
                items.append(("%d.%s" % (sec, m.group(1)), m.group(2).strip()))
    return items


def ops_for_item(ops, item):
    out = []
    if item.startswith("6 ("):
        part = item[3:6]
        pat = r"RESOLUTION[^;]*\b6 \(%s\)" % part
    elif re.match(r"^1[02]\.\d$", item):
        sec, k = item.split(".")
        pat = r"RESOLUTION[^;]*\b%s item %s\b|RESOLUTION %s, item %s\b" % (sec, k, sec, k)
    elif item in ("4", "11"):
        pat = r"RESOLUTION[^;]*(?<![\d.])%s(?![\d.])(?! \()" % item
    else:
        pat = r"RESOLUTION[^;]*(?<![\d.])%s(?![\d])" % re.escape(item)
    for op in ops:
        if re.search(pat, op["reference"]):
            out.append(op["op_id"])
    return out


def compact(ids):
    """AU1-OP-001, AU1-OP-002, AU1-OP-003 -> AU1-OP-001 to AU1-OP-003 (runs of three or more)."""
    if not ids:
        return "-"
    out, run = [], [ids[0]]

    def flush(r):
        if len(r) >= 3:
            out.append("%s to %s" % (r[0], r[-1]))
        else:
            out.extend(r)
    for x in ids[1:]:
        p, q = run[-1].rsplit("-", 1), x.rsplit("-", 1)
        if p[0] == q[0] and int(q[1]) == int(p[1]) + 1:
            run.append(x)
        else:
            flush(run)
            run = [x]
    flush(run)
    return ", ".join(out)


def main():
    probe = len(sys.argv) > 1 and sys.argv[1] == "probe"
    if C.sha256_file(ANNEX) != ANNEX_SHA:
        raise SystemExit("STOP: ANNEX A differs from its pin")
    raw = C.read(ANNEX)
    rows = list(csv.reader(io.StringIO(raw), delimiter="\t"))
    head, data = rows[0], rows[1:]
    ops = load_ops()
    audit = C.read(AUDIT)
    pl = rec_places(audit)
    out = [HEADER]
    missing = []
    for r in data:
        part, rid, row, verdict, line, resol = r[0], r[1], r[2], r[3], r[4], r[5]
        oids = ops_for_row(ops, part, rid, row)
        place = pl.get(rid, "")
        changes = not resol.startswith("ACCEPTED (CONFIRMED)") and not resol.startswith("NOT ADOPTED")
        if rid == "FP-41":
            oids = [op["op_id"] for op in ops if op["part"] == "AU7" and "FP-41" in (op["reference"] + op["new"])
                    and op["target"] == "LC-05"]
            place = "11.3 (LC-05); FP-41 retired"
            status, note = "DONE", "not a record: its evidence added to LC-05 (RESOLUTION 4, 5.6); the ID retired, not reused"
        elif (part, rid, row) in CONFLICT_ANNEX:
            status, note = "CONFLICT", CONFLICT_ANNEX[(part, rid, row)]
        elif resol.startswith("ACCEPTED (CONFIRMED)"):
            status = "DONE"
            note = "nothing to apply (CONFIRMED)" + ("; operations touching the record come from other check rows or "
                                                     "rules (see op_ids)" if oids else "")
        elif changes and not oids:
            status, note = "DONE", "NO OPERATION FOUND BY TARGET"
            missing.append((part, rid, row, resol))
        else:
            status = "DONE"
            note = "applied as the RESOLUTION states it (marked in the text)"
        if row == "proposed" and rid != "FP-41":
            note = "adopted record added in full form (RESOLUTION 4); " + note
        out.append("\t".join([part, rid, row, resol, status, compact(oids),
                              ("section " + place) if place and not place.startswith("11.3 (") else (place or "-"), note]))
    res = C.read(os.path.join(C.ROOT, "inputs", "assembly",
                              "A11_AUDIT_CONSOLIDATED_RESOLUTION_AU1_TO_AU7_REV1_2026-12-16.txt"))
    items = res_items(res)
    RES_PLACE = {
        "3.6": ("14", "totals recomputed by script in section 14 (given 0; contested RQ-06, RQ-26, XF-22, GT-13, GT-18)"),
        "4": ("5 to 11 (n.3, n.4)", "13 adopted records added in full form under their proposed IDs; FP-41 retired, its "
                                    "evidence in LC-05 (see the ANNEX A proposal rows)"),
        "5.1": ("9.3 GT-18", "as 3.3"), "5.5": ("10.4 SH-28; 10.3 SH-58, SH-59", "as 2.4 and 4"),
        "5.9": ("11.3 LC-25; 1.8; 15.3", "as 4 and question Q3"),
        "7.3": ("-", "nothing to apply (spot re-reads that agree with the checks)"),
        "11": ("1.11", "carried in section 1.11 as the RESOLUTION states it, with its preventive control"),
        "12.1": ("5 to 11", "every ANNEX A row as resolved (rows above), with the named exceptions applied"),
        "12.3": ("8.3, 11.3; 5 to 11", "7.1 and 7.2 (items above) and the rules of section 8"),
        "12.4": ("10.3, 10.4, 11.3", "the six A.2 addenda applied in place of their earlier rows (ANNEX A addendum rows); "
                                     "the AU7 B.2 addendum applied in 11.2"),
        "12.5": ("5 to 11", "labels carried as each record states them; no KNOWN DEFECT given (section 14)"),
        "12.7": ("14", "counts recomputed by script from the assembled AUDIT"),
    }
    for k in range(1, 9):
        RES_PLACE["10.%d" % k] = ("13.2", "carried as an observation (RESOLUTION section 10 quoted in 13.2); no project "
                                          "record changed")
    for item, text in items:
        oids = ops_for_item(ops, item)
        status = "CONFLICT" if item in CONFLICT_RES else "DONE"
        place, pnote = RES_PLACE.get(item, (None, ""))
        if place is None:
            secs = sorted(set(C.SECTION_NO[o.split("-OP-")[0]] for o in oids))
            place = ", ".join(str(s) for s in secs) if secs else "-"
        note = "; ".join(x for x in (CONFLICT_RES.get(item, ""), pnote or ("applied by the operations listed" if oids
                                                                           else "nothing to apply")) if x)
        out.append("\t".join(["RES", item, "item", text[:150].replace("\t", " "), status, compact(oids),
                              ("section " + place) if place != "-" else "-", note]))
    if probe:
        print("ANNEX rows %d; RES items %d: %s" % (len(data), len(items), ", ".join(i for i, _ in items)))
        for m in missing:
            print("NO OPS:", m)
        for ln in out[len(data) + 1:]:
            f = ln.split("\t")
            print("RES %s | ops %s" % (f[1], f[5][:120]))
        return
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("ledger written: %d ANNEX A rows, %d RESOLUTION items" % (len(data), len(items)))


if __name__ == "__main__":
    main()
