"""Build the A14 closure version of the Topic Completion Register (184th) from main after the verified approval commit and A06 note. args: CFG OUT"""
import runpy, subprocess, sys
C = runpy.run_path(sys.argv[1]); BASE, APP, DAY, ISO = C["BASE"], C["APP"], C["DAY"], C["ISO"]; A8, B8 = APP[:8], BASE[:8]
P = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/TOPIC_COMPLETION_REGISTER_2026-11-04.md"
s = subprocess.run(["git", "-C", C["REPO"], "show", BASE + ":" + P], capture_output=True, check=True).stdout.decode()
L = s.split("\n")
a = next(i for i, l in enumerate(L) if l.startswith("## A14 ")); b = next(i for i, l in enumerate(L) if i > a and (l.startswith(("## ", "**Related documents")) or i == len(L) - 1))
def one(t, x, y):
    assert t.count(x) == 1, (t.count(x), x); return t.replace(x, y)
def at(name):
    k = [i for i in range(a, b) if L[i].startswith(f"| {name} | ")]; assert len(k) == 1; return k[0]
UNK = "DV-10, WT-14, OW-10, JN-10 and TE-10"
ELEVEN = "IC-01, IC-02, IC-05, IC-07, IC-08, IC-10, IC-12, IC-13, IC-17, IC-18 and IC-19"
i = at("Status")
L[i] = one(L[i], f"| Status | APPROVED BY RAMA, on {C['APPISO']}", f"| Status | CLOSED, on {ISO}, by the closure commit that carries this version of the register, with its four Open Issues "
    f"Register entries (A14-01 to A14-04), its five UNKNOWN / NOT ESTABLISHED records ({UNK}) and the eleven conflicts of the sources without a question ({ELEVEN}, each with its finding) "
    "still visible, unresolved and carried forward (Document 05, "
    f"sections 11.2 and 11.3; D-24; D-75, R-1 and P2); closing resolves none of them. ChatGPT verified the approval commit `{A8}` on {C['APPPV']} (PUSH VERIFIED). The note in A06's approved record (D-75, "
    f"R-2) was committed separately (`{B8}`), after its own review by ChatGPT and Rama's own approval of its commit, and ChatGPT verified that commit too ({C['A06PV']}). The closure of A14 "
    "is complete when ChatGPT has verified the pushed closure commit; A15 may start only after that, on Rama's instruction (D-23; D-74, D1; D-75). APPROVED BY RAMA earlier, on " + C["APPISO"])
L[i] = one(L[i], "A14 is not closed: after ChatGPT has verified the approval commit, a separate closure commit (this register only) follows, and A14 is CLOSED when that commit "
    "too has been pushed and verified by ChatGPT.", "The approval commit did not close A14; the separate closure commit (this register only) was to follow ChatGPT's verification of it.")
L[i] = one(L[i], "This version of the entry was submitted for ChatGPT's review of its exact diff and for Rama's separate approval of its commit.",
    f"Rama approved the approval commit after ChatGPT's PASS of its exact diff, given on {C['APPPASS']}. This version of the entry was submitted for ChatGPT's "
    "review of its exact diff and for Rama's separate approval of its commit.")
i = at("Publication reference")
L[i] = one(L[i], "in that folder; published with the approval commit, to be verified by ChatGPT (Document 07, section 6.3).",
    f"in that folder; approved and published at commit `{APP}`, verified by ChatGPT on {C['APPPV']} (Document 07, section 6.3).")
i = at("Closure date")
L[i] = one(L[i], "Not closed.", f"{ISO}: closed with open issues under Document 05, section 11.2 (D-24; D-75, P2), after ChatGPT verified the approval commit "
    "(Document 04, section 11). The four Open Issues Register entries: the AUDIT's two questions, answered OPEN (A14-01 and A14-02), and its two contested KNOWN DEFECT "
    f"readings, answered OPEN, neither reading chosen (A14-03 and A14-04). With them, the five UNKNOWN / NOT ESTABLISHED records ({UNK}), with no treatment, "
    "the STUDY's 16 UNKNOWN items, which these five records hold, the eleven conflicts of the sources without a question, unresolved, each with its finding and without a register entry of its own "
    "(IC-01 with SV-01, IC-02 with SV-03, IC-05 with OW-03, IC-07 with WT-03, IC-08 with WT-01, IC-10 with TE-04, IC-12 with OW-02, IC-13 with TE-04, IC-17 with WT-06, IC-18 with WT-02 and IC-19 with TE-06; "
    "Rama's decision on R-1, D-75), "
    f"the 42 findings with the status T1 AGREED — CARRIED FORWARD TO PHASE 2 (agreement to the treatment only), the {C['NCONS']} Phase 2 considerations ({C['CONS']}; "
    "carried forward, not approved) and the RECONCILED TOPIC RECORD's Part D stay visible and are carried forward to Phase 2; closing resolves none of them, finally accepts no underlying finding or "
    "interpretation, and authorises no Phase 2 work.")
assert L[4].startswith("**Revision history:**") and L[4].endswith("No other entry or topic changed.")
L[4] += (f" Hundred-and-eighty-fourth version, {ISO}: A14 CLOSED on {DAY}, with its four open entries (A14-01 to A14-04), five UNKNOWN / NOT ESTABLISHED records and eleven unresolved "
    f"conflicts between sources carried forward (Document 05, sections 11.2 and 11.3; D-24; D-75, R-1 and P2), after ChatGPT verified the approval commit `{A8}`; the Status, Publication reference and Closure date "
    f"recorded, the Status field also for the separate commit of the note in A06's record (`{B8}`; D-75, R-2) and its verification, and its sentences on the closure to come and on the approval commit brought up to date; "
    "closing resolves no open item. A15 is not opened: it may start only after ChatGPT has verified the pushed closure commit, on Rama's instruction (D-23; D-74, D1; D-75). This version was submitted for "
    "ChatGPT's review of its exact diff and for Rama's separate approval of its commit. No other entry or topic changed.")
open(sys.argv[2], "w", encoding="utf-8", newline="\n").write("\n".join(L))
