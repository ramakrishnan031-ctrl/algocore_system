"""mk_message.py CFG OUT : the commit message of the A16 approval commit"""
import runpy, sys
C = runpy.run_path(sys.argv[1])
t = f"""A16 topic package approved by Rama (D-69)

The approval commit of topic A16, on Rama's approval of {C['DAY']} after
ChatGPT's review of every package file (PASS, no correction left).

The A16 RECONCILED TOPIC RECORD added as the topic's authoritative document,
marked APPROVED; the STUDY, the AUDIT and the six evidence files marked
APPROVED. The AUDIT is Revision 1: the officer's two e-mail reports compared
with the approved samples (CW-44, MATCH; new section 13.4); no result or
count changed. The other files keep their content.
Decision Register, fifty-first version: D-69, the approval, with Rama's
decisions on the record's section 22.1: P1 (a), the STUDY's content stays as
committed and the record applies the 17 corrections and additions; P2 (a),
A16 may close with A16-01 to A16-16 open and two records (SD-15, JR-17)
UNKNOWN / NOT ESTABLISHED; P3 (a), the later additions to the reports stay an
observation under CW-44.
Audit Findings Register (eighty-fourth version) and Open Issues Register
(ninety-third version): the A16 source lines and the AFR entries line record
the approval; the AFR's CW-07 cell follows the AUDIT's Revision 1. Topic
Completion Register (hundred-and-sixty-fifth version): A16 APPROVED BY RAMA.
No finding, classification, owner, treatment, issue status or count changed.
This commit does not close A16. After ChatGPT has verified it, a separate
closure commit (Topic Completion Register only) follows; A16 is CLOSED, and
A17 may start, only when ChatGPT has verified that closure commit too. The
open items of A16 stay open and no Phase 2 work is authorised.

Co-Authored-By: Claude Opus 5.6 <noreply""" + """@anthropic.com>
"""
assert max(map(len, t.split("\n"))) <= 78
open(sys.argv[2], "w", encoding="utf-8").write(t)
