"""mk_message.py ANSWERS_FILE OUT : the commit message."""
import runpy, sys, textwrap
ANS = runpy.run_path(sys.argv[1]); SPLIT = runpy.run_path("/home/user/a16_work/registers/tools/split.py")["split"](ANS)
b = (f"Audit Findings Register, eighty-third version: new A16 section with the 52 ISSUE findings and the 2 UNKNOWN / NOT ESTABLISHED items of the A16 AUDIT (4e488a30), "
     f"with Rama's treatments of {ANS['DAY']}: {SPLIT}; T1 is carried forward as a Phase 2 input, not approved" + ("; T2 is agreed, not carried forward" if "T2" in SPLIT else "")
     + ". No KNOWN DEFECT label is given. Open Issues Register, ninety-second version: A16-01 to A16-16, the five questions and the eleven contested KNOWN DEFECT readings, "
     "answered OPEN by Rama. Topic Completion Register, hundred-and-sixty-fourth version: the A16 entry brought up to date for step 8; A16 stays IN PROGRESS, M5 not "
     "started. No AUDIT result, label or count and no earlier topic's entry changed.")
t = "A16: issue discussion (step 8) recorded; 54 entries; A16-01 to A16-16\n\n" + textwrap.fill(b, 78, break_long_words=False, break_on_hyphens=False) + "\n\nCo-Authored-By: Claude Opus 5.6 <noreply" "@anthropic.com>\n"
assert len(t.split("\n")[0]) <= 72
open(sys.argv[2], "w", encoding="utf-8").write(t)
