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
