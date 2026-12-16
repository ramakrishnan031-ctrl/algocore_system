"""Count the assembled records (AUDIT section 14) by script from the assembled AUDIT.
Usage: python3 -I -B counts.py [frag]
Records: '##### <ID> — ' blocks in n.3 and n.4 (result = first word of the 'Result and classification:' field) and the
rows of the n.4 tables whose first cell is a record ID of the part (result MATCH). Prints per part and overall; with
'frag' also writes ASSEMBLY/tools/frag/sec14_records.md.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

AUDIT = os.path.join(C.ASM, "A11_AUDIT_2026-12-16.md")
PREFIX = {"AU1": "FP", "AU2": "RQ", "AU3": "SB", "AU4": "XF", "AU5": "GT", "AU6": "SH", "AU7": "LC"}


def part_text(audit, part):
    n = C.SECTION_NO[part]
    m = re.search(r"^## %d\. Part %s .*$" % (n, part), audit, re.M)
    nxt = re.search(r"^## ", audit[m.end():], re.M)
    return audit[m.start(): m.end() + (nxt.start() if nxt else len(audit))]


def subsec(txt, n, j):
    m = re.search(r"^### %d\.%d .*$" % (n, j), txt, re.M)
    if not m:
        return ""
    nxt = re.search(r"^### ", txt[m.end():], re.M)
    return txt[m.start(): m.end() + (nxt.start() if nxt else len(txt))]


def blocks(txt, pfx):
    out = []
    hs = list(re.finditer(r"^##### (%s-\d{2}) — (.*)$" % pfx, txt, re.M))
    for i, h in enumerate(hs):
        end = hs[i + 1].start() if i + 1 < len(hs) else len(txt)
        nxt = re.search(r"^#{1,4} ", txt[h.end():end], re.M)
        body = txt[h.start(): h.end() + nxt.start()] if nxt else txt[h.start():end]
        out.append((h.group(1), h.group(2), body))
    return out


def field(body, name):
    m = re.search(r"^- (?:\*\*)?%s:(?:\*\*)?(.*?)(?=\n- |\n#|\Z)" % re.escape(name), body, re.S | re.M)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""


def kd_class(res, heading):
    t = (res + " " + heading)
    tl = t.lower()
    if re.search(r"known defect[^.;]{0,40}contested|contested[^.;]{0,25}known defect", tl):
        return "contested"
    if re.search(r"known defect[^.;]*not considered", tl):
        return "not considered"
    if re.search(r"known defect[^.]*considered", tl) or "not given" in tl or "not supported" in tl:
        return "considered, not given"
    if "known defect (provisional)" in tl:
        return "GIVEN?"
    return "not stated"


def sev(body):
    s = field(body, "Severity or impact")
    sl = s.lower().replace('"', "").replace("«", "").replace("»", "")
    sl = re.sub(r"draft wording: .*?(?=$|\(corrected|\(added)", " ", sl)
    neg = r"(?<!not )(?<!no )(?<!withdrawn: )"
    lat = bool(re.search(neg + r"\blatent\b(?! word)", sl))
    mnr = bool(re.search(neg + r"\bminor\b(?! word)", sl))
    return lat, mnr, s


def main():
    audit = C.read(AUDIT)
    tot = {"ISSUE": 0, "UNKNOWN": 0, "MATCH": 0}
    lines = []
    allrows = []
    for part in sorted(C.DRAFTS):
        n = C.SECTION_NO[part]
        pfx = PREFIX[part]
        txt = part_text(audit, part)
        s3, s4 = subsec(txt, n, 3), subsec(txt, n, 4)
        recs = []
        for where, s in (("n.3", s3), ("n.4", s4)):
            for rid, head, body in blocks(s, pfx):
                res = field(body, "Result and classification")
                w = res.split()[0].strip(".,;:()") if res else "?"
                w = "UNKNOWN" if w.startswith("UNKNOWN") else w
                lat, mnr, svt = sev(body)
                recs.append({"id": rid, "where": where, "form": "block", "result": w, "kd": kd_class(res, head),
                             "latent": lat, "minor": mnr})
        for mrow in re.finditer(r"^\| (%s-\d{2}) \|(.*)$" % pfx, s4, re.M):
            cells = mrow.group(2)
            lat = bool(re.search(r"(?<!not )\blatent\b", cells.lower()))
            recs.append({"id": mrow.group(1), "where": "n.4", "form": "row", "result": "MATCH", "kd": "n/a",
                         "latent": lat, "minor": False})
        ids = [r["id"] for r in recs]
        dup = sorted(set(i for i in ids if ids.count(i) > 1))
        c = {"ISSUE": 0, "UNKNOWN": 0, "MATCH": 0}
        bad = []
        for r in recs:
            if r["result"] in c:
                c[r["result"]] += 1
            else:
                bad.append(r["id"] + ":" + r["result"])
            if r["where"] == "n.3" and r["result"] == "MATCH":
                bad.append(r["id"] + ": MATCH in n.3")
            if r["where"] == "n.4" and r["result"] != "MATCH":
                bad.append(r["id"] + ": %s in n.4" % r["result"])
        for k in tot:
            tot[k] += c[k]
        kd = {}
        for r in recs:
            kd.setdefault(r["kd"], []).append(r["id"])
        lat = [r["id"] for r in recs if r["latent"]]
        mnr = [r["id"] for r in recs if r["minor"]]
        allrows.append((part, c, len(recs), dup, bad, kd, lat, mnr, sorted(ids)))
        print("%s: I/U/M %d/%d/%d = %d records; duplicates %s; anomalies %s" % (
            part, c["ISSUE"], c["UNKNOWN"], c["MATCH"], len(recs), dup or "none", bad or "none"))
        print("   KD:", {k: len(v) for k, v in kd.items()}, "contested:", kd.get("contested", []),
              "GIVEN?:", kd.get("GIVEN?", []))
        print("   latent (%d): %s" % (len(lat), ", ".join(lat)))
        print("   minor (%d): %s" % (len(mnr), ", ".join(mnr)))
    print("TOTAL I/U/M %d/%d/%d = %d" % (tot["ISSUE"], tot["UNKNOWN"], tot["MATCH"], sum(tot.values())))
    if len(sys.argv) > 1:
        out = ["| Part | ISSUE | UNKNOWN / NOT ESTABLISHED | MATCH | Records | Blocks in n.3 / n.4, rows in n.4 |",
               "|---|---|---|---|---|---|"]
        for part, c, nrec, dup, bad, kd, lat, mnr, ids in allrows:
            out.append("| %s | %d | %d | %d | %d | %s |" % (part, c["ISSUE"], c["UNKNOWN"], c["MATCH"], nrec,
                                                          "IDs: " + ", ".join(ids)))
        out.append("| Total | %d | %d | %d | %d | |" % (tot["ISSUE"], tot["UNKNOWN"], tot["MATCH"], sum(tot.values())))
        out.append("")
        out.append("| Part | KNOWN DEFECT given | contested (none given) | considered, not given | not considered "
                   "((a) fails) | not stated in the result field | latent (records) | minor (records) |")
        out.append("|---|---|---|---|---|---|---|---|")
        for part, c, nrec, dup, bad, kd, lat, mnr, ids in allrows:
            out.append("| %s | %s | %s | %d | %d | %d | %d: %s | %d: %s |" % (
                part, ", ".join(kd.get("GIVEN?", [])) or "0", ", ".join(kd.get("contested", [])) or "0",
                len(kd.get("considered, not given", [])), len(kd.get("not considered", [])),
                len(kd.get("not stated", [])), len(lat), ", ".join(lat) or "-", len(mnr), ", ".join(mnr) or "-"))
        with open(os.path.join(C.TOOLS, "frag", "sec14_records.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
