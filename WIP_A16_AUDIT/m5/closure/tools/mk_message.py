"""mk_message.py CFG OUT : the commit message of the A16 closure commit"""
import runpy, sys
C = runpy.run_path(sys.argv[1])
t = f"""A16 closed: approval commit {C['BASE'][:8]} verified by ChatGPT

Topic Completion Register, hundred-and-sixty-sixth version: A16 CLOSED on
{C['DAY']}, with its sixteen open entries (A16-01 to A16-16) and its two
UNKNOWN / NOT ESTABLISHED records carried forward (Document 05, sections
11.2 and 11.3; D-24; D-69, P2); closing resolves none of them. The Status,
Publication reference and Closure date recorded, and the Status field's
sentences on the closure to come and on the approval commit brought up to
date.
The closure is complete when ChatGPT has verified this pushed commit; A17 is
not opened and may start only after that (D-23; D-67; D-69). Reviewed by
ChatGPT (PASS); Rama's go-ahead given.

Co-Authored-By: Claude Opus 5.6 <noreply""" + """@anthropic.com>
"""
assert max(map(len, t.split("\n"))) <= 78, max(map(len, t.split("\n")))
open(sys.argv[2], "w", encoding="utf-8").write(t)
