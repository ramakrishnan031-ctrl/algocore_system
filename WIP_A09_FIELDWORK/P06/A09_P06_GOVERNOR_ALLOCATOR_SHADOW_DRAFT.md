# A09 P06 — STRATEGY GOVERNOR, PERFORMANCE ALLOCATOR AND SHADOW ENGINE — DRAFT (helper output, working material)

- **Status:** temporary fieldwork draft for Phase 1 topic A09, part P06 (D-44 working method). Not a project record;
  kept on the temporary branch `wip/a09-fieldwork` only. Written by the P06 DRAFT helper, started 01-Dec-2026 14:23
  IST; to be checked statement by statement by the P06 checker and then by Claude (the lead). No project decision is
  made here.
- **Legacy baseline:** `trading-system-prod-snapshot` at commit 970aabf3c78d777d9d34549e021f7c8e756c7bdb (local
  read-only clone; shallow, one commit, confirmed with `git rev-parse HEAD` and `git rev-parse --is-shallow-repository`),
  so `git blame` gives no history: dates below come from the code's own comments or from earlier topics' records, and
  are marked as such.
- **Governing:** Decision Register D-44 (P3 for the governor, P5, and the working method); Master System
  Investigation Index, entry A09 (paths `capital/strategy_governor.py`, `capital/performance_allocator.py`,
  `capital/shadow_engine.py`) and entry A18 (the "S&R shadow and the portfolio allocation extensions"); the approved
  A01 to A08 RECONCILED TOPIC RECORDS and their AUDITs for the inherited items; Document 08 (method); the P06 brief.
- **Scope (P06):** the three files in full; the governor builder in `main.py` and its call site (A01's, W-23:
  interface only); the three governor `check()` call sites in `signals/signal_processor.py` (A06's file: contract
  only; A06 keeps routing, D-38); the `perf_weights` wiring (A02 K-09; part P02 records the sizer side); the
  `shadow_trades` table (A03's schema) and the A09/A18 question on it (evidence only, not decided); a fact-only
  comparison of the governor's and allocator's trade populations with `scripts/compute_strategy_metrics.py` (A07's
  script, read only to compare) as groundwork for Open Issue A07-06; configuration keys; inherited items.
- **Context parts:** P01 to P04 (DRAFT and CHECK files; where a CHECK corrects a draft statement, the CHECK governs).
  Cross-references are by statement ID (for example P02-S136, confirmed in the P02 CHECK).
- **Labels:** FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION.
  Line references are to the baseline. "Committed value" = the value in the committed configuration file;
  "code-effective value" = the value the code uses under the `main.py` wiring at the committed files;
  "production-effective value" = the value in the running production system, which is UNKNOWN / NOT ESTABLISHED
  throughout this part (no production configuration, log or database was examined).
- **Method notes:** read with Read, grep, sed and `git grep` (with the mandatory exclusions) only; no legacy file was
  run, imported, tested or installed; no endpoint was contacted. Worked numbers marked "arithmetic" and the language
  and SQLite behaviours marked "checked" were computed with plain Python numbers, or an in-memory SQLite database,
  in a scratch directory outside the legacy clone, re-stating the formulas without importing any legacy code; no
  file was kept. They illustrate the code and are labelled INTERPRETATION.
- **No classification:** this part records facts and points for the AUDIT; it does not classify findings, decide
  ownership (the `shadow_trades` question in particular), change earlier topics' items, or propose any design.
- **Name clash (read first):** the legacy code uses "shadow" for five different things. Only the first is this part's
  subject: (1) `capital/shadow_engine.py` (`ShadowEngine`, table `shadow_trades`; A09 path); (2) the shadow tracker
  (multi-inning simulation, table `innings`, configuration block `shadow_tracker`; A11's); (3) the portfolio
  allocator's "shadow" mode (regret metrics to a JSONL file; A18's); (4) the regime shadow runner (A18's); (5) the V3
  forward-shadow recorder (A18's). Likewise "allocator" means `capital/performance_allocator.py` here, never
  `allocation/portfolio_allocator.py` (A18's), unless named.

---

## 1. The strategy governor (`capital/strategy_governor.py`)

### 1.1 Module, imports and docstrings

**P06-S001** — FACT. `capital/strategy_governor.py` has 196 lines at the baseline. Its module docstring names
"FIX-130 Item 6" and states: "Intraday strategy circuit breaker: pauses a strategy for the rest of the trading day
when its cumulative daily P&L drops below –(loss_multiplier × |avg_daily_loss|) before the configured cutoff time
(default 12:00 IST)." and "Pause state is in-memory only; resets on process restart / new day." Evidence:
`capital/strategy_governor.py` L1 to L10.

**P06-S002** — FACT. Imports at module level: `annotations` (from `__future__`), `logging`, `time` as `_time` (from
`datetime`), `Optional` and `Tuple`. `today_ist` is imported inside each of the two query helpers, and `datetime` and
`timedelta` inside `_get_avg_daily_loss`. The store and the configuration are untyped parameters, described only by
comments ("StateStore", "StrategyCircuitBreakerConfig"). Evidence: `capital/strategy_governor.py` L11 to L15, L28
to L29, L92, L106 to L107.

**P06-S003** — FACT. The class docstring: "On each incoming signal the signal_processor calls check(strategy_name,
now) which returns (paused, reason). The caller raises _PipelineReject on (True, ...)." Evidence:
`capital/strategy_governor.py` L19 to L24.

### 1.2 Constructor and configuration

**P06-S004** — FACT. `StrategyGovernor.__init__(self, store, config, notifier=None, logger=None, mode="LIVE")` sets:
`_store = store`; `_enabled = bool(getattr(config, "enabled", True))`;
`_loss_multiplier = float(getattr(config, "loss_multiplier", 2.0))`;
`_cutoff_time = _parse_hhmm(getattr(config, "cutoff_time", "12:00"))`;
`_lookback_days = int(getattr(config, "lookback_days", 10))`; `_notifier = notifier`;
`_log = logger or logging.getLogger(__name__)`; `_mode = mode`; `_paused_today: set[str] = set()` (comment
"in-memory; clears on restart/new day"). Evidence: `capital/strategy_governor.py` L26 to L42.

**P06-S005** — FACT. The four configuration values are read once, in the constructor; no method reads the
configuration again. The `getattr` fallbacks (True, 2.0, "12:00", 10) equal the schema defaults of
`StrategyCircuitBreakerConfig` (`enabled: bool = True`, `loss_multiplier: float = 2.0`, `cutoff_time: str = "12:00"`,
`lookback_days: int = 10`; `extra="forbid"`) and the committed values (`enabled: true`, `loss_multiplier: 2.0`,
`cutoff_time: "12:00"`, `lookback_days: 10`). INTERPRETATION: in the `main.py` build the configuration object is a
validated `StrategyCircuitBreakerConfig` that always carries all four attributes (section 2.1), so the `getattr`
fallbacks are not used there; they apply only to an object without those attributes (for example a test double).
Evidence: `capital/strategy_governor.py` L35 to L38; `core/config_loader.py` L1838 to L1844, L2023;
`config/system_config.yaml` L732 to L736.

**P06-S006** — FACT. Neither the schema nor the class bounds the values: `StrategyCircuitBreakerConfig` has no
validator (only the field types bool, float, str and int), and the constructor only converts with `bool()`,
`float()`, `int()` and `_parse_hhmm`. INTERPRETATION: a zero or negative `loss_multiplier`, a zero or negative
`lookback_days` and any cutoff time are accepted; their effects are at P06-S014, P06-S020 and P06-S008. Evidence:
`core/config_loader.py` L1838 to L1844 (no `field_validator` or `model_validator` in the class);
`capital/strategy_governor.py` L35 to L38.

**P06-S007** — FACT. `_parse_hhmm(s)`: `h, m = str(s).split(":")` and `return _time(int(h), int(m))`; on
`ValueError` or `AttributeError` it returns `_time(12, 0)` (comment "safe default") and logs nothing. Evidence:
`capital/strategy_governor.py` L191 to L196.

**P06-S008** — INTERPRETATION (Python behaviour, checked). "9:5" gives 09:05 and " 9 : 30 " gives 09:30 (`int()`
ignores surrounding spaces); "12:00:00" (three parts), "25:00", "12:60", "-1:00", "1200", `None` and the integer 720
all raise `ValueError` inside the parse and give 12:00 silently; "0:0" gives 00:00, with which `check()` can never
create a pause (every time is at or after 00:00). The committed value is the quoted string "12:00" and parses
exactly. A wrongly written cutoff therefore becomes 12:00 without any log line. Evidence:
`capital/strategy_governor.py` L64, L191 to L196; `config/system_config.yaml` L735.

### 1.3 `is_paused`

**P06-S009** — FACT. `is_paused(strategy_name)` returns whether the name is in `_paused_today`. No non-test code
calls it (`git grep "is_paused("`: only the definition; the other hits are a legacy document). HISTORICAL: the legacy
document `docs/audit/ledger_3a_9_5_step1_03aug2026.md` L527 also records "a public method with ZERO production
callers". Evidence: `capital/strategy_governor.py` L46 to L47; `git grep` with the mandatory exclusions.

### 1.4 `check`

**P06-S010** — FACT. `check(strategy_name, now_time)` returns `(paused, reason)` in this order: (1) `_enabled` false:
`(False, "")`; (2) the name already in `_paused_today`: `(True, "strategy paused today by circuit breaker")`; (3)
`now_time >= self._cutoff_time`: `(False, "")` (comment "After cutoff time we never pause (too late to matter)"); (4)
inside `try`: `today_pnl = self._get_today_pnl(name)` and `avg_loss = self._get_avg_daily_loss(name)`; any exception:
ERROR "strategy_governor.check_db_error: %s" and `(False, "")` (comment "fail-open"); (5) `avg_loss >= 0.0`:
`(False, "")` (comment "no losing history or net-positive average"); (6) `threshold = self._loss_multiplier * avg_loss`
(comment "threshold is negative"); (7) `today_pnl < threshold`: reason
`f"daily loss {today_pnl:.0f} < {self._loss_multiplier}x avg_daily_loss {avg_loss:.0f}"`, then
`self._pause_strategy(name, today_pnl, avg_loss)` and `(True, reason)`; (8) otherwise `(False, "")`. Evidence:
`capital/strategy_governor.py` L49 to L87.

**P06-S011** — FACT. The docstring says "Fails open on any DB error to avoid blocking legitimate trades." The `try`
covers both queries and the `float()` conversions inside them, and the handler is `except Exception`, so any exception
raised there, not only a database error, gives `(False, "")`. Evidence: `capital/strategy_governor.py` L55, L67 to
L72, L102, L127.

**P06-S012** — INTERPRETATION. The pause test (2) comes before the cutoff test (3): once a strategy is paused, every
later check returns True for the life of the object, after the cutoff too; after the cutoff no new pause can be made
and no query runs; before the cutoff, every check of a strategy that is not paused runs both queries. Evidence:
`capital/strategy_governor.py` L57 to L69.

**P06-S013** — INTERPRETATION. Because `_get_avg_daily_loss` averages only dates whose total is below zero (`HAVING
SUM(gross_pnl) < 0`, P06-S019), any non-null average is negative; `avg_loss >= 0.0` is true only for the 0.0 that the
helper returns when there is no losing date in the window (or the average is NULL). The comment's "net-positive
average" cannot come from the query. Evidence: `capital/strategy_governor.py` L74 to L75, L121, L125 to L127.

**P06-S014** — INTERPRETATION (arithmetic). With a negative `avg_loss` and a positive multiplier the threshold equals
−(multiplier × |avg_loss|), as the module docstring states; the comparison is strict. At the committed 2.0: an
average losing day of −100 gives a threshold of −200; a day at −250 pauses; −200 and −150 do not. A multiplier of 0
gives a threshold of zero, so any realised loss today pauses; a negative multiplier gives a positive threshold, so a
day still in profit but below it pauses. Neither value is excluded by the schema or the class (P06-S006). Evidence:
`capital/strategy_governor.py` L4 to L7, L77 to L79.

**P06-S015** — FACT. The reason text rounds both rupee amounts to whole rupees (`:.0f`) and prints the multiplier
with Python's default float format ("2.0x"). For an already paused strategy the reason is the fixed text "strategy
paused today by circuit breaker", without the amounts. Evidence: `capital/strategy_governor.py` L61, L80 to L83.

**P06-S016** — FACT. `now_time` is compared directly with the parsed cutoff; the three callers pass `now.time()` of
the IST-aware `now_ist()` value, which is a naive IST wall-clock time (A06 PQ-20 records the processor side). The
queries' "today" is not taken from the caller: each helper calls `today_ist()` itself. Evidence:
`capital/strategy_governor.py` L64, L92 to L93, L106 to L108; `signals/signal_processor.py` L910, L986 to L988,
L2042, L2089 to L2091, L2399, L2428; `core/time_authority.py` L94 to L110.

### 1.5 `_get_today_pnl`

**P06-S017** — FACT. The query is `SELECT COALESCE(SUM(gross_pnl), 0.0) AS pnl FROM trades WHERE strategy = ? AND
status IN ('CLOSED', 'CLOSED_MANUAL') AND updated_at LIKE ?`, with the parameters `(strategy_name, f"{today}%")`,
where `today = today_ist()` ("YYYY-MM-DD" in IST); the method returns `float(row["pnl"])`, or 0.0 if no row.
Evidence: `capital/strategy_governor.py` L91 to L102; `core/time_authority.py` L107 to L109.

**P06-S018** — INTERPRETATION (SQLite behaviour checked in an in-memory database). The figure is the sum of
`gross_pnl` (before charges) over the strategy's trades in a closed status whose `updated_at` text starts with
today's IST date. Trades still open, partial or exiting, and any unrealised result, are not counted. Rows whose
`gross_pnl` is NULL add nothing (SQL `SUM` ignores NULL); no rows or only NULL values give 0.0 through `COALESCE`.
An aggregate without `GROUP BY` always returns one row, so the `else 0.0` branch is not reached. There is no `mode`
condition: rows of the same strategy marked PAPER and LIVE would be summed together if both were in the database.
Evidence: `capital/strategy_governor.py` L94 to L102; `core/schema.sql` L147 to L149 (`gross_pnl`, `charges`,
`net_pnl`), L182 (`mode TEXT -- PAPER | LIVE`).

### 1.6 `_get_avg_daily_loss`

**P06-S019** — FACT. Docstring: "Average daily P&L across losing PAST days in the lookback window (today excluded)."
Query: inner `SELECT SUBSTR(updated_at, 1, 10) AS trade_date, SUM(gross_pnl) AS daily_pnl FROM trades WHERE strategy
= ? AND status IN ('CLOSED', 'CLOSED_MANUAL') AND updated_at >= ? AND SUBSTR(updated_at, 1, 10) < ? GROUP BY
trade_date HAVING SUM(gross_pnl) < 0`, outer `SELECT AVG(daily_pnl) AS avg_loss`; parameters
`(strategy_name, f"{start}T00:00:00", today)`, where `start` is `today` minus `lookback_days` calendar days
("YYYY-MM-DD"). The method returns 0.0 when the row or `avg_loss` is None, otherwise `float(avg_loss)`. Evidence:
`capital/strategy_governor.py` L104 to L127.

**P06-S020** — INTERPRETATION (checked). The window is the calendar dates from `today − lookback_days` to
yesterday, both included: ten dates at the committed 10, weekends and market holidays included, so fewer trading
days. A `lookback_days` of 0 or below leaves no date (the lower bound is today or later while the upper bound
excludes today), so the average is 0.0 and no pause can ever be made. The lower bound compares text: an `updated_at`
written with the "T" separator on the start date is included (A03 R-13 records that the runtime writers use
`now_ist().isoformat()`), while a value written with a space on that date would sort lower and be left out. Evidence:
`capital/strategy_governor.py` L109, L118 to L119, L123; A03 AUDIT R-13.

**P06-S021** — INTERPRETATION (arithmetic). Each date's total is grouped by the first ten characters of
`updated_at`; dates whose total is positive, zero or NULL are dropped by the `HAVING` clause, so winning days neither
enter the average nor offset losses. The figure is the mean of the losing dates' totals, not the average daily P&L:
losing dates of −100 and −300 and a winning date of +500 give −200, and at 2.0 a threshold of −400. With no losing
date the average over no rows is NULL, the helper returns 0.0 and `check()` returns `(False, "")` (P06-S013).
Evidence: `capital/strategy_governor.py` L111 to L127, L74 to L75.

### 1.7 What both queries share: day key, status set, P&L field

**P06-S022** — FACT. Both queries date a trade by `trades.updated_at` (`updated_at LIKE 'today%'`;
`SUBSTR(updated_at, 1, 10)`), not by `exit_time` ("when position was fully closed", nullable) or `created_at`;
`updated_at` is `TEXT NOT NULL`. A03 R-13 records the consequence of later writes to that column as UNKNOWN / NOT
ESTABLISHED (section 7). Evidence: `capital/strategy_governor.py` L99, L113, L118 to L119; `core/schema.sql` L140,
L142, L252.

**P06-S023** — FACT. Both queries count the statuses CLOSED and CLOSED_MANUAL. The schema trigger
`trg_trades_terminal_status_guard` aborts a change of `status` away from CLOSED or CLOSED_MANUAL but does not stop
updates of other columns, `updated_at` included. Evidence: `capital/strategy_governor.py` L98, L117;
`core/schema.sql` L158 to L161, L291 to L300.

**P06-S024** — FACT. Both queries sum `gross_pnl`; neither reads `net_pnl` or `charges`. Writers at the interface
(A03's store, A10's and A12's callers): the central close `OrderManager.close_trade` writes `status = 'CLOSED'`,
`gross_pnl`, `charges`, `net_pnl = gross_pnl − charges`, and `exit_time` and `updated_at` set to the same `now`, in
one statement; the manual close (`mark_trade_manually_closed`, then `record_manual_close_financials`) and the GTT close
(`mark_trade_closed_gtt`, then `record_gtt_close_financials`) set the status first and the money fields in a later
statement, each statement writing `updated_at`. INTERPRETATION: the governor's sums leave out broker charges, and a
closed row whose money fields are not yet written adds nothing to them. Evidence: `capital/strategy_governor.py` L95,
L114, L121; `orders/order_manager.py` L613 to L672; `core/state_store.py` L1794 to L1822, L1824 to L1872, L2423 to
L2468; `orders/order_reconciler.py` L1231, L1392 to L1398.

### 1.8 `_pause_strategy`, persistence and the alert

**P06-S025** — FACT. `_pause_strategy(strategy_name, today_pnl, avg_loss)` adds the name to `_paused_today`; logs
WARNING "strategy_governor.circuit_breaker_fired" with `extra` fields `strategy`, `today_pnl` and `avg_daily_loss`
(rounded to 2 places) and `loss_multiplier`; and, when a notifier is set, inside `try`, calls
`self._notifier.send(severity="WARNING", title=f"[{self._mode}] STRATEGY PAUSED -- {strategy_name}", body=body,
source_module="strategy_governor")`; any exception gives ERROR "strategy_governor.notifier_failed: %s". Evidence:
`capital/strategy_governor.py` L131 to L143, L175 to L188.

**P06-S026** — FACT. The alert body: "Daily loss {today_pnl:.0f} exceeded {mult}x avg daily loss ({avg_loss:.0f}).",
then "Strategy paused for the rest of today -- UNLESS the service restarts. The pause is held in memory only, so a
restart drops it and what happens next depends on the {cutoff} cutoff:", "restart BEFORE {cutoff}: the loss is
re-derived and the strategy RE-PAUSES (self-heals).", "restart AT/AFTER {cutoff}: the breaker can no longer fire, so
the strategy RESUMES for the remainder of the session however large the loss." and "If the service restarts at/after
{cutoff}, verify this strategy manually.", with `cutoff` the parsed cutoff as "HH:MM". Evidence:
`capital/strategy_governor.py` L159 to L174.

**P06-S027** — HISTORICAL. The comment above the body marks it "INTERIM WORDING ONLY (ledger #9, D3 04-Aug-2026)":
"D3 ruled that the BEHAVIOUR is what is wrong -- the pause should PERSIST and `cutoff_time` should stop doing two jobs
(it conflates 'may I CREATE a pause now?' with 'is this strategy CURRENTLY paused?'). Until that lands, this text must
not LIE ... Do not treat this string as the fix and close #9 on it." The severity comment: "WARNING (not CRITICAL) ...
Without this REQUIRED arg the call raised TypeError every trip and the circuit-breaker alert was silently lost
(surfaced 24-Jun)." FACT: at the baseline the pause is not persisted (P06-S028) and the cutoff still decides both
questions (P06-S012). Evidence: `capital/strategy_governor.py` L144 to L158, L176 to L181.

**P06-S028** — FACT. `_pause_strategy` writes no database row, publishes no event and writes no file; the pause
exists only in `_paused_today`, whose only change anywhere is the `add` in `_pause_strategy` (no reset method, no date
test). INTERPRETATION: the set is emptied only when a new governor is built, which in the `main.py` build happens once
per process start (A01's builder and call site); the docstring's "resets on ... new day" holds only if the process is
restarted between trading days, which is A01's and A16's lifecycle and is not established here. After a restart
before the cutoff, a strategy whose realised loss still meets the threshold is paused again at its next check, with a
new alert; at or after the cutoff it is not paused again (as the body of P06-S026 states). Evidence:
`capital/strategy_governor.py` L9, L42, L131 to L141; `git grep _paused_today` (mandatory exclusions); `main.py` L846
to L862, L3618.

**P06-S029** — FACT (A14's notifier at the interface). `TelegramNotifier.send(severity, title, body, source_module,
context=None, write_sentinel=True)` returns early with a `SendResult` and no send when `telegram.enabled` is false;
otherwise it routes "CRITICAL" and "ERROR" to their own handlers and every other severity, "WARNING" included, to the
INFO/WARN handler ("attempt, drop on failure"), and returns a `SendResult`. The governor ignores the returned result.
INTERPRETATION: a delivery failure on the INFO/WARN branch is not an exception, so the governor's `except` sees only
errors raised by the call. Evidence: `alerts/telegram_notifier.py` L348 to L396; `capital/strategy_governor.py` L175
to L188.

**P06-S030** — FACT. The class has no lock. `check()` runs on the calling thread: the processor's worker threads
(committed `signal_processor.worker_count: 5`), the gate-release pool (two workers) and the retest monitor's thread
(section 2). Each query runs on that thread's own SQLite connection (A03's store: one connection per thread, 30-second
busy timeout). INTERPRETATION: two checks of the same strategy running at the same moment before it is paused can
both compute the loss and both call `_pause_strategy`, giving two WARNING lines and two alerts; the set stays
consistent (a repeated `add` changes nothing). Whether this happened is UNKNOWN / NOT ESTABLISHED. A lock wait that
ends in an error is caught and fails open (P06-S011). Evidence: `capital/strategy_governor.py` L42, L57 to L72, L132;
`config/system_config.yaml` L345; `core/state_store.py` L107 to L113, L215 to L249; `main.py` L864 to L865.

**P06-S031** — FACT. The governor's log lines are ERROR "strategy_governor.check_db_error: %s", WARNING
"strategy_governor.circuit_breaker_fired" (with `extra`) and ERROR "strategy_governor.notifier_failed: %s". In the
`main.py` build the logger is `get_logger("strategy_governor")`; whether the `extra` fields reach the output depends on
the logging set-up (A15's `core/logger.py`; A01's start-up), not traced here. Evidence: `capital/strategy_governor.py`
L40, L71, L133 to L141, L188; `main.py` L860.

**P06-S032** — FACT. `trades` has indexes on `status`, `symbol`, `created_at` and `signal_id` only; none on
`strategy` or `updated_at`, the columns both governor queries filter on besides `status`. The query plan was not
examined. Evidence: `core/schema.sql` L257 to L268; `capital/strategy_governor.py` L97 to L99, L116 to L119.

### 1.9 Tests and legacy texts (stated expectations and history only)

**P06-S033** — FACT (A19's tests as stated expectations only; not run). `tests/unit/test_fix130_strategy_governor.py`
(274 lines) holds nine tests in one class: the disabled governor never pauses; no history allows trading; a pause when
today's loss is below twice the average; no pause within the threshold; no pause after the cutoff; an already paused
strategy returns True with "paused today" in the reason; an alert on pause with severity "WARNING"; the alert sent
with the required severity and `source_module` "strategy_governor"; the alert body stating both restart branches.
Its seeding helper writes status CLOSED with `gross_pnl` and an `updated_at` equal to `created_at`; no test seeds
`net_pnl`, `exit_time`, CLOSED_MANUAL, a later `updated_at` or a different `lookback_days`. Evidence:
`tests/unit/test_fix130_strategy_governor.py` L59 to L85; test definitions at L90, L100, L110, L128, L145, L161, L180,
L201, L222.

**P06-S034** — HISTORICAL (legacy documents; runtime claims not verified). `docs/audit/ledger_3a_9_5_step1_03aug2026.md`
records that the pause alert "Fired live" on 03-Aug-2026 for two strategies (11:09 and 11:56), that
"`_pause_strategy` writes NO DB row" and that the pauses "exist only in logs", and sets out the restart table that the
interim alert text now states (L350 to L360, L443 to L460, L524 to L527). `docs/audit/rulings_1_2_verification_07aug2026.md`
L277 and `ops_dashboard/docs/G2a_capacity_inventory.md` L143 state 4,433 all-time `REJECTED_STRATEGY_CIRCUIT_BREAKER`
rejections as of 07-Aug-2026. UNKNOWN / NOT ESTABLISHED: whether and how often the governor paused or rejected in
production; no production log or database was examined. Evidence: the cited legacy lines.

<!-- END OF SECTION 1 -->
