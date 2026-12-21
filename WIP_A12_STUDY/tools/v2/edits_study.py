EDITS = [
# ---------- header ----------
("""**Status:** DRAFT — Claude's A12 STUDY (Document 04, section 4, steps 2 to 5; D-61, M2); not yet checked by the independent checker; not reviewed by ChatGPT; not approved.""",
 """**Status:** DRAFT — Claude's A12 STUDY (Document 04, section 4, steps 2 to 5; D-61, M2); checked by two independent helpers split by file (Rama's GO of 21-Dec-2026, 19:56 IST); not yet formally reviewed by ChatGPT; not approved."""),
("""under D-61's lean method (M2: Claude's fieldwork, one independent checker on Rama's GO, ChatGPT's step-5 review).""",
 """under D-61's lean method (M2: Claude's fieldwork, one independent checker on Rama's GO, ChatGPT's step-5 review). Revision 1, 2026-12-21: corrected after the independent check, which Rama chose to run with two helpers split by file (helper A: the EM and RC files and sections 2 to 6; helper B: the SN, INV and HO files and sections 1 and 7 to 16; 115 findings), and after ChatGPT's seven preliminary flags; each finding was re-verified against the code or the records before it was applied; statements EM-S075 to EM-S077, RC-S072 to RC-S074 and SN-S085 were added; the commit IDs are written with 8 characters."""),
("""Two broker web pages and one broker forum thread, read on 21-Dec-2026, are named in the statements that use them.""",
 """Three broker web pages and one broker forum thread, read on 21-Dec-2026, are named in the statements that use them."""),
("""the Master System Investigation Index, entry A12, section 11 and Appendix A;""",
 """the Master System Investigation Index, entry A12, section 1 (rule 11) and Appendix A;"""),
("""EM and RC IDs run without gaps; SN, INV and HO IDs are numbered by section and leave gaps""",
 """EM and RC IDs run without gaps, but the statements added in Revision 1 (EM-S075 to EM-S077, RC-S072 to RC-S074) stand beside the statements they complete, so in those two files the IDs are complete but not in numerical order; SN, INV and HO IDs are numbered by section and leave gaps"""),
# ---------- 1.2 ----------
("""the callback in `main.py` and its soft kill are A01's and A13's;""",
 """the callback in `main.py`, its kill reason and the kill state are A13's (the index's `main.py` failure callbacks; A01 owns the wiring);"""),
("""This settles the preliminary ownership of D-61 D3 as a STUDY finding; it is not a register change.""",
 """This records the ownership that D-61 D3 asks the STUDY to establish from evidence; it is not a register change."""),
("""- Paper-mode branches of the 13 files are not studied (live only).""",
 """- Paper-mode branches of the 13 files are not studied (live only); the paper-mode crash-test reports tracked in `reports/crash_test/` are cited as HISTORICAL only (SN-S085)."""),
# ---------- 1.3 ----------
("""The runtime database, logs and reports (`data_store/`, `logs/`, `reports/`) are not in the baseline (INV-S015).""",
 """The runtime database and logs (`data_store/`, `logs/`) are not in the baseline; `reports/` (A15) holds report code and three paper-mode crash-test reports, no live run record (INV-S015, SN-S085)."""),
# ---------- 1.4 ----------
("""- One independent checker checks the whole STUDY and its evidence after Rama's GO (D-61 M2); ChatGPT's step-5 review follows. Neither has run on this version.""",
 """- Two independent helpers, split by file, checked the whole STUDY and its evidence after Rama's GO (D-61 M2, varied by Rama's choice of 21-Dec-2026, 19:56 IST, which is to be recorded at the STUDY commit); their findings and ChatGPT's seven preliminary flags are resolved in Revision 1, each re-verified before it was applied. ChatGPT's step-5 review follows; it has not run on this version."""),
# ---------- 1.5 ----------
("""No runtime record survives in the baseline. Whether""",
 """No live runtime record (database, log or report) survives in the baseline; the paper-mode crash-test reports are HISTORICAL and establish no live run (INV-S015, SN-S085). Whether"""),
# ---------- 1.7 ----------
("""| 8 | MIS duplicate prevention | 3.3 | EM-S014, EM-S016, EM-S021, EM-S050, EM-S067 |""",
 """| 8 | MIS duplicate prevention | 3.3 | EM-S014, EM-S016, EM-S021, EM-S050, EM-S055, EM-S067, EM-S075 |"""),
("""| 9 | MIS failures | 3.4 | EM-S017, EM-S021, EM-S024, EM-S026, EM-S030 to EM-S033, EM-S074 |""",
 """| 9 | MIS failures | 3.4 | EM-S017, EM-S021, EM-S024, EM-S026, EM-S030 to EM-S034, EM-S074, EM-S076 |"""),
("""| 14 | EOD retries, duplicates, partial fills, stale and uncertain outcomes | 4.3 | EM-S038, EM-S039, EM-S056, EM-S058 to EM-S062; RC-S067 |""",
 """| 14 | EOD retries, duplicates, partial fills, stale and uncertain outcomes | 4.3 | EM-S038, EM-S039, EM-S056, EM-S058 to EM-S062, EM-S077; RC-S067 |"""),
("""| 16 | One position failing among others | 4.5 | EM-S039, EM-S041, EM-S074 |""",
 """| 16 | One position failing among others | 4.5 | EM-S039, EM-S041, EM-S064, EM-S065, EM-S074, EM-S077 |"""),
("""| 19 | `core/closure_source.py`, writers and readers | 5.3 | RC-S021, RC-S024; SN-S070; INV-S021 to INV-S023 |""",
 """| 19 | `core/closure_source.py`, writers and readers | 5.3 | RC-S021, RC-S024, RC-S072; SN-S070; INV-S021 to INV-S023 |"""),
("""| 20 | Closure routes distinguished | 5.4 | RC-S020, RC-S022, RC-S023, RC-S024 |""",
 """| 20 | Closure routes distinguished | 5.4 | RC-S018, RC-S020, RC-S022, RC-S023, RC-S024, RC-S071 |"""),
("""| 21 | Closed without a confirmed fill; broker flat while local open | 5.5 | RC-S007, RC-S011, RC-S016, RC-S028, RC-S044, RC-S067, RC-S071; SN-S021 |""",
 """| 21 | Closed without a confirmed fill; broker flat while local open | 5.5 | RC-S007, RC-S011, RC-S016, RC-S028, RC-S044, RC-S067, RC-S071, RC-S073; EM-S044; SN-S021 |"""),
("""| 24 | Missing, extra, duplicate, stale, partial and mismatched records | 6.3 | RC-S011 to RC-S067 (table) |""",
 """| 24 | Missing, extra, duplicate, stale, partial and mismatched records | 6.3 | RC-S011 to RC-S068, RC-S073, RC-S074 (table) |"""),
("""| 28 | Does reconciliation act or only report | 6.6 | RC-S013, RC-S014, RC-S018, RC-S033 to RC-S039, RC-S042 to RC-S063; SN section 2 to 7 |""",
 """| 28 | Does reconciliation act or only report | 6.6 | RC-S010, RC-S013, RC-S014, RC-S017, RC-S018, RC-S033 to RC-S039, RC-S042 to RC-S063; SN section 2 to 7 |"""),
("""| 37 | Exceptions, swallowed errors, retries, races, locks, duplicates | 10.2 | RC-S005, RC-S008, RC-S070; EM-S025, EM-S057, EM-S064, EM-S072; SN-S016, SN-S054, SN-S057, SN-S062 |""",
 """| 37 | Exceptions, swallowed errors, retries, races, locks, duplicates | 10.2 | RC-S005, RC-S008, RC-S070; EM-S025, EM-S039, EM-S057, EM-S064, EM-S065, EM-S072, EM-S077; SN-S016, SN-S054, SN-S057, SN-S062 |"""),
# ---------- 1.8 ----------
("""(`config/accounts.csv`, the deployment `.env` file, the token file""",
 """(`config/accounts.csv`, the deployment `.env` file (also loaded by EBR itself at import), the token file"""),
# ---------- 2.1 ----------
("""residual sweep; stale-order sweep; log row; daily P&L reset; resume only its own kill; daily summary | EM-S038, EM-S041 to EM-S063 |""",
 """residual sweep; stale-order sweep; log row; daily P&L reset; resume at the end if it set the soft kill itself (this also clears any kill raised by another component during the fire, EM-S047); daily summary | EM-S038, EM-S041 to EM-S063 |"""),
("""closes locally the trades whose broker position is gone | RC-S004, RC-S006 |""",
 """closes locally the trades whose broker position is gone | RC-S004, RC-S006, SN-S113 |"""),
("""delete SmartTgt state of non-open trades; prune fingerprints | SN-S020 to SN-S024 |""",
 """delete SmartTgt state of non-open trades; delete old signal fingerprints with their child rows in five analytics tables | SN-S020 to SN-S024 |"""),
# ---------- 2.2 ----------
("""`fire_now` is event-triggered by the daily-loss callback only (EM-S039);""",
 """`fire_now` is event-triggered by the daily-loss callback only, which runs on the thread that released the capital, inside the fund manager's lock (EM-S039);"""),
("""EOD calls the sweep at the end of each fire (EM-S041).""",
 """EOD calls the sweep in each fire right after PASS 2 (EOD L442-447; EM-S041, RC-S067)."""),
("""`core/closure_source.py` is read by the classifier, by `OrderManager.close_trade` and by the backfill (RC-S021, RC-S024, SN-S070).""",
 """`core/closure_source.py` is imported by the classifier, by `OrderManager` (for `close_trade`) and by the reconciler; the backfill imports nothing from it and re-types the OWN values in its own map (RC-S021, RC-S024, RC-S072, SN-S070)."""),
("""No A12 script calls another or reads a marker of the in-process close (SN-S006).""",
 """No A12 script launches another; EBR imports RP's credential resolver and reads RP's and EVF's result tables (SN-S052, SN-S054, SN-S059); none reads a marker of the in-process close (SN-S006)."""),
# ---------- 2.3 ----------
("""MST refuses to build unless `entry_end < check_1 < check_2 < cutoff` and the margin rule hold (EM-S008); its docstring example is the pre-03-Sep schedule (EM-S009, EM-S010).""",
 """MST refuses to build unless `entry_end < check_1 < check_2 < cutoff < eod_squareoff_time`, the first offset is larger than the second, the poll interval is a positive integer and the margin rule holds (EM-S008); its docstring example (EM-S009) and a MAIN comment (EM-S010) still show the pre-03-Sep schedule."""),
("""- FACT: the reconciler's time-dependent rules: stuck EXITING after 30 minutes (RC-S026); CHECK6 after 3 cycles (RC-S044); G3's reliable-margin window 09:00-15:45 (RC-S059); EBR's margin window, which makes MARGIN NOT_CHECKED at 15:58 (SN-S058).""",
 """- FACT: the reconciler's time-dependent rules: stuck EXITING after 30 minutes (RC-S026); CHECK6 after 3 cycles (RC-S044); G5b's 10 s settling window (RC-S053); CHECK2's 300 s oversell window (RC-S031); CHECK5's alert backoff (RC-S042); G3's reliable-margin window 09:00-15:45 and 30-minute throttle (RC-S059); three cycles of authentication errors (RC-S010); the CNC monitor only in market hours, on a 15-minute cadence (ORC L669-689, A11's monitor called at the interface). Of the scripts, EBR's margin window makes MARGIN NOT_CHECKED at 15:58 (SN-S058)."""),
("""- FACT: RP, EC, EVF and EBR skip a non-trading day through a check whose comments say it fails open; RPL has no holiday skip (SN-S004).""",
 """- FACT: RP, EC, EVF and EBR skip a non-trading day, and the comments of EVF and EBR say that check fails open; RPL has no non-trading-day check: like RP, it returns without a comparison on a live current-day run when the broker API is unavailable (weekends, a Friday holiday, Friday from 17:30 and Thursday from 17:30 before a Friday holiday), so a Monday-to-Thursday holiday is not skipped (SN-S004, SN-S011)."""),
# ---------- 2.4 ----------
("""alerts "EOD Squareoff Missed" when the open-row count is not 0 or unknown, and fires nothing;""",
 """alerts "EOD Squareoff Missed" when the open-row count is not 0 (an unknown count, -1, included), and fires nothing;"""),
("""A successful mid-day `fire_now` keeps the 15:17 run from happening that day; a failed one re-arms it (EM-S039, EM-S040).""",
 """A successful mid-day `fire_now` keeps the 15:17 run from happening that day; a failed one re-arms it (EM-S039, EM-S040). After a same-day restart, a COMPLETE row from a mid-day `fire_now` stops the 15:17 run even if that fire had failures, and the row is one per date, so a later fire replaces the first fire's counts (EM-S064). An exception from the recovery fire in the due branch ends the start-up (EM-S065)."""),
("""- Reconciler: a cycle already running makes a second call return at once (RC-S005).""",
 """- Reconciler: a cycle already running makes a second call return at once (RC-S005). Its counters and sets (CHECK6's cycles, the UNKNOWN_IN_FLIGHT poll counts, the CHECK9 block list, the alert backoff, the authentication-error count, the human and oversell sets) are in memory and start empty after a restart (SN-S115)."""),
# ---------- 3.1 ----------
("""FACT: candidates are broker positions with product exactly "MIS", quantity not 0 and a symbol;""",
 """FACT: candidates are broker positions with product "MIS" after trimming and upper-casing (an absent product is excluded), quantity not 0 and a symbol;"""),
# ---------- 3.3 ----------
("""FACT: in-memory flags per date and pass, PASS_1's attempt limit, and PASS_2's check and cancel of a PASS_1 order still open (EM-S014, EM-S016, EM-S021). Nothing is persisted and no `orders` row is written (EM-S029). Against EOD, the only guard is EOD's own filter that drops symbols flat at the broker (EM-S050, EM-S067).""",
 """FACT: in-memory flags per date and pass, PASS_1's attempt limit, and PASS_2's check and cancel of a PASS_1 order still open (EM-S014, EM-S016, EM-S021). A PASS_1 retry is a whole new pass that does not look at the earlier attempt's exit orders, and each attempt's result replaces the last, so PASS_2's gate sees only the last attempt's orders (EM-S075; EM-U06). Nothing is persisted and no `orders` row is written (EM-S029). Against EOD: EOD drops symbols flat at the broker (EM-S050) and sizes from the broker quantity (EM-S055); neither sees a MIS exit still working at the broker, which has no local row (EM-S029). INTERPRETATION: such an exit and EOD's exit for the same quantity can both fill; whether this could occur is UNKNOWN / NOT ESTABLISHED (EM-S067; EM-U09)."""),
# ---------- 3.4 ----------
("""FACT: a failed or unconfirmed leg cancel gives CANCEL_FAILED, a restore of the SL and no exit (EM-S024, EM-S026, EM-S030); a refused or raising exit gives EXIT_REJECTED with the restore, and the loop goes on (EM-S074);""",
 """FACT: a failed or unconfirmed leg cancel gives CANCEL_FAILED, an attempt to restore the SL and no exit (EM-S024, EM-S026); the SL restore fails as wired: the local row read gives no side, and the adapter refuses an empty side before any broker call (EM-S030); a raising exit (a synchronous refusal) gives EXIT_REJECTED with the same restore attempt, and the loop goes on (EM-S074); an exit accepted and then rejected by the broker stays EXIT_SUBMITTED with the legs cancelled and no restore, and the pass reports MIS_REMAINS or DEADLINE_BREACH (EM-S076);"""),
("""Critical states go to a sink that calls the Telegram notifier's `send` with a keyword its signature does not have (EM-S032, EM-S033; EM-U02).""",
 """Critical states are logged, passed to the critical sink (`mis_notifier.notify_critical`, whose `send_telegram` is built with the correct keywords, EM-S034) and also sent by a direct `notifier.send(..., message=...)` whose keyword the notifier's signature does not have, so that call fails into a log line (EM-S032, EM-S033; EM-U02)."""),
# ---------- 3.5 ----------
("""EOD writes an 'EOD' `orders` row and tracks it (EM-S056). INTERPRETATION: in both cases the local trade is closed later by the reconciler's CHECK1,""",
 """EOD's PASS 2 and promotion exits are tracked and get an 'EOD' row (EM-S056, EM-S059); its residual exits are tracked with no row (EM-S061); the CO cancel gets an untracked marker row (EM-S053). INTERPRETATION: in both units, within one process, the local trade is closed later by the reconciler's CHECK1,"""),
# ---------- 3.6 ----------
("""FACT: a position MIS could not close is still open at 15:17 and EOD acts on it if it is an intraday trade of the system (EM-S066, EM-S067);""",
 """FACT and INTERPRETATION: a symbol left CANCEL_FAILED or EXIT_REJECTED is eligible for EOD only if EOD's own broker read still shows it and it is an intraday trade of the system; RECONCILIATION_UNKNOWN leaves the state unconfirmed, and EOD's fresh read decides (EM-S049, EM-S050, EM-S066, EM-S067);"""),
# ---------- 4.1 ----------
("""FACT: `_fire` runs, in order: the entry-gate and retest clears;""",
 """FACT: `_fire` runs, in order: the entry-gate clear (no gate is wired, so it does not run, EM-S036) and the retest clear;"""),
# ---------- 4.2 ----------
("""| LTP ∓ 1 %, rounded to 2 decimals | EM-S052, EM-S055, EM-S056 |""",
 """| LTP ∓ 1 %, rounded to 2 decimals by EOD and to the tick by the adapter | EM-S052, EM-S055, EM-S056 |"""),
("""| EOD promotion after 120 s | MARKET, no `market_protection` | 'EOD' row, `leg_index` 1 |""",
 """| EOD promotion after 120 s | MARKET, no `market_protection` | intent INTRADAY; 'EOD' row, product 'MIS', `leg_index` 1 |"""),
("""| EOD residual sweep | marketable LIMIT at a tick | by the position | by sign |""",
 """| EOD residual sweep | marketable LIMIT at a tick, or MARKET without `market_protection` when there is no LTP | intent INTRADAY (product MIS) whatever the position's product | by sign |"""),
("""| Reconciler oversell cover | MARKET, no product check | INTRADAY | cover | — | — | RC-S033 |""",
 """| Reconciler oversell cover | MARKET, no product check, no `market_protection` | intent INTRADAY | cover, by sign | abs(broker quantity) | — | RC-S033 |"""),
("""| Reconciler flatten (exit kill) | marketable LIMIT | by the position | by sign |""",
 """| Reconciler flatten (exit kill) | marketable LIMIT, or MARKET without `market_protection` when there is no LTP | intent INTRADAY (product MIS) whatever the position's product | by sign |"""),
("""FACT (web, 21-Dec-2026; SN-S091): the broker's forum post of 25-Mar-2026 says that from 1 April MARKET orders need a non-zero market protection or are rejected;""",
 """FACT (web, 21-Dec-2026; SN-S091): in the broker forum thread opened on 25-Mar-2026, the opening post says that from 1 April MARKET orders with market protection set to "0" will be rejected, and a reply of 27-Mar-2026 says they must include a non-zero market protection value (the page does not label the authors' roles);"""),
# ---------- 4.3 ----------
("""FACT: no retry of a failed exit within a fire beyond the promotion and the residual sweep (EM-S058 to EM-S060); the flag stops a second scheduled fire, and `fire_now` re-arms it on failure (EM-S038, EM-S039); quantities follow the broker read and the promotion re-reads without a product filter (EM-S055, EM-S059);""",
 """FACT: no retry of a failed exit within a fire: the promotion replaces only unfilled LIMITs (EM-S058, EM-S059) and the residual sweep skips the symbols of all PASS 2 rows, failed ones included (EM-S060); the flag stops a second scheduled fire, and `fire_now` re-arms it on failure; `fire_now` itself has no re-entry guard (EM-S038, EM-S039); quantities follow the broker read; the promotion re-reads without a product filter and its MARKET is for the quantity read before the cancel, so a LIMIT that fills meanwhile is over-closed (INTERPRETATION; EM-S055, EM-S059; EM-U08);"""),
# ---------- 4.4 ----------
("""INTERPRETATION: they can act on the same position only when MIS did not close it (EM-S067). The reconciler can act during a square-off window (CHECK9, G5b) (RC-S070; RC-U04).""",
 """INTERPRETATION: they can act on the same position only when MIS did not close it, or when a MIS exit is still working at the broker at 15:17 (EM-S067; EM-U09). The reconciler can act during a square-off window: CHECK9 while a local SL row is still active and its broker order is gone; G5b once the SL row is CANCELLED, which EOD PASS 1 does itself, with a recovery SL or a MARKET exit if the stop is breached, at most once per trade; EOD's LIMIT exit does not count as a live SL (RC-S070; RC-U04)."""),
# ---------- 4.5 ----------
("""FACT: both loops catch a failure per item and go on (EM-S074); the counts reach the fire result and the log row (EM-S039, EM-S041). An uncaught `_fire` exception in the recovery branch without a `try` stops that call (EM-S064). The session close is then partial: the log row records the counts.""",
 """FACT: both loops catch a failure per item and go on (EM-S074); the counts reach the fire result and the log row (EM-S039, EM-S041). The kill-switch calls and the store reads that start PASS 1 and PASS 2 are not guarded: an exception there ends `_fire` with the log row IN_PROGRESS and zero counts, and on the scheduled path the poll calls it again every 5 s while the error lasts (EM-S077). An exception from the recovery fire in the due branch (no `try`) propagates through `post_wire_init` and ends the start-up; the log row stays IN_PROGRESS with zero counts, and the next start's recovery fires again (EM-S064, EM-S065)."""),
# ---------- 5.1 ----------
("""FACT: CLOSED (A10's `close_trade` on an exit fill, cited; RC-S024), CLOSED_MANUAL""",
 """FACT: CLOSED (A10's `close_trade` on an exit fill, cited; it accepts OPEN, PARTIAL and EXITING trades; RC-S024, RC-S029), CLOSED_MANUAL"""),
("""CANCELLED (EOD's entry cancel, EM-S044),""",
 """CANCELLED (EOD's entry cancel, with no status predicate and no fill check, EM-S044; EM-U07),"""),
# ---------- 5.2 ----------
("""two sources naming different legs, or one naming several, gives EXTERNAL_UNATTRIBUTED; a failed read gives EXTERNAL (RC-S022).""",
 """two sources naming different legs, or one naming several, gives EXTERNAL_UNATTRIBUTED; a failed `orders` read or an ambiguous cancel gives EXTERNAL, while a failed broker-trades read removes only the broker source (RC-S022)."""),
# ---------- 5.3 ----------
("""`OrderManager.close_trade` from the exit reason (RC-S024) and the backfill script (SN-S070).""",
 """`OrderManager.close_trade`, which maps the exit reason unless a caller passes a value, which its only production caller does not (RC-S024), and the backfill script (SN-S070). Readers: the ops dashboard (display) and the backfill's selection; no runtime decision code reads `trades.closure_source`. The module is imported by the classifier, `OrderManager` and the reconciler (RC-S072)."""),
# ---------- 5.4 ----------
("""FACT: CHECK1 distinguishes own SL, TGT and EOD legs from all else; `exit_reason` stays 'MANUAL' whatever the verdict (RC-S020). INTERPRETATION: system exits that write no row for the trade (MIS, residual sweep, reconciler flattens) are classified EXTERNAL_UNATTRIBUTED and alerted as "RMS/MANUAL CLOSE" (RC-S018, RC-S023; RC-U01).""",
 """FACT: CHECK1 distinguishes own SL, TGT and EOD legs from all else; OWN_EOD covers every 'EOD' row alike (EOD's own exits, the reconciler's emergency close, A11's emergency exit) and needs a broker-named or locally COMPLETE 'EOD' row with evidence that is not contradictory or ambiguous (RC-S071); `exit_reason` stays 'MANUAL' whatever the verdict (RC-S020). INTERPRETATION: a close made by an exit that writes no row for the trade (MIS, residual sweep, reconciler flattens, a human or broker close) is classified EXTERNAL_UNATTRIBUTED unless an existing SL, TGT or EOD row of the trade is named under the classifier's rules, for example an SL that filled during MIS's cancel; an EXTERNAL verdict is alerted CRITICAL "RMS/MANUAL CLOSE" when the capital release succeeds, and a failed release leaves the trade CLOSED_MANUAL with no financials, no event and no alert (RC-S018, RC-S022, RC-S023; RC-U01)."""),
# ---------- 5.5 ----------
("""with an exit price from the day's same-side fills, the entry price or the LTP (RC-S007, RC-S011, RC-S016);""",
 """with an exit price from the last of the day's exit-side fills, else the LTP, else the entry price (RC-S007, RC-S011, RC-S016); EOD's entry cancel marks the trade CANCELLED without reading fills (EM-S044; EM-U07);"""),
("""and EXITING up to 30 minutes and more (RC-S028); while positions cannot be read, checks 1 to 5 are skipped (RC-S006).""",
 """and EXITING up to 30 minutes and more (RC-S028); while positions cannot be read, checks 1 to 5 are skipped (RC-S006). A carried delivery trade without an ACTIVE `gtt_state` row, or every carried delivery trade in a cycle whose GTT read failed, reaches CHECK1 and is marked CLOSED_MANUAL while its holding is live (RC-S073; RC-U06)."""),
# ---------- 6.1 ----------
("""against broker positions, open orders, trades, quotes and margins:""",
 """against broker positions, open orders, the day's broker trades (exit prices and the classifier's evidence), local trades, quotes and margins:"""),
# ---------- 6.2 ----------
("""FACT: symbol only, no product or side, in the reconciler snapshot (RC-S007), EOD (EM-S049) and RP (SN-S012);""",
 """FACT: keyed by symbol only, with no side, in the reconciler snapshot (RC-S007, no product filter), EOD (EM-S049, products MIS and CO; the promotion re-read unfiltered, EM-S059) and RP (SN-S012);"""),
# ---------- 6.3 ----------
("""| CHECK1 | CLOSED_MANUAL, leg cancels, financials, release, `PositionClosed`, INFO or CRITICAL alert | RC-S011 to RC-S020 |""",
 """| CHECK1 | CLOSED_MANUAL, leg cancels, release; financials, `PositionClosed` and an INFO or CRITICAL alert only when the release succeeds | RC-S011 to RC-S020 |"""),
("""| Broker quantity above local | CHECK5 | alert and event only | RC-S042, RC-S043 |""",
 """| Broker quantity above local | CHECK5 | ERROR log and event (backoff); a `reconciliation_log` row every cycle | RC-S042, RC-S043 |"""),
("""| Live SL row not at the broker | CHECK9 | SL_MISSING; emergency close unless guarded; soft kill each detection | RC-S047 to RC-S051 |""",
 """| Live SL row not at the broker | CHECK9 | SL_MISSING; emergency close unless guarded; soft kill each detection; the emergency-close row stays PENDING and guards later exits | RC-S047 to RC-S051, RC-S074 |"""),
("""| OPEN trade with no active SL row | G5b | recovery SL or MARKET exit | RC-S052 to RC-S057 |""",
 """| OPEN trade with no active SL row | G5b | recovery SL or MARKET exit, also in the same cycle after a CHECK4 cancel | RC-S040, RC-S052 to RC-S057 |"""),
("""| Capital or margin difference | G3, CHECK7 | alert and event | RC-S059 to RC-S061 |""",
 """| Capital or margin difference | G3, CHECK7 | G3: alert and event (throttled); CHECK7: ERROR log and an escalating event that feeds A09's kill ladder | RC-S059 to RC-S061 |"""),
("""| CO SL drift | CHECK8 | log only | RC-S062 |""",
 """| CO SL drift | CHECK8 | CRITICAL log only | RC-S062 |"""),
("""| Finished trade with live local orders | sweep | local CANCELLED | RC-S067, RC-S068 |""",
 """| Finished trade with live local orders | sweep | local CANCELLED | RC-S067, RC-S068 |
| Carried delivery trade with no ACTIVE `gtt_state` row, or a failed GTT read | CHECK1 | CLOSED_MANUAL while the holding is live (INTERPRETATION) | RC-S073 |"""),
# ---------- 6.4 ----------
("""CHECK5 (alert only, RC-S042)""",
 """CHECK5 (log and event only, RC-S042)"""),
# ---------- 6.5 ----------
("""FACT: a position-read timeout skips checks 1 to 5;""",
 """FACT: a position-read timeout or authentication error skips checks 1 to 5 and CHECK9 (an authentication error is also counted);"""),
("""RP returns an ERROR result with no row and no notice (SN-S015);""",
 """RP returns an ERROR result with no row and no notifier call, and under cron its exit 1 gives a CRITICAL job alert (SN-S015);"""),
# ---------- 6.6 ----------
("""and refreshes MTM (RC-S063); CHECK5, CHECK7, CHECK8 and G3 report only.""",
 """and refreshes MTM, which it publishes to the fund manager for the pre-trade daily-loss gate (RC-S063); CHECK5, CHECK8 and G3 report only; CHECK7's event is escalating and feeds A09's kill ladder (RC-S061); the reconciler also soft-kills (CHECK9 on each detection, three authentication errors; RC-S048, RC-S010) and writes `orders` rows (G5b, emergency close; RC-S050, RC-S055) and `trades.closure_source` (RC-S017)."""),
]
