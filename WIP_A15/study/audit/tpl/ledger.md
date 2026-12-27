# A15 — AUDIT evidence: coverage ledger

**Status:** DRAFT — evidence for the A15 AUDIT. Made by scripts from the lists of the A15 STUDY and the records of the AUDIT, and checked by Claude; ChatGPT's review is recorded in the Topic Completion Register, entry A15.
**Date:** 2026-12-27
**Revision history:** First version, 27-Dec-2026, written with the AUDIT. Revision 1, 27-Dec-2026, after ChatGPT's review: section 5 added (the breakdown of the count in LG-01 by file). Revision 3, 27-Dec-2026: TW-08 named in one row (PI-2 2.2, 238). Revision 4, 27-Dec-2026: the sentence under the table of section 2.1 on the functions outside the records corrected (`_call_gemini_cli` is not examined); in section 2.2 the wrong lines L302-305 for the use of the AI's answer replaced by L317-319 and L328.
**Purpose and scope:** The ledger that D-77 (A3) asks for: every file of A15, the parts of the two files that are not examined, and every point, UNKNOWN / NOT ESTABLISHED item and earlier item, with its treatment in the AUDIT and, where it is set aside in whole or in part, the ground.
**Source:** The file list of the baseline trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb`; the A15 STUDY and its thirteen evidence files at `17654586`; the Decision Register, D-76 and D-77.
**Related documents:** `A15_AUDIT_2026-12-27.md`; `A15_SOURCE_INVENTORY_AND_COVERAGE_LEDGER_2026-12-27.md` (FI) and the three files on inherited items (PI) of the STUDY.

## 1. Rules and totals

- **Set aside** means not examined in the A15 AUDIT, on the ground of D-77. It is no finding, no MATCH and no statement that no defect exists. It closes, deletes, transfers or changes nothing: every item keeps its ID, owner, classification, status and treatment in its own record (D-77, A3).
- **Grounds:** D1 the existing GUI (`ops_dashboard/`); D2 the existing reports (`reports/`); D3 five scripts that make lists or texts for reading; D6 the existing AI programs; A2 the limits inside the two files that are examined in part.

@@T_TOT@@

- Lines are counted as in the STUDY: line ends, plus a last line without one; the two pictures count 0. The groups of the STUDY give the same totals; its group "listed only" has 35 files and 6,836 lines (point M-04 of ChatGPT's review of the STUDY).

## 2. Files

### 2.1 Examined (28 files, 7,063 lines)

"Functions" counts functions and methods; "in a record" those that stand inside the lines of at least one record of the AUDIT.

@@T_IN@@

Not in a record: `_call_gemini_cli` of the candle check (set aside, section 2.2); `reset_for_tests` of `core/effect_telemetry.py` (used by tests only); `_avg`, `_check`, `_wr` and `_rl_count` of `scripts/system_manager.py`, small helpers inside checks that are in a record. The other five were read; `_call_gemini_cli` is not examined, and no record rests on it.

### 2.2 Parts of the two files that are not examined

| File | Part | Ground |
|---|---|---|
| `scripts/gemini_data_integrity_check.py` | the text of the instruction (L57-70), the call of the AI (L234-238, L317), the use of its answer (L318-319) and the answer's place in the report file (L328) | D6, A2 |
| `scripts/reconstruct_excursions.py` | the logic of the choice of trades (L240-254) and of the candles (L94-135) beyond the question whether the data handed over are complete and traceable; the calculation and meaning of the best and worst price, which stay with A11 | D3, A2 |

### 2.3 Set aside: the existing reports (10 files, 5,438 lines; D2)

@@T_D2@@

### 2.4 Set aside: five scripts for reading (5 files, 1,362 lines; D3)

@@T_D3@@

### 2.5 Set aside: the existing AI programs (4 files, 1,008 lines; D6)

@@T_D6@@

### 2.6 Set aside: the existing GUI (183 files, 67,996 lines; D1)

@@T_D1@@

## 3. Points and UNKNOWN / NOT ESTABLISHED items of the STUDY

### 3.1 Examined: 47 of the 144 points and 8 of the 13 UNKNOWN items

An asterisk marks those that are examined in part (15 points, 4 items); the last column names the rest.

@@T_PTS@@

### 3.2 Set aside in whole: 97 points and 5 UNKNOWN items

@@T_POUT@@

RP-P008 is about readers that still expect the retired report. The dashboard's part is set aside; the evening check's part is examined as a check in SM-03.

## 4. Earlier findings and entries (437 rows of the STUDY's three files on inherited items)

- "Place" is part, section and row of these files. Group (a) is in PI-1 2.1, PI-2 2.2 and 2.3; the 31 entries of the Open Issues Register whose Owner names A15 are PI-2, section 3; group (d) is PI-3, sections 4 and 5.1.
- **Examined:** A15's side lies in the examined files. "New look" marks the rows that the STUDY had marked for the AUDIT (52); all others had been read again in the STUDY, which found nothing more to examine; they were searched again before a finding on their subject was opened. A dash in the last column therefore means: A15's side stands in the STUDY's row, and the AUDIT adds nothing to it.
- **In part:** the row also touches a set-aside file; that side is not examined.
- **No side:** no program of A15 carries the item (3 rows).
- Nothing here changes an item. The result on A15's side stands in the named record or section of the AUDIT.

@@T_INH@@

## 5. Breakdown of the count in LG-01 by file

Log calls of the trading program that carry one of the three fields `signal_id`, `trade_id` or `order_id`, or name a trade, a signal or an order without them (AUDIT, section 2.4 and LG-01; counted over the text with Python's syntax reader, nothing was run). Files without such a call are left out.

| File | Log calls | With one of the three fields | Without |
|---|---|---|---|
| `broker/order_monitor.py` | 40 | 1 | 39 |
| `orders/eod_squareoff.py` | 25 | 1 | 24 |
| `signals/signal_processor.py` | 23 | 0 | 23 |
| `capital/kill_switch.py` | 20 | 0 | 20 |
| `orders/smart_tgt_manager.py` | 16 | 0 | 16 |
| `orders/order_reconciler.py` | 109 | 94 | 15 |
| `screening/secondary_screener.py` | 14 | 0 | 14 |
| `broker/zerodha_adapter.py` | 10 | 0 | 10 |
| `orders/shadow_tracker.py` | 9 | 0 | 9 |
| `screening/entry_gate.py` | 9 | 0 | 9 |
| `main.py` | 7 | 0 | 7 |
| `orders/order_placer.py` | 112 | 106 | 6 |
| `orders/mis_autosquareoff.py` | 3 | 0 | 3 |
| `orders/sl_breach_monitor.py` | 3 | 0 | 3 |
| `orders/structure_exit_manager.py` | 13 | 10 | 3 |
| `signals/webhook_receiver.py` | 2 | 0 | 2 |
| `allocation/portfolio_allocator.py` | 1 | 0 | 1 |
| `capital/risk_engine.py` | 1 | 0 | 1 |
| `orders/cnc_gtt_monitor.py` | 5 | 4 | 1 |
| `orders/order_manager.py` | 7 | 6 | 1 |
| `capital/fund_manager.py` | 5 | 5 | 0 |
| `orders/breakeven_manager.py` | 10 | 10 | 0 |
| `orders/cnc_gtt.py` | 2 | 2 | 0 |
| `orders/full_entry_engine.py` | 3 | 3 | 0 |
| `orders/order_protocol_co.py` | 5 | 5 | 0 |
| `orders/order_protocol_limit.py` | 14 | 14 | 0 |
| `orders/tgt_retry_manager.py` | 5 | 5 | 0 |
| **Total (27 files)** | **473** | **266** | **207** |
