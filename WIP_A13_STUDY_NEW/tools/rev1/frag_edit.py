import re,glob
T=glob.glob("/home/user/a13_work/s2/study/evidence/A13_TRIG*.md")[0]; H=glob.glob("/home/user/a13_work/s2/study/evidence/A13_HALT*.md")[0]
def go(f,new,subs):
    s=open(f,encoding="utf-8").read()
    a=s.index("## 11. The exact fragments"); b=s.index("## 12. ",a)
    s=s[:a]+"## 11. The exact fragments read in files of other topics\n\n"+new+"\n\n"+s[b:]
    for x,y in subs:
        assert s.count(x)==1,(s.count(x),x); s=s.replace(x,y)
    open(f,"w",encoding="utf-8").write(s)
go(T,"One list serves all evidence files: the inventory, section 2 (IV-S010), gives for each file the owner, every line range that the statements of this file cite, and the reason. In each file the fragment falls to A13 only because it raises, asks or clears a kill, counts towards one, or stands beside one as another limit; the detection logic stays with the owner. The contents of the callbacks of TB-S010 are A13's by the index entry; their wiring is A01's.",[("Section 8 names the exact fragments per","The inventory, section 2, names the exact fragments per")])
go(H,"One list serves all evidence files: the inventory, section 2 (IV-S010), gives for each file the owner, every line range that the statements of this file cite, and the reason. For the start and the stop in `main.py` the order of steps is A01's; A13 studies the steps that read, clear or obey a kill, the wait for the flatten and the exit code that results. Of the service definition (A17), the watcher (A04) and the stores (A03) only the effect on a kill, a halt or a restart is described.",[("obey a kill (section 9)","obey a kill (section 11)")])
