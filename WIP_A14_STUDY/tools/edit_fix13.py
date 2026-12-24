"""edit_fix13.py : status lines as in the earlier topics; the label line of the NS file as in the STUDY, section 1.7."""
import glob,os
W="/home/user/a14/study/"
F=sorted(glob.glob(W+"ev/*.md"))+[W+"tools/fi_tpl.md",W+"tools/pi_tpl.md",os.path.join(W,"root","A14_STUDY_2026-12-24.md")]
a="It awaits ChatGPT's step-5 review."; b="ChatGPT's review is recorded in the Topic Completion Register, entry A14."
for f in F:
    t=open(f,encoding="utf-8").read(); assert t.count(a)==1,f; t=t.replace(a,b)
    if "SEND_PATH" in f:
        x="- Labels: FACT, UNKNOWN / NOT ESTABLISHED, INTERPRETATION, HISTORICAL, KNOWN DEFECT, OPEN QUESTION. A STUDY classifies nothing as ISSUE or MATCH."
        assert t.count(x)==1; t=t.replace(x,"- Labels: FACT, UNKNOWN / NOT ESTABLISHED, INTERPRETATION, HISTORICAL, OPEN QUESTION. A STUDY classifies nothing as ISSUE or MATCH, and the label KNOWN DEFECT is left to the AUDIT (the STUDY, section 1.7).")
    open(f,"w",encoding="utf-8").write(t)
print("done",len(F))
