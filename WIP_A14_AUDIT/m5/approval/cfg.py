"""Values of the A14 approval package. Rama approved on 26-Dec-2026, 11:24 IST, typed in the Claude chat after the message with the four points."""
REPO = "/home/user/algocore_system"
BASE = "0ed7ac69f5ae7e6f807f3b0350f8e7b739dcfb63"
REC = "A14_RECONCILED_TOPIC_RECORD_2026-12-26.md"   # the record's repository name
DRAFT = "/home/user/a14/m5/out/A14_RECONCILED_TOPIC_RECORD_2026-12-26.md"   # the version that ChatGPT passed
DRAFT_SHA = "551bc11425fa0a40db124432c04179bcac91e8b168ccfa580b38d56c8f011647"
DAY, ISO = "26-Dec-2026", "2026-12-26"              # the day of the approval
REVDAY = REGPV = M5DAY = "26-Dec-2026"              # ChatGPT's package review; PUSH VERIFIED of BASE; steps 9 and 10
PENDING = False
HHMM = "11:24"
WORDS = ["R-1: A", "R-2: A", "P1: a", "P2: a", "A14 package APPROVED."]
COND = ("Proceed with preparing the approval version and exact diffs for ChatGPT's independent review. Do not commit or push anything "
        "until ChatGPT has reviewed the exact changes and I have separately authorised each commit.")
COND6 = "The A06 clarification must remain a separate change with its own review and approval."
