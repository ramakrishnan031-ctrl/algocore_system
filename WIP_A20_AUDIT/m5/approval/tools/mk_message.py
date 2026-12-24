"""mk_message.py CFG OUT : the commit message of the A20 approval commit"""
import runpy, sys
C = runpy.run_path(sys.argv[1])
t = f"""A20 topic package approved by Rama (D-73)

The approval commit of topic A20, on Rama's approval of {C['DAY']} after
ChatGPT's review of every package file (PASS, no required point left).

The A20 RECONCILED TOPIC RECORD (Revision 1, with the one minor wording of
that review) added as the topic's authoritative document, marked APPROVED;
the STUDY, the AUDIT and the six evidence files marked APPROVED, their
content unchanged.
Decision Register, fifty-fifth version: D-73, the approval, with Rama's
decisions on the record's section 22.1: P1 (a), the STUDY's content stays as
committed and the record applies the 32 corrections and additions; P2 (a),
A20 may close with A20-01 to A20-04 open and three records (NT-03, CH-10,
FX-04) UNKNOWN / NOT ESTABLISHED; and with Rama's direction that the five
conflicts between sources without a question get no separate register
entries: they stay unresolved, each with its finding.
Audit Findings Register (eighty-eighth version) and Open Issues Register
(ninety-seventh version): the A20 source lines and the AFR entries line
record the approval. Topic Completion Register (hundred-and-seventy-seventh
version): A20 APPROVED BY RAMA.
The 19 findings keep the status T1 AGREED - CARRIED FORWARD TO PHASE 2; the
approval finally accepts no underlying finding or interpretation. No finding,
classification, owner, treatment, issue status or count changed.
This commit does not close A20. After ChatGPT has verified it, a separate
closure commit (Topic Completion Register only) follows; A20 is CLOSED, and
A18 may start, only when ChatGPT has verified that closure commit too. The
open items of A20 stay open and no Phase 2 work is authorised.

Co-Authored-By: Claude Opus 5.6 <noreply""" + """@anthropic.com>
"""
assert max(map(len, t.split("\n"))) <= 78, max(t.split("\n"), key=len)
open(sys.argv[2], "w", encoding="utf-8").write(t)
