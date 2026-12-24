"""answers.py : Rama's answers of A17's combined issue sheet, as given in the Claude chat on 24-Dec-2026, 09:50 IST."""
TREAT = {f"G{n}": "T1" for n in range(1, 12)}      # per group
EXC = {}                                           # no single finding differs from its group
RAMA_T = "Option A (T1 for all 11 groups)"         # Rama's words, typed in the Claude chat, 24-Dec-2026, 09:50 IST
OPT_A = "T1 for all 11 groups. All 41 findings go forward as inputs for Phase 2. All 5 questions and all 5 label readings stay OPEN."  # option A as Claude's message of 09:47 IST put it
RAMA_Q = "What I want is need to solve all the open to things in phase-2 untill that accumulate it"  # Rama's words to ChatGPT, on the screenshot attached to the answer
QWHERE = ("by option A of Claude's message in the Claude chat, which Rama chose (\"Option A (T1 for all 11 groups)\") and which reads \"All 5 questions and all 5 label "
          "readings stay OPEN.\", and by Rama's words to ChatGPT of the same day, shown with the answer")
CONFIRM = "TEST WORDS OF THE CONFIRMATION"         # Rama's words on the read-back
SHEETWORD = " on its second review of the day, three required corrections having been made after the first"
DAY, ISO = "24-Dec-2026", "2026-12-24"
HOW = (f"Claude's message offered three ways to answer (T1 for all; T2 for all; an own mix) and recommended none. Rama answered on {DAY}: \"{RAMA_T}\"; option A read "
       f"\"{OPT_A}\" With the answer Rama showed what Rama had written to ChatGPT the same day: \"{RAMA_Q}\". Claude read all the answers back once, and Rama "
       f"confirmed them (\"{CONFIRM}\"); none of these files kept, D-17.")
