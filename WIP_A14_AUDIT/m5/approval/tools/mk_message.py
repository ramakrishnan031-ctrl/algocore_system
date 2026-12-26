"""mk_message.py CFG OUT : the commit message of the A14 approval commit"""
import runpy, sys
C = runpy.run_path(sys.argv[1])
t = f"""A14 topic package approved by Rama (D-75)

The approval commit of topic A14, on Rama's approval of {C['DAY']} after
ChatGPT's review of every package file (PASS, no correction asked for).

The A14 RECONCILED TOPIC RECORD added as the topic's authoritative document,
marked APPROVED; the STUDY, the AUDIT and the eight evidence files marked
APPROVED, their content unchanged.
Decision Register, fifty-seventh version: D-75, the approval, with Rama's
decisions on the record's section 22.1: R-1 (A), the eleven conflicts between
sources without a question get no separate register entries and stay
unresolved, each with its finding; R-2 (A), a note on NC-01 is added to A06's
approved record as a separate change, which is not part of this commit; P1
(a), the STUDY's content stays as committed and the record applies the 40
corrections and additions; P2 (a), A14 may close with A14-01 to A14-04 open
and five records (DV-10, WT-14, OW-10, JN-10, TE-10) UNKNOWN / NOT
ESTABLISHED.
Audit Findings Register (ninetieth version) and Open Issues Register
(ninety-ninth version): the A14 source lines, the AFR entries line and the
passages on R-1 and R-2 record the approval and the decisions. Topic
Completion Register (hundred-and-eighty-third version): A14 APPROVED BY RAMA.
The 42 findings keep the status T1 AGREED - CARRIED FORWARD TO PHASE 2; the
approval finally accepts no underlying finding or interpretation. No finding,
classification, owner, treatment, issue status or count changed.
This commit does not close A14. After ChatGPT has verified it, a separate
closure commit (Topic Completion Register only) follows; A14 is CLOSED, and
A15 may start, only when ChatGPT has verified that closure commit too. The
open items of A14 stay open and no Phase 2 work is authorised.

Co-Authored-By: Claude Opus 5.6 <noreply""" + """@anthropic.com>
"""
assert max(map(len, t.split("\n"))) <= 78, max(t.split("\n"), key=len)
open(sys.argv[2], "w", encoding="utf-8").write(t)
