"""C02: ISSUE treatments.

Reads (git show 35a0516): the Audit Findings Register, A11 section ("A11 treatment decisions" bullets and the A11
findings rows: "Raised with Rama", treatment and status cells) and the AUDIT record blocks (results).
Reads (inputs/provenance/step8): the batch answer sheets (Revision 1) and Rama's answer files, B01 to B21.
Writes raw/C02_treatments.txt.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

PROV = lib.INPUTS + "/provenance/step8/"
SHEETS = {
    "b01": "b01/A11_STEP8_BATCH_B01_FOR_RAMA_REV1_2026-12-17.txt",
    "b02": "b02/A11_STEP8_BATCH_B02_FOR_RAMA_REV1_2026-12-18.txt",
    "b03": "b03/A11_STEP8_BATCH_B03_FOR_RAMA_REV1_2026-12-18.txt",
    "b04": "b04/A11_STEP8_BATCH_B04_FOR_RAMA_REV1_2026-12-18.txt",
    "b05": "b05/A11_STEP8_BATCH_B05_FOR_RAMA_REV1_2026-12-18.txt",
    "b06": "b06/A11_STEP8_BATCH_B06_FOR_RAMA_REV1_2026-12-18.txt",
    "b07": "b07/A11_STEP8_BATCH_B07_FOR_RAMA_REV1_2026-12-18.txt",
    "b08": "b08/A11_STEP8_BATCH_B08_FOR_RAMA_REV1_2026-12-18.txt",
    "au4": "au4/A11_STEP8_PART_AU4_B09_TO_B12_SHEET_FOR_RAMA_REV1_2026-12-18.txt",
    "au5": "au5/A11_STEP8_PART_AU5_B13_TO_B15_SHEET_FOR_RAMA_REV1_2026-12-18.txt",
    "au6": "au6/A11_STEP8_PART_AU6_B16_TO_B19_SHEET_FOR_RAMA_REV1_2026-12-19.txt",
    "au7": "au7/A11_STEP8_PART_AU7_B20_AND_B21_SHEET_FOR_RAMA_REV1_2026-12-19.txt",
}
ANSWERS = {
    "b01": "b01/rama/7b30b434-A11_B01_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt",
    "b02": "b02/rama/c147834d-A11_B02_RAMA_ANSWERS_AND_INSTRUCTIONS_FOR_CLAUDE_2026-12-18.txt",
    "b03": "b03/rama/a4157618-A11_B03_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt",
    "b04": "b04/rama/a4afc7ad-A11_B04_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt",
    "b05": "b05/rama/7ceaf4ed-A11_B05_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt",
    "b06": "b06/rama/df16d08f-A11_STEP8_BATCH_B06_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt",
    "b07": "b07/rama/e611a307-A11_B07_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt",
    "b08": "b08/rama/126144b2-A11_B08_RAMA_ANSWERS_AND_INSTRUCTIONS_FOR_CLAUDE_2026-12-18.txt",
    "au4": "au4/rama/887cf7f1-A11_AU4_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt",
    "au5": "au5/rama/6a1a4d0e-A11_AU5_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt",
    "au6": "au6/rama/REPLY_TO_CLAUDE_A11_AU6_RAMA_DECISIONS_2026-12-19.txt",
    "au7": "au7/rama/REPLY_TO_CLAUDE_A11_AU7_RAMA_DECISIONS_2026-12-19.txt",
}
BATCH_SET = {}
for b in range(1, 9):
    BATCH_SET["B%02d" % b] = "b%02d" % b
for b in range(9, 13):
    BATCH_SET["B%02d" % b] = "au4"
for b in range(13, 16):
    BATCH_SET["B%02d" % b] = "au5"
for b in range(16, 20):
    BATCH_SET["B%02d" % b] = "au6"
for b in (20, 21):
    BATCH_SET["B%02d" % b] = "au7"
BATCH_PART = {}
for b in (1, 2):
    BATCH_PART["B%02d" % b] = "AU1"
for b in (3, 4, 5):
    BATCH_PART["B%02d" % b] = "AU2"
for b in (6, 7, 8):
    BATCH_PART["B%02d" % b] = "AU3"
for b in (9, 10, 11, 12):
    BATCH_PART["B%02d" % b] = "AU4"
for b in (13, 14, 15):
    BATCH_PART["B%02d" % b] = "AU5"
for b in (16, 17, 18, 19):
    BATCH_PART["B%02d" % b] = "AU6"
for b in (20, 21):
    BATCH_PART["B%02d" % b] = "AU7"
EXPECTED_GROUPS = {"AU1": 9, "AU2": 13, "AU3": 13, "AU4": 13, "AU5": 12, "AU6": 12, "AU7": 8}


def read(p):
    with open(PROV + p, encoding="utf-8") as f:
        return f.read()


out = lib.Out("C02_treatments.txt")
R = lib.show_lines(lib.AFR)
recs = {r["id"]: r for r in lib.parse_audit_records()}

# ---- register: treatment decision bullets ----
ts, te = lib.section_range(R, "### A11 treatment decisions")
G_RE = re.compile(r"^- \*\*Group (B\d\d-TG\d+) — (.*?) \((\d+) findings?: (.*?)\)\.\*\* Rama's choice: (T\d)\b")
P_RE = re.compile(r"^- \*\*(" + lib.ID_RE + r") \(item (\d+); group (B\d\d-TG\d+) — (.*?)\)\.\*\* "
                  r"Rama's choice for the group: (T\d)\b([^.]*)")
FSC_RE = re.compile(r"Future-system consideration accepted by Rama \((.*?)\): \"(.*)\"\s*$")
groups = {}
order = []
bullets_other = []
for i in range(ts, te):
    ln = R[i]
    m = G_RE.match(ln)
    p = P_RE.match(ln)
    fs = FSC_RE.search(ln)
    if m:
        g = m.group(1)
        ids = [x.strip() for x in re.split(r",|\band\b", m.group(4)) if x.strip()]
        groups[g] = {"title": m.group(2), "n_stated": int(m.group(3)), "ids": ids, "choice": [m.group(5)],
                     "lines": [i + 1], "fsc_label": [fs.group(1) if fs else None],
                     "fsc_text": [fs.group(2) if fs else None], "split": []}
        order.append(g)
    elif p:
        g = p.group(3)
        if g not in groups:
            groups[g] = {"title": p.group(4), "n_stated": None, "ids": [], "choice": [], "lines": [],
                         "fsc_label": [], "fsc_text": [], "split": []}
            order.append(g)
        G = groups[g]
        G["ids"].append(p.group(1))
        G["choice"].append(p.group(5))
        G["lines"].append(i + 1)
        G["fsc_label"].append(fs.group(1) if fs else None)
        G["fsc_text"].append(fs.group(2) if fs else None)
        G["split"].append(p.group(6).strip())
    elif ln.startswith("- **"):
        bullets_other.append((i + 1, ln[:100]))

out.w("# C02 ISSUE treatments")
out.w("## A. Register 'A11 treatment decisions' (lines %d-%d): groups found: %d" % (ts + 1, te, len(groups)))
out.w("other bullets in the section (not group or record treatment lines):", len(bullets_other))
for b in bullets_other:
    out.w("   line", b[0], ":", b[1])

# ---- register rows ----
fs_, fe_ = lib.section_range(R, "### A11 findings")
rows = {}
for i in range(fs_, fe_):
    c = lib.split_row(R[i])
    if c and re.fullmatch(lib.ID_RE, c[0]):
        rows[c[0]] = (c, i + 1)

# ---- provenance ----
sheet_groups = {}
for key, p in SHEETS.items():
    txt = read(p)
    for m in re.finditer(r"Rama's treatment for (B\d\d-TG\d+)\n\s*Record IDs covered by this treatment: ([^\n]*)", txt):
        sheet_groups[m.group(1)] = ([x.strip() for x in m.group(2).split(",")], key)
answer = {}
for key, p in ANSWERS.items():
    txt = read(p)
    occ = [(m.start(), m.group(0)) for m in re.finditer(r"B\d\d-TG\d+", txt)]
    for k, (pos, g) in enumerate(occ):
        if g in answer and answer[g][0]:
            continue
        nxt = occ[k + 1][0] if k + 1 < len(occ) else len(txt)
        # window: to the next group ID or three lines, whichever comes first
        lines_end = pos
        for _ in range(3):
            j = txt.find("\n", lines_end + 1)
            lines_end = len(txt) if j < 0 else j
        win = txt[pos:min(nxt, lines_end)]
        t = re.findall(r"\bT[123]\b", win)
        ids = re.findall(lib.ID_RE, win)
        line_no = txt.count("\n", 0, pos) + 1
        if t:
            answer[g] = (t[0], ids, key, line_no)
        elif g not in answer:
            answer[g] = (None, ids, key, line_no)

# ---- group table ----
out.w("")
out.w("## B. Group table: group | part | batch | register record IDs | n | register choice | sheet IDs equal |"
      " Rama's answer (file, line): treatment; IDs if listed | register recommendation label")
rec_group = {}
problems = []
per_part = {p: 0 for p in lib.PARTS}
for g in order:
    G = groups[g]
    batch = g[:3]
    part = BATCH_PART[batch]
    per_part[part] += 1
    for rid in G["ids"]:
        if rid in rec_group:
            problems.append("record in two groups: %s %s %s" % (rid, rec_group[rid], g))
        rec_group[rid] = g
        if lib.part_of(rid) != part:
            problems.append("record of another part: %s in %s" % (rid, g))
    sh = sheet_groups.get(g)
    sheet_eq = sh is not None and sh[0] == G["ids"]
    sheet_set_eq = sh is not None and set(sh[0]) == set(G["ids"])
    if not sheet_set_eq:
        problems.append("sheet IDs differ for %s: sheet %s register %s" % (g, sh, G["ids"]))
    an = answer.get(g)
    if not an or an[0] != "T1":
        problems.append("Rama's answer not T1 or not found for %s: %s" % (g, an))
    if an and an[1] and set(an[1]) != set(G["ids"]):
        problems.append("IDs in Rama's answer differ for %s: %s against %s" % (g, an[1], G["ids"]))
    if G["n_stated"] is not None and G["n_stated"] != len(G["ids"]):
        problems.append("stated count differs for %s: %d against %d" % (g, G["n_stated"], len(G["ids"])))
    choices = sorted(set(G["choice"]))
    if choices != ["T1"]:
        problems.append("register choice not T1 for %s: %s" % (g, choices))
    labels = sorted(set(x for x in G["fsc_label"] if x))
    texts = sorted(set(x for x in G["fsc_text"] if x))
    if len(texts) != 1:
        problems.append("recommendation text not one per group for %s: %d texts" % (g, len(texts)))
    lab = labels[0] if labels else "NONE"
    wording = re.search(r"(CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; [^)]*)$", lab)
    out.w(g, "|", part, "|", batch, "|", ", ".join(G["ids"]), "|", len(G["ids"]), "|", "/".join(choices), "|",
          "order and set" if sheet_eq else ("set only" if sheet_set_eq else "NO"), "|",
          "%s line %s: %s; %s" % (an[2], an[3], an[0], ", ".join(an[1]) if an[1] else "IDs not listed")
          if an else "NOT FOUND", "|", wording.group(1) if wording else "LABEL: " + lab[:120],
          "| register lines", G["lines"][0], "-" if len(G["lines"]) == 1 else G["lines"][-1])
    if not wording:
        problems.append("recommendation label without 'CARRIED FORWARD - NOT APPROVED' for %s" % g)
    for lb in labels:
        if re.search(r"\bapproved\b", lb, re.I) and "NOT APPROVED" not in lb:
            problems.append("label says approved for %s" % g)
    # word-for-word against the sheet (whitespace normalised)
    sh_txt = lib.norm_ws(read(SHEETS[BATCH_SET[batch]]))
    for t in texts:
        if lib.norm_ws(t) not in sh_txt:
            problems.append("recommendation text of %s not found word for word in the sheet %s" % (g, BATCH_SET[batch]))

out.w("")
out.w("## C. Groups per part (expected AU1 9, AU2 13, AU3 13, AU4 13, AU5 12, AU6 12, AU7 8 = 80)")
for p in lib.PARTS:
    out.w(p, per_part[p], "expected", EXPECTED_GROUPS[p], "EQUAL" if per_part[p] == EXPECTED_GROUPS[p] else "DIFFERENT")
out.w("total", sum(per_part.values()), "expected 80")
out.w("sheet groups found:", len(sheet_groups), "; register groups not on a sheet:",
      sorted(set(groups) - set(sheet_groups)) or "none", "; sheet groups not in the register:",
      sorted(set(sheet_groups) - set(groups)) or "none")
out.w("Rama's answer files: groups with T1 found:", sum(1 for g in groups if answer.get(g, (None,))[0] == "T1"),
      "of", len(groups))

# ---- rows ----
out.w("")
out.w("## D. Register rows: ISSUE rows against their group")
issue_ids = [rid for rid, r in recs.items() if r["result"] == "ISSUE"]
unk_ids = [rid for rid, r in recs.items() if r["result"] == "UNKNOWN / NOT ESTABLISHED"]
n_ok = 0
row_probs = []
treat_cells = {}
for rid in issue_ids:
    c, ln = rows[rid]
    raised, treat, status = c[12], c[13], c[14]
    g = rec_group.get(rid)
    mg_r = re.findall(r"group (B\d\d-TG\d+)", raised)
    mg_t = re.match(r"^A11 batch (B\d\d), group (B\d\d-TG\d+), (T\d)((?: \([^)]*\))?: .*)$", treat)
    mb_r = re.findall(r"batch (B\d\d)\b", raised)
    ok = True
    if not g:
        row_probs.append((rid, ln, "in no register group"))
        ok = False
    if not mg_t:
        row_probs.append((rid, ln, "treatment cell form: " + treat[:80]))
        ok = False
    else:
        treat_cells.setdefault(mg_t.group(4), 0)
        treat_cells[mg_t.group(4)] += 1
        if mg_t.group(2) != g or mg_t.group(1) != g[:3] or mg_t.group(3) != "T1":
            row_probs.append((rid, ln, "treatment cell %s/%s/%s against group %s" % mg_t.groups()[:3] + (g,)))
            ok = False
    if g not in mg_r:
        row_probs.append((rid, ln, "raised cell groups %s against %s" % (mg_r, g)))
        ok = False
    if not mb_r or mb_r[0] != (g or "")[:3]:
        row_probs.append((rid, ln, "raised cell batch %s against %s" % (mb_r, g)))
        ok = False
    if status != "AGREED":
        row_probs.append((rid, ln, "status " + status))
        ok = False
    n_ok += ok
out.w("ISSUE rows:", len(issue_ids), "; consistent with their group (raised cell batch and group, treatment cell"
      " batch, group and T1, status AGREED):", n_ok)
out.w("row problems:", row_probs or "none")
out.w("treatment cell wording after 'T1: ' (count):")
for k, v in sorted(treat_cells.items()):
    out.w("   ", v, "|", k)
out.w("ISSUE records in no group:", sorted(set(issue_ids) - set(rec_group)) or "none",
      "; group members that are not ISSUE records:", sorted(set(rec_group) - set(issue_ids)) or "none")
out.w("")
out.w("## E. The 14 UNKNOWN / NOT ESTABLISHED rows: treatment and status cells")
for rid in unk_ids:
    c, ln = rows[rid]
    out.w(rid, "| line", ln, "|", c[13], "|", c[14], "| in a group:", rec_group.get(rid, "no"))
out.w("")
out.w("## F. Problems found:", len(problems))
for p in problems:
    out.w("  ", p)
out.close()
print("groups", len(groups), "problems", len(problems), "rows ok", n_ok)
