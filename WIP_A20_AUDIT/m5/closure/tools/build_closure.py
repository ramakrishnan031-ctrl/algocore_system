"""Build the A20 closure version of the Topic Completion Register (178th) from the verified approval commit. args: CFG OUT"""
import runpy, subprocess, sys
C = runpy.run_path(sys.argv[1]); NEW, DAY, ISO = C["BASE"], C["DAY"], C["ISO"]; N8 = NEW[:8]
P = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/TOPIC_COMPLETION_REGISTER_2026-11-04.md"
s = subprocess.run(["git", "-C", C["REPO"], "show", NEW + ":" + P], capture_output=True, check=True).stdout.decode()
L = s.split("\n")
a = next(i for i, l in enumerate(L) if l.startswith("## A20 ")); b = next(i for i, l in enumerate(L) if i > a and (l.startswith(("## ", "**Related documents")) or i == len(L) - 1))
def one(t, x, y):
    assert t.count(x) == 1, (t.count(x), x); return t.replace(x, y)
def at(name):
    k = [i for i in range(a, b) if L[i].startswith(f"| {name} | ")]; assert len(k) == 1; return k[0]
i = at("Status")
L[i] = one(L[i], f"| Status | APPROVED BY RAMA, on {C['APPISO']}", f"| Status | CLOSED, on {ISO}, by the closure commit that carries this version of the register, with its four Open Issues "
    "Register entries (A20-01 to A20-04), its three UNKNOWN / NOT ESTABLISHED records (NT-03, CH-10 and FX-04) and the five conflicts of the sources without a question (IC-02, IC-03, "
    "IC-06, IC-08 and IC-09, each with its finding) still visible, unresolved and carried forward (Document 05, "
    f"sections 11.2 and 11.3; D-24; D-73, P2); closing resolves none of them. ChatGPT verified the approval commit `{N8}` on {C['APPPV']} (PUSH VERIFIED). The closure "
    "is complete when ChatGPT has verified the pushed closure commit; A18 may start only after that (D-23; D-67; D-73). APPROVED BY RAMA earlier, on " + C["APPISO"])
L[i] = one(L[i], "A20 is not closed: after ChatGPT has verified the approval commit, a separate closure commit (this register only) follows, and A20 is CLOSED when that commit "
    "too has been pushed and verified by ChatGPT.", "The approval commit did not close A20; the separate closure commit (this register only) was to follow ChatGPT's verification of it.")
L[i] = one(L[i], "This version of the entry was submitted for ChatGPT's review of its exact diff and for Rama's separate approval of its commit.",
    f"Rama approved the approval commit after ChatGPT's PASS of its exact diff, given on {C['APPPASS']}. This version of the entry was submitted for ChatGPT's "
    "review of its exact diff and for Rama's separate approval of its commit.")
i = at("Publication reference")
L[i] = one(L[i], "in that folder; published with the approval commit, to be verified by ChatGPT (Document 07, section 6.3).",
    f"in that folder; approved and published at commit `{NEW}`, verified by ChatGPT on {C['APPPV']} (Document 07, section 6.3).")
i = at("Closure date")
L[i] = one(L[i], "Not closed.", f"{ISO}: closed with open issues under Document 05, section 11.2 (D-24; D-73, P2), after ChatGPT verified the approval commit "
    "(Document 04, section 11). The four Open Issues Register entries: the AUDIT's three questions, answered OPEN (A20-01 to A20-03), and its contested KNOWN DEFECT "
    "reading, answered OPEN, neither reading chosen (A20-04). With them, the three UNKNOWN / NOT ESTABLISHED records (NT-03, CH-10 and FX-04), with no treatment, "
    "the STUDY's nine UNKNOWN items, which these three records hold, the five conflicts of the sources without a question, unresolved, each with its finding and without a register entry of its own "
    "(IC-02 with TR-02, IC-03 with TR-03, IC-06 with CH-07, IC-08 with FX-01 and IC-09 with LG-03; Rama's direction, D-73), "
    f"the 19 findings with the status T1 AGREED — CARRIED FORWARD TO PHASE 2 (agreement to the treatment only), the {C['NCONS']} Phase 2 considerations ({C['CONS']}; "
    "carried forward, not approved) and the RECONCILED TOPIC RECORD's Part D stay visible and are carried forward to Phase 2; closing resolves none of them, finally accepts no underlying finding or "
    "interpretation, and authorises no Phase 2 work.")
assert L[4].startswith("**Revision history:**") and L[4].endswith("No other entry or topic changed.")
L[4] += (f" Hundred-and-seventy-eighth version, {ISO}: A20 CLOSED on {DAY}, with its four open entries (A20-01 to A20-04), three UNKNOWN / NOT ESTABLISHED records and five unresolved "
    f"conflicts between sources carried forward (Document 05, sections 11.2 and 11.3; D-24; D-73, P2), after ChatGPT verified the approval commit `{N8}`; the Status, Publication reference and Closure date "
    "recorded, and the Status field's sentences on the closure to come and on the approval commit brought up to date; closing resolves no open item. A18 is not opened: it "
    "may start only after ChatGPT has verified the pushed closure commit (D-23; D-67; D-73). This version was submitted for ChatGPT's review of its exact diff and for Rama's "
    "approval of its commit. No other entry or topic changed.")
open(sys.argv[2], "w", encoding="utf-8", newline="\n").write("\n".join(L))
