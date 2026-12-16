"""Write the section G rows (one per IS number) into ASSEMBLY_CHECK/tools/body/G_rows.md from tools/out/g/g_auto.tsv and the
verdict lists below (each list read and decided by the checker; see section G's text and findings AC-020 to AC-024).
Usage: python3 -I -B make_G.py [first IS number] [last IS number]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g_check as G  # noqa: E402

OUT = G.F + "/ASSEMBLY_CHECK/tools/out/g/g_auto.tsv"
BODY = G.F + "/ASSEMBLY_CHECK/tools/body/G_rows.md"

QUOTE = {  # AC-020: quote cut at an escaped pipe (or a raw pipe in the check's row), remainder in the citing cell
    "IS-034": "AU1 L1160", "IS-041": "AU1 L1169", "IS-104": "AU2 L1519", "IS-169": "AU3 L1609", "IS-171": "AU3 L1611",
    "IS-172": "AU3 L1612", "IS-303": "AU5 L1606", "IS-328": "AU6 L759", "IS-429": "AU2_CHECK L321",
    "IS-430": "AU2_CHECK L322", "IS-465": "AU4_CHECK L389", "IS-468": "AU5_CHECK L330", "IS-469": "AU5_CHECK L331",
    "IS-470": "AU5_CHECK L332", "IS-489": "AU6_CHECK L455", "IS-504": "AU7_CHECK L289 (raw pipe in the check's own row)",
}
BACKSLASH = {"IS-245": "AU4 L1769"}  # AC-020: escaped pipe inside code re-escaped (an extra backslash)
KIND = {}  # AC-022
for n in range(185, 212):
    KIND["IS-%03d" % n] = "SEM docstring or comment typed \"configuration\" with the configuration label (\"sem l\" read as \"em l\")"
for n in ("IS-360", "IS-367", "IS-401"):
    KIND[n] = "code comment typed \"configuration\" with the configuration label"
for n in ("IS-024", "IS-279", "IS-368", "IS-369", "IS-442", "IS-443", "IS-444"):
    KIND[n] = "docs/locked_decisions.yaml (a legacy decision document) typed \"configuration\" with the committed-value label"
for n in ("IS-052", "IS-251", "IS-354"):
    KIND[n] = "code docstring typed \"document\""
KIND["IS-111"] = "a docs/SYSTEM_MAP.md entry typed \"test (stated expectation)\" (it only names a test)"
KIND["IS-504"] = "an approved project record (A01 AUDIT) typed \"document\" and labelled HISTORICAL (the AU7 check's label), unlike IS-427 and IS-439 (\"earlier project record\")"
DATE = {  # AC-023
    "IS-016": "\"4-Aug\" is the planned flip the comment names, not the source's date; right: not stated",
    "IS-310": "\"04-Aug\" is the flip the passage names; right: not stated",
    "IS-311": "\"4-Aug\" is the flip the passage names; the file is dated 01aug2026 in its name",
    "IS-435": "\"19-Jun\" is the incident the docstring names; right: not stated",
    "IS-457": "\"16-Jun\" is the date of a commit the passage lists; the document is dated 22jul2026 in its name",
    "IS-477": "\"08-Jul\" is the date of a logged event the passage counts; right: not stated",
    "IS-490": "\"24-Jul\" is the date of an event the passage counts; the first file is dated 28-Jul-2026 in its name",
    "IS-014": "gives only the first of two dates the cell names (11-Nov-2026 for A03-31; 30-Nov-2026 for A08-23)",
}
for n, d in (("IS-046", "2026-07-24"), ("IS-062", "2026-09-03"), ("IS-122", "22jul2026"), ("IS-170", "05jul2026"),
             ("IS-171", "2026-06-01"), ("IS-255", "07jul2026"), ("IS-256", "25jul2026"), ("IS-259", "05jul2026"),
             ("IS-263", "2026-09-03"), ("IS-323", "30jul2026"), ("IS-353", "25jul2026"), ("IS-424", "22jul2026"),
             ("IS-449", "2026-07-24"), ("IS-451", "01aug2026"), ("IS-470", "21jul2026"), ("IS-476", "30jul2026"),
             ("IS-487", "25jul2026"), ("IS-489", "01aug2026"), ("IS-504", "2026-11-05")):
    DATE[n] = "\"not stated\" although the file name dates the source (%s), as other rows of the same kind carry" % d
NOTES = {  # AC-024: an upheld correction of the cited source row, applied in the AUDIT's n.9, not carried here
    "IS-218": "AU4-IS-037: file:lines stay \"KS L1600-1603, L1642-1648\"; AU4-OP-043 (AU4 check D correction 3; RESOLUTION 6 (AU4)) gives \"KS L1642-1646\"",
    "IS-371": "AU7-IS-001: file:lines stay \"L1526-1532\"; AU7-OP-062 (AU7 check D correction 2; RESOLUTION 6 (AU7)) gives \"L1526-1531 (L1532 continues)\"",
    "IS-168": "AU3-IS-032: AU3 check D.3's note (stale line references inside the quoted reason; EM L22-L23 stale) added by AU3-OP-080 is not carried",
    "IS-223": "AU4-IS-043: AU4 check D correction 1 (\"populated for symmetry\" is the contradicted part) added by AU4-OP-044 is not carried",
    "IS-247": "AU4-IS-068: AU4 check D correction 2 (also for XF-22) added by AU4-OP-045 is not carried",
    "IS-373": "AU7-IS-003: AU7 check D correction 1 added by AU7-OP-063 is not carried",
    "IS-386": "AU7-IS-019: AU7 check D correction 3 added by AU7-OP-064 is not carried",
    "IS-393": "AU7-IS-027: AU7 check D correction 5 added by AU7-OP-065 is not carried",
    "IS-003": "AU7-IS-032: AU7 check D correction 4 added by AU7-OP-066 is not carried",
}
CARRIED = {
    "IS-025": "AU1-IS-005: file:lines in the quote cell are the draft's (L2852-2857, L2858-2860); both AU1 check notes are carried and the second states the corrected lines in full (the first is cut at 400 characters)",
    "IS-053": "AU1-IS-037: the quote is the draft's; the check notes stating the omitted leading words are carried",
    "IS-133": "AU2-IS-068: the AU2 check note (the further quote, L2811-2812, and RQ-50) is carried",
    "IS-278": "AU5-IS-016: the AU5 check note (the ellipsis over L236; GT-35) is carried",
    "IS-316": "AU5-IS-058: the AU5 check note (the later AU5C-IS-004) is carried",
    "IS-493": "the source cell is the defining row's (AU6_CHECK L459) without its 27-byte machine prefix (F-1, verified: re-inserting it reproduces the stale hash b2024985... in the assembler's working fragment); N-2: IS-172 cites the same record as \"algocore_system doc/... (5537631)\", open for Claude and Rama (no alignment proposed)",
    "IS-172": "N-2: cites the record that IS-493 cites, in another form; open for Claude and Rama (no alignment proposed)",
}


def main():
    au6 = {}
    for l in open(G.F + "/ASSEMBLY_CHECK/tools/out/g/au6_cites.tsv", encoding="utf-8"):
        if "\t" in l:
            a, b = l.rstrip("\n").split("\t")
            au6[a] = b
    rows = [l.rstrip("\n").split("\t") for l in open(OUT, encoding="utf-8")][1:]
    lo = sys.argv[1] if len(sys.argv) > 1 else "IS-001"
    hi = sys.argv[2] if len(sys.argv) > 2 else "IS-504"
    out = []
    tally = {"CONFIRMED": 0, "CORRECTED": 0}
    acs = {}
    for r in rows:
        isn, line, sec, ids, flags, kind, date, label = r[:8]
        if not (lo <= isn <= hi):
            continue
        idl = ids.split(",")
        parts = []
        ac = []
        if isn in QUOTE:
            ac.append("AC-020")
            parts.append("quote cut at an escaped pipe (defining row %s); its remainder stands in the citing cell" % QUOTE[isn])
        if isn in BACKSLASH:
            ac.append("AC-020")
            parts.append("the escaped pipe inside code is re-escaped (an extra backslash) against the defining row %s" % BACKSLASH[isn])
        miss6 = [i for i in idl if i.startswith("AU6-IS-")]
        if miss6:
            ac.append("AC-021")
            parts.append("records citing it given as \"-\"; the AU6 records citing %s: %s" % (miss6[0], au6.get(miss6[0], "none")))
        if isn in KIND:
            ac.append("AC-022")
            parts.append(KIND[isn])
        if isn in DATE:
            ac.append("AC-023")
            parts.append("date: " + DATE[isn])
        if isn in NOTES:
            ac.append("AC-024")
            parts.append(NOTES[isn])
        base = "L%s (%s); %s mapped once" % (line, sec, ids.replace(",", ", "))
        if len(idl) > 1:
            base += " (same file(s) and line list)"
        if ac:
            verdict = "CORRECTED"
            acl = sorted(set(ac))
            note = "%s. %s. %s" % (", ".join(acl), base, "; ".join(parts))
            for a in acl:
                acs[a] = acs.get(a, 0) + 1
        else:
            verdict = "CONFIRMED"
            note = "%s; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind \"%s\", date \"%s\"" % (base, kind, date)
            if isn in CARRIED:
                note += "; " + CARRIED[isn]
        if isn in CARRIED and ac:
            note += "; " + CARRIED[isn]
        tally[verdict] += 1
        out.append("| %s | %s | %s |" % (isn, verdict, note.replace("|", "/")))
    with open(BODY, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("rows", len(out), tally, acs)


if __name__ == "__main__":
    main()
