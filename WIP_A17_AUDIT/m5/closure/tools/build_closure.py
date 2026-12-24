"""Build the A17 closure version of the Topic Completion Register (172nd) from the verified approval commit. args: CFG OUT"""
import runpy, subprocess, sys
C = runpy.run_path(sys.argv[1]); NEW, DAY, ISO = C["BASE"], C["DAY"], C["ISO"]; N8 = NEW[:8]
P = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/TOPIC_COMPLETION_REGISTER_2026-11-04.md"
s = subprocess.run(["git", "-C", C["REPO"], "show", NEW + ":" + P], capture_output=True, check=True).stdout.decode()
L = s.split("\n")
a = next(i for i, l in enumerate(L) if l.startswith("## A17 ")); b = next(i for i, l in enumerate(L) if i > a and l.startswith(("## ", "**Related documents")) or i == len(L) - 1)
def one(t, x, y):
    assert t.count(x) == 1, (t.count(x), x); return t.replace(x, y)
def at(name):
    k = [i for i in range(a, b) if L[i].startswith(f"| {name} | ")]; assert len(k) == 1; return k[0]
i = at("Status")
L[i] = one(L[i], f"| Status | APPROVED BY RAMA, on {C['APPISO']}", f"| Status | CLOSED, on {ISO}, by the closure commit that carries this version of the register, with its ten Open Issues "
    "Register entries (A17-01 to A17-10) and its four UNKNOWN / NOT ESTABLISHED records (UN-10, DH-12, SE-13 and DD-10) still visible and carried forward (Document 05, "
    f"sections 11.2 and 11.3; D-24; D-71, P2); closing resolves none of them. ChatGPT verified the approval commit `{N8}` on {C['APPPV']} (PUSH VERIFIED). The closure "
    "is complete when ChatGPT has verified the pushed closure commit; A20 may start only after that (D-23; D-67; D-71). APPROVED BY RAMA earlier, on " + C["APPISO"])
L[i] = one(L[i], "A17 is not closed: after ChatGPT has verified the approval commit, a separate closure commit (this register only) follows, and A17 is CLOSED when that commit "
    "too has been pushed and verified by ChatGPT.", "The approval commit did not close A17; the separate closure commit (this register only) was to follow ChatGPT's verification of it.")
L[i] = one(L[i], "This version of the entry was submitted for ChatGPT's review of its exact diff and for Rama's separate approval of its commit.",
    f"Rama approved the approval commit after ChatGPT's PASS of its exact diff, given on {C['APPPASS']}. This version of the entry was submitted for ChatGPT's "
    "review of its exact diff and for Rama's separate approval of its commit.")
i = at("Publication reference")
L[i] = one(L[i], "in that folder; published with the approval commit, to be verified by ChatGPT (Document 07, section 6.3).",
    f"in that folder; approved and published at commit `{NEW}`, verified by ChatGPT on {C['APPPV']} (Document 07, section 6.3).")
i = at("Closure date")
L[i] = one(L[i], "Not closed.", f"{ISO}: closed with open issues under Document 05, section 11.2 (D-24; D-71, P2), after ChatGPT verified the approval commit "
    "(Document 04, section 11). The ten Open Issues Register entries: the AUDIT's five questions, answered OPEN (A17-01 to A17-05), and its five contested KNOWN DEFECT "
    "readings, answered OPEN, neither reading chosen (A17-06 to A17-10). With them, the four UNKNOWN / NOT ESTABLISHED records (UN-10, DH-12, SE-13 and DD-10), with no treatment, "
    f"the STUDY's 19 UNKNOWN items, which these four records hold, the 41 findings with the status T1 AGREED — CARRIED FORWARD TO PHASE 2 (agreement to the treatment only), the {C['NCONS']} Phase 2 considerations ({C['CONS']}; "
    "carried forward, not approved) and the RECONCILED TOPIC RECORD's Part D stay visible and are carried forward to Phase 2; closing resolves none of them, finally accepts no underlying finding or "
    "interpretation, and authorises no Phase 2 work.")
assert L[4].startswith("**Revision history:**") and L[4].endswith("No other entry or topic changed.")
L[4] += (f" Hundred-and-seventy-second version, {ISO}: A17 CLOSED on {DAY}, with its ten open entries (A17-01 to A17-10) and four UNKNOWN / NOT ESTABLISHED records carried forward "
    f"(Document 05, sections 11.2 and 11.3; D-24; D-71, P2), after ChatGPT verified the approval commit `{N8}`; the Status, Publication reference and Closure date "
    "recorded, and the Status field's sentences on the closure to come and on the approval commit brought up to date; closing resolves no open item. A20 is not opened: it "
    "may start only after ChatGPT has verified the pushed closure commit (D-23; D-67; D-71). This version was submitted for ChatGPT's review of its exact diff and for Rama's "
    "approval of its commit. No other entry or topic changed.")
open(sys.argv[2], "w", encoding="utf-8", newline="\n").write("\n".join(L))
