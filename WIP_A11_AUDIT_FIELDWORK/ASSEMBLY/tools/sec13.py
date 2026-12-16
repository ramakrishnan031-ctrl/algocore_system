"""Build AUDIT section 13 (cross-topic handoffs; records observations) and section 15 (15.1 by script; 15.2 to 15.4 from
frag/sec15_tail.md, written by the assembler) by script.
Usage: python3 -I -B sec13.py
13.1: the rows of each assembled part section n.5 (the checks' corrections already applied by operations), grouped by
the owner topic(s) their first cell names. 13.2: per part, the draft's section 11, the check's rows on it (section F)
and the check's section I, quoted unchanged; then RESOLUTION section 10 quoted unchanged. 15.1: the coverage gaps found
by the matrix script, then per part the draft's section 12 and the check's rows on it (section F), quoted unchanged,
each note's status "open" unless a RESOLUTION item decides it by name (listed beside it, by script, as the items that
name the same record IDs; the assembler does not decide which). In quoted material only two changes are made, both
by script and counted: working references in plain words (D-17; the PLAIN rule of the assembly method) and local
intent-source IDs mapped to IS numbers (retired IDs left as written).
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import partbuild as PB  # noqa: E402

AUDIT = os.path.join(C.ASM, "A11_AUDIT_2026-12-16.md")
RESF = os.path.join(C.ROOT, "inputs", "assembly", "A11_AUDIT_CONSOLIDATED_RESOLUTION_AU1_TO_AU7_REV1_2026-12-16.txt")
RES_SHA = "32285c26c0882966f622b012d7fa23e6f85c510d38ba1b4e8f247c38389b17a8"
RID = re.compile(r"\b(?:FP|RQ|SB|XF|GT|SH|LC)-\d{2}\b")
STATS = {"plain": 0, "mapped": 0}


def plain(s, role):
    who = "checker's" if role == "check" else "part's"
    subs = [
        (r"/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot\S*", "the legacy clone"),
        (r"/home/user/algocore_system\S*", "the project repository"),
        (r"/home/user/a11_audit_fieldwork\S*", "the fieldwork folder"),
        (r"/tmp/\S*", "a temporary folder"),
        (r"/home/user/\S+", "a working folder"),
        (r"\bAU\d_CHECK/START_LOG\.md", "the checker's start log"),
        (r"\bAU\d_CHECK/PROGRESS_LOG\.md", "the checker's progress log"),
        (r"\bAU\d_CHECK/WORKING_NOTES\.md", "the checker's working notes"),
        (r"\bAU\d/START_LOG\.md", "the part's start log"),
        (r"\bAU\d/PROGRESS_LOG\.md", "the part's progress log"),
        (r"\bAU\d/WORKING_NOTES\.md", "the part's working notes"),
        (r"\bAU\d(?:_CHECK)?/tools/", "the part's tools folder"),
        (r"\bSTART_LOG(?:\.md)?", "the %s start log" % who),
        (r"\bPROGRESS_LOG(?:\.md)?", "the %s progress log" % who),
        (r"\bWORKING_NOTES(?:\.md)?", "the %s working notes" % who),
        (r"\bBRIEF_AU\d_CHECK(?:\.md)?", "the checker's brief"),
        (r"\bBRIEF_AU\d(?:\.md)?", "the writer's brief"),
        (r"\bBRIEF_AUDIT_CHECK_COMMON(?:\.md)?", "the common checker brief"),
        (r"\bBRIEF_AUDIT_COMMON(?:\.md)?", "the common brief"),
        (r"\bBRIEF_AUDIT_ASSEMBLY(?:\.md)?", "the assembler's brief"),
    ]
    for pat, rep in subs:
        s, k = re.subn(pat, rep, s)
        STATS["plain"] += k
    return s


def mapids(s, mp):
    def sub(mo):
        v = mp.get(mo.group(0))
        if v is None:
            raise SystemExit("STOP: unmapped local ID in quoted text: " + mo.group(0))
        if v == "retired":
            return mo.group(0)
        STATS["mapped"] += 1
        return v
    return PB.LOCAL_RX.sub(sub, s)


def quote(txt, role, mp):
    txt = mapids(plain(txt, role), mp)
    return ["> " + ln if ln.strip() else ">" for ln in txt.rstrip("\n").split("\n")]


def draft_sec(part, k):
    t = C.draft_text(part)
    s = re.search(r"^## %d\.? " % k, t, re.M)
    e = re.search(r"^## %d\.? " % (k + 1), t, re.M)
    return t[s.start(): e.start() if e else len(t)], t[:s.start()].count("\n") + 1


def check_F(part, k):
    """The check's section F subsection on draft section k (heading naming 'section k'), or, where the check has no
    subsections in F, the rows of F whose text names draft section k."""
    t = C.check_text(part)
    fs = re.search(r"^## Section F\b.*$", t, re.M)
    fe = re.search(r"^## Section G\b", t[fs.end():], re.M)
    F = t[fs.start(): fs.end() + fe.start()]
    subs = list(re.finditer(r"^### F\.\d+ .*$", F, re.M))
    for i, m in enumerate(subs):
        if re.search(r"\bsection %d\b" % k, m.group(0), re.I) or re.search(r"\bSection %d \(" % k, m.group(0)):
            end = subs[i + 1].start() if i + 1 < len(subs) else len(F)
            return F[m.start():end], "F (" + m.group(0).lstrip("# ").split(" ")[0] + ")"
    # no subsection: rows or paragraphs naming the section
    keep = [ln for ln in F.split("\n") if re.search(r"(?:[Ss]ection|§) ?%d\b" % k, ln)]
    return ("\n".join(keep) if keep else ""), "F (lines naming section %d)" % k


def check_I(part):
    t = C.check_text(part)
    m = re.search(r"^## Section I\b.*$", t, re.M)
    if not m:
        return ""
    nxt = re.search(r"^## ", t[m.end():], re.M)
    return t[m.start(): m.end() + (nxt.start() if nxt else len(t))]


def res_items_naming(ids, res):
    """RESOLUTION items (sections 2 to 9: 'n.m' numbered paragraphs and section 4's table rows) naming any of ids."""
    out = []
    cur = None
    for ln in res.split("\n"):
        m = re.match(r"^(\d\.\d+) ", ln)
        if m:
            cur = m.group(1)
        m4 = re.match(r"^\| (\w\w-\d\d) \(AU\d\)", ln)
        key = ("4 (" + m4.group(1) + ")") if m4 else cur
        if key and int(key[0]) in range(2, 10) and any(re.search(r"\b%s\b" % re.escape(i), ln) for i in ids):
            if key not in out:
                out.append(key)
    return out


def main():
    audit = C.read(AUDIT)
    mp = PB.load_map()
    if C.sha256_file(RESF) != RES_SHA:
        raise SystemExit("STOP: RESOLUTION differs from its pin")
    res = C.read(RESF)
    # 13.1
    groups = {}
    for part in sorted(C.DRAFTS):
        n = C.SECTION_NO[part]
        m = re.search(r"^### %d\.5 .*$" % n, audit, re.M)
        nx = re.search(r"^### %d\.6 " % n, audit[m.end():], re.M)
        t = audit[m.end(): m.end() + nx.start()]
        for ln in t.split("\n"):
            if not ln.startswith("| ") or ln.startswith("|---"):
                continue
            cells = [c.strip() for c in re.split(r"(?<!\\)\|", ln)[1:-1]]
            if re.match(r"^(Topic|Owner|Owner topic|To topic|Topic \(owner\))\b", re.sub(r"[*`]", "", cells[0])):
                continue
            tops = re.findall(r"\bA\d\d\b|\bAU\d\b", cells[0]) or [re.sub(r"[*`]", "", cells[0])[:40] or "(no topic named)"]
            for tp in dict.fromkeys(tops):
                groups.setdefault(tp, []).append((part, n, cells))
    out = ["## 13. Cross-topic handoffs and records observations", "",
           "Made by script (ASSEMBLY/tools/sec13.py). Nothing in another topic's records is changed, reclassified, "
           "answered or closed.", "", "### 13.1 Handoffs by owner topic", "",
           "The rows of each part's section n.5 (with the checks' corrections, applied by operations in the part "
           "sections), grouped by the owner topic(s) the row's first cell names; a row naming two topics is listed under "
           "each. The row is carried in full, its cells after the first separated by \" ‖ \".", ""]

    def tkey(x):
        m = re.match(r"A(\d\d)$", x)
        return (0, int(m.group(1))) if m else (1, x)
    nrows = 0
    for tp in sorted(groups, key=tkey):
        out += [("#### Owner topic %s" % tp if not tp.startswith("AU") else "#### Other part of this AUDIT: %s" % tp), "", "| Owner topic (row's first cell) | Part, place | The part's row |",
                "|---|---|---|"]
        for part, n, cells in groups[tp]:
            body = mapids(plain(" ‖ ".join(cells[1:]), "draft"), mp)
            out.append("| %s | %s, %d.5 | %s |" % (cells[0], part, n, body))
            nrows += 1
        out.append("")
    # 13.2
    out += ["### 13.2 Records observations (not counted)", "",
            "Per part: the draft's section 11, the check's rows on it (its section F) and the check's section I, quoted "
            "unchanged except for plain words for working references and the IS mapping (both by script, counted at "
            "the end of 13.2). No record of any topic and no STUDY statement is changed by them; they are for Claude and "
            "for the AUDIT commit (RESOLUTION section 10).", ""]
    for part in sorted(C.DRAFTS):
        d11, ln11 = draft_sec(part, 11)
        f11, fwhere = check_F(part, 11)
        i_ = check_I(part)
        out += ["#### Part %s" % part, "", "The draft's section 11 (draft line %d onward):" % ln11, ""]
        out += quote(d11, "draft", mp) + ["", "The check's section %s on draft section 11:" % fwhere, ""]
        out += (quote(f11, "check", mp) if f11.strip() else ["(the check's section F has no separate entry on draft "
                                                             "section 11)"]) + ["", "The check's section I:", ""]
        out += (quote(i_, "check", mp) if i_.strip() else ["(no section I)"]) + [""]
    r = res.index("10. RECORDS OBSERVATIONS FOR THE AUDIT COMMIT")
    r2 = res.index("=====", r + 80)
    r10 = res[r:r2].rstrip("=\n").split("\n")
    out += ["#### RESOLUTION section 10 (records observations for the AUDIT commit), quoted unchanged", ""]
    out += ["> " + ln if ln.strip() else ">" for ln in r10] + [""]
    out += ["Quoted material in sections 13.2 and 15.1, by script: %PLAIN% working references put in plain words; "
            "%MAPPED% local intent-source IDs mapped to IS numbers.", ""]
    # 15.1
    s15 = ["## 15. Coverage gaps, the independent check and points", "", "### 15.1 Coverage gaps and the drafts' scope notes",
           "", "Coverage gaps (by script, ASSEMBLY/tools/matrix.py and counts.py): every one of the 694 coverage keys has a "
           "row in section 2 with a part's disposition, except G-98, the manifest's total line, which names no part "
           "(section 2.8; its total is the manifest's and STUDY section 20's, not recounted). No key is without a "
           "disposition; no record of the parts is dropped (section 14).", "",
           "The drafts' scope notes and open points for Claude (each draft's section 12) and the check's rows on them, "
           "quoted unchanged (plain words and IS mapping only, as in 13.2). Status of every note: open, for Claude's "
           "independent check (15.2), unless a RESOLUTION item decides it; the assembler does not decide which item "
           "decides a note. Beside each part, by script, the RESOLUTION items (sections 2 to 9) that name a record the "
           "part's section 12 names.", ""]
    for part in sorted(C.DRAFTS):
        d12, ln12 = draft_sec(part, 12)
        f12, fwhere = check_F(part, 12)
        ids = []
        for x in RID.findall(d12):
            if x not in ids:
                ids.append(x)
        items = res_items_naming(ids, res)
        s15 += ["#### Part %s" % part, "", "The draft's section 12 (draft line %d onward):" % ln12, ""]
        s15 += quote(d12, "draft", mp) + ["", "The check's section %s on draft section 12:" % fwhere, ""]
        s15 += (quote(f12, "check", mp) if f12.strip() else ["(the check's section F has no separate entry on draft "
                                                             "section 12)"]) + [""]
        s15 += ["Status: open (each note), for Claude's independent check. Record IDs the draft's section 12 names: %s. "
                "RESOLUTION items naming one of them: %s." % (", ".join(ids) or "none", ", ".join(items) or "none"), ""]
    tail = C.read(os.path.join(C.TOOLS, "frag", "sec15_tail.md"))
    txt13 = "\n".join(out) + "\n"
    txt13 = txt13.replace("%PLAIN%", str(STATS["plain"])).replace("%MAPPED%", str(STATS["mapped"]))
    with open(os.path.join(C.TOOLS, "frag", "sec13.md"), "w", encoding="utf-8") as f:
        f.write(txt13)
    with open(os.path.join(C.TOOLS, "frag", "sec15.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(s15) + "\n" + tail.rstrip("\n") + "\n")
    print("sec13.md (13.1 %d rows under %d topics) and sec15.md written; plain %d; mapped %d" % (
        nrows, len(groups), STATS["plain"], STATS["mapped"]))


if __name__ == "__main__":
    main()
