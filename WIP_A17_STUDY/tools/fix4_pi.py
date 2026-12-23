import sys; sys.path.insert(0,'.')
from fixlib import F
m=F('map/own101.txt')
def row(k,side=None,st=None,d=None,file=m,side_i=2):
    L=file.t.split("\n"); n=[j for j,l in enumerate(L) if l.startswith(k+"|")]; assert len(n)==1,k
    c=L[n[0]].split("|")
    if side is not None: c[side_i]=side
    if st is not None: c[side_i+1]=st
    if d is not None: assert c[-1]!=d,k; c[-1]=d
    L[n[0]]="|".join(c); file.t="\n".join(L); file.n+=1
row("A01|C4","Re-read: no restart after 3, 4 and 5; every other code that is not 0 is restarted after ten seconds; no start limit is written in the unit, and whether the machine's own manager had one is UNKNOWN (A01-04). The comment explains 0 to 4 only. A second starter, the token watcher, treats 5 as a crash.")
row("A01|B-38","The deploy check on the PC runs the script and only shows its result; no caller on the machine was found.")
row("A01|R19","The watcher's text stands in A04's file; the unit's comment for code 4 also names \"manual --resume required\" and not `deploy/resume.sh`.")
row("A02|F-07","Two of the four readers are A17's (the monitor, whose settings the approval tool uses too, and the copy gate): a missing file, an error or an unknown key gives the values written in the program, with a line in the log at most. A treatment qualification of A02 leaves the readers' side with A17 (section 6, T4 G2).")
row("A03|N-14","Re-read: ten seconds, no limit written in the unit (as C4); code 2 is not excepted.")
row("A03|E-36",d="R")
row("A03|G-19","A17's part: the state file holds addresses and fingerprints; the record of copies holds user, addresses, the name of the machine, the reason and the whole copy command; the messages name the command too (types only are written here).")
row("A03|G-30","No unit sets an umask, no program of A17 sets rights; three guides and one runbook set those of `.env`.")
row("A03|J-05",d="R")
row("A03|J-17","POST's checkout makes no `.git` in the running folder (FACT); two measurements of July and August 2026 found none there (HISTORICAL); at the baseline UNKNOWN. A report that the machine writes below `docs/` is an untracked file there, which no push removes and no one collects.")
row("A03|J-20","Two guides state it: seven days of nightly copies and a drill once a quarter (`docs/disaster_recovery.md` L9, L233) or once a month (`docs/06_deployment_guide.md` L203-204, L218-219); no A17 program enforces a cadence.")
row("A04|TT-25","Re-read: three services are enabled, while three places of the same file say that the trading service waits for the watcher.")
row("A04|MO-35","What a thread prints goes to the journal by the unit; how long the journal keeps it is set by no file. HISTORICAL: on 22-Jul-2026 it reached back about 40 days.","UL-S007, UL-S046")
row("A05|IN-05",d="R"); row("A06|EV-09",d="R"); row("A06|EV-14",d="R"); row("A08|FC-15",d="R")
row("A06|ET-14","Every restart by unit or watcher empties the memory; no file writes a limit on their number.")
row("A07|HG-14","No file fixes the build of Python; the three guides name two versions, and a later text a third for the machine.")
row("A09|GA-01","Re-read: the unit starts the process again in the middle of the day after 1, 2 and 6 to 9 and after an end by a signal that is not clean, and the token watcher after code 5 too; each start begins with an empty set.","UL-S011, UL-S012, UL-S013, UL-S014")
row("A09|XC-03","Which commit ran at the baseline: UNKNOWN; a check compares folder and commit each evening since August 2026, without a surviving result. HISTORICAL: comparisons made by hand on 02 and 03-Sep-2026 found them equal.","HD-S024, HD-S075, HD-U04")
row("A13|RV-04","Re-read: code 1 is restarted ten seconds later, without a limit written in the unit (as C4); 3 and 4 are not.")
row("A13|RV-16","What was installed is UNKNOWN. By the unit and the watcher together, a service that ended with a code other than 3, 4 and 5 can be started by either; after 5 only by the watcher.","UL-S011, UL-S014, UL-U01")
row("A16|SD-08","No file of A17 sets up a mail program, so cron's own mail has no declared reader. For the trading service and the security watcher the case differs: without `.env` they do not start (INTERPRETATION, UL-S005), and the reason is in the journal; the units of the token watcher and the watchdog name no `.env`.")
row("A16|SD-15","No copy of an installed file survives in the baseline; the last legacy statements on units are of 26-Aug to 03-Sep-2026 and on the hook of 02-Sep-2026. The technical records quote a testing machine only.","HD-S002, HD-S075, HD-U01, UL-S055, UL-S056, UL-S061, UL-S062, UL-U01, FI-S031, FI-S032")
m.save()
o=F('map/ot26.txt'); r=lambda k,*a,**x: row(k,*a,file=o,side_i=3,**x)
r("A03|E-16",d="R"); r("A05|XC-09",d="R"); r("A05|IR-14",d="R"); r("A06|XA-05",d="R"); r("A08|FC-03",d="R")
r("A03|G-16","Re-read: the gate, `request-copy` through the gate, and the monitor add lines to the same file; it only grows.")
r("A04|CL-02","The pin is exact and the start compares it; no program installs it, the guides have the operator do it.","DK-S001, DK-S007, HD-S032, HD-S070")
r("A04|TT-12","The service that the watcher starts ends with 3, which the unit does not restart, or, if the broker accepts the token, with 6, which it restarts every ten seconds.")
r("A06|WI-24","Whether the baseline's commit was deployed is UNKNOWN; later texts say that commits after `7d4970a` were (HISTORICAL).")
o.save()
i=F('map/oir14.txt'); i.sub("A03-49|HD-S024|C","A03-49|HD-S024|R"); i.sub("A04-13|UL-S014|C","A04-13|UL-S014|R"); i.save()
g=F('map/match19.txt'); g.sub("A03|G-39|SG-S051","A03|G-39|SG-S051, SG-S061"); g.save()
u=F('map/further17.txt'); u.t=u.t.rstrip("\n")+"\n"; u.sub("A09-62|each start of the process empties the pause; the unit restarts without a limit|","A09-62|each start of the process empties the pause; no start limit is written in the unit|")
u.t+="A01-02|the restart of exits 5 and 6 under the unit|UL-S011, UL-S013\nA02-13|the comment that rests the webhook's address on the firewall|UL-S038, UL-S039, DK-S047\n"; u.save()
f=F('pi_tpl.md')
f.sub("and from Claude's text for A17's side of each item.","and from Claude's text for A17's side of each item. Corrected on 24-Dec-2026 after the check by three independent helpers (the A17 STUDY, section 1.5).")
f.sub("(c) the AUDIT records whose Owner field names A17 without such a hand-off, and every other reference found.","(c) the AUDIT records whose Owner field names A17 without such a hand-off, the @@NMO@@ further AUDIT records that name a file or a subject of A17 in their text (section 5.1), and the other references of sections 5 and 6; what was searched only by counting is said in PI-S006.")
f.sub("Two more entries name the topic in another field, A09-62 and A16-06 (section 3.1).","Two more entries name the topic in another field, A09-62 and A16-06; section 3.1 has these two and four others on a subject of A17.")
f.sub("23 are the AUDITs' own hand-off rows for A17; the last 63 have a first cell of another kind","37 are the AUDITs' own hand-off rows for A17 alone (23 with the bare name, 14 with a word in brackets); the last 49 have a first cell of another kind")
f.sub("and two to section 4 (A04 TT-13, TT-14).","and two to section 4 (A04 TT-13, TT-14). Outside its rows the register names A17 in seven paragraphs on treatments; what they leave with A17 is in section 6 (T4 G2, TG2, TG3, TG13, TG15), two hand over nothing.")
f.after("PI-S005","PI-S006 FACT, lines that name A17 outside tables, Owner fields and registers, counted by the check of 23-Dec-2026: 58 lines of the approved records outside their owner rows, 101 lines of prose of the fourteen AUDITs (12 of them mean the assumption of PI-S002) and 345 lines of the STUDIES, their evidence files and the checks of the older technical records. The helper compared them with this ledger; what was not held is now in section 6. They are not listed one by one.")
f.sub("### 3.1 Entries on a subject of this topic whose Owner field does not name A17 (context)\n\n- PI-S021 FACT: found by a search of all entries for the names of A17's files and of `config/security.yaml`, and by the two entries of PI-S002.","### 3.1 Entries on a subject of this topic whose Owner field does not name A17 (context)\n\n- PI-S021 FACT: found by a search of all entries for the names of A17's files and of `config/security.yaml`, by the two entries of PI-S002 and by the check of 23-Dec-2026 (A01-02, A02-13).")
f.sub("Disposition of all: C.\n","Disposition of all: R for the records on A17's own files (rows 5, 6, 8 to 14 and 17), and for the others where the cited statement re-reads A17's side; none is touched by a result of A17 yet.\n")
f.sub("## 6. What the AUDITs hand to A17 without a record of its own","""### 5.1 The @@NMO@@ further AUDIT records that name a file or a subject of A17 in their text

- PI-S030 FACT: these records name neither A17 as owner nor A17 in a table row; they were found by a search of the fourteen AUDITs for the names of A17's files, for `logrotate`, and for the unit and the firewall in words (check of 23-Dec-2026). They stay with their owners. A line number is the start of the record in its AUDIT. The seven to eleven records with the note A are read again beside A17's own results.

| # | Record | AUDIT line | Subject (shortened) | What touches A17 | A17 statements | D |
|---|---|---|---|---|---|---|
@@MO@@

## 6. What the AUDITs hand to A17 without a record of its own""")
f.sub("| A06 record L658-659, L735 (treatment groups TG2, TG3) |","| A02 record L419, AFR L207 (treatment group T4 G2, agreed on 09-Nov-2026, qualification 4) | \"F-07's security.yaml reader findings must be handed to A17 for the consumer-side investigation\"; the monitor's own readers and their ownership stay with A17 | SG-S011, SG-S053: missing file, error or unknown key gives built-in values | A |\n| AFR L1117, L1121 (treatment groups TG13, TG15 of A06) | \"deployment A17\" as one of the topics on which the treatment touches | a Phase 2 input that stays in A06's register rows | C |\n| A12 record L308 (SN-U05) | the zone of the database's machine for `localtime`, for EJ-13 as well as EJ-04 | DK-S051, DK-U03: UNKNOWN / NOT ESTABLISHED | R |\n| A06 record L658-659, L735; AFR L1095, L1097 (treatment groups TG2, TG3) |")
f.sub("the third pattern adds nothing to the first;","every file of the third pattern is matched twice, and the effect of that is open (UL-S042, UL-P05);")
f.sub("rights: DK-S025, SG-S040. The state is","rights: DK-S025, SG-S040; the crontab's user is the one of the program (A16). The state is")
f.sub("no file installs or checks it; the package is in no list (DK-S013, DK-S051) | R |","no file installs it, and the package is in no list (DK-S013); `scripts/check_tz.sh` can test it, but no caller on the machine was found: its only caller is DPF, on the PC (HD-S051, DK-S055) | R |")
f.sub("| A04 L935, L1289 | the logging settings in force; whether DEBUG lines were recorded | no unit sets a level; the units send the output to the journal (UL-S007). The settings are A15's | C |","""| A04 L935, L1289 | the logging settings in force; whether DEBUG lines were recorded | no unit sets a level; the units send the output to the journal (UL-S007). The settings are A15's | C |
| A04 L936, L840, L1289, L1323; A02 L2400 | the working folder and the environment in which each process ran, on which relative paths depend | declared: the units set `PROJ` (UL-S002) and the crontab lines change to it (A16); the state is UNKNOWN / NOT ESTABLISHED | R |
| A04 L940, L1289 | how the unit treats exits 2, 3 and 6 | 2 and 6 are restarted, 3 is not (UL-S011) | R |
| A04 L1401, L1974, L1977 | user and zone of the lines of 05:00 and 08:15; whether anything cleaned `/tmp` | the zone is set by a guide only (DK-S051); no file of A17 cleans `/tmp`, and TSV has its own (UL-S017); installed lines: A16 SD-15 | R |""")
f.sub("| A04 L4692, L5023; A07 L4328; A08 L3302 |","| A04 L3723, L4692, L5023; A07 L4328; A08 L3302; A09 L1121, L3850, L3852 |")
f.sub("compares them; no result survives (HD-S024, HD-U04) | R |","compares them; no result of it survives (HD-S024, HD-U04); two comparisons by hand of September 2026 do (HISTORICAL, HD-S075) | R |")
f.sub("HD-S075 names them; whether they were deployed is UNKNOWN / NOT ESTABLISHED | R |","HD-S075 names them; whether the baseline was deployed is UNKNOWN / NOT ESTABLISHED | R |")
f.sub("HD-S051; it loads the settings with the deployed loader and prints one word | R |","""HD-S051; it loads the settings with the deployed loader and prints the machine's time and whether the market is open | R |
| A02 intent sources L370; A03 intent sources L348; A06 intent sources L110 | legacy texts that these lists left to A17: the settings of the log-in key baseline, a report of 27-Jul-2026 on network access, changelog lines of SMAP, the firewall steps of April 2026 | SG-S016, SG-S031; UL-S039, UL-S060; FI-S040 has the report and the April steps. The AUDIT reads the SMAP lines (L80, L1355, L1363, L1375-1378); texts on the exposure of a credential are not used (FI-S030) | A |""")
f.sub("- PI-P02: several earlier findings describe one mechanism from different sides:","- PI-P02: several earlier findings describe one mechanism from different sides, among others:")
f.sub("(A01 C4, M-24; A03 N-13, N-14, N-17; A09 GA-01; A13 RV-04);","(A01 C2, C4, C10c, M-24; A03 N-13, N-14, N-17; A05 IN-05; A06 ET-07, ET-14; A08 FC-03, FC-17; A09 GA-01; A12 EQ-23; A13 RV-04, RV-16);")
f.sub("the log rotation (A03 E-05, E-06);","the log rotation (A03 E-05, E-06, E-45);")
f.sub("installed versions (A04 CL-18, OA-01, OA-15, OA-27; A05 LF-20; A06 WI-22, WI-23, WA-11; A07 HG-17; A08 FC-15); the machine's clock (A01 B-41; A05 CA-03, HA-06; A08 FC-02, RT-36).","installed versions (A01 W-24; A04 CL-18, OA-01, OA-15, OA-27, RL-11; A05 LF-20, HA-10, CA-16, XC-08; A06 WI-22, WI-23, WA-03, WA-08, WA-11, WD-16, PQ-09, EV-14, CK-11, CK-19, XA-05; A07 HG-14, HG-17; A08 FC-15); the machine's clock and zone (A01 B-41; A03 E-36; A04 TT-16; A05 CA-03, CA-16, HA-06; A06 PQ-09; A08 FC-02, RT-36; A12 EJ-04); which commit ran (A03 E-16; A05 XC-09; A06 EV-09, EV-14, WI-24; A08 XW-04; A09 XC-03); what `.env` gives to whom (A02 F-15; A04 CL-12, CL-13; A05 XC-02).")
f.sub("and reads the MATCH records of section 5 before","and reads the records of sections 5 and 5.1 before")
f.sub("A17 has no surviving evidence that would change one of them (FI-S031, FI-U01).","A17 has no surviving evidence of the production machine that would change one of them (FI-S031, FI-S032, FI-U01).")
f.save()
b=F('build_pi.py')
b.sub('t=open(W+"pi_tpl.md"','''MO=[];cm={}
B={}
for k,(t,i,sub,touch,s_,d) in enumerate(rd("more36.txt"),1):
    if t not in B: B[t]=blocks(t)
    n,ls=B[t][i]; r=AFR.get((t,i)); assert (t,i) not in {(x[0],x[1]) for x in m}|{(x[0],x[1]) for x in ot},(t,i)
    assert sub or r,(t,i); cm[d]=cm.get(d,0)+1
    MO.append(f"| {k} | {t} {i} | L{n} | {sub or cut(r[1][3],130)} | {touch} | {s_} | {d} |")
print("MORE",len(MO),cm)
t=open(W+"pi_tpl.md"''')
b.sub('"@@MA@@":MA}','"@@MA@@":MA,"@@MO@@":MO}')
b.sub('"@@NMA@@":len(MA),','"@@NMA@@":len(MA),"@@NMO@@":len(MO),"@@CMO@@":f(cm),')
b.sub('"@@PER@@"','"@@PER@@"')if 0 else None
b.save()
f=F('pi_tpl.md'); f.sub("The seven to eleven records with the note A are read again beside A17's own results.","Dispositions: @@CMO@@; those with the note A are read again beside A17's own results."); f.save()
