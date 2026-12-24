"""edit_fix12.py : last wording corrections before the package (quotes that are not legacy words; section 1.5)."""
import os
W="/home/user/a14/study/"
def ed(p,E):
    t=open(p,encoding="utf-8").read()
    for a,b in E:
        assert t.count(a)==1,(t.count(a),a[:70]); t=t.replace(a,b)
    open(p,"w",encoding="utf-8").write(t)
ed(W+"ev/A14_SEND_PATH_AND_SETTINGS_2026-12-24.md",[('but the test "a target failed" is not met (L508, L522, L548)','but the test whether a target failed is not met (L508, L522, L548)')])
ed(W+"ev/A14_CRON_ALERTS_AND_MIS_SQUARE_OFF_NOTICES_2026-12-24.md",[('the notice "MIS pass due at 15:03; alerting live" would go out although MIS does not run then (MIS L330-331)','the notice that the MIS pass is due at 15:03 (text: MSN L315-318) would go out although MIS does not run then (MIS L330-331)')])
S=os.path.join(W,"root","A14_STUDY_2026-12-24.md")
ed(S,[('context; "write no alert file" |','context; an option to write no alert file |'),
('that every quoted hash value is that of the baseline, and that the quoted words stand in the files.','that every quoted hash value is that of the baseline, and that the quoted legacy words stand in the files.'),
('The pass changed 16 statements, 22 table rows and four points of the evidence files and added three statements (CS-S065, SR-S007, SR-S034) and two rows (in SW-S040); in this STUDY it made 62 lines more exact.','The pass changed 17 statements, 22 table rows and four points of the evidence files and added three statements (CS-S065, SR-S007, SR-S034) and two rows (in SW-S040); the list of cited files followed. In this STUDY it made 62 lines more exact and added two.'),
('two more kinds of error end the watcher (SW-S040); at 13 places, not at eleven, a message stands before its action (CS-S050).','two more kinds of error end the watcher (SW-S040). This STUDY had counted eleven places where a message stands before its action; there are 13 (CS-S050).')])
print("done")
