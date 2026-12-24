"""mk_message.py ANSWERS_FILE OUT : the commit message."""
import runpy, sys, textwrap
ANS = runpy.run_path(sys.argv[1]); SPLIT = runpy.run_path("/home/user/a17/registers/tools/split.py")["split"](ANS)
b = (f"Audit Findings Register, eighty-fifth version: new A17 section with the 41 ISSUE findings and the 4 UNKNOWN / NOT ESTABLISHED items of the A17 AUDIT (7b4de24b), "
     f"with Rama's treatments of {ANS['DAY']}: {SPLIT}; the 41 rows read \"T1 AGREED \u2014 CARRIED FORWARD TO PHASE 2\", which agrees the treatment only and approves nothing" + ("; T2 is agreed, not carried forward" if "T2" in SPLIT else "")
     + ". No KNOWN DEFECT label is given. Open Issues Register, ninety-fourth version: A17-01 to A17-10, the five questions and the five contested KNOWN DEFECT readings, "
     "answered OPEN by Rama. Topic Completion Register, hundred-and-seventieth version: the A17 entry brought up to date for step 8; A17 stays IN PROGRESS, M5 not "
     "started. No AUDIT result, label or count and no earlier topic's entry changed.")
t = "A17: issue discussion (step 8) recorded; 45 entries; A17-01 to A17-10\n\n" + textwrap.fill(b, 78, break_long_words=False, break_on_hyphens=False) + "\n\nCo-Authored-By: Claude Opus 5.6 <noreply" "@anthropic.com>\n"
assert len(t.split("\n")[0]) <= 72
open(sys.argv[2], "w", encoding="utf-8").write(t)
