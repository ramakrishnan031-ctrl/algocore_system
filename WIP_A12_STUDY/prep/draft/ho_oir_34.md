| # | Entry | AUDIT item | Question (short) | Status | A12 side | Disp. |
|---|---|---|---|---|---|---|
| 1 | A01-13 | C23 (R17, remaining part) | Were the helper threads meant to follow special sessions (13a), and was the … | history OPEN QUESTION; treatment AGREED | EM-S007, EM-S045, EM-S048 | A |
| 2 | A01-18 | C35 (R11) | How were weekend or evening special sessions (for example Muhurat trading) … | history OPEN QUESTION; treatment AGREED | EM-S007, EM-S038 | A |
| 3 | A01-19 | C41 (R24) | Was the kill check meant to cover the second synchronous reconcile? | history OPEN QUESTION; treatment AGREED | RC-S003 | A |
| 4 | A02-11 | K-07 (the SL-offset part) | Was the crash-recovery path's fixed stop-loss limit offset (the constant … | history OPEN QUESTION; treatment AGREED in part | RC-S055 | A |
| 5 | A03-06 | P-04 | Was "last updated" (`updated_at`) of a manually closed trade's exit figures … | history OPEN QUESTION; treatment AGREED in part | RC-S018 | A |
| 6 | A03-10 | D-09 | where were heartbeats of a `--db` run meant to be written? A: To the live … | history OPEN QUESTION; treatment AGREED in part | SN-S004 | A |
| 7 | A03-12 | U-01 | were `--cleanup-pending` and `--cleanup-orders` meant to stay as operator … | history OPEN QUESTION; treatment AGREED in part | — | C |
| 8 | A03-16 | H-04 | were these statements meant to be enforced by the database (no update or delete … | history OPEN QUESTION; treatment AGREED in part | SN-S022, SN-S023 | A |
| 9 | A03-17 | H-06, H-07, H-08, H-10 | were the comment-listed status values meant to be enforced by the database (a … | history OPEN QUESTION; treatment AGREED in part | SN-S014, SN-S032, SN-S042, SN-S056 | A |
| 10 | A03-20 | H-13 | was there meant to be one position/reconciliation result per date and symbol, … | history OPEN QUESTION; treatment AGREED in part | SN-S016 | R |
| 11 | A03-21 | H-33 | was the `DEFAULT 'COMPLETE'` intended? A: Yes (for example, for single-shot … | history OPEN QUESTION; treatment AGREED in part | EM-S041, EM-S064 | A |
| 12 | A03-22 | P-01 | was the completion update meant to signal a missing row so that the fallback … | history OPEN QUESTION; treatment AGREED in part | EM-S041 | A |
| 13 | A03-28 | P-03 | which guard was intended? A: The row guard, as the docstring says (write only … | history OPEN QUESTION; treatment AGREED in part | RC-S017 | A |
| 14 | A03-29 | P-03 (a part derived from that AUDIT … | was this write meant to stamp `updated_at`? A: Yes, like the other writes. B: … | history OPEN QUESTION; treatment AGREED in part | RC-S017 | A |
| 15 | A03-30 | R-02 | were these unchecked writes meant to differ from the checked ones? A: No; every … | history OPEN QUESTION; treatment AGREED in part | RC-S045, EM-S062 | A |
| 16 | A03-31 | R-03 | were the end-of-day CANCELLED writes meant to be guarded in the same way? A: … | history OPEN QUESTION; treatment AGREED in part | SN-S021, RC-S067 | A |
| 17 | A03-34 | P-06, R-09, P-36 | were these different lists meant to differ? A: No; all were meant to follow the … | history OPEN QUESTION; treatment AGREED in part | RC-S014, RC-S067, SN-S021, SN-S030 | A |
| 18 | A03-35 | P-08 | was PENDING_FILL meant to be left out of `fail_recovery_trade`? A: Yes (left to … | history OPEN QUESTION; treatment AGREED in part | RC-S064 | A |
| 19 | A03-36 | H-16, Q-22 | was this meant to be wired later, or dropped? A: Kept, to be wired later. B: … | history OPEN QUESTION; treatment AGREED in part | — | C |
| 20 | A03-37 | Q-22, P-21 | were these methods kept as planned interface, or left over? For (a): A: Kept, … | history OPEN QUESTION; treatment AGREED in part | SN-S056 | A |
| 21 | A03-39 | H-07, Q-05 | which values were intended? A: The current writer's (OK, VARIANCE). B: The … | history OPEN QUESTION; treatment not asked | SN-S042, SN-S056 | A |
| 22 | A03-40 | H-06 | was PENDING meant to be one of the values? A: Yes (three values). B: No (two … | history OPEN QUESTION; treatment AGREED in part | SN-S032 | R |
| 23 | A03-44 | D-14 | was the end-of-day caller meant to pass the live feed, so that the FIX-088 … | history OPEN QUESTION; treatment AGREED in part | EM-S041 | A |
| 24 | A03-46 | G-29 | what retention was intended for (a) the evidence backup copies (one copy of … | history OPEN QUESTION; treatment not asked | SN-S071 | A |
| 25 | A04-16 | OA-08 | When a placement timed out, so that it was not known whether the broker had … | history OPEN QUESTION; treatment AGREED in part | RC-S050, RC-S064 | A |
| 26 | A04-17 | OA-16, OA-15 related | Was the protected-MARKET band (commit `8f9afe0`, 10-Sep-2026) meant to stay … | history OPEN QUESTION; treatment AGREED in part | EM-S027, EM-S056, SN-S090, SN-S091 | A |
| 27 | A04-19 | RD-07 | Were broker statuses that are not final, other than "OPEN" and "TRIGGER … | history OPEN QUESTION; treatment AGREED in part | RC-S044, SN-S053 | A |
| 28 | A04-20 | RD-05, RD-06 | When the broker returned a response of an unexpected shape, was the adapter … | history OPEN QUESTION; treatment AGREED in part | EM-S049, RC-S059 | A |
| 29 | A04-25 | MO-13 | When a cancel failed because the broker call timed out (not because the broker … | history OPEN QUESTION; treatment AGREED in part | EM-S024, RC-S014 | A |
| 30 | A04-28 | RL-06 | Were the scripts that call the broker with the same account outside the trading … | history OPEN QUESTION; treatment AGREED in part | SN-S012, SN-S041, SN-S053 | A |
| 31 | A04-34 | CG-05 | Was the calculator's convention (a BUY at the entry price and a SELL at the … | history OPEN QUESTION; treatment AGREED in part | RC-S018 | A |
| 32 | A04-36 | CG-08 | CHECK4 charges each partly closed slice a full round trip, entry leg included. … | history OPEN QUESTION; treatment AGREED in part | RC-S038 | A |
| 33 | A04-37 | PR-05 | Was `ProductResolver.intent_for` meant to replace the literal … | history OPEN QUESTION; treatment AGREED in part | RC-S015 | A |
| 34 | A05-07 | DC-09, part a | Was the daily stock-candle fetch meant to include symbols whose signals ended … | history OPEN QUESTION; treatment AGREED in part | — | C |

Entries that name A12 outside the Owner field (context only):

| # | Entry | Title (short) | Status | Nearest A12 statement |
|---|---|---|---|---|
| 1 | A01-14 | C25, W-04 (R13, narrowed) | history OPEN QUESTION; treatment AGREED in part | SN-S113 |
| 2 | A09-11 | A12: A delivery position sold before startup (LR-17) | KNOWN DEFECT reading OPEN QUESTION | RC-S066 (label only) |
| 3 | A10-02 | Batch 1, item 2: the 15:15 cut-off after the 15:09 MIS … | history OPEN QUESTION; treatment OPEN QUESTION | EM-S001, EM-S004, SN-S080 |
| 4 | A10-24 | Batch 5, item 2: what the entry's order record stores … | history not asked; treatment OPEN QUESTION | — |
| 5 | A10-27 | Batch 5, item 5: an order whose sending timed out is never … | history OPEN QUESTION; treatment OPEN QUESTION | RC-S064 |
| 6 | A10-34 | Batch 7, item 3: a refused cancel of a partly filled entry … | history OPEN QUESTION; treatment OPEN QUESTION | EM-S045 |
| 7 | A11-02 | Batch B00, item 2: a delivery trade lost from the … | history OPEN FOR RAMA | RC-S066 |
| 8 | A11-03 | Batch B00, item 3: exits that A12 places, and who follows … | history OPEN FOR RAMA | RC-S071 |
| 9 | A11-19 | Batch B04, D-05: whether the exit retry queue was meant to … | history OPEN QUESTION | RC-S052 |
| 10 | A11-31 | Batch B09, AU4-Q1: whether the structure exit's flatten was … | history OPEN QUESTION | RC-S028 |
| 11 | A11-53 | Batch B20, AU7-Q1: whether the "exiting" mark was meant to … | history OPEN QUESTION | RC-S026 to RC-S028 |
| 12 | A11-54 | Batch B20, AU7-Q2: whether the exit paths were meant to … | history OPEN QUESTION | RC-S070 |
| 13 | A11-56 | Batch B20, AU7-Q4: whether an entry that fills after a … | history OPEN QUESTION | RC-S052, RC-S064 |
| 14 | A11-58 | Batch B20, AU7-Q5: whether failures written only to the log … | history OPEN QUESTION | — |
| 15 | A11-59 | Batch B21, AU7-Q6: whether a target retry that finds no … | history OPEN QUESTION | RC-S065 |
| 16 | A11-60 | Batch B21, AU7-Q7: which quantity an exit or a new stop was … | history OPEN QUESTION | RC-S038, RC-S053 |
| 17 | A11-61 | Batch B21, AU7-Q8: whether a delivery trade closed by a … | history OPEN QUESTION | — |
| 18 | A11-64 | Batch B22, item A3: The wording of an item Rama answered … | history OPEN | RC-S071 |
| 19 | A11-68 | Batch B22, item A7: Legacy texts with stale or wrong … | history OPEN | INV-S022 |
