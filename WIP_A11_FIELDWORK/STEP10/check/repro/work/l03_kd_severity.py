#!/usr/bin/env python3
"""A11 step 10, drafting helper: L03, KNOWN DEFECT classes and severity words (record section 10; S9-P04; S9-X03).
Run: python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l03_kd_severity.py
Input: the AUDIT at 10a51ac (git show; SHA-256 checked).
Part A copies AUDIT 14.2's table as printed (lines 12766-12775). Part B applies 14.2's stated rule (AUDIT line
12764) to each of the 212 record blocks, with the rule's order as precedence (given; contested; not considered;
considered, not given; otherwise not stated), on the "Result and classification" field with markers and kept draft
wordings left out. 14.2 does not print which column it put each block in and its script is not committed, so Part B
is a derivation (INTERPRETATION), compared with 14.2's per-part counts. Part C derives the severity words by 14.2's
stated rule (the "Severity or impact" field; the four negated forms it names not counted) and compares them ID for
ID with 14.2's printed lists. Part D prints the fields of XF-61 and LC-25 (S9-X03; OIR A11-72 and A11-73).
Output: raw/L03_kd_severity.txt.
"""
import re
import sys

sys.path.insert(0, "/home/user/a11_step10_fieldwork/check/repro/work")
import lib  # noqa: E402

CATS = ["given", "contested", "considered, not given", "not considered", "not stated"]


def kd_class(text):
    t = lib.strip_markers(text)
    low = t.lower()
    for sent in re.split(r"(?<=\.)\s+", t):
        s = sent.lower()
        if ("known defect (provisional)" in s and "'s known defect (provisional)" not in s
                and not re.search(r"not given|none given|no known defect|stays", s)):
            return "given"
    # the KNOWN DEFECT itself called contested; or (d) contested while no other condition fails or is not established
    if re.search(r"known defect[^.;]{0,40}contested", low):
        return "contested"
    if re.search(r"\(d\)[^.;]*contested", low) and not re.search(r"\([abc]\)[^;]*?(fails|not established)", low):
        return "contested"
    if "not considered" in low:
        return "not considered"
    if "known defect" in low or re.search(r"\(a\) holds|\(a\) fails|\(b\) holds|\(b\) fails", low):
        return "considered, not given"
    return "not stated"


NEG = ["not minor", "\"minor\" not used", "not latent", "no severity word"]


NEG2 = ["no latent word", "no \"latent\" word", "not \"minor\"", "\"minor\" not given", "\"minor\" is not used",
        "not \"latent\"", "\"latent\" is not supported", "\"latent\" not used", "no \"minor\"", "not a \"minor\""]


def sev_words(text, extended=False):
    """Rule 1: 14.2's four negated forms removed, letter case ignored; then "latent" / "minor" searched.
    Rule 2 (extended=True): also the further negated forms of NEG2 (a reading test only)."""
    t = lib.strip_markers(text).lower()
    for n in NEG + (NEG2 if extended else []):
        t = t.replace(n.lower(), " ")
    return ("latent" in t, "minor" in t)


def main():
    L = lib.lines_of("AUDIT")
    recs = lib.audit_records(L)
    blocks = [r for r in recs if r["kind"] == "block"]
    out = ["L03 KNOWN DEFECT classes and severity words (AUDIT at %s, SHA-256 %s)" % (lib.COMMIT[:7],
                                                                                    lib.sha_of("AUDIT")), ""]
    a, b = lib.subsection_bounds(L, "14.2")
    rows = {}
    out.append("A. AUDIT 14.2 as printed (unit: record blocks; 212 blocks = 208 ISSUE and UNKNOWN records + 4 MATCH "
               "blocks)")
    for i in range(a, b + 1):
        l = L[i - 1]
        if l.startswith("| AU") or l.startswith("| Total"):
            c = lib.split_row(l)
            rows[c[0]] = (c, i)
            out.append("line %d: %s" % (i, " | ".join(c)))
    out += ["", "B. Derived placement by 14.2's stated rule (INTERPRETATION): per part, counts and IDs"]
    tot = {k: 0 for k in CATS}
    place = {}
    for au, n, pre in lib.PARTS:
        pb = [r for r in blocks if r["part"] == au]
        by = {k: [] for k in CATS}
        for r in pb:
            k = kd_class(r["fields"]["Result and classification"][1])
            by[k].append(r["id"])
            place[r["id"]] = k
        pr = rows[au][0]
        printed = {"given": pr[1], "contested": pr[2], "considered, not given": pr[3], "not considered": pr[4],
                   "not stated": pr[5]}
        for k in CATS:
            tot[k] += len(by[k])
            pv = printed[k]
            pcount = pv.split(":")[0].strip() if ":" in pv else pv.strip()
            if k == "contested" and pv.strip() not in ("0",):
                pcount = str(len([x for x in pv.split(",") if x.strip()]))
            out.append("%s %s: derived %d [%s]; 14.2 printed %s -> %s" % (
                au, k, len(by[k]), ", ".join(by[k]), pv, "EQUAL" if str(len(by[k])) == pcount else "DIFF"))
    out.append("Totals derived: " + "; ".join("%s %d" % (k, tot[k]) for k in CATS))
    out.append("Totals printed (line %d): %s" % (rows["Total"][1], " | ".join(rows["Total"][0][1:6])))
    # unit split: ISSUE and UNKNOWN records versus MATCH blocks
    out += ["", "B2. The derived placement split by unit"]
    for k in CATS:
        iu = [r["id"] for r in blocks if place[r["id"]] == k and lib.record_result(r) != "MATCH"]
        mb = [r["id"] for r in blocks if place[r["id"]] == k and lib.record_result(r) == "MATCH"]
        out.append("%s: ISSUE and UNKNOWN records %d; MATCH blocks %d [%s]" % (k, len(iu), len(mb), ", ".join(mb)))
    out.append("BEGIN TABLE L03_KD_PRINTED")
    hdr = [i for i in range(a, b + 1) if L[i - 1].startswith("| Part |")][0]
    out.append(L[hdr - 1])
    out.append(L[hdr])
    for i in range(hdr + 2, b + 1):
        if L[i - 1].startswith("| AU") or L[i - 1].startswith("| Total"):
            out.append(L[i - 1])
    out.append("END TABLE L03_KD_PRINTED")
    out.append("L03_KD_PRINTED: AUDIT 14.2's table, lines %d to %d, unchanged" % (hdr, b - 1 if not L[b - 1].strip()
                                                                                   else b))
    out.append("BEGIN TABLE L03_KD_DERIVED")
    out.append("| KNOWN DEFECT class (AUDIT 14.2's column) | Record blocks, derived (INTERPRETATION) | of them ISSUE "
               "and UNKNOWN / NOT ESTABLISHED records | of them MATCH blocks | Record IDs (derived) |")
    out.append("|---|---|---|---|---|")
    tb = ti = tm = 0
    for k in CATS:
        ids = [r["id"] for r in blocks if place[r["id"]] == k]
        iu = [r["id"] for r in blocks if place[r["id"]] == k and lib.record_result(r) != "MATCH"]
        mb = [r["id"] for r in blocks if place[r["id"]] == k and lib.record_result(r) == "MATCH"]
        tb, ti, tm = tb + len(ids), ti + len(iu), tm + len(mb)
        out.append("| %s | %d | %d | %d | %s |" % (k, len(ids), len(iu), len(mb), ", ".join(ids) or "-"))
    out.append("| Total | %d | %d | %d | |" % (tb, ti, tm))
    out.append("END TABLE L03_KD_DERIVED")
    out += ["", "C. Severity words: 14.2's printed lists (FACT), and two script readings compared ID for ID "
            "(unit: records). Rule 1: only the four negated forms 14.2 names are left out (case ignored). Rule 2: "
            "also further negated forms (NEG2 in this script). Neither reading is 14.2's script, which is not "
            "committed."]
    allsev = {False: True, True: True}
    printed_all = {"latent": [], "minor": []}
    for au, n, pre in lib.PARTS:
        pb = [r for r in blocks if r["part"] == au]
        pr = rows[au][0]
        plat = [x.strip() for x in pr[6].split(":", 1)[1].split(",")] if ":" in pr[6] else []
        pmin = [x.strip() for x in pr[7].split(":", 1)[1].split(",")] if ":" in pr[7] else []
        plat = [x for x in plat if x and x != "-"]
        pmin = [x for x in pmin if x and x != "-"]
        printed_all["latent"] += plat
        printed_all["minor"] += pmin
        out.append("%s printed (line %d): latent %d [%s]; minor %d [%s]" % (au, rows[au][1], len(plat),
                                                                          ", ".join(plat), len(pmin), ", ".join(pmin)))
        for ext in (False, True):
            lat = [r["id"] for r in pb if sev_words(r["fields"]["Severity or impact"][1], ext)[0]]
            mnr = [r["id"] for r in pb if sev_words(r["fields"]["Severity or impact"][1], ext)[1]]
            okl = sorted(lat) == sorted(plat)
            okm = sorted(mnr) == sorted(pmin)
            allsev[ext] = allsev[ext] and okl and okm
            out.append("   rule %d: latent %d, %s (only derived: %s; only printed: %s); minor %d, %s (only derived: "
                       "%s; only printed: %s)" % (
                           2 if ext else 1, len(lat), "EQUAL" if okl else "DIFF",
                           ", ".join(x for x in lat if x not in plat) or "none",
                           ", ".join(x for x in plat if x not in lat) or "none", len(mnr), "EQUAL" if okm else "DIFF",
                           ", ".join(x for x in mnr if x not in pmin) or "none",
                           ", ".join(x for x in pmin if x not in mnr) or "none"))
    out.append("Printed totals: latent %d records; minor %d records; distinct IDs %d and %d" % (
        len(printed_all["latent"]), len(printed_all["minor"]), len(set(printed_all["latent"])),
        len(set(printed_all["minor"]))))
    out.append("Rule 1 equal to the printed lists in every part: %s; rule 2: %s" % (allsev[False], allsev[True]))
    both = [x for x in printed_all["latent"] if x in printed_all["minor"]]
    out.append("Records in both printed lists (latent and minor): %s" % (", ".join(both) or "none"))
    out += ["", "D. S9-X03: the severity fields of XF-61 and LC-25 (markers left out), with their lines"]
    for rid in ("XF-61", "LC-25"):
        r = [x for x in blocks if x["id"] == rid][0]
        f = r["fields"]["Severity or impact"]
        out.append("%s (AUDIT line %d): %s" % (rid, f[0], lib.strip_markers(f[1])))
    lib.write_raw("L03_kd_severity.txt", out)
    print("derived totals:", tot, "; severity rule1/rule2 equal:", allsev[False], allsev[True])


if __name__ == "__main__":
    main()
