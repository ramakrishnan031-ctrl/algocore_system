"""Values of the A14 closure package. APPPV and A06PV (days of ChatGPT's PUSH VERIFIED) and the closure day are final only when both verifications have arrived."""
REPO = "/home/user/algocore_system"
BASE = "2ca17e1317bb6adc585e3fc0061dd3aa3d9009c4"          # main: the pushed A06 note, on top of the approval commit
APP = "3b49c3f47627c470be7b6391d9bfc0b7f36f2660"           # the pushed A14 approval commit
REC = "A14_RECONCILED_TOPIC_RECORD_2026-12-26.md"
DAY, ISO = "26-Dec-2026", "2026-12-26"      # the day of the closure
APPISO = "2026-12-26"                       # the day of Rama's approval of the package
APPPASS = "26-Dec-2026"                     # the day of ChatGPT's PASS of the approval diff
APPPV = A06PV = "26-Dec-2026"               # the day of PUSH VERIFIED: TO BE CONFIRMED when it arrives
PV_CONFIRMED = False
NCONS, CONS = 10, "one for each of the eight treatment groups and of the two questions"
