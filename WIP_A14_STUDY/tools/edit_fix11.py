"""Corrections of the last full reading (24-Dec-2026): section 11 and 13 of the STUDY."""
import os
ST=os.path.join("/home/user/a14/study","root","A14_STUDY_2026-12-24.md")
E=[
(ST,"- FACT: the dashboard reads the alert switch from a key that does not exist and shows \"UNKNOWN\" (SR-S021).",
    "- FACT: the dashboard reads the alert switch from a key that does not exist and shows \"UNKNOWN\" (SR-S021). The sheet \"Telegram\" of the daily trade review does not come from A14's records: it is rebuilt from trades and signals, with fixed words for delivery and retry (SR-S033)."),
(ST,"| A07 | two messages about strategies | CS 2.4; CS-S041 |","| A07 | two messages about strategies; the job alerts of two programs | CS 2.4; CS-S041; CM-S002 |"),
(ST,"| A12 | reconciliation and evening messages; the MIS states | CS 2.3, CS 2.4; CM-S020 to CM-S028 |",
    "| A12 | reconciliation and evening messages; the job alerts of two programs; the MIS states | CS 2.3, CS 2.4; CM-S002, CM-S020 to CM-S028 |"),
(ST,"the evening report and two programs with a language model; 22 calls | NS-S033; SR-S020 to SR-S034 |",
    "the evening report and two programs with a language model; the disk monitor; 22 calls and the job alerts of three programs | NS-S033; CM-S002; SR-S007, SR-S020 to SR-S034 |"),
]
if __name__=="__main__":
    bad=[(p[-60:],a[:90],open(p,encoding="utf-8").read().count(a)) for p,a,b in E if open(p,encoding="utf-8").read().count(a)!=1]
    if bad: raise SystemExit("\n".join(map(str,bad)))
    for p,a,b in E:
        t=open(p,encoding="utf-8").read(); assert t.count(a)==1,(p[-40:],t.count(a),a[:70]); open(p,"w",encoding="utf-8").write(t.replace(a,b))
    print("done",len(E))
