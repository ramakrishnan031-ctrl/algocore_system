"""mk_message.py ANSWERS_FILE OUT : the commit message."""
import runpy, sys, textwrap
ANS = runpy.run_path(sys.argv[1]); SPLIT = runpy.run_path("/home/user/a20/reg/tools/split.py")["split"](ANS)
b = (f"Audit Findings Register, eighty-seventh version: new A20 section with the 19 ISSUE findings and the 3 UNKNOWN / NOT ESTABLISHED items of the A20 AUDIT (2a64280b), "
     f"with Rama's treatments of {ANS['DAY']}: {SPLIT}; the 19 rows read \"T1 AGREED \u2014 CARRIED FORWARD TO PHASE 2\", which agrees the treatment only and approves nothing" + ("; T2 is agreed, not carried forward" if "T2" in SPLIT else "")
     + ". No KNOWN DEFECT label is given. Open Issues Register, ninety-sixth version: A20-01 to A20-04, the three questions and the contested KNOWN DEFECT reading, "
     "answered OPEN by Rama. Topic Completion Register, hundred-and-seventy-sixth version: the A20 entry brought up to date for step 8; A20 stays IN PROGRESS, M5 not "
     "started. No AUDIT result, label or count and no earlier topic's entry changed.")
t = "A20: issue discussion (step 8) recorded; 22 entries; A20-01 to A20-04\n\n" + textwrap.fill(b, 78, break_long_words=False, break_on_hyphens=False) + "\n\nCo-Authored-By: Claude Opus 5.6 <noreply" "@anthropic.com>\n"
assert len(t.split("\n")[0]) <= 72
open(sys.argv[2], "w", encoding="utf-8").write(t)
