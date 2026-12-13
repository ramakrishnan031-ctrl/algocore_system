"""Compare the inherited-item fields in the AU2 draft section 2.3 with EV-HO blocks (read-only)."""
import re
EVHO = ("/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
        "A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md")
DRAFT = ("/home/user/a11_audit_fieldwork/AU2/"
         "A11_AU2_PROTECTION_FAILURE_RETRIES_EMERGENCY_EXIT_AUDIT_DRAFT.md")
ev = open(EVHO, encoding="utf-8").read().split("\n")
dr = open(DRAFT, encoding="utf-8").read().split("\n")
ids = ["L1-001", "L1-006", "L1-020", "L1-090", "L1-096", "L1-100", "L2-01", "L2-02", "L2-03", "L2-08", "L2-09"]
def block(i):
    start = None
    for n, line in enumerate(ev):
        if line.startswith("### " + i + " "):
            start = n
            break
    if start is None:
        return None, None
    out = []
    for line in ev[start + 1:]:
        if line.startswith("### "):
            break
        out.append(line)
    return start + 1, out
def draft_row(i):
    for n, line in enumerate(dr):
        if line.startswith("| B-") and (" " + i + " ") in line[:20]:
            return n + 1, line
    return None, None
def norm(s):
    return re.sub(r"\s+", " ", s.replace("`", "")).strip()
for i in ids:
    ln, b = block(i)
    dn, row = draft_row(i)
    print("=" * 20, i, "EV-HO line", ln, "draft line", dn)
    if b is None or row is None:
        print("  MISSING")
        continue
    nrow = norm(row)
    for line in b:
        for key in ("- Original owner (AUDIT Owner text):", "- Classification:", "- Status:"):
            if line.startswith(key):
                val = line[len(key):].strip()
                parts = [val]
                if key == "- Status:" and "|  Treatment:" in val:
                    st, tr = val.split("|  Treatment:", 1)
                    parts = [st.strip(), tr.strip()]
                for p in parts:
                    np_ = norm(p)
                    found = np_ in nrow
                    if not found:
                        # allow the draft's own truncation "…"
                        cut = None
                        for seg in re.findall(r'"([^"]*)…"', row):
                            if np_.startswith(norm(seg)):
                                cut = seg
                        print("  ", key, "VERBATIM" if found else ("TRUNCATED-PREFIX OK" if cut else "NOT FOUND"), "|", np_[:160])
                    else:
                        print("  ", key, "VERBATIM |", np_[:100])
