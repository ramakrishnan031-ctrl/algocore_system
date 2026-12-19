"""C04: questions (B00's five STUDY sub-questions, the AUDIT's 51 draft questions, and the five contested readings
asked with them) against the Open Issues Register entries A11-01 to A11-61.

Reads (git show 35a0516): the Open Issues Register (A11 summary rows and entries A11-01 to A11-61), the AUDIT
(sections 5.8 to 11.8, 6.6.2, 8.6, 9.6, 12.1), the STUDY (section 19.1), the Audit Findings Register A11 rows
("Raised with Rama" batch of each record). Reads (inputs/provenance/step8): Rama's answer files.
Wording comparison: the register's quoted wording, whitespace runs collapsed to one space, must occur as one
continuous string in the cited section's text, whitespace collapsed the same way (line wrapping removed).
Writes raw/C04_questions.txt.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

PROV = lib.INPUTS + "/provenance/step8/"
ANSWER_FILE = {
    "B00": "b00/rama/883c10a9-RAMA_REPLY_TO_CLAUDE_A11_B00_ALL_OPEN_PHASE2_SUGGESTIONS_ACCEPTED_2026-12-17.txt",
    "B01": "b01/rama/7b30b434-A11_B01_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt",
    "B02": "b02/rama/c147834d-A11_B02_RAMA_ANSWERS_AND_INSTRUCTIONS_FOR_CLAUDE_2026-12-18.txt",
    "B03": "b03/rama/a4157618-A11_B03_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt",
    "B04": "b04/rama/a4afc7ad-A11_B04_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt",
    "B05": "b05/rama/7ceaf4ed-A11_B05_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt",
    "B06": "b06/rama/df16d08f-A11_STEP8_BATCH_B06_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt",
    "B07": "b07/rama/e611a307-A11_B07_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt",
    "B08": "b08/rama/126144b2-A11_B08_RAMA_ANSWERS_AND_INSTRUCTIONS_FOR_CLAUDE_2026-12-18.txt",
}
for b in range(9, 13):
    ANSWER_FILE["B%02d" % b] = "au4/rama/887cf7f1-A11_AU4_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt"
for b in range(13, 16):
    ANSWER_FILE["B%02d" % b] = "au5/rama/6a1a4d0e-A11_AU5_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt"
for b in range(16, 20):
    ANSWER_FILE["B%02d" % b] = "au6/rama/REPLY_TO_CLAUDE_A11_AU6_RAMA_DECISIONS_2026-12-19.txt"
for b in (20, 21):
    ANSWER_FILE["B%02d" % b] = "au7/rama/REPLY_TO_CLAUDE_A11_AU7_RAMA_DECISIONS_2026-12-19.txt"


def read(p):
    with open(PROV + p, encoding="utf-8") as f:
        return f.read()


def norm_map(lines, s, e):
    """Whitespace-collapsed text of lines[s:e] and, per character, its 1-based line number."""
    chars = []
    lmap = []
    prev_space = True
    for i in range(s, e):
        for ch in lines[i] + "\n":
            if ch.isspace():
                if not prev_space:
                    chars.append(" ")
                    lmap.append(i + 1)
                prev_space = True
            else:
                chars.append(ch)
                lmap.append(i + 1)
                prev_space = False
    return "".join(chars), lmap


out = lib.Out("C04_questions.txt")
A = lib.show_lines(lib.AUDIT)
S = lib.show_lines(lib.STUDY)
summary, entries = lib.parse_oir_a11()

# record -> batch from the Audit Findings Register rows
R = lib.show_lines(lib.AFR)
fs_, fe_ = lib.section_range(R, "### A11 findings")
rec_batch = {}
for i in range(fs_, fe_):
    c = lib.split_row(R[i])
    if c and re.fullmatch(lib.ID_RE, c[0]):
        m = re.search(r"batch (B\d\d)\b", c[12])
        rec_batch[c[0]] = m.group(1) if m else None


def section_text(doc_lines, prefix):
    s, e = lib.section_range(doc_lines, prefix)
    return norm_map(doc_lines, s, e) + ((s, e),)


out.w("# C04 questions; Open Issues Register A11 entries A11-01 to A11-61")
out.w("## A. Question table: entry | question | kind | source section | source line of the wording | batch"
      " (summary / entry) | records (summary) | batch of the records (AFR) | register answer | Rama's file |"
      " wording")
rows = []
for n in range(1, 62):
    eid = "A11-%02d" % n
    sm = summary.get(eid)
    E = entries.get(eid)
    if not sm or not E:
        out.w(eid, "MISSING (summary or entry)")
        continue
    cells, sline = sm
    ids_cell = cells[1]
    m_st = re.match(r"STUDY item (P7-S\d+(?: SQ\d)?) \(routing question; batch-B00 item (\d)\)", ids_cell)
    m_q = re.match(r"AUDIT (intent question|confirmation question|recall question|contested KNOWN DEFECT reading) "
                   r"(\S+) \((?:part AU\d, )?section ([\d.]+)", ids_cell)
    if m_st:
        qid, kind, sec = m_st.group(1), "STUDY item (B00)", "19.1"
    elif m_q:
        qid, kind, sec = m_q.group(2), m_q.group(1), m_q.group(3)
    else:
        out.w(eid, "UNPARSED summary cell:", ids_cell[:120])
        continue
    recs_sum = re.findall(lib.ID_RE, ids_cell.split("records:")[1]) if "records:" in ids_cell else []
    b_sum = re.search(r"batch (B\d\d)\b", cells[2])
    b_sum = b_sum.group(1) if b_sum else ("B00" if "batch B00" in cells[2] else None)
    q = E["fields"].get("Question or discrepancy", (0, ""))
    b_ent = re.search(r"[Bb]atch (B\d\d)\b", q[1])
    b_ent = b_ent.group(1) if b_ent else None
    # quoted region: from '): "' to the earliest closing marker; split into segments at '" and "' and '" "'
    segs = None
    k0 = q[1].find('): "')
    if k0 >= 0 and kind != "contested KNOWN DEFECT reading":
        body = q[1][k0 + 4:]
        ends = [body.find(mk) for mk in ('" A question', '" The options', '" Recorded as', '" A routing question')]
        ends = [x for x in ends if x >= 0]
        if ends:
            region = body[:min(ends)]
            segs = [lib.norm_ws(x) for x in re.split(r'" and "|" "|", with the STUDY\'s note "', region)
                    if x.strip()]
    wording = " / ".join(segs) if segs else None
    # source text
    found = []
    if kind == "STUDY item (B00)":
        srcs = [("STUDY 19.1", S, "### 19.1 "), ("AUDIT 12.1", A, "### 12.1 ")]
    elif kind == "contested KNOWN DEFECT reading":
        srcs = []
    else:
        srcs = [("AUDIT " + sec, A, "### %s " % sec)]
    for name, doc, head in srcs:
        txt, lmap, (s, e) = section_text(doc, head)
        for sg in segs or []:
            j = txt.find(sg)
            found.append((name + (" seg%d" % (segs.index(sg) + 1) if len(segs) > 1 else ""),
                          lmap[j] if j >= 0 else None))
    eq = (segs is not None and all(x[1] is not None for x in found)) if srcs else None
    # status
    st_sum = cells[3]
    st_ent = E["fields"].get("Status", (0, ""))[1]
    ans_ok = bool(re.match(r"(History: |Recollection: |Reading: )?(OPEN QUESTION|OPEN FOR RAMA) \(Rama answered OPEN",
                           st_ent)) and bool(re.match(r"(History: |Recollection: |Reading: )?(OPEN QUESTION|OPEN FOR RAMA)"
                                                      r" \(Rama answered OPEN", st_sum))
    # Rama's file
    af = ANSWER_FILE.get(b_sum or "")
    rama = "no file"
    if af:
        at = read(af)
        key = qid
        pat = re.escape(key) + r"(?:\s*\([^)\n]*\))?\s*(?::|-|—)\s*OPEN\b"
        mm = re.search(r"(?m)^[-\d. ]*" + pat, at)
        rama = "OPEN (%s line %d)" % (af.split("/")[0], at.count("\n", 0, mm.start()) + 1) if mm else "NOT FOUND"
    rb = sorted(set(rec_batch.get(x) for x in recs_sum if rec_batch.get(x)))
    rows.append((eid, qid, kind, sec, found, b_sum, b_ent, recs_sum, rb, ans_ok, rama, eq))
    out.w(eid, "|", qid, "|", kind, "|", sec, "|", "; ".join("%s line %s" % f for f in found) or "-", "|",
          "%s / %s" % (b_sum, b_ent), "|", ", ".join(recs_sum) or "-", "|", ",".join(rb) or "-", "|",
          "OPEN" if ans_ok else "NOT OPEN: " + st_ent[:60], "|", rama, "|",
          "EQUAL" if eq else ("NOT FOUND" if eq is not None else
                              "n/a (reading: the texts and readings 'as Claude's answer sheet gave them')"))

out.w("")
out.w("## B. Summary")
kinds = {}
for r in rows:
    kinds[r[2]] = kinds.get(r[2], 0) + 1
out.w("entries read:", len(rows), "; by kind:", kinds)
out.w("AUDIT draft questions (intent + confirmation + recall):",
      sum(v for k, v in kinds.items() if k in ("intent question", "confirmation question", "recall question")))
out.w("wording equal (every quoted segment found continuous in every cited source):", sum(1 for r in rows if r[11]),
      "; not found:", [r[0] for r in rows if r[11] is False] or "none", "; not applicable (readings):",
      [r[0] for r in rows if r[11] is None])
out.w("register answer OPEN (summary and Status):", sum(1 for r in rows if r[9]), "; not:",
      [r[0] for r in rows if not r[9]] or "none")
out.w("Rama's answer file gives OPEN:", sum(1 for r in rows if r[10].startswith("OPEN")), "; not:",
      [(r[0], r[1], r[10]) for r in rows if not r[10].startswith("OPEN")] or "none")
out.w("batch in the summary = batch in the entry:", sum(1 for r in rows if r[5] == r[6] or (r[5] == "B00" and r[6] is None)),
      "; differ:", [(r[0], r[5], r[6]) for r in rows if r[5] != r[6] and not (r[5] == "B00" and r[6] is None)] or "none")
diff_rb = [(r[0], r[1], r[5], r[8]) for r in rows if r[8] and r[5] not in r[8] and r[5] != "B00"]
out.w("AUDIT question or reading asked in a batch other than that of every record it names (AFR raised cells;"
      " B00 items excluded, being STUDY routing items):", diff_rb or "none")
out.w("records named by a question that have no AFR row (MATCH records):",
      sorted(set(x for r in rows for x in r[7] if x not in rec_batch)) or "none")

# AUDIT draft question labels per part section, for completeness
out.w("")
out.w("## C. AUDIT question IDs per part as the register names them (from section B rows)")
by_sec = {}
for r in rows:
    if r[2] in ("intent question", "confirmation question", "recall question"):
        by_sec.setdefault(r[3], []).append(r[1])
for k in sorted(by_sec, key=lambda x: [int(y) for y in x.split(".")]):
    out.w(k, len(by_sec[k]), ", ".join(by_sec[k]))
out.close()
print("rows", len(rows))
