import sys,re
s=open(sys.argv[1]).read()
def r(a,b):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
NEW='FILES="$(sed -n \'s#^diff --git a/.* b/##p\' "$DIFF" | tr \'\\n\' \' \')"'
s,n=re.subn(r'(?m)^FILES="\$REG.*"$',lambda m:NEW,s); assert n==1
r("NF=3","NF=22")
r("the A14 register commit's script with the labels changed","the A15 register commit's script for the 22 files of the approval commit; the file list is read from the reviewed diff")
if "NEWFILES" in s:
    r('NEWFILES=""','NEWFILES="$TOP/A15_RECONCILED_TOPIC_RECORD_2026-12-27.md"')
    r("the three files","the 22 files"); r("(3 M)","(21 M, 1 A)"); r("(3 modified)","(21 modified, 1 added)")
else:
    r("-- . ':(exclude)'\"$REG\"","-- . ':(exclude)'\"$REG\" ':(exclude)'\"$TOP\""); r("outside the register folder changed","outside the register folder and the A15 folder changed"); r("exactly the three files changed","exactly the 22 files changed"); r("a15regfresh","a15apprfresh")
s=re.sub(r"A15 step-8 register commit","A15 approval commit",s); s=re.sub(r"\(Audit Findings Register 91st, Open Issues Register\n# 100th and Topic Completion Register 190th version\)","(D-78)",s)
open(sys.argv[2],"w").write(s)
