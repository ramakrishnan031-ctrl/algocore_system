"""answers.py : Rama's answers of A17's combined issue sheet, as given (DRAFT with test values until Rama has answered and confirmed)."""
TREAT = {f"G{n}": "T1" for n in range(1, 12)}      # per group: T1 or T2 (T3 needs an Open Issues Register entry: not built here)
EXC = {}                                           # single findings that differ from their group, e.g. {"UN-09": "T2"}
RAMA_T = "TEST WORDS OF THE TREATMENT ANSWER"      # Rama's words on the treatments
RAMA_Q = "TEST WORDS OF THE ANSWER ON THE QUESTIONS"  # Rama's words on the questions and readings
QWHERE = "TEST WORDS OF THE PLACE OF THE ANSWER"   # where and how, e.g. "in the Claude chat on 24-Dec-2026"
CONFIRM = "TEST WORDS OF THE CONFIRMATION"         # Rama's words on the read-back
SHEETWORD = " on its second review of the day, three required corrections having been made after the first"   # check against ChatGPT's final review
DAY, ISO = "24-Dec-2026", "2026-12-24"
HOW = (f"Rama answered on {DAY}: TEST WORDS OF HOW, \"{RAMA_Q}\", \"{RAMA_T}\". Claude read all the answers back once, and Rama "
       f"confirmed them (\"{CONFIRM}\"); none of these files kept, D-17.")
