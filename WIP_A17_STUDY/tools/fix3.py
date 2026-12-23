import sys
R="/home/user/a17/study/"
def ed(f,prs):
    p=R+f; t=open(p).read()
    for a,b in prs:
        assert t.count(a)==1,(f,t.count(a),a[:70]); t=t.replace(a,b)
    open(p,"w").write(t)
UL="ev/A17_UNITS_INSTALLATION_AND_LOG_ROTATION_2026-12-23.md"
DK="ev/A17_DEPENDENCIES_ENVIRONMENT_KEYS_AND_GUIDE_2026-12-23.md"
S="root/A17_STUDY_2026-12-23.md"
ed(UL,[("the baseline holds nine unit files: seven in `deploy/systemd/` and one service of the dashboard in `ops_dashboard/deployment/`, plus one timer among the seven:","the baseline holds eight unit files, seven services and one timer: seven files in `deploy/systemd/` and the dashboard's service in `ops_dashboard/deployment/`:"),
("which of the nine units,","which of the eight units,")])
ed(DK,[("DK-P01: three Python versions in the guides, none of them the one on the machine, and no file that fixes it","DK-P01: two Python versions in the three guides, neither of them the one that a later text gives for the machine, and no file that fixes it"),
("Neither guide would build that environment.","None of the three guides would build that environment.")])
ed(S,[
("HD-S070 lists twelve routes. The columns that the direction asks for:","HD-S070 lists every route with what it changes and what it leaves out, the dashboard's unit (A15) and the guides included. The columns that the direction asks for, for A17's own files:"),
("- FACT: a predecessor of the hook installed the package list at each push. It was written after a missing package had stopped the trading service on 27-Apr-2026, was never the installed hook by a later legacy text, and was deleted on 17-Jul-2026 without a successor (HD-S030 to HD-S032).","- FACT: an older hook file, `deploy/post-receive`, held a step that installs the package list at each push. It was deleted on 17-Jul-2026, and no other file took the step over (HD-S030, HD-S032). HISTORICAL: it was written after a missing package had stopped the trading service on 27-Apr-2026, and by a later legacy text it was never the installed hook (HD-S031)."),
("the audit rules watch four units, the settings, the log-in files and `.env`.","the audit rules watch four units, the folder of the settings, the log-in and `sudo` files and `.env`."),
("| rights | calls `sudo -n` three times |","| rights | calls `sudo -n` at three places |"),
("| retention of the logs | UL-P05 | A03-07 and A03-08 are the inputs that A03-46 names |","| retention of the logs | UL-P05 | none for the logs themselves; A03-46 (OPEN) holds the record of copies |"),
])
