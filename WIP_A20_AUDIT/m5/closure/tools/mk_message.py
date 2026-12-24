"""mk_message.py CFG OUT : the commit message of the A20 closure commit"""
import runpy, sys
C = runpy.run_path(sys.argv[1])
t = f"""A20 closed: approval commit {C['BASE'][:8]} verified by ChatGPT

Topic Completion Register, hundred-and-seventy-eighth version: A20 CLOSED on
{C['DAY']}, with its four open entries (A20-01 to A20-04), its three
UNKNOWN / NOT ESTABLISHED records (NT-03, CH-10 and FX-04) and five
unresolved conflicts between sources (IC-02, IC-03, IC-06, IC-08 and IC-09)
carried forward (Document 05, sections 11.2 and 11.3; D-24; D-73, P2);
closing resolves none of them. The Status, Publication reference and Closure
date recorded, and the Status field's sentences on the closure to come and
on the approval commit brought up to date.
The closure is complete when ChatGPT has verified this pushed commit; A18 is
not opened and may start only after that (D-23; D-67; D-73). Reviewed by
ChatGPT (PASS); Rama's go-ahead given.

Co-Authored-By: Claude Opus 5.6 <noreply""" + """@anthropic.com>
"""
assert max(map(len, t.split("\n"))) <= 78, max(map(len, t.split("\n")))
open(sys.argv[2], "w", encoding="utf-8").write(t)
