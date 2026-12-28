"""build.py REPO : write TCR 199th version (A19 closure) into REPO's working tree. REPO must be at the approval commit."""
import sys
p = sys.argv[1] + "/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/TOPIC_COMPLETION_REGISTER_2026-11-04.md"
FULL = "f4fe966e0d3ce93bde943cd78adb3faba8ba865d"; S = FULL[:8]; DAY, ISO = "28-Dec-2026", "2026-12-28"
L = open(p, encoding="utf-8").read().split("\n")
a = L.index("| Topic ID | A19 |")
def row(name):
    i = [k for k in range(a, min(a + 20, len(L))) if L[k].startswith(f"| {name} | ")]; assert len(i) == 1; return i[0]
def sub(i, old, new):
    assert L[i].count(old) == 1, (old, L[i].count(old)); L[i] = L[i].replace(old, new)
U = "RU-20, UN-20, XS-20, TS-20 and CV-20"
r = [k for k, l in enumerate(L) if "Hundred-and-ninety-eighth version" in l]; assert len(r) == 1
L[r[0]] += (f" Hundred-and-ninety-ninth version, {ISO}: A19 CLOSED on {DAY}, with its thirty open entries (A19-01 to A19-30), five UNKNOWN / NOT ESTABLISHED "
 f"records and six unresolved conflicts between sources carried forward (Document 05, sections 11.2 and 11.3; D-24; D-81, P2), after ChatGPT verified the approval "
 f"commit `{S}`; the Status, Publication reference and Closure date recorded, and the Status field's sentence on the closure to come brought up to date; closing "
 "resolves no open item. The synthesis items S1 to S5 are not started: they may start only after ChatGPT has verified the pushed closure commit, on Rama's instruction "
 "(D-23; D-81). This version was submitted for ChatGPT's review of its exact diff and for Rama's separate approval of its commit. No other entry or topic changed.")
s = row("Status")
sub(s, "| Status | APPROVED BY RAMA, on 2026-12-28", f"| Status | CLOSED, on {ISO}, by the closure commit that carries this version of the register, with its thirty "
 f"Open Issues Register entries (A19-01 to A19-30), its five UNKNOWN / NOT ESTABLISHED records ({U}) and the six conflicts of the sources (IC-01 to IC-06, each in the "
 "entry of its finding's group; whether they get entries of their own is the open entry A19-29) still visible, unresolved and carried forward (Document 05, sections 11.2 "
 f"and 11.3; D-24; D-81, P2); closing resolves none of them. ChatGPT verified the approval commit `{S}` on {DAY} (PUSH VERIFIED). The closure of A19 is complete when "
 "ChatGPT has verified the pushed closure commit; the synthesis items S1 to S5 may start only after that, on Rama's instruction (D-23; D-81). APPROVED BY RAMA earlier, on 2026-12-28")
sub(s, "A19 is not closed: after ChatGPT has verified the approval commit, a separate closure commit (this register only) follows, and A19 is CLOSED when that commit too has "
 "been pushed and verified by ChatGPT.", "The approval commit did not close A19; the separate closure commit (this register only) was to follow ChatGPT's verification of it.")
sub(s, "and the package reviewed and approved as stated above. |", f"and the package reviewed and approved as stated above. Rama approved the approval commit after "
 f"ChatGPT's PASS of its exact diff, given on {DAY}. |")
sub(row("Publication reference"), "published with the approval commit, to be verified by ChatGPT (", f"approved and published at commit `{FULL}`, verified by ChatGPT on {DAY} (")
sub(row("Closure date"), "| Closure date | Not closed. |", f"| Closure date | {ISO}: closed with open issues under Document 05, section 11.2 (D-24; D-81, P2), by this separate "
 "closure commit; the closure is complete only when ChatGPT has verified the pushed closure commit (Document 04, section 11). ChatGPT's verification of the earlier approval "
 "commit did not close A19. The thirty Open Issues Register entries, all answered OPEN: the treatments of the nine groups G1 to G9, which "
 "hold all 52 ISSUE findings (A19-01 to A19-09; T3, no treatment agreed), the 19 provisional KNOWN DEFECT labels (A19-10 to A19-28), the point R-1, whether the six "
 "conflicts of the sources get entries of their own (A19-29), and the point R-2, whether the reason to read one test of `test_instrument_cache.py` was enough (A19-30). "
 f"With them, the five UNKNOWN / NOT ESTABLISHED records ({U}), with no treatment, which also carry the STUDY's 7 UNKNOWN / NOT ESTABLISHED items, the six conflicts, "
 "unresolved (IC-01 to IC-06), ChatGPT's nine suggestions for the new system (one for each group; inputs for Phase 2 consideration only, not approved) and the RECONCILED "
 "TOPIC RECORD's Part D stay visible and are carried forward to Phase 2. The depth of reading stays that of D-80: 202 of the 448 files were only listed, and the 34 "
 "set-aside test files (A18, D-79; D-77) were not opened, which is no finding and no statement that they have no defect. Closing resolves none of these, agrees to no "
 "treatment, finally accepts no underlying finding or interpretation, and authorises no Phase 2 work. |")
open(p, "w", encoding="utf-8").write("\n".join(L))
