"""Build the A12 closure version of the Topic Completion Register (154th) from main 199eef5d. arg: OUT file"""
import subprocess, sys
NEW = "199eef5dec27c329360899e38cd700f1c0756614"
P = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/TOPIC_COMPLETION_REGISTER_2026-11-04.md"
s = subprocess.run(["git", "-C", "/home/user/algocore_system", "show", NEW + ":" + P], capture_output=True, check=True).stdout.decode()
L = s.split("\n")
a = next(i for i, l in enumerate(L) if l.startswith("## A12 ")); b = next(i for i, l in enumerate(L) if i > a and l.startswith("## "))
def one(t, x, y):
    assert t.count(x) == 1, (t.count(x), x); return t.replace(x, y)
def at(name):
    k = [i for i in range(a, b) if L[i].startswith(f"| {name} | ")]; assert len(k) == 1; return k[0]
i = at("Status")
L[i] = one(L[i], "| Status | APPROVED BY RAMA, on 2026-12-22", "| Status | CLOSED, on 2026-12-22, with its 15 Open Issues Register entries (A12-01 to A12-15) "
    "and its five UNKNOWN / NOT ESTABLISHED records still visible and carried forward (Document 05, sections 11.2 and 11.3; D-24; D-64, P3); "
    "closing resolves none of them: ChatGPT verified the approval commit `199eef5d` on 22-Dec-2026 (PUSH VERIFIED). APPROVED BY RAMA earlier, on 2026-12-22")
L[i] = one(L[i], "A12 closes once ChatGPT has verified the approval commit.", "A12 was to close once ChatGPT had verified the approval commit.")
i = at("Publication reference")
L[i] = one(L[i], "in that folder; published with the approval commit, to be verified by ChatGPT (Document 07, section 6.3).",
    f"in that folder; approved and published at commit `{NEW}`, verified by ChatGPT on 22-Dec-2026 (Document 07, section 6.3).")
i = at("Closure date")
L[i] = one(L[i], "Not closed.", "2026-12-22: closed with open issues under Document 05, section 11.2 (D-24; D-64, P3), after ChatGPT verified the approval commit "
    "(Document 04, section 11). The 15 Open Issues Register entries: the AUDIT's five questions, answered OPEN (A12-01 to A12-05); its nine contested KNOWN DEFECT "
    "readings, answered OPEN, neither reading chosen (A12-06 to A12-14); and the OPEN QUESTION of record EJ-07 for the broker's documentation (A12-15). With them, the "
    "five UNKNOWN / NOT ESTABLISHED records (AM-10, AM-12, EQ-22, AR-24 and EJ-13), with no treatment, the STUDY's 25 UNKNOWN items, the 13 Phase 2 considerations of "
    "the T1 groups (carried forward, not approved) and the RECONCILED TOPIC RECORD's Part D stay visible and are carried forward to the topics they name and to "
    "Phase 2; closing resolves none of them and authorises no Phase 2 work.")
assert L[4].startswith("**Revision history:**") and L[4].endswith("No other entry or topic changed.")
L[4] += (" Hundred-and-fifty-fourth version, 2026-12-22: A12 CLOSED on 22-Dec-2026, with its 15 open entries and five UNKNOWN / NOT ESTABLISHED records carried forward "
    "(Document 05, sections 11.2 and 11.3; D-24), after ChatGPT verified the approval commit `199eef5d`; the Status, Publication reference and Closure date recorded, and "
    "one closing phrase put in the past tense; closing resolves no open item. A13 is not opened (D-23). This version was submitted for ChatGPT's review of its exact diff "
    "and for Rama's approval of its commit. No other entry or topic changed.")
open(sys.argv[1], "w", encoding="utf-8", newline="\n").write("\n".join(L))
