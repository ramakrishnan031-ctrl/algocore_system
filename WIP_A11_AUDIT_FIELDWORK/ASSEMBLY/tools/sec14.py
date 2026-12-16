"""Build AUDIT section 14 (counts) by script from the assembled AUDIT, the operations file, the ledger, the intent-sources
file and the coverage keys; then compare with the RESOLUTION's expected counts (its section 13; slice lines from 1.1).
Usage: python3 -I -B sec14.py      Writes ASSEMBLY/tools/frag/sec14.md. Nothing is copied from the RESOLUTION except
the expected figures of the comparison table, which are written here as the RESOLUTION states them.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import counts as K  # noqa: E402

AUDIT = os.path.join(C.ASM, "A11_AUDIT_2026-12-16.md")
OPS = os.path.join(C.ASM, "ASSEMBLY_OPERATIONS.jsonl")
LEDGER = os.path.join(C.ASM, "ASSEMBLY_LEDGER.tsv")
ISFILE = os.path.join(C.ASM, "evidence", "A11_AUDIT_INTENT_SOURCES_2026-12-16.md")
KEYS = os.path.join(C.ROOT, "inputs", "assembly", "A11_AUDIT_COVERAGE_KEYS_2026-12-16.txt")
SEC2 = os.path.join(C.TOOLS, "frag", "sec2.md")
# RESOLUTION section 13 (expected; I/U/M per part) and 1.1 (slice-line verdicts per part), as written there
EXP = {"AU1": (20, 1, 19), "AU2": (32, 1, 18), "AU3": (31, 3, 12), "AU4": (37, 2, 22), "AU5": (27, 6, 18),
       "AU6": (30, 1, 28), "AU7": (17, 0, 8)}
EXP_SLICE = {"AU1": 54, "AU2": 93, "AU3": 122, "AU4": 125, "AU5": 111, "AU6": 94, "AU7": 108}
ALLOC_PINS = {"AU1": "2bcb25478d8a4c7e74a9e443df0f6a8acbcea1826cd89495b21042f75afe22c0",
              "AU2": "df26704445fe84a0b315d4345c075fa9c648e5df49163c67dc49f32509339040",
              "AU3": "ae206183f6642c2e86ab238819ed7f7862e83697c917c79e1b03ff1d43963468",
              "AU4": "38907fa93bdc20e4512ced10201909458ad73d4e18bf57b26db03eee48f156eb",
              "AU5": "dba8eba32211b13a9da642b1685e170ec75d951ccd523415e479f7a174343ada",
              "AU6": "57f2c004cdd5aef62853a3a30124c387af18707e37cbd3abc35667ca03e291fa",
              "AU7": "b957b905a0c086e1f183b579793f87616889c1451da911f322ee8201f81916a9"}
EXP_CONTESTED = ["RQ-06", "RQ-26", "XF-22", "GT-13", "GT-18"]
KINDS = [("disposition in AU", "added side (disposition in the primary part)"), ("cited only", "cited only (D-49, D-52 D1)"),
         ("not applicable", "not applicable"), ("reference only", "reference only"),
         ("stays as recorded", "stays as recorded"), ("allocation note", "allocation note"),
         ("OPEN FOR RAMA", "OPEN FOR RAMA, preserved"), ("CORRECTED", "CORRECTED"), ("EXTENDED", "EXTENDED"),
         ("NARROWED", "NARROWED"), ("CONFIRMED", "CONFIRMED"), ("ointer", "pointer"), ("read in full", "read in full"),
         ("answered", "answered"), ("UNKNOWN", "record outcome: UNKNOWN"), ("ISSUE", "record outcome: ISSUE"),
         ("MATCH", "record outcome: MATCH")]


def kind_of(entry):
    for w, name in KINDS:
        if w in entry:
            return name
    return "other wording (see the row)"


def main():
    audit = C.read(AUDIT)
    allrows, tot = K.compute(audit)
    out = ["## 14. Counts", "",
           "Made by script (ASSEMBLY/tools/sec14.py, with counts.py, over the assembled AUDIT, the operations file, the "
           "ledger, the intent-sources file and the coverage keys). Records are counted from the part sections: each "
           "\"##### <ID> — \" block in n.3 and n.4 by the first word of its \"Result and classification\" field, and "
           "each row of an n.4 table whose first cell is a record ID of the part (MATCH). Superseded draft wording kept "
           "after a correction marker (\"Draft wording: «...»\") and the markers themselves are not read by the tests. "
           "Expected totals are not proof; the comparison with the RESOLUTION's expected counts is at the end.", "",
           "### 14.1 Records by result", "",
           "| Part | ISSUE | UNKNOWN / NOT ESTABLISHED | MATCH | Records | Duplicated IDs | Anomalies (result against place) |",
           "|---|---|---|---|---|---|---|"]
    for part, c, nrec, dup, bad, kd, lat, mnr, ids in allrows:
        out.append("| %s | %d | %d | %d | %d | %s | %s |" % (part, c["ISSUE"], c["UNKNOWN"], c["MATCH"], nrec,
                                                            ", ".join(dup) or "none", ", ".join(bad) or "none"))
    out.append("| Total | %d | %d | %d | %d | | |" % (tot["ISSUE"], tot["UNKNOWN"], tot["MATCH"], sum(tot.values())))
    out += ["", "IDs not counted: FP-41 (retired; its finding is counted once, in LC-05; RESOLUTION 4, 8.5, 8.6). "
            "Retired intent-source IDs are not records. No ID is renumbered or reused.", "",
            "Record IDs by part (as counted):", ""]
    for part, c, nrec, dup, bad, kd, lat, mnr, ids in allrows:
        out.append("- %s: %s" % (part, ", ".join(ids)))
    out += ["", "### 14.2 KNOWN DEFECT and severity words, per part", "",
            "KNOWN DEFECT class of each block's result field, by script (rule: \"given\" only where the field gives "
            "\"KNOWN DEFECT (provisional)\" for the record itself; \"contested\" where the KNOWN DEFECT itself is called "
            "contested, or condition (d) is contested while no other condition fails or is not established; \"not "
            "considered\" where the field says so, (a) failing for want of a mechanism; \"considered, not given\" "
            "otherwise where the field considers the conditions). MATCH rows carry no KNOWN DEFECT field. Severity words: "
            "the records whose \"Severity or impact\" field uses \"latent\" or \"minor\" for the record or one of its "
            "parts, negated uses (\"not minor\", \"\\\"minor\\\" not used\", \"not latent\", \"no severity word\") not "
            "counted.", "",
            "| Part | KNOWN DEFECT given | contested (none given) | considered, not given | not considered ((a) fails) | "
            "not stated in the result field | \"latent\" (records) | \"minor\" (records) |",
            "|---|---|---|---|---|---|---|---|"]
    allc, allg = [], []
    for part, c, nrec, dup, bad, kd, lat, mnr, ids in allrows:
        allc += kd.get("contested", [])
        allg += kd.get("GIVEN?", [])
        out.append("| %s | %s | %s | %d | %d | %s | %d: %s | %d: %s |" % (
            part, ", ".join(kd.get("GIVEN?", [])) or "0", ", ".join(kd.get("contested", [])) or "0",
            len(kd.get("considered, not given", [])), len(kd.get("not considered", [])),
            ("%d: %s" % (len(kd["not stated"]), ", ".join(kd["not stated"]))) if kd.get("not stated") else "0",
            len(lat), ", ".join(lat) or "-", len(mnr), ", ".join(mnr) or "-"))
    out.append("| Total | %d | %d: %s | %d | %d | %d | %d | %d |" % (
        len(allg), len(allc), ", ".join(allc), sum(len(r[5].get("considered, not given", [])) for r in allrows),
        sum(len(r[5].get("not considered", [])) for r in allrows), sum(len(r[5].get("not stated", [])) for r in allrows),
        sum(len(r[6]) for r in allrows), sum(len(r[7]) for r in allrows)))
    out.append("")
    # coverage keys
    keys = [ln for ln in C.read(KEYS).split("\n") if ln and not ln.startswith("#")]
    sec2 = C.read(SEC2)
    secs = ["A", "B", "C", "D", "E", "F", "G", "H"]
    names = {"A": "points for the AUDIT", "B": "inherited items and records", "C": "Open Issues Register entries",
             "D": "UNKNOWN items", "E": "functions", "F": "FH rows", "G": "STUDY areas, flows and statement lines",
             "H": "section 19 lines"}
    rowkeys = {}
    for ln in sec2.split("\n"):
        m = re.match(r"^\| ((?:[A-H]-[\w-]+|FH-\d\d)) \| (.*?) \| (.*?) \| (.*) \| (.*?) \|$", ln)
        if m:
            rowkeys.setdefault(m.group(1), []).append(m.group(4))
    kc = {s: {} for s in secs}
    ksec = {}
    for ln in keys:
        f = [x.strip() for x in ln.split(" | ")]
        ksec[f[0]] = f[1]
    nrow = {s: 0 for s in secs}
    for key, s in ksec.items():
        cells = rowkeys.get(key, [])
        if len(cells) == 1:
            nrow[s] += 1
        for entry in (cells[0].split(" ;; ") if cells else []):
            k = kind_of(entry)
            kc[s][k] = kc[s].get(k, 0) + 1
    out += ["### 14.3 Coverage keys", "",
            "Keys per manifest section with exactly one row in section 2, and the outcome kinds of the parts' entries "
            "(one entry per part named by the key; the kind is the first of these words found in the entry, in this "
            "order: disposition in AU<k>, cited only, not applicable, reference only, stays as recorded, allocation note, "
            "OPEN FOR RAMA, CORRECTED, EXTENDED, NARROWED, CONFIRMED, pointer, read in full, answered, then a record "
            "outcome).", "", "| Manifest section | Keys | Keys with one row | Part entries by outcome kind |",
            "|---|---|---|---|"]
    for s in secs:
        nk = sum(1 for v in ksec.values() if v == s)
        kinds = "; ".join("%s %d" % (k, v) for k, v in sorted(kc[s].items(), key=lambda x: -x[1]))
        out.append("| %s (%s) | %d | %d | %s |" % (s, names[s], nk, nrow[s], kinds or "-"))
    out.append("| Total | %d | %d | |" % (len(ksec), sum(nrow.values())))
    fh = [k for k, s in ksec.items() if s == "F"]
    co = [k for k in ("FH-36", "FH-37", "FH-38") if any("cited only" in e for e in rowkeys.get(k, []))]
    e_ok = sum(1 for k, s in ksec.items() if s == "E" and rowkeys.get(k))
    fh_entries = sum(len(rowkeys[k][0].split(" ;; ")) for k in fh if rowkeys.get(k))
    out += ["", "E-IDs with an outcome: %d of %d. FH rows with an outcome: %d of %d (%d part entries, branch by branch "
            "as each part's section n.2.5 states them); FH-36, FH-37 and FH-38 \"cited only (D-49, D-52 D1)\": %s." % (
                e_ok, sum(1 for v in ksec.values() if v == "E"), sum(1 for k in fh if rowkeys.get(k)), len(fh),
                fh_entries, ", ".join(co) if len(co) == 3 else "only " + (", ".join(co) or "none")), ""]
    # keys per part: primary (first part named) and all named
    prim, alln = {p: 0 for p in C.DRAFTS}, {p: 0 for p in C.DRAFTS}
    for ln in keys:
        f = [x.strip() for x in ln.split(" | ")]
        ps = re.findall(r"AU[1-7]", f[2])
        ps = [p for i, p in enumerate(ps) if p not in ps[:i]]
        if not ps:
            continue
        if f[1] == "H":
            for p in ps:
                prim[p] += 1
        else:
            prim[ps[0]] += 1
        for p in ps:
            alln[p] += 1
    # IS, IC, RS
    ist = C.read(ISFILE)
    n_is = len(set(re.findall(r"^\| (IS-\d{3}) \|", ist, re.M)))
    n_ic = len(set(re.findall(r"^\| (IC-\d{3}) \|", ist, re.M)))
    n_rs = len(set(re.findall(r"^\| (RS-\d{2}) \|", ist, re.M)))
    n_loc = len(re.findall(r"^\| AU[1-7]C?-IS-\d{3} \| (?:IS-\d{3}|retired) \|", ist, re.M))
    n_ret = len(re.findall(r"^\| AU[1-7]C?-IS-\d{3} \| retired \|", ist, re.M))
    out += ["### 14.4 Intent sources", "", "IS numbers %d (IS-001 to IS-%03d); IC numbers %d; RS numbers %d; local IDs "
            "%d, of which %d retired (section 3)." % (n_is, n_is, n_ic, n_rs, n_loc, n_ret), ""]
    # operations
    ops = C.load_jsonl(OPS)
    kinds = ["CORRECT", "ADD", "MOVE", "POINTER", "PLAIN", "NOTE"]
    out += ["### 14.5 Operations per part and kind", "", "| Part | " + " | ".join(kinds) + " | Total |",
            "|---|" + "---|" * (len(kinds) + 1)]
    for p in sorted(C.DRAFTS):
        po = [o for o in ops if o["part"] == p]
        out.append("| %s | %s | %d |" % (p, " | ".join(str(sum(1 for o in po if o["kind"] == k)) for k in kinds), len(po)))
    out.append("| Total | %s | %d |" % (" | ".join(str(sum(1 for o in ops if o["kind"] == k)) for k in kinds), len(ops)))
    out.append("")
    # ledger
    led = [ln.split("\t") for ln in C.read(LEDGER).rstrip("\n").split("\n")[1:]]
    st = {}
    for r in led:
        key = ("ANNEX A" if r[0] != "RES" else "RESOLUTION items", r[4])
        st[key] = st.get(key, 0) + 1
    out += ["### 14.6 Ledger statuses", "", "| Ledger rows | DONE | NOT APPLICABLE | CONFLICT | Rows |", "|---|---|---|---|---|"]
    for grp in ("ANNEX A", "RESOLUTION items"):
        n = sum(v for (g, s), v in st.items() if g == grp)
        out.append("| %s | %d | %d | %d | %d |" % (grp, st.get((grp, "DONE"), 0), st.get((grp, "NOT APPLICABLE"), 0),
                                                st.get((grp, "CONFLICT"), 0), n))
    out.append("| Total | %d | %d | %d | %d |" % (sum(v for (g, s), v in st.items() if s == "DONE"),
                                                sum(v for (g, s), v in st.items() if s == "NOT APPLICABLE"),
                                                sum(v for (g, s), v in st.items() if s == "CONFLICT"), len(led)))
    out.append("")
    # comparison
    out += ["### 14.7 Recomputed against the RESOLUTION's expected counts (section 13; slice lines from 1.1)", "",
            "| Item | Expected (RESOLUTION) | Recomputed (this section) | Difference |", "|---|---|---|---|"]
    diffs = []
    for part, c, nrec, dup, bad, kd, lat, mnr, ids in allrows:
        e = EXP[part]
        got = (c["ISSUE"], c["UNKNOWN"], c["MATCH"])
        d = "none" if got == e else "differs"
        if d != "none":
            diffs.append(part)
        out.append("| %s records I/U/M | %d/%d/%d (%d) | %d/%d/%d (%d) | %s |" % (part, e[0], e[1], e[2], sum(e), got[0],
                                                                          got[1], got[2], nrec, d))
    et = tuple(sum(EXP[p][i] for p in EXP) for i in range(3))
    gt = (tot["ISSUE"], tot["UNKNOWN"], tot["MATCH"])
    out.append("| Total records I/U/M | %d/%d/%d (%d) | %d/%d/%d (%d) | %s |" % (et + (sum(et),) + gt + (sum(gt),) + (
        "none" if et == gt else "differs",)))
    out.append("| KNOWN DEFECT given | 0 | %d | %s |" % (len(allg), "none" if not allg else "differs"))
    out.append("| KNOWN DEFECT contested | 5: %s | %d: %s | %s |" % (", ".join(EXP_CONTESTED), len(allc), ", ".join(allc),
                                                                 "none" if sorted(allc) == sorted(EXP_CONTESTED) else "differs"))
    slice_n = {}
    for p in sorted(C.DRAFTS):
        path = os.path.join(C.ROOT, "inputs", "allocation", "%s_ALLOCATION.txt" % p)
        if C.sha256_file(path) != ALLOC_PINS[p]:
            raise SystemExit("STOP: allocation file differs from its pin: " + path)
        slice_n[p] = sum(1 for ln in C.read(path).split("\n") if not ln.startswith("#") and " | " in ln)
        d = slice_n[p] - EXP_SLICE[p]
        out.append("| %s slice lines (RESOLUTION 1.1) against the item lines of the part's allocation file | %d | %d "
                   "(keys naming the part in section 2.1, added sides included: %d) | %s |" % (
                       p, EXP_SLICE[p], slice_n[p], alln[p], "none" if d == 0 else "%+d (section 15.4)" % d))
        if d:
            diffs.append(p + " slice")
    out.append("| Slice lines, all parts | %d | %d | %s |" % (sum(EXP_SLICE.values()), sum(slice_n.values()),
                                                          "none" if sum(EXP_SLICE.values()) == sum(slice_n.values()) else "differs"))
    out += ["", "Differences: %s. A difference is reported, never adjusted to fit. The keys naming a part in section 2.1 "
            "exceed its slice lines where a key also names the part as an added side, or names several parts (section "
            "19 lines); every key has one row (14.3)." % (", ".join(diffs) or "none"), ""]
    with open(os.path.join(C.TOOLS, "frag", "sec14.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("sec14.md written; differences: %s; primary keys %s" % (diffs or "none", prim))


if __name__ == "__main__":
    main()
