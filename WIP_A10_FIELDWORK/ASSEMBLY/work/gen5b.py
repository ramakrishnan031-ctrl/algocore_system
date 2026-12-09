import sys, re; sys.path.insert(0, "/home/claude/a10_fieldwork/ASSEMBLY/work")
import build as B, gen5
B.CORR["P5-S054"] = dict(ref="P5 CHECK A, P5-S054 (rows 5, 6, 62, 63, 93; row 59 part column, D point 8); P5 CHECK C3, C5 and D point 8 "
                         "(the eleven D-49 items); P3 CHECK C (P3-S108 mapping and suggestions); rows 94 and 102 carried unchanged as CONFLICT",
                         table=True, full="\n".join(gen5.S054_TEXT))
st = B.newstats(); body = B.body("P5", {6}, st)
body = [re.sub(r'^## 6\. ', '## 1. ', l) if isinstance(l, str) else l for l in body]
fname = "A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md"
lines = B.header("A10 evidence: prior-topic handoffs (the 140 inherited items) and the Open Issues Register entries naming A10",
  "The A10 side of the 140 items handed to A10 by the approved A01 to A09 RECONCILED TOPIC RECORDS (direction Revision 1, section 5; "
  "D-48), as part P5 section 6 mapped them, with every check correction applied: each row names the A10 statements (in the other "
  "A10 evidence files) that hold its A10 side; every item keeps its original owner topic, ID, classification, status and treatment, "
  "and nothing here reclassifies, reopens or transfers an item or changes an approved record. The eleven items of plan section 3b "
  "(D-49) carry the owner text verbatim with its AUDIT line, the A10 handoff point and the D-49 explanation. Section 3 lists the 26 "
  "Open Issues Register entries whose Owner field names A10 and the 8 whose other fields mention A10; they stay under their "
  "originating topics, unchanged.", "part P5, section 6", st,
  extra_rev=(" In the map, 50 rows changed at check or assembly (the changed rows' draft wording is kept below the table); rows 94 and "
             "102 are carried unchanged and marked \"(CONFLICT — reported to Claude)\"; rows 3, 61, 123, 130, 132 and 139 carry a CONFLICT "
             "note for their P3 citation only. Section 3 (the register entries) was compiled at assembly from the Open Issues Register at "
             "algocore_system ac94171 (read only)."))
lines += B.conventions("part P5 section 6 (statements P5-S054 to P5-S057) and the register list of section 3.",
  "OP = orders/order_placer.py, OM = orders/order_manager.py, FEE = orders/full_entry_engine.py, LIM = orders/order_protocol_limit.py; "
  "statement IDs P1-Snnn, P2-Snnn, P3-Snnn, P3A-Snnn, P5-Snnn and check additions Pn-Mnn refer to the other A10 evidence files.",
  f"`{B.DRAFTS['P5'].split('/')[-1]}` (SHA-256 `{B.sha(B.DRAFTS['P5'])}`) section 6 and its check `A10_P5_CHECK.md` "
  f"(SHA-256 `{B.sha('/home/claude/a10_fieldwork/P5/A10_P5_CHECK.md')}`)")
lines += body
# ---- section 2: the eleven D-49 items (index)
lines += ["", "## 2. The eleven D-49 items (plan section 3b): index", "",
  "Rama's decision of 09-Dec-2026, 13:52 IST (\"A11 pointers, explained\"; D-49, proposed): the owner rows stay unchanged; the STUDY "
  "records the handoff point and explains that the exit code is A11's under D-48 B2 and Q1 (b); the section 3a carve-out is not "
  "extended to them. The full text of each is in its map row (section 1).", "",
  "| Map row | ID | Owner topic | Owner text source | A10 handoff point |", "|---|---|---|---|---|"]
for n in (71, 43, 59, 60, 61, 62, 63, 64, 103, 129, 135):
    c = [x.strip() for x in gen5.rowmap[n].strip().strip("|").split(" | ")][:3]; c = [None] + c
    own, src, ho = gen5.D49[n]
    lines.append(f"| {n} | {c[2]} | {c[3]} | {src} | {'P5-S001' if 'P5-S001' in ho else 'P5-S006'} |")
# ---- section 3: Open Issues Register entries
oir = open("/home/claude/a10_fieldwork/ASSEMBLY/work/oir.txt").read().split("\n")
lines += ["", "## 3. Open Issues Register entries naming A10 (unchanged, under their topics)", "",
  "Source: `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` at algocore_system ac94171, read only; the "
  "list of IDs is direction Revision 1, section 5 (26 with A10 in the Owner field; 8 with A10 in another field). Each entry stays under "
  "its originating topic with its owner, status and treatment unchanged; naming A10 does not transfer it to A10. For each: the summary "
  "row as it stands in the register, and the line(s) of the entry that name A10 (the Owner field quoted; other fields by name and line).", ""]
cur = None
for l in oir:
    m = re.match(r'^== (OWNER|OTHER) (\S+) summary (L\d+) (.*)$', l)
    if m:
        grp, i, ln, row = m.groups()
        if grp != cur:
            cur = grp
            lines += ["", "### 3.1 Owner field names A10 (26)" if grp == "OWNER" else "### 3.2 Another field mentions A10 (8)", ""]
        lines.append(f"- **{i}** — summary row ({ln}): `{row.strip()}`")
        continue
    m = re.match(r'^  (L\d+): (.*)$', l)
    if m:
        ln, txt = m.groups()
        if txt.startswith("| Owner |"):
            lines.append(f"  - Owner field ({ln}), verbatim: {txt.strip()}")
        elif txt.startswith("###"):
            lines.append(f"  - Entry heading ({ln}) contains \"A10\" as a batch item label: {txt.strip()}")
        else:
            fld = txt.split("|")[1].strip() if txt.startswith("|") else "text"
            lines.append(f"  - {fld} field ({ln}) mentions A10 (not quoted here).")
# entries with no located A10 text
for i in ("A03-51", "A08-36"):
    idx = next(k for k, x in enumerate(lines) if x.startswith(f"- **{i}**"))
    lines.insert(idx + 1, "  - The assembler's line search found no \"A10\" text in this entry at ac94171; listed as in direction Revision 1 "
                          "section 5 (reported to Claude).")
n = B.write(fname, lines)
print(fname, n, {k: len(v) for k, v in st.items()})
