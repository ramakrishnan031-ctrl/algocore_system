"""Builds the proposed A06 record with the cross-topic note (point R-2 of A14). a06_note.py REPO_RECORD OUT"""
import sys
s = open(sys.argv[1], encoding="utf-8").read()
bul = "the receiver sends no alert for its own `EXPIRED` (STUDY 6; PQ-03).\n"
NOTE = ("[Cross-topic clarification (A14, NC-01): At the A14 study baseline, the expired-signal warning call names `send_warning`, "
        "which the notifier does not implement. The call therefore cannot send the warning; the error is swallowed, and the 60-second "
        "limiter is set before the call. A06's statement records the behaviour described in its own scope, but should not be read as "
        "evidence that this warning was successfully delivered. See A14 NC-01.]")
end = "(the closure position and the hashes of the approved files); content otherwise unchanged.\n"
HIST = (" Cross-topic note, 2026-12-26: on Rama's decision of that day (point R-2 of topic A14) and after ChatGPT's review of the exact "
        "change, one clarification in square brackets added at the end of the statement on the `EXPIRED` alert in section 4.4 (A14 NC-01). "
        "No statement, finding, count, classification, treatment or status of A06 changed; the A06 STUDY, AUDIT and evidence files are unchanged.")
assert s.count(bul) == 1 and s.count(end) == 1 and "A14, NC-01" not in s
t = s.replace(bul, bul[:-1] + " " + NOTE + "\n").replace(end, end[:-1] + HIST + "\n")
assert t.count("\n") == s.count("\n")
open(sys.argv[2], "w", encoding="utf-8", newline="").write(t)
