import glob
ev="/home/user/a17/study/ev/"
def ed(f,prs):
    s=open(f,encoding="utf-8").read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(f,"w",encoding="utf-8").write(s)
dk=glob.glob(ev+"A17_DEPEND*.md")[0]
ed(dk,[
("- DK-S002 FACT: every one of the ten is used.","- DK-S002 FACT: every one of the ten is used, and none stands twice; RQD takes them over by naming the file and repeats none."),
("and no installer puts it on the machine.","and no installer puts it on the machine. No file sets up a mail program either, to which cron hands the output that a line does not redirect (A16 SD-08)."),
("## 4. The guide DEPLOYMENT.md","""- DK-S026 INTERPRETATION, how the pinned `python-dotenv` finds `.env` (the open library question of the A01 record, L446): the published package 1.2.2, read as text (section 6), searches without a given path from the folder of the calling file upwards; it takes the working folder only in an interactive session, under a debugger or in a frozen program. FACT: 20 of the 22 calls name the path; two do not, `scripts/zerodha_login.py` L36 and `scripts/refresh_instruments.py` L45. By this reading both find `PROJ/.env` from any working folder, unless a file of that name lies in `scripts/`. Whether 1.2.2 was installed is DK-U01; whether the file was there is DK-U04. The question itself stays with the A01 record.

## 4. The guide DEPLOYMENT.md"""),
("- chrony.conf(5), Ubuntu 24.04 manual page,","- python-dotenv 1.2.2, the published wheel (PyPI; SHA-256 `1d8214789a24de45…`), `dotenv/main.py` L332-380 and L382-430, read as text and not installed.\n- chrony.conf(5), Ubuntu 24.04 manual page,"),
])
ed("pi_tpl.md",[("| A03 L3897, L4457, L4869 |","""| A01 record L193, L446 (OPEN QUESTION) | how the pinned `python-dotenv` searches for `.env`; the module that calls it is A04's | the published source of the pinned version searches from the folder of the calling file (DK-S026, INTERPRETATION); what was installed is UNKNOWN / NOT ESTABLISHED. The question keeps its status | A |
| A06 record L658-659, L735 (treatment groups TG2, TG3) | design of authentication and of the network route in the new system, "with security design at A17" | a Phase 2 input that stays in A06's record; nothing is designed in Phase 1 | C |
| A03 L3897, L4457, L4869 |"""),
("| A16 L557, L1135, L1169 | hooks as files, their installation, the watchdog's units, the security watcher | in section 2 under A16's nine items | A |","| A16 L557, L1135, L1169; A16 record L345 | hooks as files, their installation, the watchdog's units, the security watcher; the market-hours part of the hook, \"A17's and … not examined\" there | in section 2 under A16's nine items; the market-hours part: HD-S010 to HD-S014 | A |")])
s=open("map/own101.txt",encoding="utf-8").read()
a="A unit whose `.env` is missing does not start and leaves the reason in the journal; the crontab line is A16's.|UL-S005, UL-S007|C"
assert s.count(a)==1
s=s.replace(a,"No file of A17 sets up a mail program, so cron's own mail has no declared reader. For a unit the case differs: without `.env` it does not start, and the reason is in the journal.|DK-S013, UL-S005, UL-S007|A")
open("map/own101.txt","w",encoding="utf-8").write(s)
open("itf17.txt","a",encoding="utf-8").write("scripts/zerodha_login.py|A04|loads `.env` without naming a path\nscripts/refresh_instruments.py|A05|loads `.env` without naming a path\n")
