"""Write tools/blocks/study_s19.md: STUDY section 19 from EV-P7's final texts of P7-S119 to P7-S132 (quoted)."""
import re
F = "/home/user/a11_fieldwork/ASSEMBLY/evidence/A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md"
L = open(F, encoding="utf-8").read().split("\n")
STOP = ("Check (", "Resolution (", "Draft wording", ">", "(corrected at", "(added at check", "Check wording")
def final(sid):
    i = [k for k, x in enumerate(L) if x.startswith("- " + sid + " ")]
    assert len(i) == 1, sid
    i = i[0]; out = [L[i][2:]]
    j = i + 1
    while j < len(L) and L[j].strip() and not L[j].strip().startswith(STOP) and not L[j].startswith("- "):
        out.append(L[j].strip()); j += 1
    return re.sub(r"\s+", " ", " ".join(out)).strip()
def head(t):
    m = re.match(r"(P7-S\d+) (FACT|OPEN QUESTION) \(([^)]*(?:\([^)]*\)[^)]*)*)\)", t)
    return m.group(1), m.group(2), m.group(3)
o = []
o.append("## 19. Scope questions")
o.append("")
o.append("The parts' scope questions are consolidated in EV-P7, section 15 (P7-S119 to P7-S131), with the new ones of the synthesis (P7-S132). Under the Round 8 E4 addendum (Rev 1; P-6 to P-8) three stay OPEN FOR RAMA, one is answered and ten are allocation notes. The writers' open points for Claude (P1-S164, P7-S133 and the parts' others) are not scope questions; they are listed in section 1.5.")
o.append("")
o.append("### 19.1 OPEN FOR RAMA")
o.append("")
o.append("Exactly three statements, quoted from their final text (nothing else in this STUDY is OPEN FOR RAMA):")
o.append("")
for sid in ["P7-S129", "P7-S130", "P7-S132"]:
    t = final(sid)
    o.append("- " + t)
    if sid == "P7-S132":
        o.append("  (SQ2's facts as corrected by P7-S092 and P7-M01: on the TGT leg the abort also leaves a live SL with no row; Round 8 record, section 6; Round 8 E4 addendum Rev 1, \"What stays open for Rama\".)")
    o.append("")
o.append("### 19.2 Answered")
o.append("")
o.append("- " + final("P7-S131") + " (label FACT and last sentence per P-6, Round 8 E4 addendum Rev 1.)")
o.append("")
o.append("### 19.3 Allocation notes (not questions for Rama)")
o.append("")
for n in range(119, 129):
    sid = "P7-S%d" % n
    t = final(sid)
    s, lab, sub = head(t)
    k = t.find("Allocation note")
    assert k > 0, sid
    note = t[k:]
    ref = "P-7" if n in (119, 120) else "P-8"
    o.append("- %s (%s; label %s; per %s, Round 8 E4 addendum Rev 1): %s" % (sid, sub, lab, ref, note))
    o.append("")
open("/home/user/a11_fieldwork/ASSEMBLY/tools/blocks/study_s19.md", "w", encoding="utf-8").write("\n".join(o) + "\n")
print("ok", sum(1 for x in o if "OPEN FOR RAMA" in x))
