"""Corrections of the last full reading (24-Dec-2026): the disk monitor as a further remover of traces."""
import glob,os
EV="/home/user/a14/study/ev/"; ST=os.path.join("/home/user/a14/study","root","A14_STUDY_2026-12-24.md")
f=lambda k: glob.glob(EV+"A14_"+k+"*.md")[0]
SR,SW=f("STORED_TRACES"),f("CRITICAL_FILES")
E=[
(SR,"CS-S063 names events that end in such a line.\n",
    "CS-S063 names events that end in such a line.\n- SR-S007 FACT, one more program can remove traces: the disk monitor (A15; declared hourly, CRON L48-49). When the disk is 86 percent full or more, it deletes from `logs/` and `reports/output/` the oldest tenth, at least one, of the files that have not changed for two days (`scripts/disk_monitor.py` L32-34, L77-87, L104-154). The trading program's logs, the watcher's logs and the failed-alerts log can be among them; the alert files lie in another folder.\n"),
(SW,"newest 7 dates kept (`scripts/output_retention.py` L111-114); files unchanged for 30 days (REG L8-21) |",
    "newest 7 dates kept (`scripts/output_retention.py` L111-114); files unchanged for 30 days (REG L8-21); earlier when the disk is nearly full (SR-S007) |"),
(SW,"| whole file when unchanged for 30 days (REG L8-21) |","| whole file when unchanged for 30 days (REG L8-21), or earlier when the disk is nearly full (SR-S007) |"),
(ST,"- FACT, readers: the dashboard shows the empty table,",
    "- FACT, one more way of removal: when the disk is 86 percent full, the hourly disk monitor (A15) deletes the oldest tenth of the files in `logs/` that have not changed for two days; the failed-alerts log and the watcher's log can be among them (SR-S007).\n- FACT, readers: the dashboard shows the empty table,"),
(ST,"Basis: the declared removal jobs (SR-S005), if they ran (SR-U02).","Basis: the declared removal jobs (SR-S005, SR-S007), if they ran (SR-U02)."),
]
if __name__=="__main__":
    bad=[(p[-60:],a[:90],open(p,encoding="utf-8").read().count(a)) for p,a,b in E if open(p,encoding="utf-8").read().count(a)!=1]
    if bad: raise SystemExit("\n".join(map(str,bad)))
    for p,a,b in E:
        t=open(p,encoding="utf-8").read(); assert t.count(a)==1,(p[-40:],t.count(a),a[:70]); open(p,"w",encoding="utf-8").write(t.replace(a,b))
    print("done",len(E))
