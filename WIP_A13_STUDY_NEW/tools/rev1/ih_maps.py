W="/home/user/a13_work/s2/tools/map/"
def load(f): return open(W+f,encoding="utf-8").read().rstrip("\n").split("\n")
def save(f,L): open(W+f,"w",encoding="utf-8").write("\n".join(L)+"\n")
# own90: row -> (id check, text or None, statements or None, disposition or None)
R={
2:("C4","Kill-related exits are 4, 3 and 1; the service manager restarts neither 3, 4 nor 5 and restarts 1 itself after 10 seconds, so the watcher's crash branch does not see it as a rule.",None,None),
3:("C5","Both options run the two automatic clears; under an active kill and with a session row `--status` ends with 4 and shows nothing.",None,None),
4:("C7b","Without a session row the kill is not read first; the second detection gives exit 3 and `--resume` is not applied. The conflict of G5c with the headless guarantee (A01 IC-27) is A13's to raise.","RR-S016, IV-S038",None),
5:("S-05","The clears come before the detection; any kill of an earlier day goes, a scheduled one of today when no trade is open. IC-27: see row 4.","RR-S011 to RR-S014, KW-S064, KW-S065, IV-S038",None),
8:("C23","(e) The texts are literals: \"15:15\" in the stored reason and the message, \"15:17\" in the same message, \"3 consecutive\" in the API-failure message. (g) The daily-loss message says \"Closing all positions\", while the end-of-day routine it runs leaves delivery open.",None,None),
11:("C30","Only the 30-second tier has a callback; it repeats without effect while the kill is active, and nothing lifts the kill in the running process.",None,None),
13:("B-05","`--resume` also bypasses the window guard and leaves the self-exit unarmed, also when no kill is active; with `--status` or `--dry-run` it clears an active kill and ends without trading.","RR-S015, RR-S017",None),
16:("B-03","The mark is never set, so the condition of the rename is never true.",None,None),
20:("M-30","NRML is outside the known set: an alert, then an exit with the intent DELIVERY, which goes out as CNC and does not offset an NRML position.",None,None),
21:("IS-9.14","No operator route raises a kill in the running service.",None,None),
24:("N-08","The two clears run on every start that reaches them, diagnostics included; they write only when a kill qualifies.",None,None),
31:("TT-15","The service manager restarts exits 1, 2, 6 and 9 itself; this branch is left for exit 5 and for a stop that ended by force. The text is A04's.",None,None),
32:("TT-17","The hourly limit and the once-a-day marks rest on files in the watcher's state folder and hold as long as that folder exists.","RR-S061, RR-S062",None),
33:("TT-19","The watcher names `main.py --resume`, the script's header names itself. Answered by evidence in A01 (R19, IC-65): `resume.sh`; not asked again.","RR-S065, RR-S051, IV-S038",None),
43:("RL-01","The documented ladder to a SOFT_KILL does not exist. Three 429s in a row on order polls raise a HARD_KILL; a single one can raise a kill when it refuses the cancel of an entry (SOFT_KILL) or the stop after a fill (HARD_KILL).","TB-S022, TB-S027, TB-S036",None),
45:("RL-03","A stop can end in a stored HARD_KILL; the next start of the day is a HALT. The flatten of that kill is not awaited by the stop and runs under refused broker calls.",None,None),
47:("MO-13","A refused cancel of a partly filled entry or at the fill time-out ends in the orphan soft kill.",None,None),
51:("PR-09","The flatten's cover-order branch depends on the stored product word \"CO\"; the order placer stores MIS or CNC for a cover-order entry, so such an entry would be closed by a reverse order or spared as delivery.",None,None),
54:("PR-13","KS's second reader has no caller; the sweep marks a symbol after its first row that is neither delivery nor a cover order.",None,None),
59:("XC-06","No A13 file is concerned; the documented consumers are A09's (shadow engine) and A11's.",None,None),
63:("EV-04","The time-out is counted; when the count trips the kill and its write fails, the pipeline's own handler marks the signal PLACEMENT_FAILED and releases the reservation.",None,None),
66:("RP-01","Up to three counts for one signal at the committed values; the third count of the process trips the kill, and the next run of the signal is refused.",None,None),
82:("LR-14","Three log-only events of the three fund-manager sources, without a smaller or larger one between them, trip the soft kill; repeated calls are no-ops.",None,None),
88:("AL-03","Both routes call the orphan callback and so raise a SOFT_KILL; the filled part has no protection from A10's side.",None,"R"),
89:("AL-15","A hard kill does not stop the first placement of protection; only the retry of a missing target asks the kill and pauses.","KW-S023, KW-S025, KW-S027, TB-S051",None)}
L=load("own90.txt"); assert len(L)==90
for n,(i,t,s,d) in R.items():
    x=L[n-1].split("|"); assert len(x)==5 and x[1].split(" ")[0]==i,(n,x[1],i)
    if t: x[2]=t
    if s: x[3]=s
    if d: x[4]=d
    L[n-1]="|".join(x)
save("own90.txt",L)
L=load("a11.txt")
def sub(L,n,pairs):
    for a,b in pairs:
        assert L[n].count(a)==1,(n,a,L[n]); L[n]=L[n].replace(a,b)
sub(L,0,[("the kill texts against placements under a kill|","the kill texts against placements under a kill; the target retry, which does ask the kill|"),("No exit placement asks the kill.|KW-S025,","No exit placement asks the kill, except the target-retry manager, which places no missing target under either kill.|KW-S023, KW-S025,")])
sub(L,6,[("All are re-read. Which topic examines the stop route stays OIR A11-04's question.","All are re-read, the fill during a stop included. Which topic examines the stop route stays OIR A11-04's question.")])
save("a11.txt",L)
L=load("a12.txt")
sub(L,3,[("Re-read, with the flatten choice in the recovery.|KW-S054, TB-S064","Re-read. While the HARD_KILL lasts the reconciler makes the choice anew in every 15-second cycle that still sees the position, without a memory, a row or a cancel of the exit before.|KW-S054, KW-S089, TB-S064")])
save("a12.txt",L)
L=load("ot.txt")
O={0:("W-04","the kill paths",None,None),4:("R-14","(no part named)","KW-S043, KW-S047","R"),5:("E-47","the restart contract","RR-S067","R"),7:("TT-18","the restart contract","RR-S067","R"),8:("TT-26",None,"TB-S002, RR-S058",None),11:("MO-46","the alert text; the text meant is the API-failure message's fixed \"3 consecutive\"","TB-S013",None),12:("PR-14",None,"KW-S047",None),23:("LC-02",None,"KW-S053, KW-S055, KW-S088",None),25:("EQ-07",None,"TB-S032 to TB-S034, RR-S081, RR-S082",None)}
for n,(i,b,s,d) in O.items():
    x=L[n].split("|"); assert x[1]==i,(n,x)
    if b: x[2]=b
    if s: x[3]=s
    if d: x[4]=d
    L[n]="|".join(x)
save("ot.txt",L)
