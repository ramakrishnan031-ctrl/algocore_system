"""mk_message.py OUT : the commit message of the A06 cross-topic note"""
import sys
t = """A06 record: cross-topic note on the EXPIRED alert (A14 NC-01; D-75, R-2)

A documentation change of its own, separate from A14's approval commit, on
Rama's decision on point R-2 of topic A14 (option A; Decision Register, D-75).

One clarification in square brackets added at the end of the statement on the
EXPIRED alert in section 4.4 of A06's approved RECONCILED TOPIC RECORD: at
the A14 study baseline the call names send_warning, which the notifier does
not implement, so the call cannot send the warning. One sentence added to the
record's revision history.

Only words are added: no word of A06 is removed or replaced and no line
number moves. No statement, finding, count, classification, treatment or
status of A06 changed; A06 stays CLOSED. The A06 STUDY, AUDIT and evidence
files, the registers and every other file are unchanged. This commit neither
approves nor closes A14.

Co-Authored-By: Claude Opus 5.6 <noreply""" + """@anthropic.com>
"""
assert max(map(len, t.split("\n"))) <= 78, max(t.split("\n"), key=len)
open(sys.argv[1], "w", encoding="utf-8").write(t)
