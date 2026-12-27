## 12. The programs with a language model and the watchman (group E, questions 18 to 21)

- FACT, limits kept: the texts of the instructions, raw log lines and answers of a model are not reproduced; no model was asked (section 1.9).

### 12.1 The programs

| Program | Declared start | Is given | Leaves | Sends |
|---|---|---|---|---|
| Watchman `scripts/gemini_watchman.py` | a unit of its own (A17) | lines of the running log | notes, flow trace | ERROR when an answer holds certain words |
| Log review `scripts/gemini_log_review.py` | 16:20 Mon-Fri | warnings and errors of the day, the watchman's notes | a review | INFO; WARN when no model answers |
| Morning brief `scripts/gemini_premarket_brief.py` | 08:55 Mon-Fri | yesterday's review, open trades, kill switch, yesterday's trades | a brief | INFO |
| Trade coach `scripts/gemini_trade_coach.py` | 16:40 Mon-Fri | closed trades, rejected signals, day's ranges | a coach's text | INFO |
| Check of the candles `scripts/gemini_data_integrity_check.py` | 17:00 Mon-Fri | the program's own comparison with the broker's candles | a report | WARNING on a difference |
| Weekly review `scripts/gemini_weekly_patterns.py` | Sunday 18:00 | the beginnings of the daily notes and reviews | a review | INFO |

- FACT: all six start the same command-line tool through `scripts/agy_runner.py`, which tries a fixed list of models one after the other (SP-S030, SP-S031, SP-S033). The tool gets the whole environment of the calling program and runs without its permission questions (SP-S033; stated as a fact of the program only, D-07).
- FACT, what is handed to the model tool: unchanged log lines (watchman, log review), the whole flow trace of the day (watchman), figures of trades (brief, coach) (SP-S015, SP-S016, SP-S048, SP-S052, SP-S061).

### 12.2 The watchman

- FACT: it follows the system log from 09:15 to 16:30, begins at the present end of the file, and hands every group of lines with WARNING, ERROR or CRITICAL to the model after five minutes or 20 lines (SP-S012 to SP-S014, SP-S016).
- FACT, the escalation: the words of the model's answer decide. One of seven words sends a Telegram message; the phrase `all clear` anywhere in the answer prevents it. The last group of the day is not tested. A failed send leaves only a DEBUG line (SP-S017, SP-S023).
- INTERPRETATION: a start before 09:15 ends at once and is not repeated, so the watchman works only when something starts its unit within the window; what does so is not in the snapshot (SP-S020). HISTORICAL texts speak of alerts on days in June and July 2026 (SP-S022).

### 12.3 What happens without an answer, and what an answer can cause

- FACT: a used-up quota, a time limit or an error leads to the next model, then to no answer. The watchman drops the group; the brief, the coach and the weekly review write a fixed text and end like a success; the log review says that it failed (SP-S016, SP-S033, SP-S044, SP-S053, SP-S062, SP-S084).
- INTERPRETATION: a proper answer that quotes a number such as 429 is taken for a used-up quota and thrown away (SP-S034).
- FACT: "Clean day" of the log review is also written when the log file is missing and the watchman left no notes (SP-S200). CLEAN of the check of the candles is also written when nothing was compared; with the committed schema this is always so, because the table with the broker's numbers does not exist (SP-S072, SP-S201).
- FACT: no program changes a trade, a setting or a state because of an answer. Apart from the watchman's alert, answers are only stored and sent to a person (SP-S187).
- FACT, chains: the watchman's notes feed the log review and the weekly review, the log review feeds the weekly review; the brief takes the beginning of yesterday's review (SP-S042, SP-S047, SP-S052, SP-S082).
- UNKNOWN / NOT ESTABLISHED: whether a program ran, what a model answered, whether it was right, and whether an alert followed (SP-U001). A14 owns the record of the sent alerts (its TE-05); this STUDY says nothing about whether a second alert was sent.
