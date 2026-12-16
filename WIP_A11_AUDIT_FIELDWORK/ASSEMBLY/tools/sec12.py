"""Build AUDIT section 12 (the three items OPEN FOR RAMA and the audit work that depends on them) by script.
Usage: python3 -I -B sec12.py [probe]
12.1 quotes STUDY section 19.1 (pinned) unchanged; 12.2 and 12.3 list every assembled record whose 'Depends on' field
(blocks) or row (MATCH table rows) names P7-S129, P7-S130 or P7-S132, sorted by the kind the field states under
RESOLUTION rule 8.1 ("the <clause> part" -> 12.2; "audit of facts the item names; the result does not turn on it" ->
12.3; a field naming both kinds is listed in both; a field that states neither kind is listed in 12.2 with its words
and marked, as RESOLUTION 9.1 lists it); 12.4 quotes STUDY 19.2 and 19.3 and the F-17 notes unchanged.
Writes ASSEMBLY/tools/frag/sec12.md; 'probe' prints the fields only.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import counts as K  # noqa: E402

AUDIT = os.path.join(C.ASM, "A11_AUDIT_2026-12-16.md")
STUDY = ("/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
         "A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/A11_STUDY_2026-12-12.md")
STUDY_SHA = "fc61ea519f8a12e940900a04d0942d2252052ef4658b63b104251932ff0e7026"
OFR = re.compile(r"P7-S1(?:29|30|32)")
# RESOLUTION 9.1, as written there (the assembler's comparison list; never a change to a record)
RES91 = {
    "P7-S129": ["GT-03"],
    "P7-S130": ["RQ-27", "GT-02", "GT-04", "GT-06", "GT-08", "GT-23", "GT-32", "GT-43", "GT-47", "GT-51", "LC-03", "LC-06"],
    "P7-S132": ["XF-48", "LC-11", "FP-02", "RQ-29", "LC-07", "XF-18", "XF-32"],
}


def records(audit):
    out = []
    for part in sorted(C.DRAFTS):
        n = C.SECTION_NO[part]
        pfx = K.PREFIX[part]
        txt = K.part_text(audit, part)
        for j in (3, 4):
            s = K.subsec(txt, n, j)
            for rid, head, body in K.blocks(s, pfx):
                dep = K.field(body, "Depends on")
                res = K.field(body, "Result and classification")
                out.append({"part": part, "id": rid, "place": "%d.%d" % (n, j), "form": "block", "dep": dep,
                            "result": (res.split()[0].strip(".,;:()") if res else "?")})
            if j == 4:
                for m in re.finditer(r"^\| (%s-\d{2}) \|(.*)$" % pfx, s, re.M):
                    row = m.group(2)
                    hits = sorted(set(OFR.findall(row)))
                    out.append({"part": part, "id": m.group(1), "place": "%d.4" % n, "form": "row",
                                "dep": ("row names " + ", ".join(hits) + ": " + K.re.sub(r"\s+", " ", row).strip()[:0])
                                if hits else "", "rowtext": row, "result": "MATCH"})
    return out


def kind(dep):
    d = dep.lower()
    facts = "audit of facts" in d
    clause = bool(re.search(r"\bthe [^;:()]*? part\b", d)) or "clause" in d
    return facts, clause


EVID = ("/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
        "A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/")
EV = {"P4": ("A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md",
             "b5e40992669394c71e73174522b79c118724a788873c3dba3ffd5fdd0b698555"),
      "P5": ("A11_CNC_GTT_PROTECTION_2026-12-12.md", "443a50e52bda451f9e5e71875438911259b1017da79ca0337645f136bc88a9ae")}


def pinned(path, sha):
    if C.sha256_file(path) != sha:
        raise SystemExit("STOP: pinned file differs: " + path)
    return C.read(path)


def dep_text(r):
    if r["form"] == "block":
        return r["dep"]
    m = re.search(r"Depends on:(.*?)(?= \(corrected at| \| |\|\s*$|$)", r["rowtext"])
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else r["dep"]


def short(s, n=700):
    s = re.sub(r"\s+", " ", s).strip().replace("|", "/")
    s = re.sub(r" ?\(corrected at (?:check|resolution):.*$", "", s) if "Draft wording" in s else s
    return s if len(s) <= n else s[:n].rstrip() + " …"


def main():
    probe = len(sys.argv) > 1 and sys.argv[1] == "probe"
    audit = C.read(AUDIT)
    recs = records(audit)
    hit = [r for r in recs if OFR.search(r["dep"])]
    if probe:
        for r in hit:
            print("%s %s %s %s | %s" % (r["part"], r["id"], r["place"], r["form"], r["dep"][:400]))
        print("records naming an item in 'Depends on' or row: %d" % len(hit))
        return
    study = pinned(STUDY, STUDY_SHA)
    a = study.index("### 19.1 OPEN FOR RAMA")
    b = study.index("### 19.2 Answered")
    c = study.index("### 19.3 Allocation notes")
    d = study.index("## 20. Evidence index")
    q191 = study[a:b].rstrip("\n").split("\n")[1:]
    q192 = study[b:c].rstrip("\n").split("\n")[1:]
    q193 = study[c:d].rstrip("\n").split("\n")[1:]
    notes = []
    for pfx, sid in (("P4", "P4-S191"), ("P4", "P4-S193"), ("P5", "P5-S121")):
        t = pinned(EVID + EV[pfx][0], EV[pfx][1])
        m = re.search(r"^- %s (?:\[FACT\]|FACT) .*?\(STUDY section 19\.3\)\." % sid, t, re.S | re.M)
        if not m:
            raise SystemExit("STOP: statement not found: " + sid)
        notes.append((sid, EV[pfx][0], t[:m.start()].count("\n") + 1, m.group(0)))
    deps = []
    for r in recs:
        dt = dep_text(r) if r["form"] == "row" else r["dep"]
        if not OFR.search(dt):
            continue
        dl = dt.lower()
        lead = dt.split("(OPEN FOR RAMA)")[0] if "(OPEN FOR RAMA)" in dt else dt
        items = sorted(set(OFR.findall(lead))) or sorted(set(OFR.findall(dt)))
        if dl.startswith("none"):
            deps.append((r, dt, "none", items))
            continue
        if "audit of facts" in dl or "result does not turn" in dl:
            k = "facts"
        elif re.search(r"\(open for rama\): the [^;]*? part\b", dl):
            k = "clause"
        else:
            k = "other"
        deps.append((r, dt, k, items))
    out = ["## 12. The three items OPEN FOR RAMA and the audit work that depends on them", "",
           "Made by script (ASSEMBLY/tools/sec12.py) from STUDY section 19 and two evidence files (quoted unchanged) and from "
           "the \"Depends on\" field of every assembled record (blocks) or the \"Depends on\" words of its row (MATCH "
           "table rows). P7-S129, P7-S130 and P7-S132 stay OPEN FOR RAMA: nothing here answers, relabels, narrows or "
           "closes them, names an owner topic for them or turns them into allocation notes. RESOLUTION rule 8.1: every "
           "mark is kept, and each field names what depends, either \"P7-S1xx (OPEN FOR RAMA): the <clause> part\" "
           "where a result turns on the open question, or \"P7-S1xx (OPEN FOR RAMA): audit of facts the item names; the "
           "result does not turn on it\". The script sorts each field by those words only; a field in other words is "
           "carried as written and listed apart (12.2 (b)), not sorted by the assembler.", "",
           "### 12.1 P7-S129, P7-S130 and P7-S132 as STUDY section 19.1 states them", "",
           "Quoted unchanged from the STUDY, section 19.1:", ""]
    out += ["> " + ln if ln.strip() else ">" for ln in q191]
    out += ["", "### 12.2 Records whose result turns on one of them, by clause", "",
            "(a) Fields in rule 8.1's clause form (\"the <clause> part\"):", "",
            "| Record | Part and place | Item | \"Depends on\", as the record states it |", "|---|---|---|---|"]

    def rowf(r, dt, items):
        return "| %s | %s, %s (%s) | %s | %s |" % (r["id"], r["part"], r["place"], r["form"], ", ".join(items), short(dt))
    for r, dt, k, items in deps:
        if k == "clause":
            out.append(rowf(r, dt, items))
    out += ["", "(b) Fields that name an item in other words (carried as written; the kind under rule 8.1 is not stated in "
            "its words, and RESOLUTION 9.1 lists these records without stating it for them; POINT FOR CLAUDE, section "
            "15.4):", "",
            "| Record | Part and place | Item | \"Depends on\", as the record states it |", "|---|---|---|---|"]
    for r, dt, k, items in deps:
        if k == "other":
            out.append(rowf(r, dt, items))
    out += ["", "### 12.3 Records that audit facts the item names, the result not turning on it", "",
            "| Record | Part and place | Item | \"Depends on\", as the record states it |", "|---|---|---|---|"]
    for r, dt, k, items in deps:
        if k == "facts":
            out.append(rowf(r, dt, items))
    out += ["", "Records whose field names one of the items but depends on none (the field says why; RESOLUTION 9.1: RQ-06 and "
            "XF-09 removed by the checks and upheld):", "",
            "| Record | Part and place | \"Depends on\", as the record states it |", "|---|---|---|"]
    for r, dt, k, items in deps:
        if k == "none":
            out.append("| %s | %s, %s | %s |" % (r["id"], r["part"], r["place"], short(dt)))
    # comparison with RESOLUTION 9.1 and with the drafts' section 10
    have = {}
    for r, dt, k, items in deps:
        if k != "none":
            for it in items:
                have.setdefault(it, []).append(r["id"])
    out += ["", "Comparison with RESOLUTION 9.1 (by script; AU3 and AU6: none):", "",
            "| Item | RESOLUTION 9.1 | Assembled records naming it (not \"none\") | Difference |", "|---|---|---|---|"]
    for it in ("P7-S129", "P7-S130", "P7-S132"):
        r91 = RES91[it]
        hv = have.get(it, [])
        diff = sorted(set(r91) ^ set(hv))
        out.append("| %s | %s | %s | %s |" % (it, ", ".join(r91), ", ".join(hv) or "none",
                                            ", ".join(diff) if diff else "none"))
    out += ["", "The drafts' section 10 lists (not carried as text; their content is the table above, with the checks' "
            "corrections as upheld): record IDs each draft's section 10 names:", "",
            "| Part | Record IDs named in the draft's section 10 | Assembled records of the part naming an item | Not in both |",
            "|---|---|---|---|"]
    for part in sorted(C.DRAFTS):
        t = C.draft_text(part)
        s = re.search(r"^## 10\.? ", t, re.M).start()
        e = re.search(r"^## 11\.? ", t, re.M).start()
        ids = []
        for x in re.findall(r"\b(?:FP|RQ|SB|XF|GT|SH|LC)-\d{2}\b", t[s:e]):
            if x not in ids:
                ids.append(x)
        mine = []
        for r, dt, k, items in deps:
            if k != "none" and r["part"] == part and r["id"] not in mine:
                mine.append(r["id"])
        diff = [x for x in ids if x not in mine] + [x for x in mine if x not in ids]
        out.append("| %s | %s | %s | %s |" % (part, ", ".join(ids) or "none", ", ".join(mine) or "none",
                                            ", ".join(diff) or "none"))
    out += ["", "The differences are listed, not resolved by the assembler. A draft's section 10 also names records as "
            "cross-references or as related records (for example AU7's list of other parts' records, AU3's SB-34 and "
            "SB-43); the records the checks took out of the list (RQ-06, XF-09: RESOLUTION 6 and 9.1) and the adopted "
            "GT-51 (RESOLUTION 4, 5.2) follow the RESOLUTION; the assembled \"Depends on\" fields above govern.", "",
            "### 12.4 P7-S131 answered and the allocation notes, carried unchanged", "",
            "Quoted unchanged from the STUDY, section 19.2:", ""]
    out += ["> " + ln if ln.strip() else ">" for ln in q192]
    out += ["", "Quoted unchanged from the STUDY, section 19.3 (P7-S119 to P7-S128):", ""]
    out += ["> " + ln if ln.strip() else ">" for ln in q193]
    out += ["", "The F-17 allocation notes (accepted at the STUDY review), quoted unchanged from the evidence files:", ""]
    for sid, fn, ln, txt in notes:
        out += ["%s (evidence/%s, line %d):" % (sid, fn, ln), ""]
        out += ["> " + x if x.strip() else ">" for x in txt.split("\n")]
        out.append("")
    with open(os.path.join(C.TOOLS, "frag", "sec12.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("sec12.md written: clause %d, other %d, facts %d, none %d" % tuple(
        sum(1 for x in deps if x[2] == k) for k in ("clause", "other", "facts", "none")))


if __name__ == "__main__":
    main()
