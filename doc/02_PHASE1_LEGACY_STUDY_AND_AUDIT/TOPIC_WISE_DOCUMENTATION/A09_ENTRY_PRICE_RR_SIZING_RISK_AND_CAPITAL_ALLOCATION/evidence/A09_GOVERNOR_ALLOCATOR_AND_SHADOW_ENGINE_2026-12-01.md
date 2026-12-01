# A09 evidence: the strategy governor, the performance allocator and the shadow engine (part P06)

**Status:** DRAFT — evidence for the A09 STUDY (Document 04, section 4; Document 07, section 5; D-25); checked by the assembly checker and independently by Claude, 01-Dec-2026; reviewed with the STUDY by ChatGPT, step-5 review passed on 2026-12-01 (Document 04, section 4, step 5); not approved by Rama
**Date:** 2026-12-01
**Revision history:** First version, 2026-12-01: assembled from part P06 of the A09 fieldwork (D-44, working method). The part was written by one read-only helper and checked statement by statement against the baseline by a second read-only helper; where the check corrects or adds, the check governs. 126 statements are carried as written; 2 are carried with the check's correction applied, each marked "(corrected at check)" (P06-S054, P06-S123); the check's 4 omissions are added as P06-S129 to P06-S132, each marked "(added at check)" with the check's omission number (section 8.4); no statement was dropped (the check found none NOT SUPPORTED). The draft's header bullets are carried as section 0 without its working-status bullet; the heading of section 8.3 ("Notes on this draft (for the checker)") is renamed "Method", its statement P06-S128 kept; the words "for the lead" are removed from the heading of section 8.2 and from P06-S083, P06-S107, P06-S115, P06-S125 and P06-S127 (in the two OPEN QUESTIONs on `shadow_trades`, "for the lead and Rama" becomes "for Rama"), wording only. Assembled by a read-only assembly helper on Rama's decision of 01-Dec-2026; to be checked by a second helper and then independently by Claude. Checked by a second helper (A09_ASSEMBLY_CHECK, not kept, D-17) and corrected by Claude in the independent check, 01-Dec-2026 18:43 (IST): P06-S039's evidence lines for `reservation_id = None` are corrected to L2030 and L2389 (L2029 and L2388 are the `start_mono` lines; re-read at the baseline); the references to the P02 and P03 checks in the section 3 preface, P06-S062, P06-S110 and P06-S123 are written as the statements that hold their content; the section 0 note on the context parts and the section 8.4 preface name the parts' evidence files instead of the check files; four facts that the part's check noted on confirmed statements, found in no evidence statement, are added as P06-S133 to P06-S136, each marked "(added at check)". The file holds 136 statements.
**Purpose and scope:** Part P06 of the A09 STUDY fieldwork: `capital/strategy_governor.py` in full (D-44 P3: its configuration, inputs, queries, calculations, decisions and effects; A01 keeps the builder `_build_strategy_governor` and its call site, A01 W-23 unchanged); the governor's call contract on the three admission paths (A06's file, contract only); `capital/performance_allocator.py` in full and the `perf_weights` wiring (never constructed; the weight is always 1.0); `capital/shadow_engine.py` in full and the `shadow_trades` table (A03's schema), with the A09 / A18 question on `shadow_trades` recorded as evidence only and not decided; a fact-only comparison of the governor's, the allocator's and the metrics script's trade populations (groundwork for Open Issue A07-06; nothing inferred); the configuration keys read, with code defaults; the A09 side of the inherited items; the UNKNOWNs; and the points the AUDIT may examine. It classifies nothing and contains no design for the new system.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21; Source Inventory, SRC-10), read on 01-Dec-2026 from the local read-only clone with Read, grep, `git grep` and sed; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json`, none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted. Worked numbers and the Python and SQLite behaviours were re-stated with plain numbers or an in-memory database outside the clone: INTERPRETATION, never runtime evidence. Project records: the algocore_system repository, branch `main`, commit `a4a2c12`, read only (the Decision Register, D-44; the Master System Investigation Index, entries A09 and A18; the approved A01 to A08 records, cited by ID).
**Related documents:** the A09 STUDY (`A09_STUDY_2026-12-01.md`); the Decision Register, D-21, D-25, D-38 and D-44; the Master System Investigation Index, entries A09 and A18; the Topic Completion Register, entry A09; Documents 04, 07 and 08; the approved A01 to A08 RECONCILED TOPIC RECORDS and AUDITs (cited by ID); the Open Issues Register (A07-06); the other A09 evidence files (listed in the STUDY, section 17.2).

## 0. Conventions (from the part's header)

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
- **Context parts:** P01 to P04 as checked (their evidence files `A09_PRICE_DERIVATION_AND_PRICE_MATH_2026-12-01.md`, `A09_POSITION_SIZER_2026-12-01.md`, `A09_RISK_ENGINE_AND_PROCESSOR_CAPS_2026-12-01.md` and `A09_FUND_MANAGER_LIFECYCLE_2026-12-01.md`). Cross-references are by statement ID (for example P02-S136).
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
`config/system_config.yaml` L345; `core/state_store.py` L107 to L113, L215 to L249; `main.py` L865 to L866, L870
to L887, L3786; `signals/signal_processor.py` L2381 to L2382.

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

**P06-S034** — HISTORICAL (legacy documents; runtime claims not verified).
`docs/audit/ledger_3a_9_5_step1_03aug2026.md` records that the pause alert "Fired live" on 03-Aug-2026 for two
strategies (11:09 and 11:56), that "`_pause_strategy` writes NO DB row" and that the pauses "exist only in logs", and
sets out the restart table that the interim alert text now states (L350 to L360, L443 to L460, L524 to L527).
`docs/audit/rulings_1_2_verification_07aug2026.md` L277 and `ops_dashboard/docs/G2a_capacity_inventory.md` L143 state
4,433 all-time `REJECTED_STRATEGY_CIRCUIT_BREAKER` rejections as of 07-Aug-2026. UNKNOWN / NOT ESTABLISHED: whether
and how often the governor paused or rejected in production; no production log or database was examined. Evidence: the
cited legacy lines.

## 2. The governor's call contract (interface only)

The builder and its call site are A01's (W-23; D-44 P3: the owner cells of W-23 stay as written); the three call
sites and what follows a verdict are A06's routing (D-38). This section records only what the governor receives and
returns there, and what a pause causes at the interface.

### 2.1 The builder (`main.py`, A01's)

**P06-S035** — FACT (interface). `_build_strategy_governor(store, app_config, notifier, mode)` imports
`StrategyGovernor`, reads `cfg = getattr(app_config.system, "strategy_circuit_breaker", None)`, returns None when
`cfg is None`, and otherwise calls `effect_telemetry.register_constructed("strategy_governor")` and returns
`StrategyGovernor(store=store, config=cfg, notifier=notifier, logger=get_logger("strategy_governor"), mode=mode)`.
Its only call is the `strategy_governor=` argument of the `SignalProcessor` construction. Evidence: `main.py` L846
to L862, L3618.

**P06-S036** — INTERPRETATION (interface; a point for the AUDIT; A01 W-23 unchanged). `SystemConfig` declares
`strategy_circuit_breaker: StrategyCircuitBreakerConfig = StrategyCircuitBreakerConfig()`, and `load_all` validates
`system_config.yaml` against `SystemConfig`; through the loader the attribute is therefore always an object: the
committed block when present, the schema defaults (enabled true, 2.0, "12:00", 10) when the block is absent, while an
explicit null would fail validation (the field is not optional). The builder's None branch is not reached through
`load_all`. A01 W-23 records that the builder "returns None when `strategy_circuit_breaker` is absent" (MATCH).
Which reading that record carries is A01's; it is noted here only. Evidence: `core/config_loader.py` L1987 to
L1988, L2023, L2420 to L2426, L2441 to L2450, L2457; `main.py` L849 to L851; A01 AUDIT W-23 (table row L532; detail
row L2006).

**P06-S037** — FACT (interface). In the `main.py` build the governor receives: the process's `StateStore` (A03); the
validated `app_config.system.strategy_circuit_breaker`; the `TelegramNotifier` built in `_main_locked` (A14's
class); the logger `get_logger("strategy_governor")`; and `mode_label` = `str(args.mode or "live").upper()`, which
the governor uses only in the alert title. Evidence: `main.py` L2193, L2628, L2645, L846 to L862, L3618;
`capital/strategy_governor.py` L41, L183.

### 2.2 The three call sites (`signals/signal_processor.py`, A06's file)

**P06-S038** — FACT. `SignalProcessor.__init__` takes `strategy_governor=None` (comment "FIX-130 Item 6: intraday
strategy circuit breaker") and keeps it as `_strategy_governor`. There are three calls, each guarded by
`if self._strategy_governor is not None:` and each passing `(strategy_name, now.time())`: L985 to L990 in
`_process_one` (the FCFS path); L2085 to L2093 in `continue_from_gate` (comment "FIX-166 F06: strategy governor check
(mirrors _process_one). Gate-released entries must respect cooldowns and circuit breakers just like direct webhook
entries do."); L2427 to L2430 in `continue_from_retest` (docstring: "Re-checks kill-switch / market-window /
strategy-control / governor"). No other non-test code calls the governor. Evidence: `signals/signal_processor.py`
L191, L235, L985 to L990, L2085 to L2093, L2376 to L2378, L2427 to L2430; `git grep _strategy_governor` (mandatory
exclusions).

**P06-S039** — FACT (contract; the order is A06's). FCFS: the governor is called after the kill switch, the global
window, the signal-age check, the shadow-inning guard, the strategy lookup, strategy control and the per-strategy
window, and before screening (L998). Gate and retest: after the kill switch, the global window, the shadow-inning
guard, the strategy lookup, strategy control and the per-strategy window (no age check), and before the stored or
structure prices are taken. On none of the three paths does a reservation exist when the governor is called:
`reservation_id` starts as None and the reservation calls (L1328, L2158, L2491) come later. Evidence:
`signals/signal_processor.py` L890, L904 to L998, L2030, L2035 to L2094, L2389, L2394 to L2431, L1328, L2158, L2491;
A06 AUDIT EV-19.

**P06-S040** — FACT (A06's routing at the interface). On `(True, reason)` each path raises
`_PipelineReject("STRATEGY_CIRCUIT_BREAKER", pause_reason)`. A06's handler then logs at INFO "... rejected at
STRATEGY_CIRCUIT_BREAKER: <reason>", adds one to `entries_rejected`, writes the signal status
`REJECTED_STRATEGY_CIRCUIT_BREAKER` with the governor's reason as the rejection reason, captures a P2_REJECT evidence
record, releases nothing (no reservation exists yet) and adds one to the per-check tally
`rejected["STRATEGY_CIRCUIT_BREAKER"]`. The status passes the `signals.status` CHECK through its `REJECTED*` pattern.
On `(False, "")` the path continues. Evidence: `signals/signal_processor.py` L94 to L100, L1193 to L1220, L2309 to
L2338, L2594 to L2614; `core/schema.sql` L60 to L70.

**P06-S041** — FACT. A governor verdict leaves no other durable record: no trade row exists yet, no ledger row is
written and no governor table exists; the signal's status and reason (A03's `signals` table) and the evidence record
(A15's recorder) are the only stored traces besides the logs. HISTORICAL: the effect registry lists the governor as
`state: infra` with the note "verdicts persisted as signals.status (covered-existing)" and the constructor reference
"main.py:835 (helper)" (the registry is frozen at 2026-08-01 against `297b587`; at the baseline the builder starts at
L846). Evidence: `signals/signal_processor.py` L1201 to L1211; `config/expected_managers.yaml` L25 to L27, L380.

**P06-S042** — FACT. The processor reads nothing from the governor except the `check()` result; `is_paused()` has no
caller (P06-S009). One A15 reader lists the status `REJECTED_STRATEGY_CIRCUIT_BREAKER`
(`ops_dashboard/backend/readers/db_reader.py` L50; pointer only). Evidence: `git grep` for `_strategy_governor`,
`is_paused(` and `STRATEGY_CIRCUIT_BREAKER` (mandatory exclusions).

**P06-S043** — INTERPRETATION. `check()` absorbs errors of its two queries (P06-S011); its other steps (the
comparisons, the formatting of the reason, the WARNING log, whose `extra` keys do not collide with the standard log
record's attributes, and the notifier call, which is inside its own `try`) raise nothing in normal operation. An
exception that did leave `check()` would reach each path's outer `except Exception` (A06's routing: status
PLACEMENT_FAILED). Evidence: `capital/strategy_governor.py` L57 to L87, L131 to L188; `signals/signal_processor.py`
L1233 to L1238, L2340 to L2345, L2616 to L2620.

**P06-S044** — FACT (owners' records, cited unchanged). The FCFS call is on the path of every dispatched signal that
passes the earlier checks (P06-S039) in the `main.py` build. The gate path is reached only by entries already in the
gate: no route adds a new entry (A07 EG-01; A03 H-50: only rows rehydrated from `gate_state`). The retest path is
built only with the V2 switch; at the committed values nothing is built, and with the switch on `continue_from_retest`
is not reached through the monitor at the baseline wiring (A08 AUDIT L352, the row for A07 SL-06; RT-01). The
processor's own comment calls the two resume dispatch sites "production-unreachable" (A06 PQ-13: a runtime claim,
UNKNOWN as a fact). INTERPRETATION: at the baseline wiring the governor is consulted through the FCFS call; whether
the other two calls ever ran in production is UNKNOWN / NOT ESTABLISHED. Evidence: `signals/signal_processor.py` L212
to L216; A07 AUDIT EG-01; A03 AUDIT H-50; A08 AUDIT L352, RT-01; A06 AUDIT PQ-13.

**P06-S045** — FACT (D-38). The governor is called before the screening call (L998), on A06's side of the hand-over
line that D-38 fixed (reading (b)); the Open Issues entry A06-08 names "A09 (the strategy governor)" among the calls
made before that line whose logic stays with its owner and is studied by it. Evidence: Decision Register D-38; Open
Issues Register A06-08 (Owner and Next action fields); `signals/signal_processor.py` L985 to L998.

**P06-S046** — INTERPRETATION. The verdict rests on the realised P&L at the moment of the check: a strategy whose
open trades would meet the threshold if closed is not paused until they close (P06-S018), and the first check before
the cutoff after the threshold is met makes the pause; later signals of that strategy are then rejected with the
fixed reason (P06-S015). A paused strategy's signals never reach screening, sizing or reservation on any of the three
paths. Evidence: P06-S010, P06-S012, P06-S018, P06-S039; `signals/signal_processor.py` L985 to L998.

## 3. The performance allocator (`capital/performance_allocator.py`) and the `perf_weights` wiring

Part P02 records the sizer's side (P02-S061 to P02-S066, P02-S131, P02-S136, P02-S158, P02-S167): the sizer applies `max(0.0, perf_weight)` and the processor always passes 1.0. This section adds the
allocator itself and the allocator side of the wiring.

### 3.1 Module, data class and constructor

**P06-S047** — FACT. `capital/performance_allocator.py` has 174 lines. Its docstring names "FIX-132 Item 9", states
the purpose "Compute per-strategy position-size multipliers from recent win rates, so outperforming strategies
receive more capital than underperformers", and lists ten "Locked Design Decisions": PA1 "Standalone read-only module;
no state mutations."; PA2 "win_rate = (CLOSED trades with net_pnl > 0) / (total CLOSED trades)."; PA3 "raw_weight =
max(min_weight, min(max_weight, win_rate / avg_win_rate))."; PA4 "Normalized so weights average 1.0 (neutral: same as
equal-weight baseline)."; PA5 "Fallback: < min_history_days days of CLOSED trades for a strategy → weight = 1.0."; PA6
"Global avg_win_rate uses all strategies with sufficient history."; PA7 "Thread-safe: compute_weights() is pure;
cached at session start in main.py."; PA8 "Weights never exceed max_weight, never go below min_weight (after
normaliz.)."; PA9 "ConfigModel: CapitalAllocationConfig in config_loader.py."; PA10 "No DB writes; queries trades
table (CLOSED status, net_pnl column)." Evidence: `capital/performance_allocator.py` L1 to L19.

**P06-S048** — FACT. Imports: `annotations`, `dataclass`, `date` and `timedelta`, and `Any`, `Dict`, `List`,
`Optional`, `Sequence` from `typing`; `Optional` is not used in the file (text search). Evidence:
`capital/performance_allocator.py` L20 to L24.

**P06-S049** — FACT. `_StrategyStats` is a frozen data class with `strategy: str`, `closed_trades: int`, `wins: int`,
`trading_days: int` and `win_rate: float`. Evidence: `capital/performance_allocator.py` L27 to L33.

**P06-S050** — FACT. `PerformanceAllocator.__init__(self, state_store, logger)` takes both arguments without
defaults and keeps them as `_store` and `_log`. The class docstring's usage example builds
`PerformanceAllocator(state_store, logger)`, calls `compute_weights` with lookback 10, history 5, weights 0.5 and 2.0,
and shows `weights == {"momentum_long": 1.3, "mean_reversion_short": 0.7}`, "called once at session start".
INTERPRETATION: the logger must accept `info(..., extra=...)` and `error(..., extra=...)`; a `None` logger would
raise `AttributeError` at the first log call. Evidence: `capital/performance_allocator.py` L36 to L54, L90 to L93,
L118 to L125, L153 to L156.

### 3.2 `compute_weights`

**P06-S051** — FACT. `compute_weights(strategy_names, lookback_days=10, min_history_days=5, min_weight=0.5,
max_weight=2.0) -> Dict[str, float]`: (1) no names: `{}`; (2) `today = date.today()`,
`since = (today − timedelta(days=lookback_days)).isoformat()`; (3) `stats = self._fetch_stats(list(strategy_names),
since)`; (4) for each name, no stats, or `trading_days < min_history_days`, or `closed_trades == 0`: raw weight 1.0
(comment "PA5 fallback"); otherwise the stats go to `sufficient`; (5) if `sufficient` is empty: INFO
"performance_allocator.equal_weights" with `extra` `reason` "no_sufficient_history" and the names, and return 1.0 for
every name; (6) `avg_win_rate` = the mean win rate of `sufficient`, replaced by 0.5 when `<= 0.0` (comment "avoid
division by zero; fallback to 50%"); (7) each sufficient strategy's raw weight `max(min_weight, min(max_weight,
win_rate / avg_win_rate))`; (8) `mean_w` = the mean of all raw weights, fallbacks included; normalised weight
`w / mean_w`, or 1.0 each if `mean_w <= 0`; (9) re-clamp to `[min_weight, max_weight]` (comment "PA8"); (10) INFO
"performance_allocator.weights_computed" with `lookback_days`, `avg_win_rate` (3 places) and the weights (3 places);
return the re-clamped dict, keyed by every name passed. Evidence: `capital/performance_allocator.py` L56 to L126.

**P06-S052** — FACT. The date comes from `datetime.date.today()`, the process's local calendar date, while the time
authority's docstring says `now_ist()` "is the ONLY function any module should call to get the current time. No
datetime.now() elsewhere." and the governor uses `today_ist()`. INTERPRETATION: if the process's local time zone is
not IST, `since` can be one day off the IST date around midnight; the production host's time zone is UNKNOWN / NOT
ESTABLISHED. Evidence: `capital/performance_allocator.py` L73 to L74; `core/time_authority.py` L94 to L99, L107 to
L109; `capital/strategy_governor.py` L92 to L93.

**P06-S053** — INTERPRETATION (arithmetic). The PA5 fallback weight 1.0 enters the normalisation, so whenever at least
one strategy has sufficient history a fallback strategy ends at `1 / mean_w` (then clamped), not at 1.0, and after
the re-clamp the mean is not always 1.0. Example: A with 9 wins of 10 and B with 1 of 10 (both with enough trading
days), C without enough history: `avg_win_rate` 0.5; raw A 1.8, B 0.2 raised to 0.5, C 1.0; `mean_w` 1.1; normalised
A 1.636, B 0.455 raised again to 0.5, C 0.909; final mean 1.015. PA4 ("average 1.0") and PA5 ("weight = 1.0") do not
hold as stated in such a case. Evidence: `capital/performance_allocator.py` L12 to L13, L84, L104 to L116;
arithmetic.

**P06-S054** — INTERPRETATION (arithmetic). (corrected at check) With exactly one strategy with sufficient history,
`avg_win_rate` is its own win rate (L97), and its raw weight is 1.0 when that rate is above zero; when the rate is
zero, `avg_win_rate` 0.0 is replaced by 0.5 (L98-99), so its raw weight is max(0.5, min(2.0, 0.0 / 0.5)) = 0.5 (L102).
When every sufficient strategy has zero wins, `avg_win_rate` becomes 0.5 and each raw weight is the floor 0.5;
normalisation then turns them back to 1.0 if no fallback strategy is present (0.5 / 0.5), or, with one fallback
strategy beside two such strategies, to 0.75, 0.75 and 1.5 for the fallback (raw 0.5, 0.5 and 1.0; `mean_w` 2/3). A
single sufficient strategy at zero wins beside one fallback strategy gives `mean_w` = (0.5 + 1.0) / 2 = 0.75 and final
weights 0.5 / 0.75 = 0.667 and 1.0 / 0.75 = 1.333 (L105-116, inside the clamp), so it is weighted apart from the
fallback strategies. The weighting separates strategies only among two or more with sufficient history when their win
rates are above zero. All of this is unreachable at the baseline (P06-S061). Evidence: `capital/performance_allocator.py`
L83-86, L96 to L116; arithmetic.

**P06-S055** — INTERPRETATION. No parameter is checked: with `min_weight` above `max_weight` every re-clamped weight
equals `min_weight` (1.5 and 1.2 give 1.5 for all, except the all-fallback return of 1.0); a `min_history_days` of 0
or below makes every strategy with a closed trade sufficient; a negative `lookback_days` puts `since` in the future, so
no row is read and every strategy falls back. Evidence: `capital/performance_allocator.py` L56 to L63, L83, L102,
L113 to L116; arithmetic.

**P06-S056** — FACT. The module writes nothing (no INSERT, UPDATE or DELETE), keeps no state between calls other than
the store and the logger, and has no cache; PA7's "cached at session start in main.py" has no counterpart in
`main.py`, which never mentions the module. Evidence: `capital/performance_allocator.py` (whole file); `git grep
performance_allocator main.py`.

### 3.3 `_fetch_stats`

**P06-S057** — FACT. The query: `SELECT strategy, COUNT(*) AS closed_trades, SUM(CASE WHEN net_pnl > 0 THEN 1 ELSE 0
END) AS wins, COUNT(DISTINCT DATE(exit_time)) AS trading_days FROM trades WHERE status IN ('CLOSED', 'CLOSED_MANUAL')
AND net_pnl IS NOT NULL AND DATE(created_at) >= ? AND strategy IN (<one ? per name>) GROUP BY strategy`, with the
parameters `(since, *strategy_names)`. Any exception: ERROR "performance_allocator.fetch_failed" with `extra`
`error`, and `{}` is returned. Each row is turned into a dict; the three counts become `int` (None as 0) and
`win_rate = wins / closed` (0.0 when `closed` is 0). Evidence: `capital/performance_allocator.py` L130 to L174.

**P06-S058** — INTERPRETATION (SQLite behaviour checked). The population is the strategy's trades in a closed status
with a non-NULL `net_pnl` whose row was created on or after `since`, with no upper bound (trades created on the day of
the call count too). A win is `net_pnl > 0` (zero is not a win). Trading days are distinct dates of `exit_time`.
`DATE()` turns the "+05:30" text into the UTC date, so an `exit_time` or `created_at` before 05:30 IST falls on the
previous date (A03 R-12, latent at the documented hours); a NULL `exit_time` adds no day although its trade is
counted in `closed_trades`. The window is keyed on the entry row's creation, the history test on exit dates.
Evidence: `capital/performance_allocator.py` L139 to L148; `core/schema.sql` L140, L142; A03 AUDIT R-12.

**P06-S059** — INTERPRETATION. On a read failure the method logs the ERROR line and returns `{}`; every strategy then
falls back and `compute_weights` also logs "performance_allocator.equal_weights" with the reason
"no_sufficient_history", so that INFO line names a lack of history for what was a read failure. Evidence:
`capital/performance_allocator.py` L83 to L94, L152 to L157.

**P06-S060** — FACT (docstring against code). PA2 and PA10 name CLOSED only, while the query also counts
CLOSED_MANUAL; PA9 names a `CapitalAllocationConfig` in `config_loader.py`, which does not exist (the docstring is its
only occurrence in the repository); PA7 calls `compute_weights()` "pure", while it reads the database and writes log
lines. Evidence: `capital/performance_allocator.py` L10, L15, L17, L18, L144; `git grep CapitalAllocationConfig`
(mandatory exclusions).

### 3.4 Wiring: never constructed; the weight is always 1.0

**P06-S061** — FACT. No non-test code constructs `PerformanceAllocator`, imports `capital.performance_allocator` or
calls `compute_weights`. `git grep` for `PerformanceAllocator`, `performance_allocator` and `compute_weights`
(mandatory exclusions) finds, outside the module itself (the class at L36, the docstring example at L41 to L42, its
log names): a comment in `capital/position_sizer.py` L561 to L564 (P02-S062); the YAML comment
`config/system_config.yaml` L241; a file list, `core/evidence_artefact_manifest.txt` L30 (A15's evidence contract);
an A15 dashboard note `ops_dashboard/backend/services/capacity.py` L275 ("applied per-trade at sizing
(PerformanceAllocator in-process)"); legacy documents under `docs/`; and tests. `capital/__init__.py` is empty (0
bytes), and the auditor's `importlib` registry imports only `capital.position_sizer` and `capital.fund_manager`.
No test constructs the class or calls `compute_weights` either; the allocator has no unit test. Evidence: the `git
grep` searches; `capital/__init__.py`; `core/config_auditor.py` L175 to L180, L620 to L626.

**P06-S062** — FACT (P02-S136; restated from the allocator side). `perf_weights` reaches
the processor as an empty dict: the parameter `perf_weights: Optional[Dict[str, float]] = None` (L192) is stored as
`dict(perf_weights or {})` (L236); `main.py` passes no `perf_weights` (L3575 to L3623); the three sizing calls pass
`perf_weight=self._perf_weights.get(strategy_obj.name, 1.0)` (L1120, L2116, L2458), which is 1.0 on every call; no
other non-test code writes `_perf_weights`. Added here: no non-test code produces a weight dict that could be passed
(P06-S061). Evidence: `signals/signal_processor.py` L192, L236, L1120, L2116, L2458; `main.py` L3575 to L3623.

**P06-S063** — FACT. Every non-test reference to the performance weighting, by file: `config/system_config.yaml` L241
to L243 (`dynamic_by_winrate: true  # FIX-133 Item 21: PerformanceAllocator weights applied to sizing`;
`min_multiplier: 0.5`; `max_multiplier: 2.0`); `core/config_loader.py` L476 to L478 (defaults True, 0.5, 2.0; no
validator); `main.py` L2871 (`dynamic_by_winrate` in the INFO line "position_sizing.mode") and L2873 (print "Tier
multiplier: ON (tier weights: ... x perf_weights)"); `core/config_auditor.py` L401 to L413 (`max_multiplier` read as
the performance-weight ceiling) and L448 to L452 (comment "perf_weight is still unwired"); `capital/position_sizer.py`
L545 and L561 to L564 (P02-S061, P02-S062); `signals/signal_processor.py` as in P06-S062; and the dashboard readers
`ops_dashboard/backend/services/capacity.py` L272 to L275 and `ops_dashboard/backend/services/config_view.py` L825 to
L831 (A15's). The allocator's `min_weight` and `max_weight` parameters are fed from nowhere (not from `min_multiplier`
or `max_multiplier`), and its `lookback_days` and `min_history_days` have no configuration key. Evidence: the cited
lines; `git grep` for `dynamic_by_winrate`, `min_multiplier`, `max_multiplier`, `perf_weights` (mandatory exclusions).

**P06-S064** — INTERPRETATION. If the allocator were wired as its docstring describes, its output would be keyed by
strategy name and the processor looks weights up by `strategy_obj.name`; the sizer raises a negative weight to 0
(`max(0.0, perf_weight)`) and caps the tiered quantity at twice the base quantity (P02-S061, P02-S063), and the
allocator's own clamp would bound the weight to `[min_weight, max_weight]`. None of this runs at the baseline
(P06-S061, P06-S062); it is recorded only to show the contract the two sides would share. Evidence:
`capital/performance_allocator.py` L113 to L116, L126; `signals/signal_processor.py` L1120;
`capital/position_sizer.py` L545, L605.

**P06-S065** — FACT (A19's test as a stated expectation; not run) and HISTORICAL.
`test_perf_weight_is_never_wired_in_production` asserts that the wired processor's `_perf_weights` is `{}`, that no
non-test `*.py` file (tests, `ops_dashboard` and the module itself excluded) contains `PerformanceAllocator(`, and
that `main.py` contains no `perf_weights=`; its module docstring states "empirically: perf_weight_applied = 1.0 on 298
of 298 sized production trades" (HISTORICAL; not verified). The legacy decision file
`docs/decisions/06_performance_allocator.md` lists "wire it, or leave `perf_weight ≡ 1.0`" as "OPEN — Rama's call"
(HISTORICAL; a legacy record, not a project decision). Evidence:
`tests/integration/test_q9_sizing_floors_caps_wired.py` L60 to L70, L874 to L912;
`docs/decisions/06_performance_allocator.md` L1 to L3; `docs/decisions/00_INDEX.md` L16.

## 4. The shadow engine (`capital/shadow_engine.py`) and `shadow_trades`

### 4.1 Module and docstring

**P06-S066** — FACT and HISTORICAL. `capital/shadow_engine.py` has 271 lines. Its docstring names "FIX-135 Item 41"
and states: Purpose: "Shadow paper engine that runs in parallel with live trading. Receives same signals as the live
engine, simulates fills at the signal trigger price, and stores shadow trades in DB for regret analysis (live vs
shadow comparison at EOD). Does NOT place real orders. Does NOT affect capital allocation. Only active when mode=LIVE
(no shadow in paper mode)." Design: "Injected into signal_processor via set_shadow_engine()."; "Called after live
pipeline completes (success or reject)."; "Simulates: entry at trigger_price, SL/TGT from strategy config."; "Exit
simulated at EOD or when SL/TGT would have been hit (checked via on_tick from live feed)."; "Results stored in
shadow_trades table for daily report comparison." HISTORICAL: dated 31-May-2026 by the earlier records (A05 XC-06 and
A06 EV-10 cite commit `25c4a77`). Evidence: `capital/shadow_engine.py` L1 to L20; A05 AUDIT XC-06; A06 AUDIT EV-10.

**P06-S067** — FACT. Imports: `annotations`, `logging`, `math`, `threading`, `uuid`, `Dict`, `Optional`, and `now_ist`
from `core.time_authority`; `math` is not used in the file (text search). Evidence: `capital/shadow_engine.py` L21 to
L29.

### 4.2 `ShadowTrade`

**P06-S068** — FACT. `ShadowTrade` declares 17 `__slots__`: `shadow_trade_id`, `date`, `signal_id`, `symbol`,
`strategy`, `direction`, `entry_price`, `qty`, `sys_sl`, `sys_tgt`, `live_trade_id`, `live_status`, `created_at`,
`simulated_exit_price`, `simulated_exit_reason`, `simulated_pnl`, `closed`. Its keyword-only constructor takes
`signal_id`, `symbol`, `strategy`, `direction`, `entry_price`, `qty`, `sys_sl`, `sys_tgt`, `live_trade_id=None`,
`live_status="UNKNOWN"` and `date=None`, and sets `shadow_trade_id = str(uuid.uuid4())`,
`date = date or now_ist().strftime("%Y-%m-%d")` (the IST date), `created_at = now_ist().isoformat()`, the three
simulated fields None and `closed = False`. No value is checked. Evidence: `capital/shadow_engine.py` L32 to L65.

### 4.3 `ShadowEngine`

**P06-S069** — FACT. `ShadowEngine.__init__(self, state_store, logger=None, enabled=True)` keeps `_store`,
`_log = logger or logging.getLogger("shadow_engine")`, `_enabled`, `_active: Dict[str, ShadowTrade] = {}`,
`_token_map: Dict[int, str] = {}` and `_lock = threading.Lock()`. `set_token_map(token_map)` replaces the map without
the lock; `active_count` returns `len(self._active)` without the lock, closed trades included. Evidence:
`capital/shadow_engine.py` L68 to L89.

**P06-S070** — FACT. The class has no mode parameter and no mode test; its only switch is `enabled` (default True).
INTERPRETATION: the docstring's "Only active when mode=LIVE (no shadow in paper mode)" would have to be enforced by
the code that builds it, and no such code exists (P06-S080). Evidence: `capital/shadow_engine.py` L11, L71 to L79,
L109, L144, L169.

**P06-S071** — FACT. `record_shadow_trade(*, signal_id, symbol, strategy, direction, entry_price, qty, sys_sl,
sys_tgt, live_trade_id=None, live_status="TRADED") -> Optional[str]` returns None when disabled; otherwise builds a
`ShadowTrade`, adds it to `_active` under the lock, calls `_persist_shadow_trade` outside the lock, logs INFO
"shadow_engine.trade_recorded" with `extra` `shadow_trade_id`, `symbol`, `direction`, `entry_price` and
`live_trade_id`, and returns the id. Its `live_status` default is "TRADED", while `ShadowTrade`'s default and the
table's default are "UNKNOWN" (A03 H-10 item 3). The entry price, quantity, stop and target are taken as given:
nothing in the class derives them from a trigger price or a strategy's configuration, so the docstring's "simulates
fills at the signal trigger price" and "SL/TGT from strategy config" would be the caller's choices. Evidence:
`capital/shadow_engine.py` L5 to L8, L16, L46, L91 to L140; `core/schema.sql` L969.

**P06-S072** — FACT. `on_tick(tick)` returns when disabled; reads `token = tick.get("instrument_token")` and `ltp =
tick.get("last_price", 0.0)`; returns when `token is None or ltp <= 0`; maps `symbol = self._token_map.get(token)` and
returns when there is none; then, under the lock, tests every active trade that is not closed and has that symbol with
`_check_sl_tgt(st, ltp)`, and closes each hit with `_close_shadow_trade(sid, ltp, reason)`, still under the lock.
INTERPRETATION (Python behaviour): a tick whose `last_price` is present but None raises `TypeError` at `ltp <= 0`,
which nothing in the method catches; with the default empty token map every tick returns at the lookup, so
`set_token_map` must be called before any tick can act. Evidence: `capital/shadow_engine.py` L81, L84 to L85, L142 to
L165.

**P06-S073** — FACT. `_check_sl_tgt(st, ltp)`: for direction "LONG", `ltp <= sys_sl` gives "SL_HIT", otherwise
`ltp >= sys_tgt` gives "TGT_HIT"; every other direction is treated as short: `ltp >= sys_sl` gives "SL_HIT",
otherwise `ltp <= sys_tgt` gives "TGT_HIT"; otherwise None. INTERPRETATION: a direction written "BUY" instead of
"LONG" would be simulated as a short; the stop is tested before the target; one last-traded price per tick is used,
with no high or low. Evidence: `capital/shadow_engine.py` L191 to L202; `core/schema.sql` L963 (`direction` comment
"LONG | SHORT").

**P06-S074** — FACT. `close_all_eod(eod_price_map=None)` returns 0 when disabled; otherwise, under the lock, closes
every active trade that is not closed at `(eod_price_map or {}).get(st.symbol, st.entry_price)` with reason "EOD",
and returns the count. INTERPRETATION: a symbol absent from the map closes at its own entry price, so its simulated
result is exactly zero. HISTORICAL (another component, cited for comparison only): the `shadow_tracker` block's
comment (A11's component) records that its EOD close "falls back to entry_price when _last_price was never
tick-populated" and gave `exit_price == entry_price` on 130 of 130 EOD innings; nothing comparable is recorded for
the shadow engine, which wrote no row (P06-S080, P06-S084). Evidence: `capital/shadow_engine.py` L167 to L180;
`config/system_config.yaml` L492 to L503.

**P06-S075** — FACT. `get_daily_summary(date=None)` uses `date or now_ist().strftime("%Y-%m-%d")`, runs
`SELECT * FROM shadow_trades WHERE date = ? ORDER BY created_at` and returns the rows as dicts; it has no `try`, so a
read error goes to its caller. Evidence: `capital/shadow_engine.py` L182 to L189.

**P06-S076** — FACT. `_close_shadow_trade(shadow_trade_id, exit_price, reason)` returns when the id is unknown or
already closed; otherwise sets `closed`, the exit price and reason, and `simulated_pnl = (exit_price − entry_price) ×
qty` for "LONG" or `(entry_price − exit_price) × qty` for any other direction; then calls `_update_shadow_trade_exit`
and logs INFO "shadow_engine.trade_closed" with `shadow_trade_id`, `symbol`, `reason` and `pnl`. INTERPRETATION: the
simulated result is gross (no charges, no slippage); both callers hold `_lock`, so the database write runs under the
lock; nothing ever removes an entry from `_active`, so the dict grows for the life of the object. Evidence:
`capital/shadow_engine.py` L155 to L165, L172 to L179, L204 to L229.

**P06-S077** — FACT. `_persist_shadow_trade(st)` runs, inside `self._store.transaction()`, `INSERT INTO shadow_trades
(shadow_trade_id, date, signal_id, symbol, strategy, direction, entry_price, qty, sys_sl, sys_tgt, live_trade_id,
live_status, created_at) VALUES (` thirteen placeholders `)`; any exception is logged as ERROR
"shadow_engine.persist_failed: %s" and dropped. `_update_shadow_trade_exit(st)` runs, inside a transaction,
`UPDATE shadow_trades SET simulated_exit_price = ?, simulated_exit_reason = ?, simulated_pnl = ? WHERE
shadow_trade_id = ?`; any exception is logged as ERROR "shadow_engine.update_exit_failed: %s" and dropped; the number
of rows changed is not checked. Evidence: `capital/shadow_engine.py` L231 to L271; `core/state_store.py` L505 to L544
(`transaction`: BEGIN IMMEDIATE, COMMIT, ROLLBACK on error).

**P06-S078** — INTERPRETATION (store and SQLite behaviour). Every store connection runs `PRAGMA foreign_keys = ON`,
and `shadow_trades` declares foreign keys to `signals(signal_id)` and `trades(trade_id)`. An INSERT whose `signal_id`
has no `signals` row, or whose non-NULL `live_trade_id` has no `trades` row, therefore fails and is only logged, while
the trade stays in `_active`; its later exit UPDATE then changes no row, silently. A NULL `live_trade_id` is
accepted. The NOT NULL columns that a caller fills (`signal_id`, `symbol`, `strategy`, `direction`, `entry_price`,
`qty`, `sys_sl`, `sys_tgt`) reject a None in the same way (an explicit NULL is refused even for `qty`, whose DEFAULT 0
applies only when the column is left out); `date` and `created_at` are always set by the class. Checked in an
in-memory SQLite database opened as the store opens its connections. The test fixture seeds parent rows for this
reason (P06-S081). Evidence:
`core/state_store.py` L107 to L113; `core/schema.sql` L957 to L979; `capital/shadow_engine.py` L125 to L128, L249 to
L250, L270 to L271.

### 4.4 The table, the missing wiring and the tests

**P06-S079** — FACT (A03's schema, read at the interface). `shadow_trades` ("TABLE 25: shadow_trades (v21 / FIX-135
Item 41)"; "Shadow paper engine: simulated trades run in parallel with live. Entry at signal trigger price; exit at
SL/TGT/EOD simulation. Used for regret analysis in daily report.") has 16 columns: `shadow_trade_id TEXT PRIMARY KEY`,
`date TEXT NOT NULL`, `signal_id TEXT NOT NULL`, `symbol`, `strategy` and `direction` (`TEXT NOT NULL`),
`entry_price REAL NOT NULL`, `qty INTEGER NOT NULL DEFAULT 0`, `sys_sl` and `sys_tgt` (`REAL NOT NULL`),
`live_trade_id TEXT` ("FK to trades.trade_id (nullable if live rejected)"), `live_status TEXT DEFAULT 'UNKNOWN'`
("TRADED | REJECTED | CANCELLED"), `simulated_exit_price REAL`, `simulated_exit_reason TEXT` ("SL_HIT | TGT_HIT |
EOD"), `simulated_pnl REAL`, `created_at TEXT NOT NULL`; foreign keys on `signal_id` and `live_trade_id` (added at
v26, "O1"); indexes on `date` and `signal_id`; no CHECK on any column. The engine's INSERT fills 13 columns; the three
simulated columns are filled only by its UPDATE. Evidence: `core/schema.sql` L951 to L985, L1638, L1645 to L1649.

**P06-S080** — FACT. No non-test code constructs `ShadowEngine` or imports `capital.shadow_engine`, and no
`set_shadow_engine` method or call exists anywhere: the docstring line L14 is the only occurrence of that name in the
repository, tests and documents included. `main.py` never mentions the module; its tick dispatcher calls
`candle_store.on_tick` and `shadow_tracker.on_tick` only; `SignalProcessor` has no shadow-engine parameter or
attribute. The other non-test references to `shadow_trades` are `scripts/eod_cleanup.py` L192 to L204 and L255 to L266
(rows deleted as children of pruned `signals` rows), `scripts/backup_restore_drill.py` L66 (a table list),
`core/migrations.py` L40 and L117 to L118 (the v26 table-rebuild list), the schema itself and legacy documents; the
module file is also listed in `core/evidence_artefact_manifest.txt` L33 (a file list). No report reads the table.
INTERPRETATION: in the `main.py` build nothing can write a row to `shadow_trades`; the only code that removes rows is
the cleanup's child delete. Evidence: `git grep` for `ShadowEngine`, `shadow_engine`, `set_shadow_engine`,
`shadow_trades` (mandatory exclusions); `main.py` L2963 to L2971, L3575 to L3623; A03 AUDIT H-49; A06 AUDIT EV-10;
A05 AUDIT XC-06.

**P06-S081** — FACT (A19's tests as stated expectations only; not run). `tests/unit/test_fix135_shadow_engine.py`
(279 lines) builds the engine directly (the only constructions of the class in the repository) and holds 17 tests in
four classes: recording (4), tick simulation (7), EOD close (4) and daily summary (2). They expect, among other
things, the row's `date` to equal `today_ist()`, a "REJECTED" `live_status` when passed, stop and target hits for LONG
and SHORT with the gross result `(exit − entry) × qty` for LONG and `(entry − exit) × qty` for SHORT, an unknown token
to be ignored, EOD closes with and without a price map, no second close, and the summary by date. Its fixture seeds
`signals` and `trades` parent rows because of the v26 foreign keys, with the comment "in production the signal/trade
always exist". Evidence: `tests/unit/test_fix135_shadow_engine.py` L11, L14 to L50, L54 to L279.

### 4.5 The A09 / A18 question on `shadow_trades` (evidence only; not decided)

**P06-S082** — FACT (records, cited unchanged). The index gives `capital/shadow_engine.py` to A09 (entry A09, Paths)
and gives A18 "the S&R shadow and the portfolio allocation extensions", with the paths `regime/`, `v3_chain/` and
`allocation/` and the integration points in `capital/` ("the owners of those integration call sites remain A01, A06,
A07 and A09"); its coverage table row 9, "Risk and capital allocation", names "A09, A18". A03 H-49's owner field is
"A09 or A18 (index question); part R (point 62, unconstructed classes); A03 (table)", and A03's hand-off table lists
under "A09 or A18" the never-constructed `shadow_trades` writer and reader class (H-49), its default 'UNKNOWN' (H-10
item 3) and the `fm_ledger` retention point (H-04). A05 XC-06, A06 EV-10 and the Open Issues entry A05-55 name A09
for the shadow engine. Evidence: Master System Investigation Index L129, L218 to L219, L253; A03 AUDIT L1017 to L1029
(H-49), L1092; A05 AUDIT XC-06 (Owner); A06 AUDIT EV-10 (Owner); Open Issues Register A05-55 (Owner).

**P06-S083** — FACT (code evidence bearing on the question; no reading adopted). The only writer and reader of
`shadow_trades` is the class in `capital/shadow_engine.py`. None of the A18 paths (`regime/`, `v3_chain/`,
`allocation/`) refers to `shadow_trades` or the shadow engine (`git grep`: no match). The A18 portfolio allocator's
"shadow" mode persists its regret summary "as a JSONL row" to `regret_log_path`, not to `shadow_trades`. HISTORICAL:
the regime work's legacy investigation names `shadow_trades` only as a "precedent" if a database table were later
preferred, and chose JSONL. The shadow engine's docstring ties its rows to "regret analysis (live vs shadow comparison
at EOD)" in "the daily report", which reads nothing from the table (P06-S080). OPEN QUESTION (A03 H-49, unchanged; for
Rama, not decided here): whether the shadow engine and `shadow_trades` are recorded under A09 or A18.
Evidence: `allocation/models.py` L68 to L70; `allocation/portfolio_allocator.py` L276 to L283;
`docs/audit/regime_phase1_investigation_18jul2026.md` L260 to L269; `git grep` for `shadow_trades`, `shadow_engine`
and `ShadowEngine` in `allocation/`, `regime/` and `v3_chain/`.

**P06-S084** — HISTORICAL (legacy documents; not verified). Legacy documents report the table empty:
`docs/audit/mk3_fk_enforcement_25jul2026.md` L105 ("shadow_trades rows=0", read on 25-Jul-2026 "against a
byte-identical copy of the live VM databases", L7 to L12), `docs/audit/fixes_15jul2026.md` L56 (0 before and after a
prune) and `docs/decisions/DESIGN_09_prune_retention.md` L103 ("empty"). UNKNOWN / NOT ESTABLISHED: the table's
production contents, and whether any deployed variant ever built the engine (A05 XC-06 records the latter as UNKNOWN);
no production database was examined. Evidence: the cited legacy lines; A05 AUDIT XC-06.

## 5. The capital-metrics populations compared (facts only; groundwork for A07-06)

`scripts/compute_strategy_metrics.py` is A07's script (A07 SL-08, SL-12; A07-33 cited only); it is read here only to
compare populations. Nothing in this section is a finding, a defect or a classification.

**P06-S085** — FACT (scope). The Open Issues entry A07-06 records Rama's note of 24-Nov-2026, "Capital metrics may
have a bug, but it should consider that too (later we will discuss deeply)", as an OPEN QUESTION handed to A09, with
the resolution "nothing establishes a defect in A09's capital metrics, and its nature is not inferred". The note does
not define "capital metrics", and no meaning is inferred here. This section compares, as facts, how the governor,
the allocator and the metrics script choose trades and which money field each reads. Evidence: Open Issues Register
A07-06; A07 AUDIT SL-12; A07 STUDY P07-S047.

**P06-S086** — FACT. The six queries side by side (G = governor, A = allocator, M = metrics script):

| Aspect | G `_get_today_pnl` | G `_get_avg_daily_loss` | A `_fetch_stats` | M `compute_sharpe` | M `compute_win_rate` | M `_get_active_strategies` |
|---|---|---|---|---|---|---|
| Status set | CLOSED, CLOSED_MANUAL | CLOSED, CLOSED_MANUAL | CLOSED, CLOSED_MANUAL | CLOSED | CLOSED | CLOSED |
| Money field | `SUM(gross_pnl)` | `SUM(gross_pnl)` per date, losing dates only, then `AVG` | wins `net_pnl > 0`; `COUNT(*)` | `SUM(net_pnl)` per date | each `net_pnl` | none |
| NULL money | ignored by `SUM` | ignored; NULL-total dates dropped | rows excluded (`net_pnl IS NOT NULL`) | rows excluded | rows excluded | no condition |
| Day key | `updated_at LIKE 'today%'` | `SUBSTR(updated_at,1,10)` | window `DATE(created_at)`; days `DATE(exit_time)` | `SUBSTR(updated_at,1,10)` | `SUBSTR(updated_at,1,10)` | `SUBSTR(updated_at,1,10)` |
| Window | today | the 10 calendar dates before today | `DATE(created_at) >= today − 10`, no upper bound | run date − 30 to run date (31 dates) | as `compute_sharpe` | `>= run date − 30`, no upper bound |
| Clock | `today_ist()` | `today_ist()` | `date.today()` | `--date` or `today_ist()` | as `compute_sharpe` | as `compute_sharpe` |
| `mode` filter | none | none | none | none | none | none |
| Result | rupees | rupees (negative, or 0.0) | win rate, trading days | Sharpe or None (0.0 at zero spread) | win rate, average P&L, count | strategy names |

Evidence: `capital/strategy_governor.py` L91 to L127; `capital/performance_allocator.py` L56 to L74, L130 to L174;
`scripts/compute_strategy_metrics.py` L35, L60, L70 to L173, L315.

**P06-S087** — FACT. Status sets: the governor and the allocator count CLOSED and CLOSED_MANUAL; the script's three
queries count CLOSED only (A07 SL-12, unchanged). CLOSED_MANUAL is set by the reconciler's check when the broker
position is gone while the local trade is open, partial or exiting ("a manual broker close, an SL-hit not relayed to
the system, or ... a trade left in EXITING by a HARD_KILL / emergency flatten"), with `exit_reason = 'MANUAL'`; the
money fields follow in a second write. Evidence: `capital/strategy_governor.py` L98, L117;
`capital/performance_allocator.py` L144; `scripts/compute_strategy_metrics.py` L95, L140, L168;
`core/state_store.py` L1794 to L1822, L1824 to L1872.

**P06-S088** — FACT. Money fields: the governor sums `gross_pnl`; the allocator and the script read `net_pnl`; on a
row closed by the central close, `net_pnl = gross_pnl − charges` (P06-S024). INTERPRETATION: the governor's figures
leave out charges and the other two include them; a trade with a small gross gain and a net loss adds to a positive
day for the governor and counts as a loss (not a win) for the allocator and the script. Evidence:
`capital/strategy_governor.py` L95, L114, L121; `capital/performance_allocator.py` L141, L145;
`scripts/compute_strategy_metrics.py` L92, L96, L137, L141; `orders/order_manager.py` L613.

**P06-S089** — FACT. NULL money values: the governor's `SUM` ignores a NULL `gross_pnl` (the row adds nothing, and a
date whose total is NULL is left out of the average); the allocator and the script's two metric queries leave out rows
with a NULL `net_pnl`; the script's strategy-set query has no money condition. Between the two writes of a manual or
GTT close, a closed row has NULL money fields unless they were set before (P06-S024). Evidence:
`capital/strategy_governor.py` L95, L121; `capital/performance_allocator.py` L145;
`scripts/compute_strategy_metrics.py` L96, L141, L165 to L172.

**P06-S090** — FACT. Day keys: the governor and the script date a trade by `updated_at`; the allocator windows on
`DATE(created_at)` and counts days on `DATE(exit_time)`. HISTORICAL (another reader in A03's store):
`get_today_closed_pnl` keys on `substr(COALESCE(exit_time, updated_at), 1, 10)`, its docstring (M-K1, "date-key fix
14-Jul") stating that "exit_time is the immutable moment of exit; updated_at is mutable, so a later touch of a closed
row (e.g. a reconciler action days later) must NOT re-attribute its P&L to another day -> prefer exit_time" and that
SQLite `DATE()` "would FIRST normalise a '+05:30'-offset timestamp to UTC". The risk engine's consecutive-loss read
keys on `SUBSTR(exit_time, 1, 10)` (P03-S053). INTERPRETATION: one closed trade can fall on different dates for these
readers when a later write moved its `updated_at` (A03 R-13; A07 SL-13) or when a time falls before 05:30 IST (A03
R-12, the allocator's `DATE()`). Evidence: `capital/strategy_governor.py` L99, L113, L118 to L119;
`capital/performance_allocator.py` L142, L146; `scripts/compute_strategy_metrics.py` L91, L97 to L98, L142 to L143,
L169; `core/state_store.py` L3194 to L3230; A03 AUDIT R-12, R-13; A07 AUDIT SL-13.

**P06-S091** — FACT. Windows: the governor uses today and, for the average, the `lookback_days` (10) calendar dates
before today, losing dates only; the allocator uses entries created since `date.today() − lookback_days` (10 by
default, no configuration key) with no upper bound; the script uses the run date minus `--lookback` (30 by default) up
to the run date inclusive, and a fixed 30-day lower bound without upper bound for its strategy set (A07 P07-S017,
P07-S019). INTERPRETATION: "lookback" names three different spans in the three components. Evidence:
`capital/strategy_governor.py` L109, L118 to L119; `capital/performance_allocator.py` L59, L73 to L74, L146;
`scripts/compute_strategy_metrics.py` L60, L85 to L87, L97 to L98, L131 to L133, L162 to L164, L169.

**P06-S092** — FACT. Clocks: the governor calls `today_ist()`; the script uses `--date` or `today_ist()`; the allocator
uses `date.today()` (P06-S052). Evidence: `capital/strategy_governor.py` L92 to L93, L106 to L108;
`scripts/compute_strategy_metrics.py` L35, L315; `capital/performance_allocator.py` L73.

**P06-S093** — FACT. None of the three filters on `trades.mode`, and all three match `trades.strategy` exactly. The
governor's key is the processor's `strategy_name`, which is also the `strategy` the processor passes to the placer
for the trade row on each path. INTERPRETATION: the three readers see the same strategy's rows only as far as every
writer of `trades.strategy` uses the same names (A10's writer, at the interface). Evidence:
`capital/strategy_governor.py` L97, L116; `capital/performance_allocator.py` L147;
`scripts/compute_strategy_metrics.py` L94, L139, L167; `signals/signal_processor.py` L1455, L2260, L2557;
`orders/order_placer.py` L996 to L1000.

**P06-S094** — FACT. Outputs and consumers: the governor's two figures are used at once inside `check()` and stored
nowhere (P06-S028); the allocator's figures become weights that nothing consumes (P06-S061); the script writes Sharpe,
win rate, average P&L and trade count to `strategy_metrics` (rounded to 4, 4 and 2 places), read by its own demotion
check, which only logs (A07 SL-08). No file under `capital/` refers to `strategy_metrics` (text search; as A07
P07-S047 records). INTERPRETATION: the three components share only the `trades` table, and none consumes another's
result. Evidence: `capital/strategy_governor.py` L67 to L87; `capital/performance_allocator.py` L56 to L126;
`scripts/compute_strategy_metrics.py` L176 to L291; `git grep strategy_metrics -- 'capital/*'` (no match).

**P06-S095** — FACT. When they run: the governor at each check before the cutoff (in practice the FCFS path,
P06-S044); the allocator never in the `main.py` build; the script as a separate process, its docstring saying "Run
by cron at 16:15 IST -- after EOD report and reconciliation", through `_cron_main` with a non-trading-day skip. The
script opens `--db` or `_ROOT / "data_store" / "trading_system.db"`, while `main.py` opens
`Path("data_store/trading_system.db")` relative to its working directory. INTERPRETATION: the two name the same file
when the trading process runs from the repository root, which is A01's and A16's and is not established here.
Evidence: `scripts/compute_strategy_metrics.py` L11, L52 to L54, L308, L335 to L352; `main.py` L2233 to L2237.

**P06-S096** — INTERPRETATION (arithmetic; an illustration of the differences above, no defect inferred). One
strategy, one day, three closed trades with their money fields written: T1 CLOSED, gross −100, charges 20, net −120;
T2 CLOSED_MANUAL, gross −50, charges 10, net −60; T3 CLOSED, gross +15, charges 20, net −5. The governor's day total is
−100 − 50 + 15 = −135 (gross, T2 included). The script's daily total for that date is −120 − 5 = −125 (net, CLOSED
only), with a win rate of 0 of 2. The allocator counts 3 closed trades and 0 wins. Evidence: the queries of P06-S086;
arithmetic.

**P06-S097** — FACT (A07's records, cited unchanged). A07 SL-12 is an ISSUE with the owners "A07 (the script's status
set); A09 (the governor and the allocator); A03 (the status values); A15 (the readers)"; A07-05 (OPEN QUESTION:
whether CLOSED_MANUAL was meant to count in the metrics) and A07-06 (OPEN QUESTION: Rama's suspicion) stay as
recorded; whether CLOSED_MANUAL trades existed in production is UNKNOWN / NOT ESTABLISHED (A07-SU-38). This section
adds A09-side facts only and changes no A07 record. Evidence: A07 AUDIT SL-12; Open Issues Register A07-05, A07-06;
A07 STUDY A07-SU-38.

**P06-S098** — FACT (pointers to other readers of closed-trade results, for the AUDIT's context only). The risk
engine's DAILY_LOSS check reads the fund manager's `daily_realized_pnl`, the sum of `fm_ledger.pnl_delta` for the
date, net of costs (P03-S056); its CONSECUTIVE_LOSSES check reads `recent_trade_pnls` (CLOSED and CLOSED_MANUAL,
`net_pnl IS NOT NULL`, `SUBSTR(exit_time, 1, 10)` equal to today; P03-S053). `get_today_closed_pnl` (net, CLOSED and
CLOSED_MANUAL, `COALESCE(exit_time, updated_at)`) is read by `reports/daily_trade_review.py` L1055,
`scripts/eod_broker_reconcile.py` L268 and `scripts/reconcile_pnl.py` L151 (A15's and A12's files). Other readers of
`strategy_metrics` exist outside `capital/` (`scripts/system_manager.py` L563 to L572,
`scripts/gemini_premarket_brief.py` L113 to L114; A15's scripts by the index's Appendix A). Evidence: P03-S053,
P03-S056; `core/state_store.py` L972 to L1009, L3194 to L3230; the cited callers.

## 6. Configuration keys read by this part, with code defaults

Committed values are from `config/system_config.yaml` at the baseline; schema defaults from `core/config_loader.py`
(A02's loader, interface only). Production values are UNKNOWN / NOT ESTABLISHED for every key (no production file
examined).

**P06-S099** — FACT. Keys and values:

| Key | Reader (file:line) | Code fallback | Schema default | Committed value | Notes |
|---|---|---|---|---|---|
| `strategy_circuit_breaker.enabled` | `capital/strategy_governor.py` L35 (through `main.py` L849, L856 to L862) | True | True (L1841) | true (L733) | read once at construction |
| `strategy_circuit_breaker.loss_multiplier` | `capital/strategy_governor.py` L36 | 2.0 | 2.0 (L1842) | 2.0 (L734) | no bound (P06-S006, P06-S014) |
| `strategy_circuit_breaker.cutoff_time` | `capital/strategy_governor.py` L37 with `_parse_hhmm` L191 to L196 | "12:00"; 12:00 on any parse failure | "12:00" (L1843) | "12:00" (L735) | no format check (P06-S007, P06-S008) |
| `strategy_circuit_breaker.lookback_days` | `capital/strategy_governor.py` L38 | 10 | 10 (L1844) | 10 (L736) | calendar days; no bound (P06-S020) |
| `position_sizing.dynamic_by_winrate` | no A09 reader; `main.py` L2871 (boot log only) | — | True (L476) | true (L241) | A02 K-09 |
| `position_sizing.min_multiplier` | no runtime reader | — | 0.5 (L477) | 0.5 (L242) | A02 K-09; not fed to the allocator's `min_weight` |
| `position_sizing.max_multiplier` | `core/config_auditor.py` L412 (A02's auditor) | — | 2.0 (L478) | 2.0 (L243) | A02 K-09; not fed to the allocator's `max_weight` |

The schema class `StrategyCircuitBreakerConfig` is `extra="forbid"`, so an unknown key under the block fails the
load (A02's loader). Evidence: the cited lines; `core/config_loader.py` L1838 to L1844, L2023.

**P06-S100** — FACT. Values with no configuration key: the allocator's `lookback_days` (10), `min_history_days` (5),
`min_weight` (0.5) and `max_weight` (2.0) are `compute_weights` defaults only; the shadow engine's `enabled` (True)
and logger are constructor defaults only. No key named for the shadow engine exists in the configuration files or the
schema; the `shadow_tracker` block (`enabled: false`, `max_innings`, `alert_per_inning`) belongs to the shadow
tracker (A11's) and is not read by `capital/shadow_engine.py`. None of the three files reads an environment variable.
Evidence: `capital/performance_allocator.py` L56 to L63; `capital/shadow_engine.py` L71 to L79;
`config/system_config.yaml` L492 to L506; text search for `environ` and `getenv` in the three files (no match).

**P06-S101** — INTERPRETATION. Committed values of other topics' keys that bear on the governor's effect (context
only; their owners keep them): with the global entry window `trading_hours.entry_start: "10:00"` to
`entry_end: "15:00"` (A01's `MarketWindows`) and the cutoff "12:00", the governor can create a pause only for checks
from 10:00 to just before 12:00, and only for signals inside the strategy's own entry window (checked just before the
governor; A01's); a paused strategy's signals are rejected by the governor for the rest of the global window, after
which the window check rejects them first. `signal_processor.worker_count: 5` sets how many FCFS checks can run at
once (P06-S030). The per-strategy windows' committed values were not tabulated here. Evidence:
`config/system_config.yaml` L28, L47, L345, L735; `signals/signal_processor.py` L910 to L990.

**P06-S102** — FACT (A02's records, cited unchanged). A02 K-72: the `strategy_circuit_breaker` block (four keys) "all
reach; an invalid time silently becomes 12:00 (no loader validator: part L)", MATCH (4), FACT, owner A09, with the
dashboard's display default False handed to A15. A02 L-12 items 3 and 4: the "HH:MM" format of `cutoff_time` and the
positivity and order of `min_multiplier` and `max_multiplier` are stated but not enforced (ISSUE, owner A02). A02 K-09:
the three performance keys have no behavioural effect (ISSUE; owners include A09 for the sizer and allocator).
Evidence: A02 AUDIT K-72 (row L2339; A15 hand-off row L2383), L-12 (detail rows 3 and 4), K-09.

**P06-S103** — FACT (pointers; other readers of the same keys, not A09's). The A15 dashboard reads
`strategy_circuit_breaker` from the raw YAML for display (`ops_dashboard/backend/services/capacity.py` L120, L255 to
L259; `ops_dashboard/backend/services/audit.py` L73; `ops_dashboard/backend/services/config_view.py` L38, L263) and the
three performance keys (P06-S063). Legacy documents describe the block (`docs/CONFIG_GUIDE.md` L411 to L416: "pause a
strategy if its daily loss > `loss_multiplier`(2×) the avg daily loss; no new pause after `cutoff_time` 12:00"). None
of these changes what the governor receives. Evidence: the cited lines; `git grep strategy_circuit_breaker`
(mandatory exclusions).

## 7. Inherited items: the A09 side (facts only; IDs, owners, classifications, treatments and statuses unchanged)

Each item keeps its record in the earlier topic (D-44: "A09 records its own side only"). The statements named are
this part's facts on the A09 side.

**P06-S104** — FACT. A03 R-13 (UNKNOWN / NOT ESTABLISHED: "the strategy governor's day key is `trades.updated_at`,
which later writes can move"; owners A09, and A03 for the column's use as a clock). A09 side: both governor queries
date a trade by `updated_at` (a `LIKE` prefix for today, `SUBSTR(updated_at, 1, 10)` for the past dates), count
CLOSED and CLOSED_MANUAL and sum `gross_pnl`; the average uses only the losing dates among the 10 calendar dates
before today; a database error fails open, as R-13 states. The schema trigger guards status changes only, so other
columns of a closed row, `updated_at` included, can still be written; which writers do so on a later day is R-13's
and A07 SL-13's open point and is not re-examined here. Another reader in A03's store keys the same kind of total on
`exit_time` and gives its reason in a comment (P06-S090). Statements: P06-S011, P06-S017 to P06-S024, P06-S090.

**P06-S105** — FACT. A03 H-49 (ISSUE: "`shadow_trades` is written and read only by a class never constructed"; owner
"A09 or A18 (index question); part R (point 62, unconstructed classes); A03 (table)"; KNOWN DEFECT not applicable).
A09 side: no non-test construction or import of the class and no `set_shadow_engine` anywhere; the class's INSERT,
UPDATE and SELECT; the table's columns, defaults and foreign keys; the cleanup's child delete; the evidence on the A18
side (no A18 path refers to the table; the portfolio allocator's shadow mode writes JSONL). The ownership question
stays as H-49 records it (OPEN QUESTION; not decided here). Statements: P06-S066, P06-S071, P06-S075 to P06-S084.

**P06-S106** — FACT. A03 H-10 item 3 (`shadow_trades.live_status DEFAULT 'UNKNOWN'` against its comment "TRADED |
REJECTED | CANCELLED"; the writer's default "UNKNOWN" and `record_signal` (sic in the record; the method is
`record_shadow_trade`) default "TRADED"; listed in A03's hand-off table under "A09 or A18"; handed to this part by the
P04 table). A09 side: as recorded: `ShadowTrade` defaults `live_status` to "UNKNOWN" (L46), `record_shadow_trade` to
"TRADED" (L103), the table to 'UNKNOWN' (L969), with no CHECK; the class has no construction site. Statements:
P06-S068, P06-S071, P06-S079, P06-S080.

**P06-S107** — FACT (related; not in the brief's list). A03 R-12 (ISSUE (latent): `DATE()` on
IST-offset text yields the UTC date; owners A12, A09; A03). A09 side: the allocator applies `DATE()` to `created_at`
(the window) and to `exit_time` (the trading-day count); latent at the documented hours; the class is never built.
Statements: P06-S057, P06-S058, P06-S090.

**P06-S108** — FACT. A03 R-15 (withdrawn; pointers only: the shadow engine to H-49, the allocator to A02 K-09).
Nothing is counted; both pointers are covered at P06-S105 and P06-S115. Statements: P06-S061, P06-S080.

**P06-S109** — FACT. A05 XC-06 (ISSUE (minor), with a MATCH part: three consumers documented as fed by the live feed
or its candles that nothing constructs; owner A09 for the shadow engine). A09 side: `on_tick` exists but acts only
after `set_token_map`; nothing builds the engine or sets its map; the dispatcher feeds only the candle store and the
shadow tracker; the injection method named by the docstring does not exist; whether any deployed variant built the
engine is UNKNOWN / NOT ESTABLISHED, as XC-06 records. Statements: P06-S066, P06-S069, P06-S072 to P06-S074,
P06-S080, P06-S084.

**P06-S110** — FACT. A06 EV-10 (ISSUE (minor): collaborators documented but absent or unused; owner includes "A09 (the
shadow engine; the rule and the private names; CD-12)"). A09 side, shadow-engine part: the docstring's injection
through `set_shadow_engine()` and its "Called after live pipeline completes (success or reject)" have no counterpart
in the code (no such method, no call, no construction, no processor attribute). The rule and the private names are
part P03's (P03-S134). Statements: P06-S066, P06-S070, P06-S071, P06-S080.

**P06-S111** — FACT. A07 SL-08 (ISSUE: the metrics script's "demotion" to PAPER_ONLY changes no strategy state and
hands nothing to A09; owners A07, and A09 for "the governor and capital side, which reads nothing from the script;
interface only"). A09 side, checked in A09's files: no file under `capital/` refers to `strategy_metrics`, a Sharpe
value or `PAPER_ONLY`; the governor reads `trades` directly and keeps its pause in memory, writing no strategy state;
the allocator is never constructed and `perf_weights` is never passed. Statements: P06-S028, P06-S061, P06-S062,
P06-S094.

**P06-S112** — FACT. A07 SL-09 (records observation, not counted: the index's Appendix A ("may set a strategy to
PAPER_ONLY") and its entry A07 ("A09 may cite the capital and governor handoff of
`scripts/compute_strategy_metrics.py`") describe behaviour the code does not have; the index is not amended). A09
side, facts only: at the baseline nothing passes from the script to the governor or to any `capital/` module; the
governor's inputs are the `trades` rows of its two queries and its configuration. No reading of the index sentence is
adopted (A07-33 stays OPEN). Statements: P06-S017, P06-S019, P06-S094, P06-S111.

**P06-S113** — FACT. A07 SL-12 (ISSUE: the per-strategy metrics count only CLOSED trades, while A09's governor and
allocator and several store helpers also count CLOSED_MANUAL; owners A07, A09 (the governor and the allocator), A03,
A15). A09 side: confirmed (governor L98 and L117, allocator L144); added as facts: the money field (gross for the
governor, net for the allocator and the script), the day keys, the windows and the clocks also differ (P06-S086);
nothing is classified. Statements: P06-S085 to P06-S098.

**P06-S114** — FACT (Open Issues context, cited unchanged; this part answers none of them). A05-55 (was
`capital/shadow_engine.py` meant to be part of the Live system? Rama answered OPEN on 17-Nov-2026; a Phase 2 input is
recorded; the follow-up on live ticks is not yet asked): P06-S070, P06-S080, P06-S084. A07-02 and A07-03 (what
PAPER_ONLY and the demotion rule were meant to do; A09's governor and capital logic at the interface only): P06-S028,
P06-S094, P06-S111. A07-05 (whether CLOSED_MANUAL was meant to count in the strategy metrics): P06-S087, P06-S113.
A07-06 (Rama's capital-metrics note; destination A09; no defect established): section 5 records facts only
(P06-S085 to P06-S098). A07-33 (how the index's handoff sentence is to be read; A07's records question):
P06-S112. Evidence: Open Issues Register A05-55, A07-02, A07-03, A07-05, A07-06, A07-33.

**P06-S115** — FACT (related records not in the brief's list; unchanged). A02 K-09, allocator
side (P06-S061 to P06-S063; the sizer side is P02-S167); A02 K-72 and L-12 items 3 and 4 (P06-S102); A01 W-23
(MATCH; the builder at the interface, P06-S035 to P06-S037, with the reading of its None branch noted at P06-S036
without change); A06 PQ-20 (the governor receives `now.time()`, P06-S016); D-38 and A06-08 (the governor is called
before the screening call, P06-S045); A07 SL-13 (the script dates trades by `updated_at`; A07's, P06-S090); A07
EG-01, A08 RT-01 and A06 PQ-13 (reachability of the gate and retest call sites, P06-S044); A07 IC-011 and XS-17 (the
owner cells of A01 W-23, A01 S-53 and A04 CS-31; D-44 P3 states that IC-011 is not closed by that decision; nothing
here changes them).

## 8. UNKNOWNs and points for the AUDIT (no classification)

### 8.1 UNKNOWN / NOT ESTABLISHED

**P06-S116** — UNKNOWN / NOT ESTABLISHED. The production-effective values of the keys in section 6; whether, when
and for which strategies the governor paused or rejected in production, and whether its alerts were delivered (the
legacy figures of P06-S034, two pauses on 03-Aug-2026 and 4,433 rejections to 07-Aug-2026, are HISTORICAL and
unverified); whether two checks ever made the same pause twice (P06-S030); whether the trading process ever ran from
one trading day into the next without a restart, which decides whether a pause outlived its day (P06-S028).
Evidence: none examined (no production configuration, log or database in scope).

**P06-S117** — UNKNOWN / NOT ESTABLISHED. Whether closed `trades` rows had their `updated_at` moved on a later day
(A03 R-13; A07 SL-13); whether CLOSED_MANUAL rows existed (A07-SU-38); whether closed rows kept NULL money fields;
whether PAPER and LIVE rows shared the production database; the production host's time zone (the allocator's
`date.today()`, P06-S052); whether the metrics script and the trading process opened the same database file
(P06-S095). Evidence: none examined.

**P06-S118** — UNKNOWN / NOT ESTABLISHED. Whether any deployed variant built `ShadowEngine` or `PerformanceAllocator`
(A05 XC-06 records the former as UNKNOWN); whether `shadow_trades` ever held rows in production (legacy documents say
empty at their dates, P06-S084); whether the gate and retest governor calls ever ran (P06-S044); the change history
of the three files (the clone is shallow; dates come from comments and earlier records). Evidence: as cited;
`git rev-parse --is-shallow-repository` (true).

### 8.2 Points for the AUDIT (not classified)

**P06-S119** — INTERPRETATION (point). The governor's stated lifetime against the code: the docstring's "pauses a
strategy for the rest of the trading day" and "resets on process restart / new day" against a set that is never
cleared and a cutoff that decides both whether a pause may be made and whether a check can still find one after a
restart; the code's own comment records a ruling (D3, 04-Aug-2026) that "the pause should PERSIST" and calls the alert
text "INTERIM WORDING ONLY" (an intent source; HISTORICAL). Statements: P06-S001, P06-S012, P06-S026 to P06-S028.

**P06-S120** — INTERPRETATION (point). The governor's measures: a day keyed on `updated_at` (A03 R-13) while another
reader in the same store keys on `exit_time` and explains why (P06-S090); gross P&L while the risk engine's daily loss,
the allocator and the script use net results (P06-S024, P06-S088, P06-S098); realised results only, so open losses do
not count (P06-S018, P06-S046); the "average daily loss" taken over losing dates only (P06-S013, P06-S021); a lookback
in calendar dates, which a value of 0 or below turns off (P06-S020); no `mode` filter (P06-S018). Neither the
docstring's "cumulative daily P&L" nor the configuration guide's "daily loss > `loss_multiplier`(2×) the avg daily
loss" (P06-S103) says which of these was meant, and no source read for this part states it (the intent-source search
is part P07's).

**P06-S121** — INTERPRETATION (point). The governor's failure and edge handling: any exception in the two queries
fails open, wider than the docstring's "any DB error" (P06-S011); a malformed cutoff becomes 12:00 silently (P06-S008;
A02 K-72 records the same); no bound on the multiplier or the lookback (P06-S006, P06-S014, P06-S020); no lock, so two
simultaneous checks can each make the pause and send an alert (P06-S030); the notifier's result is ignored
(P06-S029); `is_paused()` has no caller (P06-S009).

**P06-S122** — INTERPRETATION (point; A01's to judge). Through `load_all` the builder always receives a configuration
object, so its None branch is not reached, while A01 W-23 records a None return "when `strategy_circuit_breaker` is
absent" (P06-S036). Recorded for A01's reading; W-23 is not changed here.

**P06-S123** — INTERPRETATION (point). (corrected at check) The allocator's text against its code: PA2 and PA10
(CLOSED only) against the query's two statuses; PA4 ("average 1.0") and PA5 ("weight = 1.0") against the
normalisation of fallback weights and the re-clamp (P06-S053); PA7 ("pure", "cached at session start in main.py") and
PA9 (a `CapitalAllocationConfig` that does not exist) (P06-S056, P06-S060); `date.today()` against the time
authority's rule (P06-S052); a read failure logged as "no_sufficient_history" (P06-S059); a single sufficient strategy
weighted 1.0 only when it has at least one win or no fallback strategy is present (with zero wins beside one fallback
strategy it ends at 0.667 and the fallback at 1.333; L97-99, L102, L105-116; P06-S054); no parameter checks
(P06-S055); an unused import (P06-S048). All of it is unreachable at the baseline: the class is never built and the
weight is always 1.0, while `dynamic_by_winrate: true`, the boot print "x perf_weights", the dashboard note "applied
per-trade at sizing (PerformanceAllocator in-process)" and the sizer's M-C6 comment ("performance_allocator clamps
min_weight=0.5") describe it as working (A02 K-09; P06-S061 to P06-S063; P02-S062; P02-S136 (no performance weight reaches the sizer)).

**P06-S124** — INTERPRETATION (point). The shadow engine's text against its code and wiring: "Only active when
mode=LIVE" with no mode test (P06-S070); "Injected into signal_processor via set_shadow_engine()" and "Called after
live pipeline completes" with no such method, call or construction (P06-S080; A06 EV-10, A05 XC-06); "simulates fills
at the signal trigger price" and "SL/TGT from strategy config" with the caller supplying all four values (P06-S071);
"for daily report comparison" with no report reading the table (P06-S080); the three `live_status` defaults (A03 H-10
item 3; P06-S071). Behaviour that would matter only if it were built: the EOD close at the entry price when no price
is given (P06-S074); every direction other than "LONG" simulated as a short (P06-S073); a `TypeError` on a None price
(P06-S072); write errors and foreign-key failures only logged, with the trade kept in memory (P06-S077, P06-S078); the
database write under the lock and an in-memory dict that is never pruned (P06-S076); a gross simulated result
(P06-S076); an unused import (P06-S067).

**P06-S125** — OPEN QUESTION (A03 H-49, unchanged; for Rama). Whether the shadow engine and
`shadow_trades` are recorded under A09 or A18. Evidence for both readings is at P06-S082 and P06-S083; this part
adopts neither.

**P06-S126** — INTERPRETATION (point; groundwork for A07-06, not a finding). The status sets, money fields, day keys,
windows and clocks of the governor, the allocator and the metrics script differ (P06-S086 to P06-S096); the worked
example shows one day valued at −135 by the governor and −125 by the script (P06-S096). Whether any of these
differences is what Rama's note refers to, and whether any is a defect, is for the AUDIT and Rama's discussion
(A07-06, "later we will discuss deeply"); nothing is classified here.

**P06-S127** — FACT (records points; nothing is changed). (a) A03 H-10 item 3 names the method
`record_signal`; the method is `record_shadow_trade` (`capital/shadow_engine.py` L91), and no `record_signal` exists in
the repository's Python files; the record's line L103 is right. (b) The effect registry's constructor reference for the
governor is "main.py:835 (helper)", against L846 at the baseline (the registry is frozen at 2026-08-01; A06 WI-19
records the same kind of older line reference for the receiver's entry, with the owners A01, A02 for the registry
file, A15 for its consumer and A06). Evidence: A03 AUDIT L861; `git grep record_signal -- '*.py'` (no
match); `config/expected_managers.yaml` L380; `main.py` L846.

### 8.3 Method

**P06-S128** — FACT (method). All three files were read in full (196, 174 and 271 lines). Every `git grep` carried the
mandatory exclusions. No legacy file was run, imported, tested or installed; the governor, allocator-guard and
shadow-engine tests were read as stated expectations only. Worked numbers (P06-S008, S014, S020, S021, S053 to S055,
S096) and the SQLite and Python behaviours (P06-S018, S020, S058, S072, S078) were checked with plain Python and an
in-memory SQLite database in a scratch directory outside the legacy clone, re-stating the formulas without importing
legacy code; no file was kept. Not done here, by scope: the writers that can move `updated_at` on a closed row (A03
R-13 and A07 SL-13 own that question); the full intent-source list (part P07); the processor's routing beyond the
contract (A06); the builder's lifecycle (A01). Evidence: `wc -l` of the three files; the method notes in the header.

### 8.4 Statements added at check

The checker's omissions (O-01 to O-04), each added as a new statement numbered after the last.

**P06-S129** — FACT, INTERPRETATION, HISTORICAL. (added at check, O-01) (population; adds to P06-S018 and P06-S104) FACT: neither governor query nor `check()` has an intent,
product or trade-type condition, and `trades` has no such column (`core/schema.sql` L110-255); the queries filter on
`strategy`, `status` and `updated_at` only (`capital/strategy_governor.py` L95-99, L111-122). The module docstring
(L4), the schema class (`core/config_loader.py` L1839) and the committed comment (`config/system_config.yaml` L732)
call it an intraday breaker. Which strategies reach the governor is decided by the strategy-control gate just before
it (A07's; committed `force_intraday_only: false` and `trade_type: BOTH`, `config/system_config.yaml` L142, L149).
INTERPRETATION: the same rule applies to any strategy that passes that gate, delivery-intent included, and a trade
held over several days counts on the date of its closing write (`updated_at`). Whether a delivery strategy traded is
not established here. HISTORICAL: `docs/MASTER_PENDING_01-Aug-2026.md` L1660 (item H4) records the same label
difference (the code is "strategy-agnostic and WILL govern the 3 delivery strategies"; truth not assumed).

**P06-S130** — FACT. (added at check, O-02) (A19's test as a stated expectation; not run; adds to P06-S028 and P06-S033) A second test file constructs the
governor: `tests/crash_test/ct_day3_isolated_batch2.py`, function `ct087` (L269-319), seeds three past dates at −500
each (one trade per date) and three of today's trades at −2,000 (helper L72-84: CLOSED, `gross_pnl` = `net_pnl`,
`updated_at` now), expects a pause at 11:00 (L310), then builds a second governor on the same database (L312) and
expects no pause at 12:01 (L313-318). It thus pins, as expected behaviour, the restart-at-or-after-cutoff branch that
the alert body states (P06-S026). Arithmetic: average −500, threshold −1,000; today −6,000 < −1,000.

**P06-S131** — FACT. (added at check, O-03) (pointer; A15's file; groundwork for A07-06, nothing inferred) `reports/daily_trade_review.py` L1372-1377 states
that its strategies sheet does not use `strategy_metrics` ("thin/derived/CLOSED-only") and counts "win = net_pnl>0,
loss = net_pnl<0 (the system's own definition, `compute_strategy_metrics`)" from `trades`; the same file filters
CLOSED and CLOSED_MANUAL elsewhere (L1452, L2176). This is the legacy reader on which A07 SL-12's basis rests ("a
legacy reader rejects the table for that difference"); recorded as a fact beside P06-S086 to P06-S098.

**P06-S132** — INTERPRETATION. (added at check, O-04) (Python behaviour; adds to P06-S072, P06-S076 and P06-S124; would matter only if the class were built,
P06-S080) A None among the values the class takes as given raises `TypeError`: a None stop or target in
`_check_sl_tgt` (`capital/shadow_engine.py` L192-201), inside `on_tick`'s lock; a None EOD map price, entry price or
quantity in `_close_shadow_trade` (L215-218), after `closed`, the exit price and the reason are already set
(L211-213), so the trade stays closed in memory with no result and no UPDATE; in `close_all_eod` the loop then stops
for the remaining trades and the error reaches the caller (no handler, L167-180). A None entry price or quantity also
fails the INSERT (P06-S078), so such a trade exists only in memory.

Added in the independent check (Claude, 01-Dec-2026): facts that the part's check noted on confirmed statements and that
no evidence statement held, each added as a new statement numbered after the last, marked "(added at check)" and naming
the statement it adds to.

**P06-S133** — INTERPRETATION. (added at check) (the loader side of the cutoff; library behaviour as documented, nothing
run; adds to P06-S008) Through `load_all` a non-string never reaches `_parse_hhmm`: PyYAML resolves an unquoted `12:00`
as the YAML 1.1 base-60 integer 720 (`requirements.txt` L6), and Pydantic does not convert an integer into a `str` field
by default (`requirements.txt` L7; the class sets no `coerce_numbers_to_str`), so such a file fails the load
(`ConfigSchemaError`, `core/config_loader.py` L2506-2514) instead of becoming 12:00.

**P06-S134** — FACT, INTERPRETATION. (added at check) (the strategies' own windows; adds to P06-S101) Fifteen committed
strategy files end their own window at 15:00 and `config/strategies/pb01_breakout_retest.yaml` L73 ends it at 11:00; for
a strategy whose own window closes earlier, the per-strategy check (`signals/signal_processor.py` L977) rejects its
signals first from that time, so "rejected by the governor for the rest of the global window" holds for strategies whose
own window ends at 15:00.

**P06-S135** — FACT. (added at check) (records; A03 AUDIT L1017-1029; adds to P06-S083 and P06-S105) A03 H-49 records
the ownership in its Owner field as "A09 or A18 (index question)" under the classification ISSUE; OPEN QUESTION is this
part's label for that open point only.

**P06-S136** — FACT. (added at check) (the close writers' gross P&L; adds to P06-S024) Both financial close writers set
`gross_pnl` to `net_pnl` when no gross is passed ("a zero-cost close", `core/state_store.py` L1846-1850, L1857,
L2454-2457); the reconciler's manual-close call passes `gross_pnl = pnl_delta + charges` (`orders/order_reconciler.py`
L1396).
