"""Build the A13 closure version of the Topic Completion Register (160th) from main 4aca1633. arg: OUT file"""
import subprocess, sys
NEW = "4aca1633c1cf73884a96c70065b9fb2d04736209"
P = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/TOPIC_COMPLETION_REGISTER_2026-11-04.md"
s = subprocess.run(["git", "-C", "/home/user/algocore_system", "show", NEW + ":" + P], capture_output=True, check=True).stdout.decode()
L = s.split("\n")
a = next(i for i, l in enumerate(L) if l.startswith("## A13 ")); b = next(i for i, l in enumerate(L) if i > a and l.startswith("## "))
def one(t, x, y):
    assert t.count(x) == 1, (t.count(x), x); return t.replace(x, y)
def at(name):
    k = [i for i in range(a, b) if L[i].startswith(f"| {name} | ")]; assert len(k) == 1; return k[0]
i = at("Status")
L[i] = one(L[i], "| Status | APPROVED BY RAMA, on 2026-12-23", "| Status | CLOSED, on 2026-12-23, by the closure commit that carries this version of the register, with its six Open Issues "
    "Register entries (A13-01 to A13-06) and its three UNKNOWN / NOT ESTABLISHED records (KE-19, BK-10 and RV-16) still visible and carried forward (Document 05, "
    "sections 11.2 and 11.3; D-24; D-66, P2); closing resolves none of them. ChatGPT verified the approval commit `4aca1633` on 23-Dec-2026 (PUSH VERIFIED). The closure "
    "is complete when ChatGPT has verified the pushed closure commit; A14 may start only after that (D-23; D-66). APPROVED BY RAMA earlier, on 2026-12-23")
L[i] = one(L[i], "A13 is not closed: after ChatGPT has verified the approval commit, a separate closure commit (this register only) follows, and A13 is CLOSED when that commit "
    "too has been pushed and verified by ChatGPT.", "The approval commit did not close A13; the separate closure commit (this register only) was to follow ChatGPT's verification of it.")
L[i] = one(L[i], "This version of the entry was submitted for ChatGPT's review of its exact diff, its commit approved by Rama in advance, subject to ChatGPT's PASS of that diff.",
    "Rama approved the approval commit in advance, subject to ChatGPT's PASS of its exact diff, given on 23-Dec-2026. This version of the entry was submitted for ChatGPT's "
    "review of its exact diff and for Rama's separate approval of its commit.")
i = at("Publication reference")
L[i] = one(L[i], "in that folder; published with the approval commit, to be verified by ChatGPT (Document 07, section 6.3).",
    f"in that folder; approved and published at commit `{NEW}`, verified by ChatGPT on 23-Dec-2026 (Document 07, section 6.3).")
i = at("Closure date")
L[i] = one(L[i], "Not closed.", "2026-12-23: closed with open issues under Document 05, section 11.2 (D-24; D-66, P2), after ChatGPT verified the approval commit "
    "(Document 04, section 11). The six Open Issues Register entries: the AUDIT's three questions, answered OPEN (A13-01 to A13-03), and its three contested KNOWN DEFECT "
    "readings, answered OPEN, neither reading chosen (A13-04 to A13-06). With them, the three UNKNOWN / NOT ESTABLISHED records (KE-19, BK-10 and RV-16), with no treatment, "
    "the STUDY's 10 UNKNOWN items, which these three records hold, the 14 Phase 2 considerations (one for each of the eleven treatment groups and of the three questions; "
    "carried forward, not approved) and the RECONCILED TOPIC RECORD's Part D stay visible and are carried forward to Phase 2; closing resolves none of them and authorises "
    "no Phase 2 work.")
assert L[4].startswith("**Revision history:**") and L[4].endswith("No other entry or topic changed.")
L[4] += (" Hundred-and-sixtieth version, 2026-12-23: A13 CLOSED on 23-Dec-2026, with its six open entries and three UNKNOWN / NOT ESTABLISHED records carried forward "
    "(Document 05, sections 11.2 and 11.3; D-24; D-66, P2), after ChatGPT verified the approval commit `4aca1633`; the Status, Publication reference and Closure date "
    "recorded, and the Status field's sentences on the closure to come and on the approval commit brought up to date; closing resolves no open item. A14 is not opened: it "
    "may start only after ChatGPT has verified the pushed closure commit (D-23; D-66). This version was submitted for ChatGPT's review of its exact diff and for Rama's "
    "approval of its commit. No other entry or topic changed.")
open(sys.argv[1], "w", encoding="utf-8", newline="\n").write("\n".join(L))
