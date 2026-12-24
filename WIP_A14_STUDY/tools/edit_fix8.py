"""Corrections of the separate self-check pass (24-Dec-2026): the word WARN, the marker's readers."""
import glob,os
EV="/home/user/a14/study/ev/"; ST=os.path.join("/home/user/a14/study","root","A14_STUDY_2026-12-24.md")
f=lambda k: glob.glob(EV+"A14_"+k+"*.md")[0]
NS,SW,CS=f("SEND_PATH"),f("CRITICAL_FILES"),f("ALERT_CALL")
E=[
(NS,"`WARN` stands at MAIN L2668 and `scripts/gemini_log_review.py` L284.",
    "`WARN` stands at MAIN L2668 and `scripts/gemini_log_review.py` L284, and the reports of the cron officer and of pre-flight can carry it as a computed word (OFF L637, L670; `scripts/preflight/report.py` L99-105)."),
(SW,"the file's severity when it is one of four words and CRITICAL otherwise, through the recorder of DEL.",
    "the file's severity when it is one of four words and CRITICAL otherwise (L421), through the recorder of DEL. The word `WARN` is not among the four, so a report of the cron officer or of pre-flight that carries it (NS-S010) goes out as CRITICAL on this way."),
(SW,"and the deployment test, as a warning that never stops (`scripts/deploy_assert.py` L70-75).",
    "and the deployment test, as a warning that never stops (`scripts/deploy_assert.py` L70-75). Both test only whether the file exists."),
(SW,"- SW-P08: CRITICAL as the assumed severity of every file without one (SW-S003).",
    "- SW-P08: CRITICAL as the assumed severity of every file without one (SW-S003), and of a `WARN` report on the way by Telegram (SW-S032)."),
(CS,"| OFF L800, L804, L845 | A16 | `send` without alert file, twice; file | briefing and evening report; jobs, health |",
    "| OFF L800, L804, L845 | A16 | `send` without alert file, twice; file; INFO, `WARN` or CRITICAL | briefing and evening report; jobs, health |"),
(CS,"| `system_manager.py` L926, L932 | A15 | `send` without alert file; file always | evening report; whole report |",
    "| `system_manager.py` L926, L932 | A15 | `send` without alert file; file always; INFO or CRITICAL (L1337) | evening report; whole report |"),
(CS,"| `preflight/deliver.py` L78 | A20 | file (HTML) | pre-flight report; report |",
    "| `preflight/deliver.py` L78 | A20 | file (HTML); INFO, `WARN` or CRITICAL | pre-flight report; report |"),
(CS,"- CS-P08: the words `WARN`, and ERROR where the text says CRITICAL:","- CS-P08: the word `WARN` (NS-S010; SW-S032), and ERROR where the text says CRITICAL:"),
(ST,"ten of the 16 direct writers have not (SW-S003; CS-S070).",
    "ten of the 16 direct writers have not (SW-S003; CS-S070). On its way by Telegram the watcher also turns the word `WARN` into CRITICAL (SW-S032)."),
]
if __name__=="__main__":
    bad=[(p[-60:],a[:90],open(p,encoding="utf-8").read().count(a)) for p,a,b in E if open(p,encoding="utf-8").read().count(a)!=1]
    if bad: raise SystemExit("\n".join(map(str,bad)))
    for p,a,b in E:
        t=open(p,encoding="utf-8").read(); assert t.count(a)==1,(p[-40:],t.count(a),a[:70]); open(p,"w",encoding="utf-8").write(t.replace(a,b))
    print("done",len(E))
