## 4. Reports, journals and lists (group A, questions 1 to 4)

### 4.1 All outputs of A15 at a glance

| Output | Made by | Declared start | Kind | Who reads it next |
|---|---|---|---|---|
| Daily trade review, ten sheets | `reports/daily_trade_review.py` | 16:07 Mon-Fri | file `.xlsx` | a person; listed by the dashboard; its presence is checked by the System Manager |
| Daily report, seven sheets (retired) | `reports/daily_report.py` | none since 29-Aug-2026 | file `.xlsx` | as above |
| List of screened symbols | `scripts/generate_screened_stocks_csv.py` | 16:01 Mon-Fri | file `.csv` | a person; no program |
| Trade journal | `scripts/trade_journal.py` | 16:10 Mon-Fri | rows in `trade_journal` | no production program |
| Best and worst price of a trade | `scripts/reconstruct_excursions.py` | 15:50 Mon-Fri | rows in `trade_excursions`, candles, a run record | trade review, trade coach, dashboard; the Control Tower reads the run record |
| Notes, flow trace, log review, brief, coach, check of the candles, weekly review | six Gemini programs | section 12 | files `.md`; Telegram | a person; two of the files feed later Gemini programs |
| Report of the System Manager | `scripts/system_manager.py` | 18:45 Mon-Fri | file `.txt`; Telegram; an alert file that becomes an e-mail | a person |
| Page of the Control Tower | `ops/control_tower/` | 17:05 Mon-Fri | files `.html` and `.csv`; five tables; Telegram | a person; the dashboard reads one of the tables |
| Metrics of the machine | `scripts/capture_metrics_baseline.py` | every 5 minutes; 16:16 | rows in two tables; Telegram on a drift | dashboard |
| Log files, evidence records | `core/logger.py`, `core/evidence_contract.py` | with the trading program | files | sections 5 and 6 |
| Pages and exports of the dashboard | `ops_dashboard/` | on request | views, downloads | a person (section 11) |

- FACT: sources for the table are RP-S001, RP-S050, RP-S083; SP file, section 1; CT-S030, CT-S036, CT-S042; CL-S004, CL-S025. A declared start is a line of the schedule; whether a job ran is UNKNOWN / NOT ESTABLISHED (SP-U002).
- FACT: no program reads a figure out of a report file and acts on it. Two chains lead from one file to the next: watchman, log review, weekly review; and yesterday's review, morning brief (RP-S083, SP-S043, SP-S052, SP-S082).
