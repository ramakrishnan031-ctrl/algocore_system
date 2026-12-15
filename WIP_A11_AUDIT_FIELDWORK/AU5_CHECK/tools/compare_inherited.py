"""AU5 checker helper: compare the draft's section 2.3 quotes of inherited items with the
ledger copy (EV-HO) and the ledger's owner lines with the original AUDIT records.
Reads project files only; writes nothing; prints to the terminal."""
import re
import sys

DRAFT = "/home/user/a11_audit_fieldwork/AU5/A11_AU5_CNC_GTT_PROTECTION_AUDIT_DRAFT.md"
BASE = "/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
LEDGER = BASE + "A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md"
FOLDERS = {
    "A02": "A02_CONFIGURATION_AND_EFFECTIVE_SETTINGS/A02_AUDIT_2026-11-08.md",
    "A03": "A03_DATABASE_PERSISTENCE_MIGRATIONS_AND_BACKUPS/A03_AUDIT_2026-11-10.md",
    "A04": "A04_BROKER_INTERFACE_AUTHENTICATION_AND_BROKER_STATE/A04_AUDIT_2026-11-13.md",
    "A09": "A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION/A09_AUDIT_2026-12-06.md",
}
ITEMS = ["L1-016", "L1-022", "L1-023", "L1-024", "L1-025", "L1-032", "L1-034", "L1-036", "L1-037",
         "L1-039", "L1-041", "L1-042", "L1-046", "L1-050", "L1-051", "L1-052", "L1-055", "L1-084",
         "L1-088", "L1-089", "L1-040", "R-19", "R-27", "R-31", "R-32", "R-33", "R-37", "R-41", "R-49",
         "R-50", "R-10"]


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read().split("\n")


def norm(s):
    return re.sub(r"\s+", " ", s.replace("…", "...")).strip()


led = read(LEDGER)
draft = read(DRAFT)
audits = {k: read(BASE + v) for k, v in FOLDERS.items()}

blocks = {}
for i, line in enumerate(led):
    m = re.match(r"^### (L1-\d{3}|R-\d+)\s+(.*)$", line)
    if m:
        j = i + 1
        body = []
        while j < len(led) and not led[j].startswith("### "):
            body.append(led[j])
            j += 1
        blocks.setdefault(m.group(1), (m.group(2), body))

for it in ITEMS:
    if it not in blocks:
        print(it, "NOT IN LEDGER")
        continue
    head, body = blocks[it]
    owner = cls = st = tr = src = ""
    for b in body:
        if b.startswith("- Original owner (AUDIT Owner text): "):
            owner = b.split(": ", 1)[1]
        elif b.startswith("- Owner text: "):
            owner = b.split(": ", 1)[1]
        elif b.startswith("- Classification: "):
            cls = b.split(": ", 1)[1]
        elif b.startswith("- Status: "):
            parts = b.split("|")
            st = parts[0].split(": ", 1)[1].strip()
            tr = parts[1].split(": ", 1)[1].strip() if len(parts) > 1 else ""
        elif b.startswith("- Sources: "):
            src = b
    # draft row
    drow = ""
    for d in draft:
        if d.startswith("| ") and (" " + it + " " in d or " " + it + " |" in d or d.startswith("| " + it + " ")):
            drow = d
            break
    res = []
    for label, val in (("owner", owner), ("class", cls), ("status", st), ("treat", tr)):
        if not val:
            continue
        v = norm(val).rstrip(".")
        res.append(label + ("=OK" if v[:60] in norm(drow) else "=DIFF"))
    # original owner line
    orig = ""
    m = re.search(r"(A0\d)_AUDIT_[\d-]+\.md L(\d+) \(record\), Owner L(\d+)", src)
    if m and m.group(1) in audits:
        oline = audits[m.group(1)][int(m.group(3)) - 1]
        o = norm(owner).replace("...", "")
        frag = o[:50]
        orig = "origOwner L%s %s" % (m.group(3), "OK" if frag in norm(oline) else "DIFF: " + norm(oline)[:200])
    print(it, "|", head[:70], "|", " ".join(res), "|", orig, "| draft row found" if drow else "| NO DRAFT ROW")
