"""List EV-P2 statement IDs not cited anywhere in the AU2 draft (ranges expanded). Read-only."""
import re
EVP2 = ("/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
        "A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/"
        "A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md")
DRAFT = ("/home/user/a11_audit_fieldwork/AU2/"
         "A11_AU2_PROTECTION_FAILURE_RETRIES_EMERGENCY_EXIT_AUDIT_DRAFT.md")
ev = open(EVP2, encoding="utf-8").read()
dr = open(DRAFT, encoding="utf-8").read()
stmts = {}
for m in re.finditer(r"^- (P2-S\d{3}|P2-M\d{2}) \[([A-Z /]+)\] (.*)$", ev, re.M):
    stmts.setdefault(m.group(1), (m.group(2), m.group(3)[:150]))
cited = set()
for m in re.finditer(r"P2-S(\d{3})(?:\s*(?:to|-)\s*P2-S(\d{3}))?", dr):
    a = int(m.group(1)); b = int(m.group(2)) if m.group(2) else a
    for k in range(a, b + 1):
        cited.add("P2-S%03d" % k)
for m in re.finditer(r"P2-M(\d{2})", dr):
    cited.add("P2-M" + m.group(1))
print("statements in EV-P2:", len(stmts), "cited in draft:", len([s for s in stmts if s in cited]))
for s in sorted(stmts):
    if s not in cited:
        print(s, stmts[s][0], "|", stmts[s][1])
