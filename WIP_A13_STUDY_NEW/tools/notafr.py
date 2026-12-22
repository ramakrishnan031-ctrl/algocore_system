import re,glob
T="/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
for t,i in [("A01","S-05"),("A01","C22"),("A01","C27"),("A04","TT-39"),("A06","PQ-12"),("A08","RT-31"),("A09","PD-20"),("A09","RE-18"),("A10","AS-23"),("A10","AL-15"),("A10","AX-06")]:
    f=glob.glob(f"{T}{t}_*/{t}_AUDIT_2*.md")[0]
    for n,l in enumerate(open(f,encoding="utf-8"),1):
        if re.match(r"\| *\**"+re.escape(i)+r"\** *\|",l):
            c=[x.strip() for x in l.strip().strip("|").split(" | ")]
            print(t,i,n,len(c),"||".join(x[:150]+("…"+x[-120:] if len(x)>270 else x[150:]) for x in c[1:]))
