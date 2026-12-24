"""mk_message.py CFG OUT : the commit message of the A17 closure commit"""
import runpy, sys
C = runpy.run_path(sys.argv[1])
t = f"""A17 closed: approval commit {C['BASE'][:8]} verified by ChatGPT

Topic Completion Register, hundred-and-seventy-second version: A17 CLOSED on
{C['DAY']}, with its ten open entries (A17-01 to A17-10) and its four
UNKNOWN / NOT ESTABLISHED records (UN-10, DH-12, SE-13 and DD-10) carried
forward (Document 05, sections 11.2 and 11.3; D-24; D-71, P2); closing
resolves none of them. The Status, Publication reference and Closure date
recorded, and the Status field's sentences on the closure to come and on the
approval commit brought up to date.
The closure is complete when ChatGPT has verified this pushed commit; A20 is
not opened and may start only after that (D-23; D-67; D-71). Reviewed by
ChatGPT (PASS); Rama's go-ahead given.

Co-Authored-By: Claude Opus 5.6 <noreply""" + """@anthropic.com>
"""
assert max(map(len, t.split("\n"))) <= 78, max(map(len, t.split("\n")))
open(sys.argv[2], "w", encoding="utf-8").write(t)
