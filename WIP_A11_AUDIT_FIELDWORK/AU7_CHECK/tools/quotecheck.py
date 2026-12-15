"""Check quoted fragments of the AU7 draft's 2.3 tables against EV-HO and the OIR (project files only).
Usage: quotecheck.py FIRST_LINE LAST_LINE"""
import sys, re
DRAFT = "/home/user/a11_audit_fieldwork/AU7/A11_AU7_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_AUDIT_DRAFT.md"
EVHO = ("/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
        "A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md")
OIR = "/home/user/algocore_system/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md"
def load(p):
    with open(p, encoding="utf-8") as f:
        return f.read().splitlines()
d, e, o = load(DRAFT), load(EVHO), load(OIR)
norm = lambda s: re.sub(r"\s+", " ", s).strip()
etext, otext = norm(" ".join(e)), norm(" ".join(o))
a, b = int(sys.argv[1]), int(sys.argv[2])
for i in range(a, b + 1):
    row = d[i - 1]
    if not row.startswith("| ") or row.startswith("|---") or row.startswith("| Item") or row.startswith("| Entry"):
        continue
    key = row.split("|")[1].strip()
    cells = row.split("|")
    src_cell = cells[2] if len(cells) > 2 else ""
    m = re.search(r"EV-HO L(\d+)", src_cell); n = re.search(r"OIR L(\d+)", src_cell)
    info = []
    if m:
        info.append("EV-HO L%s: %s" % (m.group(1), e[int(m.group(1)) - 1][:110]))
    if n:
        info.append("OIR L%s: %s" % (n.group(1), o[int(n.group(1)) - 1][:110]))
    parts = src_cell.replace("\\|", "|").split('"')
    missing = []
    for k in range(1, len(parts), 2):
        frag = norm(parts[k].replace("…", "").replace("(EV-HO truncation)", ""))
        frag = frag.strip(" .")
        if len(frag) < 12:
            continue
        if frag not in etext and frag not in otext:
            missing.append(frag[:140])
    print("== %s (draft L%d)" % (key, i))
    for x in info: print("   " + x)
    for x in missing: print("   NOT FOUND: " + x)
