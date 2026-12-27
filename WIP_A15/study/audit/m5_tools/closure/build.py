"""build.py REPO : write TCR 192nd version (A15 closure) into REPO's working tree. REPO must be at the approval commit."""
import sys
p = sys.argv[1] + "/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/TOPIC_COMPLETION_REGISTER_2026-11-04.md"
FULL = "c3feb88754c4906f2d2af755baed9cc238058b64"; S = FULL[:8]; DAY, ISO = "27-Dec-2026", "2026-12-27"
L = open(p, encoding="utf-8").read().split("\n")
a = L.index("| Topic ID | A15 |")
def row(name):
    i = [k for k in range(a, min(a + 20, len(L))) if L[k].startswith(f"| {name} | ")]; assert len(i) == 1; return i[0]
def sub(i, old, new):
    assert L[i].count(old) == 1, (old, L[i].count(old)); L[i] = L[i].replace(old, new)
U = "LG-10, EV-10, TL-10, CC-10, HP-10, TW-10 and XU-10"
r = [k for k, l in enumerate(L) if "Hundred-and-ninety-first version" in l]; assert len(r) == 1
L[r[0]] += (f" Hundred-and-ninety-second version, {ISO}: A15 CLOSED on {DAY}, with its thirteen open entries (A15-01 to A15-13), seven UNKNOWN / NOT ESTABLISHED "
 f"records and six unresolved conflicts between sources carried forward (Document 05, sections 11.2 and 11.3; D-24; D-78, P2), after ChatGPT verified the approval "
 f"commit `{S}`; the Status, Publication reference and Closure date recorded, and the Status field's sentence on the closure to come brought up to date; closing "
 "resolves no open item. A18 is not opened: it may start only after ChatGPT has verified the pushed closure commit, on Rama's instruction (D-23; D-74, D1; D-78). "
 "This version was submitted for ChatGPT's review of its exact diff and for Rama's separate approval of its commit. No other entry or topic changed.")
s = row("Status")
sub(s, "| Status | APPROVED BY RAMA, on 2026-12-27", f"| Status | CLOSED, on {ISO}, by the closure commit that carries this version of the register, with its thirteen "
 f"Open Issues Register entries (A15-01 to A15-13), its seven UNKNOWN / NOT ESTABLISHED records ({U}) and the six conflicts of the sources (IC-01 to IC-06, each in the "
 "entry of its finding's group; whether they get entries of their own is the open entry A15-13) still visible, unresolved and carried forward (Document 05, sections 11.2 "
 f"and 11.3; D-24; D-78, P2); closing resolves none of them. ChatGPT verified the approval commit `{S}` on {DAY} (PUSH VERIFIED). The closure of A15 is complete when "
 "ChatGPT has verified the pushed closure commit; A18 may start only after that, on Rama's instruction (D-23; D-74, D1; D-78). APPROVED BY RAMA earlier, on 2026-12-27")
sub(s, "A15 is not closed: after ChatGPT has verified the approval commit, a separate closure commit (this register only) follows, and A15 is CLOSED when that commit too has "
 "been pushed and verified by ChatGPT.", "The approval commit did not close A15; the separate closure commit (this register only) was to follow ChatGPT's verification of it.")
sub(s, "and the package reviewed and approved as stated above. |", f"and the package reviewed and approved as stated above. Rama approved the approval commit after "
 f"ChatGPT's PASS of its exact diff, given on {DAY}. |")
sub(row("Publication reference"), "published with the approval commit, to be verified by ChatGPT (", f"approved and published at commit `{FULL}`, verified by ChatGPT on {DAY} (")
sub(row("Closure date"), "| Closure date | Not closed. |", f"| Closure date | {ISO}: closed with open issues under Document 05, section 11.2 (D-24; D-78, P2), by this separate "
 "closure commit; the closure is complete only when ChatGPT has verified the pushed closure commit (Document 04, section 11). ChatGPT's verification of the earlier approval "
 "commit did not close A15. The thirteen Open Issues Register entries, all answered OPEN: the treatments of the seven groups G1 to G7, which "
 "hold all 35 findings (A15-01 to A15-07; T3, no treatment agreed), the four provisional KNOWN DEFECT labels (A15-08 to A15-11), the contested reading of TW-04, neither "
 "reading chosen (A15-12), and the point R-1, whether the six conflicts of the sources get entries of their own (A15-13). With them, the seven UNKNOWN / NOT ESTABLISHED "
 f"records ({U}), with no treatment, the STUDY's 13 UNKNOWN / NOT ESTABLISHED items, the six conflicts, unresolved (IC-01 to IC-06), ChatGPT's 13 recommendations for the "
 "new system (one for each open entry; inputs for Phase 2 consideration only, not approved) and the RECONCILED TOPIC RECORD's Part D stay visible and are carried forward "
 "to Phase 2. The 202 files that D-77 sets aside stay not examined, which is no finding and no statement that they have no defect. Closing resolves none of these, agrees to no "
 "treatment, finally accepts no underlying finding or interpretation, and authorises no Phase 2 work. |")
open(p, "w", encoding="utf-8").write("\n".join(L))
