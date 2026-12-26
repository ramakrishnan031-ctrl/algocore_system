"""mk_message.py ANSWERS_FILE OUT : the commit message."""
import runpy, sys, textwrap
ANS = runpy.run_path(sys.argv[1]); SPLIT = runpy.run_path("/home/user/a14/reg/tools/split.py")["split"](ANS)
b = (f"Audit Findings Register, eighty-ninth version: new A14 section with the 42 ISSUE findings and the 5 UNKNOWN / NOT ESTABLISHED items of the A14 AUDIT (48c7d8ea), "
     f"with Rama's treatments of {ANS['DAY']}: {SPLIT}; the 42 rows read \"T1 AGREED \u2014 CARRIED FORWARD TO PHASE 2\", which agrees the treatment only and approves nothing. "
     "The four provisional KNOWN DEFECT labels stay as the AUDIT gives them. Open Issues Register, ninety-eighth version: A14-01 to A14-04, the two questions and the two contested KNOWN DEFECT readings, "
     "answered OPEN by Rama. No entry is made or ruled out for the eleven conflicts of the sources without a question (R-1), and no text of A06 is changed (R-2); Rama left both points OPEN. "
     "Topic Completion Register, hundred-and-eighty-second version: the A14 entry brought up to date for step 8; A14 stays IN PROGRESS, M5 not "
     "started. No AUDIT result, label or count and no earlier topic's entry changed.")
t = "A14: issue discussion (step 8) recorded; 47 entries; A14-01 to A14-04\n\n" + textwrap.fill(b, 78, break_long_words=False, break_on_hyphens=False) + "\n\nCo-Authored-By: Claude Opus 5.6 <noreply" "@anthropic.com>\n"
assert len(t.split("\n")[0]) <= 72
open(sys.argv[2], "w", encoding="utf-8").write(t)
