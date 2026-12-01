# A09 P03 — THE RISK ENGINE AND THE PROCESSOR'S CAP AND DIRECTION RULES — DRAFT (helper output, working material)

- **Status:** temporary fieldwork draft for Phase 1 topic A09, part P03 (D-44 working method). Not a project record;
  kept on the temporary branch `wip/a09-fieldwork` only. Written by the P03 DRAFT helper; to be checked statement by
  statement by the P03 checker and then by Claude (the lead). No project decision is made here.
- **Legacy baseline:** `trading-system-prod-snapshot` at commit 970aabf3c78d777d9d34549e021f7c8e756c7bdb (local
  read-only clone; shallow, one commit, so no `git blame` history: dates come from the code's own comments or from
  earlier topics' records and are marked as such).
- **Governing:** Decision Register D-44 (P1, P5 and the working method); Master System Investigation Index, entry A09;
  the approved A01 to A08 RECONCILED TOPIC RECORDS and AUDITs for the inherited items; Document 08 (method); the P03
  brief. Context only (not repeated): part P01 (price derivation) and part P02 (the position sizer), with their CHECK
  files, which govern where they correct a draft statement; statement IDs P01-Sxxx and P02-Sxxx are cited where useful.
- **Scope (P03):** `capital/risk_engine.py` in full (A09's file); in `signals/signal_processor.py` (A06's file) the
  decision content of `_enforce_strategy_position_cap`, `_pipeline_for_intent` and
  `_enforce_one_trade_per_symbol_direction`, and the order cap, direction rule, approval and reservation inside
  `portfolio_lock` on the three paths as the A09 contract (A06 keeps the in-flight counter, the status writes, the
  exception routing and the orchestration); the store reads relied on (A03's contract, interface only); the `main.py`
  construction (A01's file, interface only); the configuration keys read; the inherited items named in the brief
  (facts only, no reclassification).
- **Labels:** FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL (what a legacy comment, docstring or document
  says; its truth is not assumed), KNOWN DEFECT (provisional; not used in this part), OPEN QUESTION. No finding is
  classified here; section 11 lists points for the AUDIT.
- **Values:** "committed value" = the text of a configuration file at the baseline; "code default" = a constructor,
  loader or schema default; "code-effective value" = what the code uses under the `main.py` wiring with the committed
  files; "production-effective value" = UNKNOWN / NOT ESTABLISHED throughout this part (no production configuration,
  log or database examined).
- **Method notes:** read with Read, grep, sed and `git grep` (with the mandatory exclusions of the common brief) only;
  no legacy file was run, imported, tested or installed; no endpoint was contacted. Worked numbers marked "arithmetic"
  were computed by hand from the code's formulas; they are INTERPRETATION, never runtime evidence. Test files were not
  examined. Line references are repository-relative at the baseline (Lx or Lx to Ly).
- **Boundaries kept (D-44):** A06 keeps `signal_processor` orchestration, the in-flight counter, the status writes,
  the throttle, the kill-switch and shutdown checks and the exception routing (P1); the callers' sequencing stays with
  their topic (P5); A13 keeps the kill-switch implementation; A03 keeps the SQL and schema; earlier topics' IDs, owners,
  classifications, treatments and statuses are unchanged; A06-09 stays OPEN (P2). No V2 design, no recommendation.
- **Started:** 01-Dec-2026 13:19 IST.

---

## 1. ApprovalResult and the constructor

### 1.1 Module, imports and the loss threshold

**P03-S001** — FACT. `capital/risk_engine.py` has 839 lines at the baseline. Its module docstring states the purpose
"Portfolio-level pre-trade approval gate. Validates a proposed trade against ALL portfolio limits in one atomic check.
Returns approve/reject with reason. No state mutation. No side effects. Pure decision function.", lists the locked
design decisions RE1 to RE12, RE14 and RE16 to RE18 (RE13 and RE15 are not in the list; RE13 labels the `risk:` block
of the configuration and the loader's `RiskConfig`, RE15 the store's "Risk engine query helpers" section), and lists
five things the module "does NOT do" (reserve or release capital, place orders, monitor open positions, track
unrealized P&L, write to the state store or emit events). Evidence: `capital/risk_engine.py` L1 to L56;
`config/system_config.yaml` L261; `core/config_loader.py` L749 to L787 (RE13 comments); `core/state_store.py` L614.

**P03-S002** — FACT. Imports: `logging`; `dataclass`; `datetime` from `datetime`; `Callable`, `List`, `Optional`,
`TYPE_CHECKING`; `handle` from `core.effect_telemetry` (as `_effect_handle`); `now_ist` from `core.time_authority`;
under `TYPE_CHECKING` only, `FundManager`, `CapitalSnapshot`, `SizingResult` and `StateStore`. `datetime` is imported
and not used (its only occurrence is the import line). RE14 says the module imports "stdlib, core.logger,
core.exceptions, capital.fund_manager (type), capital.position_sizer (type), core.state_store (for queries)"; the code
imports neither `core.logger` nor `core.exceptions`, imports `core.effect_telemetry` and `core.time_authority` instead,
and imports the store only for typing. INTERPRETATION: RE14's import list does not describe the current imports.
Evidence: `capital/risk_engine.py` L34 to L36, L57 to L70 (text search for `datetime`: L61 only).

**P03-S003** — FACT. `_LOSS_THRESHOLD = -1e-6`, with the comment "Threshold for 'net loss' per RE10 audit fix.
net_pnl >= -1e-6 is treated as breakeven, not a loss." It is read only in `_count_trailing_losses` (section 4). The
unit is that of `trades.net_pnl` (rupees). INTERPRETATION: a closed trade counts as a loss when its net P&L is below
minus one millionth of a rupee; a net P&L of exactly 0, or any value from -0.000001 upward, breaks a streak.
Evidence: `capital/risk_engine.py` L74 to L76, L805 to L817; RE10 at L30.

### 1.2 ApprovalResult

**P03-S004** — FACT. `ApprovalResult` is a `@dataclass(frozen=True)` with five fields, in this order and without
defaults: `approved: bool`, `reason: str`, `failed_check: str`, `checks_run: List[str]`, `snapshot: dict`.
Evidence: `capital/risk_engine.py` L83 to L105.

**P03-S005** — FACT. The docstring defines the fields: `approved` "True if all checks passed and the trade may
proceed"; `reason` "Human-readable explanation (always non-empty)"; `failed_check` "Name of the first check that
failed; '' on approval"; `checks_run` "Ordered list of check names executed in this call. Shorter than 9 on rejection
(short-circuit, RE5)"; `snapshot` "Capital + counts at decision time. Always has all 9 keys regardless of which check
failed (RE11)", namely `available_intraday`, `available_positional`, `open_count`, `in_flight_count`,
`daily_trades_count`, `daily_realized_pnl`, `sector_exposure_pct`, `consecutive_losses`, `kill_switch_active`.
Evidence: `capital/risk_engine.py` L85 to L100.

**P03-S006** — FACT. Every result is built either by the `reject` closure (twelve `return reject(` sites) or by the
single approval return, and each carries the same nine-key `snapshot` dict built before the checks, a copy of
`checks_run`, a non-empty `reason` and, on approval, `failed_check=""` and `reason="All checks passed"`. With a kill
switch injected the engine can run ten checks (KILL_SWITCH first), without one nine. INTERPRETATION: RE11's nine-key
statement holds; the docstring's "Shorter than 9 on rejection" does not hold in general: a rejection at
DUPLICATE_SYMBOL carries ten names with a kill switch and nine without, and an approval carries ten or nine.
Evidence: `capital/risk_engine.py` L378 to L388, L506 to L513, L515 to L803 (text search: 12 `return reject(`).

**P03-S007** — FACT. The three callers read only `approved`, `failed_check` and `reason` (`if not approval.approved:
raise _PipelineReject(approval.failed_check, approval.reason)`); no non-test code reads `checks_run` or `snapshot`
after the call. INTERPRETATION: the snapshot reaches no store, log or alert (the INFO line of P03-S034 logs
`len(checks_run)`, not the snapshot); `frozen=True` prevents re-binding the five attributes but leaves the list and the
dict mutable (standard dataclass behaviour), and each call builds a fresh dict and copies the list. Evidence:
`signals/signal_processor.py` L1324 to L1325, L2154 to L2155, L2488 to L2489; `capital/risk_engine.py` L408 to L414,
L511, L801.

### 1.3 The class and the constructor

**P03-S008** — FACT. The class docstring states "Thread-safe: stateless after construction; approve() reads shared
state but never mutates it. Multiple threads may call approve() concurrently." Its usage example passes
`max_open_positions=5`, `max_daily_trades=10`, `max_sector_exposure_pct=0.40`, `max_consecutive_losses=4`,
`daily_loss_limit_pct=0.03`, `delivery_max_sector_exposure_pct=0.40`, `delivery_daily_loss_limit_pct=0.03`, a sector
lookup `lambda s: instrument_cache.sector(s)` (comment "BUG A (16-Jul): the real InstrumentCache method is .sector")
and `kill_switch=ks` ("optional; None disables KILL_SWITCH check"), with the comment "NOTE: RiskEngine takes NO
defaults — all caps are required, so a component built without config fails fast rather than running loose."
Evidence: `capital/risk_engine.py` L113 to L143.

**P03-S009** — FACT. `RiskEngine.__init__` has seventeen parameters:

| Parameter | Default | Stored as | Line |
|---|---|---|---|
| `fund_manager` | none | `_fm` | L147, L192 |
| `state_store` | none | `_store` | L148, L193 |
| `max_open_positions` | none | `_max_open` | L149, L194 |
| `max_daily_trades` | none | `_max_daily` | L150, L195 |
| `max_sector_exposure_pct` | none | `_max_sector_pct` | L151, L196 |
| `max_consecutive_losses` | none | `_max_consec` | L152, L197 |
| `daily_loss_limit_pct` | none | `_daily_loss_pct` | L153, L198 |
| `sector_lookup_fn` | none | `_sector_fn` | L154, L206 |
| `logger` | none | `_log` | L155, L207 |
| `kill_switch` | `None` | `_ks` | L156, L208 |
| `max_open_delivery_positions` | `None` | `_max_open_delivery` | L166, L204 |
| `max_daily_delivery_trades` | `None` | `_max_daily_delivery` | L167, L205 |
| `daily_loss_include_unrealized` | `False` | `_daily_loss_include_unrealized` | L170, L201 |
| `sector_cap_mode` | `"observe"` | `_sector_cap_mode` (coerced, P03-S012) | L174, L202 |
| `one_trade_per_symbol_direction_per_day` | `False` | `_one_trade_per_symbol_direction` (`bool(...)`) | L180, L203 |
| `delivery_max_sector_exposure_pct` | `None` | `_delivery_max_sector_pct` | L189, L199 |
| `delivery_daily_loss_limit_pct` | `None` | `_delivery_daily_loss_pct` | L190, L200 |

Evidence: `capital/risk_engine.py` L145 to L208.

**P03-S010** — FACT. RE3 states the constructor as "RiskEngine(fund_manager, state_store, max_open_positions,
max_daily_trades, max_sector_exposure_pct, max_consecutive_losses, daily_loss_limit_pct, sector_lookup_fn, logger,
kill_switch=None)": ten parameters. INTERPRETATION: RE3 lists the first ten parameters only; the seven later ones
(the two delivery count caps, the unrealized switch, the sector mode, the direction flag and the two delivery
percentages) are described only by their own comments. Evidence: `capital/risk_engine.py` L14 to L17, L157 to L190.

**P03-S011** — FACT. Against the class docstring's "takes NO defaults — all caps are required": the five global limits
and the three collaborators (`fund_manager`, `state_store`, `sector_lookup_fn`) and `logger` have no default; eight
parameters have one: the four delivery limits default to `None` and refuse on use through `_require_delivery`
(comments BUG-NI9, 23-Aug-2026, L158 to L165, and fix item 1, 22-Aug-2026, L181 to L188: "They default to None only so
an intraday-only caller need not supply delivery config it will never use"); `kill_switch` defaults to `None` (check
skipped, P03-S017); the three switches default to the permissive setting (`daily_loss_include_unrealized=False`,
"SHADOW"; `sector_cap_mode="observe"`, log-only; `one_trade_per_symbol_direction_per_day=False`, "OFF").
INTERPRETATION: the "NO defaults" statement holds for the caps in the sense the comments give (a missing delivery cap
raises on use rather than borrowing a value); the three switch defaults are the less restrictive setting of each
switch, and `main.py` passes all three (section 8). Evidence: `capital/risk_engine.py` L125 to L126, L156 to L190.

**P03-S012** — FACT. The constructor range- or type-checks no numeric limit (`max_open_positions`,
`max_daily_trades`, `max_consecutive_losses`, the four percentages and the two delivery counts are stored as passed).
Its only transformations: `sector_cap_mode` is kept if it is exactly "observe" or "enforce" and otherwise replaced by
"observe", with no log (L202); the direction flag is converted with `bool()` (L203); `daily_loss_include_unrealized`
is stored as passed and used later by truth value (L201, L699, L704). Validation at configuration load is in section
9. Evidence: `capital/risk_engine.py` L192 to L208.

**P03-S013** — FACT. `_one_trade_per_symbol_direction` is assigned at L203 and read nowhere in
`capital/risk_engine.py`; the parameter's comment says the flag is "Held here (not enforced here) because it is a risk
rule and the SignalProcessor already reads scalars off this engine; enforcement lives in the gate layer beside the
H-7 per-strategy cap so the rejection is recorded the same way" (27-Jul-2026). The processor reads it through
`getattr` (section 6). Evidence: `capital/risk_engine.py` L175 to L180, L203 (text search for
`_one_trade_per_symbol_direction`: L203 only); `signals/signal_processor.py` L834.

**P03-S014** — FACT. Telemetry: the constructor resolves three effect-telemetry handles, `_fx_verdict =
handle("risk_engine")`, `_fx_sector_cap = handle("risk.sector_cap_bound")` and `_fx_daily_loss =
handle("risk.daily_loss_gate")`. `_fx_verdict` is incremented once per returned verdict in `approve` (not on a raise);
`_fx_sector_cap` at the "projected above the cap" branch of SECTOR_EXPOSURE in both modes; `_fx_daily_loss` at the
enforced DAILY_LOSS rejection. `EffectCounter.inc()` takes no lock (P02-S028). Evidence: `capital/risk_engine.py` L210
to L214, L254 to L255, L725, L742; `core/effect_telemetry.py` L84 to L87, L102 to L114.

**P03-S015** — FACT. The registry `config/expected_managers.yaml` declares the three units: `risk_engine`
"expected-active", acted meaning "an approve/reject verdict issued" (L51 to L56); `risk.sector_cap_bound`
"expected-dormant", reason "IA-P3-05 — cap unapproachable at current sizing; the soak is structurally eventless.
acted>0 = the soak finally has evidence" (L240 to L246); `risk.daily_loss_gate` "expected-dormant", reason "IA-P6-06 —
0 ever (E4 worst day -Rs107 vs ~Rs296 limit). DUAL mechanism: see fm.daily_loss_post_trade" (L247 to L253).
HISTORICAL: the registry is "Frozen 01-Aug-2026 against deployed code 297b587" (L4); its line references
("main.py:2481", "capital/risk_engine.py:189", ":618", ":605-607") are to that code, not to the baseline (the baseline
constructor is `main.py` L2896, the branches `capital/risk_engine.py` L736 to L763 and L722 to L731); the "-Rs107" and
"~Rs296" figures are runtime claims not examined here. The sector-cap reachability claim is taken up in section 11.
Evidence: `config/expected_managers.yaml` L4, L51 to L56, L240 to L253.

**P03-S016** — HISTORICAL / FACT. The class docstring and RE1 call the engine "stateless" and a "Pure decision
function" with "No side effects". FACT: every `approve` call mutates the process-wide verdict counter (and, on the
branches above, the two gamma counters) and writes at least one log line (INFO always, WARNING on some branches).
INTERPRETATION: the decision has no state effect on capital, store or kill switch; the side effects are telemetry and
logging only (the sizer has the same character, P02 CHECK O-03). Evidence: `capital/risk_engine.py` L10 to L11, L116
to L117, L255, L408 to L414, L725, L742.

**P03-S017** — FACT. With `kill_switch=None` the constructor logs one WARNING, "RiskEngine: kill_switch=None;
KILL_SWITCH check will be skipped. Ensure kill_switch is injected before live trading.", and check 1 is then skipped on
every call (RE8: "WARNING logged once at construction. Last-mile check; order_placer re-checks too."). In the `main.py`
build the kill switch is a `KillSwitch` built unconditionally at L2243, and the Q4(b) boot check stops a live start
when it is `None` (return 3). INTERPRETATION: check 1 runs on every call in the `main.py` build. The placer's own
kill-switch tests ("entry" scope) are A10's (pointer: `orders/order_placer.py` L1050, L1335). Evidence:
`capital/risk_engine.py` L27 to L28, L216 to L220, L515 to L519; `main.py` L2243, L2881 to L2889, L2913;
`utils/startup_checks.py` L1017 to L1038.

### 1.4 `_require_delivery`

**P03-S018** — FACT. `_require_delivery(value, key)` returns `value` when it is not `None`. When it is `None` it logs
at CRITICAL "risk_engine.delivery_limit_missing key=risk.%s — refusing to gate a delivery (CNC) entry on the intraday
limit" and raises `ValueError`: "RiskEngine: risk.{key} is not configured; a delivery (positional) entry cannot be
gated. This value does NOT fall back to the intraday (global) setting." Its docstring quotes "No Silent Fallbacks:
missing params cause immediate rejection with logged reason." and says that "In production config/system_config.yaml
makes both keys REQUIRED". Evidence: `capital/risk_engine.py` L222 to L242.

**P03-S019** — FACT. `_require_delivery` is called only for a delivery entry (`sizing_result.bucket ==
"positional"`), in `_approve` before any check runs, for four keys in this order: `delivery_daily_loss_limit_pct`,
`delivery_max_sector_exposure_pct`, `max_open_delivery_positions`, `max_daily_delivery_trades`; for an intraday entry
the two global percentages are used and the two delivery counts are set to `None` (unused). The delivery database
counts (P03-S024) are read before these calls. INTERPRETATION: (a) the docstring's "both keys" predates BUG-NI9, which
added the two count caps to the same refusal (four keys pass through it); its type hints (`Optional[float]` -> `float`)
also cover the two integer counts, which are returned unchanged; (b) a delivery entry with a missing key raises even
when check 1 (KILL_SWITCH) would have rejected it, because the limits are resolved before the checks; (c) in the
`main.py` build the schema requires all four keys (section 9), so the raise is not reached there; its route, if
reached, is in section 5. Evidence: `capital/risk_engine.py` L222 to L231, L316 to L343.

<!-- END OF SECTION 1 -->

---

## 2. `approve` and `_approve`: inputs and reads

### 2.1 The entry point and the arguments

**P03-S020** — FACT. `approve(self, *args, **kwargs)` passes its arguments unchanged to `_approve`, increments
`_fx_verdict` after `_approve` returns, and returns the result; an exception raised inside `_approve` propagates
without the increment. Its docstring says "`_approve` returns via the reject() closure at five sites plus the final
approval; all funnel here". INTERPRETATION: the count is stale (twelve `return reject(` sites in `_run_checks`,
P03-S006); no behavioural effect, since every verdict passes through `approve`. Evidence: `capital/risk_engine.py`
L248 to L256, L506 to L803.

**P03-S021** — FACT. `_approve(self, symbol, side, intent, sizing_result, signal_id, processor_in_flight_count=0)`.
Use of each argument: `symbol` for the sector lookup, the duplicate and direction reads and the observe-mode log;
`side` only in check 9 (and the INFO log); `intent` and `signal_id` only in the INFO log (L409 to L411); `sizing_result`
as in P03-S035; `processor_in_flight_count` only in check 4's intraday branch (L585, L616). INTERPRETATION: the
engine decides the book from `sizing_result.bucket`, not from `intent` (P03-S036). Evidence: `capital/risk_engine.py`
L258 to L266, L293 to L416 (text search for `intent`: L262, L277, L409, L411 and comments).

**P03-S022** — FACT. The docstring of `processor_in_flight_count` says: "FIX-018 TOCTOU fix. Number of signals currently
in the signal_processor pipeline (between approve() and DB insert). Added to DB in_flight_count when checking
max_open_positions to prevent race." The code adds it to `active_count` (OPEN, PARTIAL and PENDING_FILL), not to the
PENDING_FILL count, and only on the intraday branch of check 4; the delivery branch does not use it. INTERPRETATION:
the docstring predates Bug E (the single `active_count` query, 2026-06-15 per its comment) and the delivery branch.
Evidence: `capital/risk_engine.py` L283 to L286, L298 to L303, L564 to L585.

### 2.2 The reads made before the checks

**P03-S023** — FACT. `today = now_ist().date().isoformat()` is read once at the start (RE16: "Date read once per
approve() call"); every date-scoped store read of the engine uses it. `get_snapshot()` reads the clock again inside the
fund manager for `daily_realized_pnl` (`capital/fund_manager.py` L1598), and the processor's direction rule reads its
own date (section 6). INTERPRETATION: within one admission, three clock reads in three places decide the day key; they
can differ only across a midnight boundary. Evidence: `capital/risk_engine.py` L37 to L38, L292 to L293, L306, L310,
L320, L349; `capital/fund_manager.py` L1596 to L1599; `signals/signal_processor.py` L840.

**P03-S024** — FACT. The reads in `_approve`, in order (store methods are A03's; interface only):

| Line | Call | What it returns (SQL at the baseline) | Statuses counted | Day key | Used by |
|---|---|---|---|---|---|
| L296 | `self._fm.get_snapshot()` | frozen `CapitalSnapshot`; the engine reads `total`, `intraday_avail`, `positional_avail`, `daily_realized_pnl` | n/a | `daily_realized_pnl` for the fund manager's own date | checks 3, 7, 8; snapshot |
| L303 | `count_active_positions()` | `COUNT(*) FROM trades` | OPEN, PARTIAL, PENDING_FILL | none | check 4 (intraday) |
| L304 | `count_open_positions()` | `COUNT(*) FROM trades` | OPEN, PARTIAL | none | check 4 (intraday); snapshot |
| L305 | `count_in_flight_orders()` | `COUNT(*) FROM trades` | PENDING_FILL | none | snapshot only |
| L306 | `count_trades_today(today)` | `COUNT(*) FROM trades` | `_EXECUTED_TRADE_STATUSES`: PENDING_FILL, OPEN, PARTIAL, EXITING, CLOSED, CLOSED_MANUAL | `SUBSTR(created_at,1,10) = today` | check 5 (intraday); snapshot |
| L310 | `count_settled_trades_today(today)` | `COUNT(*) FROM trades` | `_SETTLED_TRADE_STATUSES`: OPEN, PARTIAL, EXITING, CLOSED, CLOSED_MANUAL | `SUBSTR(created_at,1,10) = today` | check 5 (intraday) |
| L317 to L318 | `count_open_delivery_positions()` (delivery entry only; else 0) | `COUNT(DISTINCT t.trade_id)` over `trades` JOIN `orders` on `leg='ENTRY' AND product='CNC'` | OPEN, PARTIAL, PENDING_FILL | none | check 4 (delivery) |
| L319 to L320 | `count_daily_delivery_trades(today)` (delivery entry only; else 0) | as above | executed set | `SUBSTR(t.created_at,1,10) = today` | check 5 (delivery) |
| L349 | `recent_trade_pnls(max_consecutive_losses + 1, today=today)` | `net_pnl` of the most recently closed trades, newest first, `net_pnl IS NOT NULL` | CLOSED, CLOSED_MANUAL | `SUBSTR(exit_time,1,10) = today` | check 6 |
| L354 | `sector_exposure(sector)` | `COALESCE(SUM(margin_reserved),0.0) FROM trades WHERE sector = ?` | PENDING_FILL, OPEN, PARTIAL (default) | none | check 8 (floor); snapshot |
| L358 (L460) | `_effective_sector_margin(...)` -> `get_live_reservations()` and `sector_exposure(sector, statuses=("OPEN","PARTIAL"))` | in-memory reservations plus trade rows | OPEN, PARTIAL | none | check 8 |
| L361 | `has_active_position(symbol)` | `COUNT(*) FROM trades WHERE symbol = ?` | PENDING_FILL, OPEN, PARTIAL | none | check 10 |
| L364 | `get_active_position_direction(symbol)` | `direction FROM trades WHERE symbol = ? ... LIMIT 1` (no ORDER BY) | PENDING_FILL, OPEN, PARTIAL | none | check 9 |
| L368 to L369 | `self._ks.is_active()` (when injected) | `True` in SOFT_KILL or HARD_KILL (default scope "entry") | n/a | n/a | check 1; snapshot |

Evidence: `capital/risk_engine.py` L296 to L369; `core/state_store.py` L618 to L656, L734 to L756, L831 to L853, L867
to L893, L909 to L1009; `capital/fund_manager.py` L1591 to L1613; `capital/kill_switch.py` L510 to L526.

**P03-S025** — FACT. The Bug E comment says the two separate reads (`count_open_positions`,
`count_in_flight_orders`) "are kept only for the observability snapshot below". `open_count` is also an input to
check 4's authoritative total and its reject text (FIX-185, L607, L615); `in_flight_count` is used only in the
snapshot (it is passed to `_run_checks`, whose `in_flight_count` parameter is never read). INTERPRETATION: the comment
holds for `in_flight_count` and no longer for `open_count`. Evidence: `capital/risk_engine.py` L298 to L305, L381 to
L382, L394, L478, L607, L615 (text search inside L470 to L803: `in_flight_count` only at L478).

**P03-S026** — FACT. `is_delivery_entry = sizing_result.bucket == "positional"`. Its comment says that for an
intraday entry "and ALWAYS while force_intraday_only coerces every strategy to INTRADAY — this guard is False, so ZERO
extra DB queries hit the hot intraday path". The four per-book limits are resolved once, before the checks
(P03-S019). Evidence: `capital/risk_engine.py` L312 to L343.

**P03-S027** — FACT. Three fund-manager reads happen inside `_run_checks`, after the snapshot and only when the
earlier checks have passed: `count_live_reservations()` in check 4's intraday branch (L605 to L606) and again in check
5's intraday branch (L660 to L661), both through `getattr(..., None)` with 0 when absent; and
`get_unrealized_mtm_status()` in check 7 (L695), called directly. The `_approve` docstring says it "Reads fund_manager
snapshot and state_store queries once at the start for consistency (RE11, RE16)"; RE11 says "all reads happen in
approve() body". INTERPRETATION: the statement holds for the snapshot and the store queries; the reservation count
and the MTM status are read later, but each takes the fund manager's `_lock`, which is the `portfolio_lock` the
callers hold around `approve` (section 7), so another thread cannot change the reservations or the MTM dict between
these reads. The trade rows can still change between the separate store reads, because the store writes of the
placer and the order monitor do not take that lock (A03 P-13's subject, section 10). Evidence:
`capital/risk_engine.py` L31 to L32, L268 to L272, L605 to L606, L660 to L661, L695; `capital/fund_manager.py` L427
to L443, L1562 to L1576, L1615 to L1625, L1660 to L1672.

**P03-S028** — FACT. Sector inputs: `sector = self._resolve_sector(symbol)` (section 4); `existing_sector_margin =
self._store.sector_exposure(sector)` ("DB truth (trade rows only)"); `effective_sector_margin =
self._effective_sector_margin(sector, existing_sector_margin)` (section 4), with the comment "The snapshot's sector_pct
below intentionally keeps DB truth (reporting unchanged); ONLY the gate consumes the effective (hardened) value."
Evidence: `capital/risk_engine.py` L352 to L358.

**P03-S029** — FACT. `kill_active` is `False` unless a kill switch is injected, then `bool(self._ks.is_active())`;
`is_active(intent="entry")` returns `True` for SOFT_KILL or HARD_KILL and raises `ValueError` only for an unknown
scope string, which the engine never passes. The kill switch's states and transitions are A13's. Evidence:
`capital/risk_engine.py` L366 to L369; `capital/kill_switch.py` L510 to L526.

**P03-S030** — FACT. `sector_pct = existing_sector_margin / snap.total if snap.total > 0 else 0.0`: a fraction of total
capital computed from the DB-truth figure, not from the hardened one; it goes into the snapshot and into the
observe-mode log (multiplied by 100). Evidence: `capital/risk_engine.py` L371 to L375, L385, L759.

**P03-S031** — FACT. The snapshot dict: `available_intraday` = `snap.intraday_avail`; `available_positional` =
`snap.positional_avail`; `open_count` = OPEN and PARTIAL rows; `in_flight_count` = PENDING_FILL rows; `daily_trades_count`
= `count_trades_today`; `daily_realized_pnl` = `snap.daily_realized_pnl`; `sector_exposure_pct` = `sector_pct`;
`consecutive_losses` = the streak; `kill_switch_active` = `kill_active`. INTERPRETATION: the snapshot does not hold the
values that checks 4, 5 and 8 decide on (`active_count`, the processor's in-flight count, the live reservations,
`settled_today`, the delivery counts, the effective sector margin); its `in_flight_count` is the database PENDING_FILL
count, not the processor's counter; since no caller reads the snapshot (P03-S007), this affects only a reader of a
returned result. Evidence: `capital/risk_engine.py` L377 to L388.

**P03-S032** — FACT. `_run_checks` receives, positionally, `checks_run`, `snapshot`, `snap`, `sizing_result`,
`active_count`, `open_count`, `in_flight_count`, `daily_count`, `settled_today`, `consec`, `effective_sector_margin`,
`has_dup`, `kill_active`, `processor_in_flight_count`, `symbol`, `side`, `active_direction`, `open_delivery_count`,
`daily_delivery_count`, then `sector` by keyword and four keyword-only limits without defaults (`eff_daily_loss_pct`,
`eff_max_sector_pct`, `eff_max_open_delivery`, `eff_max_daily_delivery`), whose comment says they are "deliberately
not defaulted to the global values, because a default here would quietly reinstate the inheritance this build exists
to remove". `open_delivery_count`, `daily_delivery_count` and `sector` have defaults (0, 0, "UNKNOWN") that the only
caller always overrides. Evidence: `capital/risk_engine.py` L391 to L405, L470 to L503.

**P03-S033** — FACT. The check order in the code is: 1 KILL_SWITCH (only with a kill switch), 2 SIZING_VALID, 3
CAPITAL, 4 OPEN_POSITIONS, 5 DAILY_TRADES, 6 CONSECUTIVE_LOSSES, 7 DAILY_LOSS, 8 SECTOR_EXPOSURE, 9 CONTRARY_POSITION,
10 DUPLICATE_SYMBOL, short-circuiting on the first failure. This is the order RE5 lists ("10 checks, short-circuit on
first fail"); the brief lists the same ten names in another order, and no other check exists in the engine.
Evidence: `capital/risk_engine.py` L20 to L23, L515 to L803.

**P03-S034** — FACT. After `_run_checks` returns, every call logs at INFO "risk_engine.approve signal_id=%s symbol=%s
side=%s intent=%s approved=%s failed_check=%s checks_run=%d margin=%.2f" with `failed_check or "none"`,
`len(checks_run)` and `sizing_result.margin_required` (RE12). Nothing is logged at this point when `_approve` raises.
Evidence: `capital/risk_engine.py` L33, L407 to L414.

### 2.3 What the engine reads from the sizer's result

**P03-S035** — FACT. The engine reads four `SizingResult` fields: `success` (check 2, L523), `reason` (check 2's reject
text, L526), `bucket` (five code reads: L316, L533, L539, L564, L652) and `margin_required` (four reads: L413, L536,
L540, L737). It does not read `qty`, `risk_amount`, `constraint` or `breakdown` (as P02-S144, corrected by its CHECK,
records). RE2 says the engine "Uses SizingResult.margin_required and SizingResult.risk_amount directly", and the
`_approve` docstring says the result "Contains the margin_required and risk_amount that will be used".
INTERPRETATION: no check uses the trade's rupee risk; the RE2 statement about `risk_amount` does not describe the code.
Evidence: `capital/risk_engine.py` L12 to L13, L278 to L281, lines cited (text search for `sizing_result.`).

**P03-S036** — FACT. The sizer's `bucket` decides the book in three slightly different tests: `is_delivery_entry`
(and so the per-book limits, checks 7 and 8) and the delivery branches of checks 4 and 5 are taken only for exactly
"positional"; check 3 uses `intraday_avail` only for exactly "intraday" and `positional_avail` for any other value.
The sizer produces only "intraday" (intents INTRADAY, COVER_ORDER, BRACKET_ORDER) or "positional" (DELIVERY)
(P02-S005, P02-S118). INTERPRETATION: with the sizer's two values the tests agree; a third value would be gated as
positional by check 3 and as intraday by the others, which the sizer cannot produce. The fund manager decides the
reservation's bucket from its own intent sets (`_bucket_for_intent`), and the processor's direction rule from the
fund manager's sets (section 6); the three agree at the baseline. Evidence: `capital/risk_engine.py` L316, L531 to
L535, L564, L652; `capital/fund_manager.py` L100 to L101, L2337 to L2342; `capital/position_sizer.py` L52 to L54,
L356.

<!-- END OF SECTION 2 -->
