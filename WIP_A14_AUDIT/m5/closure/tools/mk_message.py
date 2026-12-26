"""mk_message.py CFG OUT : the commit message of the A14 closure commit"""
import runpy, sys
C = runpy.run_path(sys.argv[1])
t = f"""A14 closed: approval commit {C['APP'][:8]} verified by ChatGPT

Topic Completion Register, hundred-and-eighty-fourth version: A14 CLOSED on
{C['DAY']}, with its four open entries (A14-01 to A14-04), its five
UNKNOWN / NOT ESTABLISHED records (DV-10, WT-14, OW-10, JN-10 and TE-10) and
eleven unresolved conflicts between sources (IC-01, IC-02, IC-05, IC-07,
IC-08, IC-10, IC-12, IC-13, IC-17, IC-18 and IC-19) carried forward
(Document 05, sections 11.2 and 11.3; D-24; D-75, R-1 and P2); closing
resolves none of them. The Status, Publication reference and Closure date
recorded; the Status field also names the separate commit of the note in
A06's record ({C['BASE'][:8]}; D-75, R-2), and its sentences on the closure to
come and on the approval commit are brought up to date.
The closure is complete when ChatGPT has verified this pushed commit; A15 is
not opened and may start only after that, on Rama's instruction (D-23;
D-74, D1; D-75). Reviewed by ChatGPT (PASS); Rama's go-ahead given.

Co-Authored-By: Claude Opus 5.6 <noreply""" + """""" + """@anthropic.com>
"""
assert max(map(len, t.split("\n"))) <= 78, max(map(len, t.split("\n")))
open(sys.argv[2], "w", encoding="utf-8").write(t)
