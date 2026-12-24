"""mk_message.py CFG OUT : the commit message of the A17 approval commit"""
import runpy, sys
C = runpy.run_path(sys.argv[1])
t = f"""A17 topic package approved by Rama (D-71)

The approval commit of topic A17, on Rama's approval of {C['DAY']} after
ChatGPT's review of every package file (PASS, no correction left).

The A17 RECONCILED TOPIC RECORD (Revision 1) added as the topic's
authoritative document, marked APPROVED; the STUDY, the AUDIT and the seven
evidence files marked APPROVED, their content unchanged.
Decision Register, fifty-third version: D-71, the approval, with Rama's
decisions on the record's section 22.1: P1 (a), the STUDY's content stays as
committed and the record applies the 23 corrections and additions; P2 (a),
A17 may close with A17-01 to A17-10 open and four records (UN-10, DH-12,
SE-13, DD-10) UNKNOWN / NOT ESTABLISHED.
Audit Findings Register (eighty-sixth version) and Open Issues Register
(ninety-fifth version): the A17 source lines and the AFR entries line record
the approval. Topic Completion Register (hundred-and-seventy-first version):
A17 APPROVED BY RAMA.
The 41 findings keep the status T1 AGREED - CARRIED FORWARD TO PHASE 2; the
approval finally accepts no underlying finding or interpretation. No finding,
classification, owner, treatment, issue status or count changed.
This commit does not close A17. After ChatGPT has verified it, a separate
closure commit (Topic Completion Register only) follows; A17 is CLOSED, and
A20 may start, only when ChatGPT has verified that closure commit too. The
open items of A17 stay open and no Phase 2 work is authorised.

Co-Authored-By: Claude Opus 5.6 <noreply""" + """@anthropic.com>
"""
assert max(map(len, t.split("\n"))) <= 78
open(sys.argv[2], "w", encoding="utf-8").write(t)
