### 4.3 The list of screened symbols, the trade journal, best and worst prices

- FACT, `scripts/generate_screened_stocks_csv.py` (16:01): one CSV file with a column of traded symbols and a column of symbols that were not traded, with the stored reason. A symbol can stand in both; a signal whose placing failed stands in neither (SP-S140, SP-S141).
- FACT, when its input fails: a missing database or a failed query leaves a file with the head line only and the code 1. A day without any symbol gives one line of empty cells, which the program's own test counts as a data row (SP-S142, SP-S143).
- FACT, `scripts/trade_journal.py` (16:10): one row for each trade with the status CLOSED; trades closed by hand (CLOSED_MANUAL) are left out. Missing values are stored like measured ones: score 0, prices 0, slippage "LOW". The share of the best price is never filled, because the query names a column that the table does not have and the error is swallowed (SP-S151, SP-S152, SP-S154).
- INTERPRETATION: a second run that finds no trade leaves the old rows, and an error in the middle leaves a part of the day (SP-S151).
- FACT, `scripts/reconstruct_excursions.py` (15:50): works out the best and the worst price that a closed trade saw, from stored one-minute candles or, when a day has none, from the broker's. Every trade ends in one of four classes, which must add up; a run record and a heartbeat are written (SP-S160 to SP-S164).
- INTERPRETATION: one stored candle is enough for a day to count as present, and a middle day of a longer trade is not looked at; the stored value does not show this (SP-S204).
- FACT, dates: the journal and the list take the date from the machine's own clock when no date is given; the journal chooses trades by the date of creation, the excursion run by the date of the exit (SP-S142, SP-S152, SP-S161).

### 4.4 Outputs on a failure

| Program | Failure | What is left |
|---|---|---|
| Trade review | error in the program | FAILED heartbeat, no new file; without a database no heartbeat |
| List of screened symbols | database missing, query fails | file with the head line, code 1, heartbeat with a state |
| Trade journal | database error | A14's job alert; perhaps a part of the rows |
| Excursions | run fails, classes do not add up | an alert file; a FAILED heartbeat when the run itself failed |
| Log review | no model answers | a file that says so, an alert file, Telegram WARN; no heartbeat |
| Brief, coach, weekly review | no model answers | a fixed text in the file, SUCCESS heartbeat |
| Check of the candles | nothing could be compared | the file says CLEAN, SUCCESS heartbeat |
| System Manager | no database or settings | code 1, no heartbeat |
| Control Tower | a source fails | an ERROR line and an empty status; the run stays OK |

- FACT: the rows rest on RP-S076, RP-S078; SP-S143, SP-S144, SP-S151, SP-S164, SP-S044, SP-S045, SP-S053, SP-S054, SP-S062, SP-S063, SP-S084, SP-S201, SP-S183; CT-S020, CT-S049.
