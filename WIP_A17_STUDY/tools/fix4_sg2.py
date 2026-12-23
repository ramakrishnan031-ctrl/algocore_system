import sys; sys.path.insert(0,'.')
from fixlib import F
f=F('../ev/A17_SECURITY_CONTROLS_2026-12-23.md')
f.sub("a listed file that can never be read (SG-S017).","a listed file that can never be read (SG-S017); and the controls' own programs and files, which nothing watches (SG-S031).")
f.sub("with one try for WARNING (SG-S016, SG-S027, SG-S028).","with one try for WARNING (SG-S016, SG-S027, SG-S028); and messages that are shown as sent, or not written as a file, when Telegram is switched off (SG-S048, SG-S057).")
f.sub("- SG-P09: a withdrawn permission still counts for the monitor (SG-S022).","- SG-P09: a withdrawn permission still counts for the monitor (SG-S022); a withdrawal that fails is reported as done (SG-S057).")
f.sub("and for ASK (SG-S075).","for ASK, for RCP and for the call of CPG by the wrapper (SG-S075).\n- SG-P12: two runs of the monitor at the same moment, without a lock (SG-S040); and the times that depend on the machine's time zone (DK-S051).")
f.save()
