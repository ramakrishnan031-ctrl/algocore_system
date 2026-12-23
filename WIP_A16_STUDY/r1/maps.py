"""maps.py: the corrections of the ledger's map files, from the frozen first version (tagged for the findings map)."""
import json
W='/home/user/a16_work/study/'; M=[]
def ed(f,E):
    t=open(W+'r1/v1/map/'+f,encoding='utf-8').read()
    for ids,a,b in E:
        assert t.count(a)==1,(f,t.count(a),a); t=t.replace(a,b); M.append([ids.split(),a,b])
    open(W+'tools/map/'+f,'w',encoding='utf-8').write(t)
ed('own96.txt',[
("B-063","a failure stops the line, and its message does not reach the job's log.","a failure stops the job, not the marker, which then holds the code of the failed step; its message does not reach the job's log."),
("B-051","The officer reads two of the three switches raw, with its own defaults, for the table of its briefing; it does not read `delivery_enabled`.","The officer reads two of the three switches raw, with its own defaults, for the table of its briefing; it does not read `delivery_enabled`. A02 leaves the KNOWN DEFECT test of the table's \"never lies\" to A16; which topic applies it is an OPEN QUESTION (A07 IC-009; section 6)."),
("B-055","An abort in planning leaves the marker with 1 and no heartbeat; the readers look for the heartbeat.|HB-S042, HB-S060 (row 5), OF-S011|R","An error while the plan is built leaves the marker with 1 and no heartbeat, so the readers of the heartbeat report the job as missing; an abort at the deletion limit writes FAILED, sends a WARNING and ends with 2.|HB-S021, HB-S042, HB-S060 (row 5), OF-S011|R"),
("B-054 A-036","The row says SUCCESS whatever the drill found; the line has no marker, so the exit code is stored nowhere.|HB-S019, HB-S040, HB-S060 (row 10)|A","The row says SUCCESS when the drill ran to its end, whatever it found. Without a backup, or when a step raises, there is no row, and the officer and the drift check report the job as missing. The line has no marker, so the exit code is stored nowhere.|HB-S019, HB-S021, HB-S040, HB-S060 (row 10)|A"),
("B-053","One declared refresh, 09:00 Monday to Friday; a second route is the pre-flight's repair.","One declared refresh, 09:00 Monday to Friday; a second route is the pre-flight's repair, on the next trading day at 08:30. For the order against the start of the trading process see section 6."),
("B-058","Retention of the rows is not found in the baseline.|HB-S022, OF-S010, OF-S030|A","No program of the baseline deletes the rows.|HB-S022, HB-S026, OF-S010, OF-S030|A"),
("B-051","The officer's part: a raw read of two switches and a table built in its own process at 09:20.","The officer's part: a raw read of two switches and a table built in its own process at 09:20. The KNOWN DEFECT test of \"can NEVER disagree\": OPEN QUESTION, carried forward by Rama's decision of 25-Nov-2026 (IC-009; section 6)."),
("R-B16","the job makes every report of the officer CRITICAL and every drift check a WARNING.","the job makes every report of the officer CRITICAL and every drift check of a trading day at least a WARNING."),
("B-063","The same pattern in every script with the common guard: the entry for hand runs is the guarded one.","The same pattern in every script with the common guard: the entry for hand runs is the guarded one; only the control tower offers an option to pass it (`--force`)."),
("B-053","for the drift check and the control tower a marker of today is enough.|HB-S060 (row 26), OF-S011, OF-S030, OF-S060|R","for the drift check and the control tower a marker of today is enough. A holiday skip and a real run leave the same marker with code 0.|HB-S060 (row 26), OF-S011, OF-S030, OF-S060, OF-S070|R"),
])
ed('oir19.txt',[("B-058","A03-46|OF-S023, HB-S035|A","A03-46|OF-S023, HB-S026, HB-S035|A")])
ed('ot28.txt',[]); ed('match22.txt',[])
ed('further16.txt',[
("B-073 A-030","a missing or broken holiday file|HB-S003, HB-S009","a missing or broken holiday file|HB-S003, HB-S009, HB-S044, HB-S045"),
("B-073 A-030","a calendar for the current year only|HB-S009","a calendar for the current year only|HB-S009, HB-S044, HB-S045"),
("B-058 B-059","whether the `pb01_capture` heartbeat was meant to be watched; retention of the heartbeat table|HB-S022","whether the `pb01_capture` heartbeat was meant to be watched; retention of the heartbeat table|HB-S022, HB-S026\nA06-43|whether the scanner check script was meant to run by a schedule or by hand; it has none|DG-S070\nA08-20|how trades still open at 15:58 were meant to get their result: the declared run passes no date, no later scheduled run goes back, and a run by hand is skipped on a weekend or holiday|DG-S050 (row 26), DG-S054, HB-S008"),
])
json.dump({'file':'tools/map/*.txt','edits':M},open(W+'r1/map_maps.json','w'),ensure_ascii=False); print('OK maps',len(M))
