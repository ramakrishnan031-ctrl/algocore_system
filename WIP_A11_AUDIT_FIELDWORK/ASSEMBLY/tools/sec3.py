"""Build AUDIT section 3 (intended-behaviour sources and conflicts: summary, counts, family coverage, pointer) by script
from the intent-sources file (ASSEMBLY/evidence/A11_AUDIT_INTENT_SOURCES_2026-12-16.md).
Usage: python3 -I -B sec3.py      Writes ASSEMBLY/tools/frag/sec3.md.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

ISFILE = os.path.join(C.ASM, "evidence", "A11_AUDIT_INTENT_SOURCES_2026-12-16.md")


def sect(txt, head_rx):
    m = re.search(head_rx, txt, re.M)
    nxt = re.search(r"^#{2,3} ", txt[m.end():], re.M)
    return txt[m.end(): m.end() + (nxt.start() if nxt else len(txt))]


def cells(ln):
    return [c.strip() for c in re.split(r"(?<!\\)\|", ln)[1:-1]]


def main():
    t = C.read(ISFILE)
    out = ["## 3. Intended-behaviour sources and conflicts (summary)", "",
           "Made by script (ASSEMBLY/tools/sec3.py) from the intent-sources file, "
           "evidence/A11_AUDIT_INTENT_SOURCES_2026-12-16.md, which holds every source in full (file:lines, key, record "
           "or decision; date; the quoted words; label; the parts and records citing it), the conflicts between sources "
           "(IC numbers), Rama's recorded intent (RS numbers), the coverage of the Document 04 section 5.1 families and "
           "the mapping of every local intent-source ID to its IS number. The records of sections 5 to 11 cite IS "
           "numbers. Every legacy source is HISTORICAL; a committed configuration value is FACT about the file only; code "
           "is never an intent source for itself; no source is chosen over another here beyond what a record states.", "",
           "### Counts", "", "| Subsection of the intent-sources file | IS numbers |", "|---|---|"]
    total = 0
    subs = [("2.1", "Sources cited by two or more parts")] + [("2.%d" % (k + 1), "AU%d" % k) for k in range(1, 8)] + \
        [("2.9", "Sources first found at the checks")]
    for num, name in subs:
        body = sect(t, r"^### %s .*$" % re.escape(num))
        n = len(re.findall(r"^\| IS-\d{3} \|", body, re.M))
        total += n
        out.append("| %s %s | %d |" % (num, name, n))
    out.append("| Total (IS-001 onward, without gaps) | %d |" % total)
    isnums = sorted(int(x) for x in re.findall(r"^\| IS-(\d{3}) \|", sect(t, r"^## 2\. .*$") + "".join(
        sect(t, r"^### %s .*$" % re.escape(num)) for num, _ in subs), re.M))
    uniq = sorted(set(isnums))
    gaps = [i for i in range(1, (uniq[-1] if uniq else 0) + 1) if i not in set(uniq)]
    out += ["", "IS numbers run from IS-001 to IS-%03d; gaps: %s." % (uniq[-1], ", ".join("IS-%03d" % g for g in gaps) or "none"), ""]
    # kinds and labels
    kinds, labels = {}, {}
    for ln in t.split("\n"):
        if re.match(r"^\| IS-\d{3} \|", ln):
            c = cells(ln)
            if len(c) >= 6:
                kinds[c[1]] = kinds.get(c[1], 0) + 1
                lab = c[5].split(";")[0].split("(")[0].strip() or c[5][:30]
                labels[lab] = labels.get(lab, 0) + 1
    out += ["| Kind (as the file's rows give it) | IS rows |", "|---|---|"]
    for k in sorted(kinds, key=lambda x: (-kinds[x], x)):
        out.append("| %s | %d |" % (k.replace("|", "/"), kinds[k]))
    out += ["", "| Label (first label word of the row) | IS rows |", "|---|---|"]
    for k in sorted(labels, key=lambda x: (-labels[x], x)):
        out.append("| %s | %d |" % (k, labels[k]))
    # local IDs
    s6 = sect(t, r"^## 6\. .*$")
    loc = re.findall(r"^\| (AU([1-7])(C?)-IS-\d{3}) \| (IS-\d{3}|retired) \|", s6, re.M)
    out += ["", "| Part | Local IDs of the writer (AU<k>-IS-nnn) | Local IDs added at the check (AU<k>C-IS-nnn) | Retired |",
            "|---|---|---|---|"]
    for k in range(1, 8):
        w = [x for x in loc if x[1] == str(k) and x[2] == ""]
        c_ = [x for x in loc if x[1] == str(k) and x[2] == "C"]
        r = [x[0] for x in loc if x[1] == str(k) and x[3] == "retired"]
        out.append("| AU%d | %d | %d | %s |" % (k, len(w), len(c_), ", ".join(r) or "none"))
    out.append("| Total | %d | %d | %d |" % (sum(1 for x in loc if x[2] == ""), sum(1 for x in loc if x[2] == "C"),
                                           sum(1 for x in loc if x[3] == "retired")))
    out += ["", "Local IDs: %d in all, each in one row of the intent-sources file's section 6. Retired (mapped to "
            "\"retired\" and left as written in the text): AU1C-IS-010, AU2C-IS-011 and AU2C-IS-015 (RESOLUTION 8.6), "
            "and AU4-IS-069 and AU6-IS-040, two numbers the AU4 and AU6 writers left unassigned (no source carries them; "
            "intent-sources file 1.2)." % len(loc), ""]
    # conflicts and Rama's intent
    s3 = sect(t, r"^## 3\. .*$")
    ics = [cells(ln) for ln in s3.split("\n") if re.match(r"^\| IC-\d{3} \|", ln)]
    s4 = sect(t, r"^## 4\. .*$")
    rss = [cells(ln) for ln in s4.split("\n") if re.match(r"^\| RS-\d{2} \|", ln)]
    out += ["### Conflicts between sources and Rama's recorded intent", "",
            "Conflicts between sources: %d (IC-001 to IC-%03d), one per record whose text states a conflict between "
            "sources, side by side and none chosen (intent-sources file, section 3). By record: %s." % (
                len(ics), len(ics), "; ".join("%s %s" % (c[0], c[1]) for c in ics)), "",
            "Rama's recorded intent: %d rows (RS-01 to RS-%02d), the project's records of Rama's decisions and answers "
            "and the legacy texts that attribute a decision to Rama (HISTORICAL accounts), as the parts cite them "
            "(intent-sources file, section 4). No Rama statement was asked for or obtained in this AUDIT; draft questions "
            "for Rama stay in each part's section n.8, not asked." % (len(rss), len(rss)), "",
            "Stale or contradictory sources are named in the records that rely on them (field \"Intended behaviour and "
            "source\"), with the later-dated or naming source where a record finds one (\"MATCH with a recorded "
            "conflict\"); RESOLUTION 8.4 governs legacy decision records (SB-02, SB-46) and legacy assessments (GT-18).", ""]
    # family coverage
    s5 = sect(t, r"^## 5\. .*$")
    fam = [cells(ln) for ln in s5.split("\n") if ln.startswith("| ") and not ln.startswith("|---") and not ln.startswith("| Family")]
    out += ["### Coverage of the Document 04 section 5.1 families", "",
            "Every family was searched by every part and again by its check (level 2 of three; plan REV1 6.6); the "
            "search records are each part's section n.1.3 and each check's section D (summarised in the intent-sources "
            "file, section 5).", "", "| Family | Parts with a search entry | IS numbers named in the checks' additions (\"Added at the checks\") |",
            "|---|---|---|"]
    for c in fam:
        parts = sorted(set(re.findall(r"\*\*(AU[1-7]):\*\*", c[1])))
        nis = len(set(re.findall(r"IS-\d{3}", c[2] if len(c) > 2 else "")))
        out.append("| %s | %d (%s) | %d |" % (c[0], len(parts), ", ".join(parts), nis))
    out.append("")
    with open(os.path.join(C.TOOLS, "frag", "sec3.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("sec3.md written: IS %d, local %d, IC %d, RS %d, families %d" % (total, len(loc), len(ics), len(rss), len(fam)))


if __name__ == "__main__":
    main()
