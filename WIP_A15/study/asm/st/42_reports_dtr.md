### 4.2 The daily trade review and the retired daily report

- FACT: `reports/daily_trade_review.py` is declared for 16:07 on weekdays and makes one workbook with ten sheets (Dashboard, Reconciliation, Orders, Signals, Strategies, Slippage, Capital, Candles, Telegram, Config). It reads the trading database through the store and, for the holiday test, the holiday list; nothing else (RP-S050, RP-S079, RP-S081).
- FACT: `reports/daily_report.py` made an older workbook with seven sheets. It is retired since 29-Aug-2026: no job is declared, but it can be started by hand. Three of its sheets live on in the trade review (RP-S001, RP-S070).
- FACT, end of a run: the file is written under a fixed name for the date, and a second run overwrites it. A success and an error each leave a heartbeat row; a missing database ends the run without one (RP-S076, RP-S078). Nobody is told: the trade review sends no message.
- FACT, readers: the dashboard lists the files and can hand them out when a setting allows it; the System Manager checks that both workbooks exist, the retired one included; the weekly review looks for a text form that neither program makes. No program reads a value out of a workbook (RP-S083, RP-S084).

**Where the values come from (question 2).** Section 2.9 of the RP file names source, calculation and behaviour without a source for the main values. In short:

| Kind of value | Examples | Evidence |
|---|---|---|
| copied from the database | prices, quantities, costs, results, states | RP-S053, RP-S054 |
| calculated in the report | kind of closure, ROI, share of the best price reached, grade, ranking, share of the slippage, opening and closing capital, highlights | RP-S052, RP-S061, RP-S062, RP-S067, section 2.9 |
| fixed words | "100%" for six of eight lines of the coverage table; "SENT", retries 0 and the module name in the sheet Telegram | RP-S064, RP-S075 |
| placeholders | "— pending W2" (broker margin), W5 (exit trigger), W7 (exchange number) in every row; W0 without a settings snapshot | RP-S051, RP-S060 |
| substitutes without a mark | the exit price as best and worst price; the planned price for a missing fill; a balance that starts at 0.0; "LIMIT" for a trade without an order; in the retired report also the score 0 | RP-S071, RP-S072, RP-S074, RP-S005, RP-S006 |

- FACT, the verdict: four checks lead to one verdict. Three compare the database with itself; the fourth, against the broker, is always pending. INTERPRETATION: the best possible verdict is therefore "PASS — 1 pending capture" (RP-S058, RP-S059).
- FACT: the report calls two kinds of data missing which the baseline stores elsewhere: the cause of a closure (`trades.closure_source`) and the comparison with the broker (three tables; two of them are filled by a job that is declared nine minutes before the report) (RP-S087, RP-S088).
- FACT: some words stand for two calculations within one workbook: the closing capital, the drift of the capital, the win rate, and "reached storage" (RP-S065, RP-S067, RP-S073, RP-S080, RP-S089).

**When inputs are missing, old or wrong (question 3).**

- FACT: a missing source gives a placeholder, an empty cell or one of the substitutes above; an unknown signal or trade state makes the verdict FAIL; an error in the program ends the run with a FAILED heartbeat and no new file (RP-S051, RP-S057, RP-S058, RP-S078).
- FACT: no sheet tests whether an input is old, for example whether the jobs of 15:50 to 16:00 had finished. The only times shown are the latest time in the sources of the four checks (RP-S085).
