"""Write the fragments for sections 3, 4 and 5 of the intent-sources file from the assembled part sections (read-only on
every input). Usage: python3 -I -B is_secs.py
Section 3 (IC-nnn): every record (block or n.4 row) of the assembled AUDIT whose text states a conflict between sources
(phrases below), one row each, with the sentence quoted and the IS numbers it names; none chosen.
Section 4 (RS-nn): every IS row of section 2 whose source or quoted words name Rama, one row each.
Section 5: one row per Document 04 section 5.1 family, from each part's section n.1.3 table (the writer's search record,
with the check's corrections applied) and each check's section D family table (sources added at the checks).
Writes ASSEMBLY/tools/frag/is_sec3.md, is_sec4.md, is_sec5.md.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

AUDIT = os.path.join(C.ASM, "A11_AUDIT_2026-12-16.md")
ISFILE = os.path.join(C.ASM, "evidence", "A11_AUDIT_INTENT_SOURCES_2026-12-16.md")
PREFIX = {"AU1": "FP", "AU2": "RQ", "AU3": "SB", "AU4": "XF", "AU5": "GT", "AU6": "SH", "AU7": "LC"}
CONFLICT = re.compile(r"recorded conflict|conflict between (?:intent )?sources|sources conflict|conflicting source|"
                      r"conflict between (?:the )?(?:two )?(?:texts|statements)", re.I)
FAMILIES = [
    ("Configuration by key (YAML, schema comments, loaders)", r"^config"),
    ("Environment variables (by name only)", r"^env"),
    ("Strategy files", r"^strateg"),
    ("Documents and legacy technical records", r"^(?:documents|docs|legacy doc|documentation)"),
    ("Comments and docstrings", r"^comment"),
    ("Function and variable names", r"^(?:function|names)"),
    ("Log and alert texts", r"^log"),
    ("Tests (stated expectations only; never run)", r"^test"),
    ("Earlier approved records and registers", r"^(?:earlier|approved|prior|registers)"),
    ("Rama's recorded intent", r"^rama"),
]


def part_text(audit, part):
    n = C.SECTION_NO[part]
    m = re.search(r"^## %d\. Part %s .*$" % (n, part), audit, re.M)
    nxt = re.search(r"^## ", audit[m.end():], re.M)
    return n, audit[m.start(): m.end() + (nxt.start() if nxt else len(audit))]


def subsec(txt, n, j):
    m = re.search(r"^### %d\.%d .*$" % (n, j), txt, re.M)
    if not m:
        return ""
    nxt = re.search(r"^### ", txt[m.end():], re.M)
    return txt[m.end(): m.end() + (nxt.start() if nxt else len(txt))]


def records(txt, n, pfx):
    out = []
    for j in (3, 4):
        s = subsec(txt, n, j)
        hs = list(re.finditer(r"^##### (%s-\d{2}) — .*$" % pfx, s, re.M))
        for i, h in enumerate(hs):
            end = hs[i + 1].start() if i + 1 < len(hs) else len(s)
            nx = re.search(r"^#{1,4} ", s[h.end():end], re.M)
            out.append((h.group(1), s[h.start(): h.end() + nx.start()] if nx else s[h.start():end]))
        if j == 4:
            for m in re.finditer(r"^\| \**(%s-\d{2})\**[ |].*$" % pfx, s, re.M):
                out.append((m.group(1), m.group(0)))
    return out


def cell(s):
    return re.sub(r"\s+", " ", s.replace("|", "/")).strip()


def sentence_around(text, m, width=420):
    a = max(0, text.rfind(". ", 0, m.start()) + 2)
    if m.start() - a > width // 2:
        a = m.start() - width // 2
    b = text.find(". ", m.end())
    b = len(text) if b < 0 else b + 1
    if b - m.end() > width // 2:
        b = m.end() + width // 2
    return cell(text[a:b])


def result_word(body):
    m = re.search(r"Result and classification:\**\s*(ISSUE|UNKNOWN|MATCH)", body)
    if m:
        return m.group(1)
    if body.startswith("|"):
        return "MATCH"
    return "?"


def main():
    audit = C.read(AUDIT)
    isf = C.read(ISFILE)
    # section 3
    rows3 = []
    for part in sorted(C.DRAFTS):
        n, txt = part_text(audit, part)
        for rid, body in records(txt, n, PREFIX[part]):
            clean = re.sub(r"Draft wording: «[^»]*»", "", body)
            ms = [mm for mm in CONFLICT.finditer(clean) if not re.search(r"\bno(?:t)?\s+(?:\w+\s+)?$", clean[max(0, mm.start() - 14):mm.start()])]
            if not ms:
                continue
            sent = sentence_around(clean, ms[0])
            iss = sorted(set(re.findall(r"\bIS-\d{3}\b", sent))) or sorted(set(re.findall(r"\bIS-\d{3}\b", clean)))[:8]
            rows3.append((part, rid, result_word(body), sent, iss))
    out = ["Side by side; none chosen here. One row per record of the assembled AUDIT whose text states a conflict between "
           "sources (found by tools/is_secs.py with the phrases \"recorded conflict\", \"conflict between (intent) "
           "sources\", \"sources conflict\", \"conflicting source\"; draft wording kept in the records is not searched). "
           "The record named gives the AUDIT's treatment: \"MATCH with a recorded conflict\" only where a later-dated "
           "source, or a source that names the earlier one, replaces the conflicting source; otherwise the conflict is "
           "the basis of an ISSUE or stays recorded unresolved (AUDIT section 1.6). The sentence is quoted from the "
           "record (cut at about 420 characters); the IS numbers are those it names (or, where it names none, the "
           "first IS numbers of the record).", "",
           "| IC | Record (part) | Result of the record | What conflicts (quoted from the record) | IS numbers |",
           "|---|---|---|---|---|"]
    for k, (part, rid, res, sent, iss) in enumerate(rows3, 1):
        out.append("| IC-%03d | %s (%s) | %s | %s | %s |" % (k, rid, part, res, sent, ", ".join(iss) or "none named"))
    out.append("")
    out.append("%d conflicts (IC-001 to IC-%03d), none chosen." % (len(rows3), len(rows3)))
    with open(os.path.join(C.TOOLS, "frag", "is_sec3.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    # section 4
    rows4 = []
    sec2 = isf[isf.index("## 2. Sources by part"): isf.index("## 3. Conflicts between sources")]
    for ln in sec2.split("\n"):
        m = re.match(r"^\| (IS-\d{3}) \| ([^|]*) \| (.*)$", ln)
        if not m:
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", ln)[1:-1]]
        if len(cells) < 7:
            continue
        src, quote, cites = cells[2], cells[4], cells[6]
        if re.search(r"\bRama\b", src + " " + quote):
            rows4.append((cells[0], cells[1], src, cells[3], quote, cells[5], cites))
    out = ["The project's records of Rama's decisions and answers, and the legacy texts that attribute a decision to Rama, "
           "as the parts cite them: one row per IS row of section 2 whose source or quoted words name Rama (found by "
           "tools/is_secs.py). Legacy attributions are HISTORICAL accounts of a decision; project records are quoted as "
           "recorded and are unchanged. No part found a recorded statement of Rama's intent on the subjects of its records "
           "beyond these and the Open Issues Register answers (\"Rama answered OPEN\", which establish no intent) that each "
           "part's section 1.3 names. P7-S129, P7-S130 and P7-S132 stay OPEN FOR RAMA; nothing here answers them.", "",
           "| RS | IS | kind | source | date | what it records (quoted, cut at about 300 characters) | label | cited by "
           "(parts) |", "|---|---|---|---|---|---|---|---|"]
    for k, (isn, kind, src, date, quote, label, cites) in enumerate(rows4, 1):
        parts = re.match(r"parts: ([^.]*)\.", cites)
        out.append("| RS-%02d | %s | %s | %s | %s | %s | %s | %s |" % (
            k, isn, kind, src[:300], date, quote[:300] + ("…" if len(quote) > 300 else ""), label,
            parts.group(1) if parts else cites[:120]))
    out.append("")
    out.append("%d rows (RS-01 to RS-%02d)." % (len(rows4), len(rows4)))
    with open(os.path.join(C.TOOLS, "frag", "is_sec4.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    # section 5
    fam = {f: {} for f, _ in FAMILIES}
    unplaced = []
    for part in sorted(C.DRAFTS):
        n, txt = part_text(audit, part)
        s = subsec(txt, n, 1)
        m = re.search(r"^#### %d\.1\.3 .*$" % n, s, re.M)
        if not m:
            unplaced.append("%s: no %d.1.3" % (part, n))
            continue
        nx = re.search(r"^#{2,4} ", s[m.end():], re.M)
        t = s[m.end(): m.end() + (nx.start() if nx else len(s))]
        for ln in t.split("\n"):
            if not ln.startswith("| ") or ln.startswith("| Family") or ln.startswith("|---"):
                continue
            cells = [c.strip() for c in re.split(r"(?<!\\)\|", ln)[1:-1]]
            first = re.sub(r"[*`]", "", cells[0]).strip()
            key = None
            for f, rx in FAMILIES:
                if re.search(rx, first, re.I):
                    key = f
                    break
            if key is None:
                unplaced.append("%s: %s" % (part, first[:60]))
                continue
            found = cells[-1] if len(cells) > 1 else ""
            iss = sorted(set(re.findall(r"\bIS-\d{3}\b", " ".join(cells[1:]))))
            prev = fam[key].get(part)
            txt2 = "%s%s" % (cell(found)[:260] + ("…" if len(cell(found)) > 260 else ""),
                              (" (IS: %s)" % ", ".join(iss)) if iss else "")
            fam[key][part] = (prev + "; " if prev else "") + txt2
    chk = {f: {} for f, _ in FAMILIES}
    for part in sorted(C.DRAFTS):
        t = C.check_text(part)
        m = re.search(r"^## Section D.*$", t, re.M)
        if not m:
            continue
        nx = re.search(r"^## ", t[m.end():], re.M)
        d = t[m.end(): m.end() + (nx.start() if nx else len(t))]
        for ln in d.split("\n"):
            if not ln.startswith("| ") or ln.startswith("| Family") or ln.startswith("|---"):
                continue
            cells = [c.strip() for c in re.split(r"(?<!\\)\|", ln)[1:-1]]
            if len(cells) < 4:
                continue
            first = re.sub(r"[*`]", "", cells[0]).strip()
            for f, rx in FAMILIES:
                if re.search(rx, first, re.I):
                    added = cells[-1]
                    if added and added.lower() not in ("none", "-"):
                        chk[f][part] = cell(added)[:160]
                    break
    out = ["One row per family. \"What the parts searched and found\" is each part's search record (its section n.1.3 in "
           "the AUDIT, with the check's corrections applied; cut at about 260 characters per part; the full rows are in "
           "the part sections); \"Added at the checks\" is the last column of each check's section D family table (local "
           "IDs; their IS numbers are in section 6). Environment variables by name only, never a value. Made by "
           "tools/is_secs.py.", "",
           "| Family | What the parts searched and found (IS) | Added at the checks |", "|---|---|---|"]
    for f, _ in FAMILIES:
        a = "; ".join("**%s:** %s" % (p, fam[f][p]) for p in sorted(fam[f])) or "none recorded"
        b = "; ".join("%s: %s" % (p, chk[f][p]) for p in sorted(chk[f])) or "none"
        out.append("| %s | %s | %s |" % (f, a, b))
    out.append("")
    if unplaced:
        out.append("Search-record rows not placed in a family by the script (shown in the part sections): " +
                   "; ".join(unplaced) + ".")
    with open(os.path.join(C.TOOLS, "frag", "is_sec5.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("IC rows %d; RS rows %d; unplaced family rows %d: %s" % (len(rows3), len(rows4), len(unplaced),
                                                                   "; ".join(unplaced)[:600]))


if __name__ == "__main__":
    main()
