# A09 evidence: the risk engine and the processor's cap and direction rules (part P03)

**Status:** DRAFT — evidence for the A09 STUDY (Document 04, section 4; Document 07, section 5; D-25); checked by the assembly checker and independently by Claude, 01-Dec-2026; reviewed with the STUDY by ChatGPT, step-5 review passed on 2026-12-01 (Document 04, section 4, step 5); not approved by Rama
**Date:** 2026-12-01
**Revision history:** First version, 2026-12-01: assembled from part P03 of the A09 fieldwork (D-44, working method). The part was written by one read-only helper and checked statement by statement against the baseline by a second read-only helper; where the check corrects or adds, the check governs. 135 statements are carried as written; 13 are carried with the check's correction applied, each marked "(corrected at check)" (P03-S010, S011, S016, S021, S024, S063, S079, S083, S084, S088, S096, S120, S125); the check's 7 omissions are added as P03-S149 to P03-S155, each marked "(added at check)" with the check's omission number (section 11.4); no statement was dropped (the check found none NOT SUPPORTED). The draft's header bullets are carried as section 0 without its working-status and timing bullets; the words "for the lead" are removed from the heading of section 11.2, from P03-S134 and from three OPEN QUESTIONs in section 11.2, wording only. Cross-references to the P02 check's omissions O-02, O-03 and O-04 are written as P02-S190, P02-S191 and P02-S192, the statements added for them in the P02 evidence file. Assembled by a read-only assembly helper on Rama's decision of 01-Dec-2026; to be checked by a second helper and then independently by Claude. Checked by a second helper (A09_ASSEMBLY_CHECK, not kept, D-17) and corrected by Claude in the independent check, 01-Dec-2026 18:42 (IST): P03-S035 and P03-S113 name the corrected statements P02-S144 and P02-S150 instead of the P02 check; the section 0 note on the context parts and the section 11.4 preface name the parts' evidence files instead of the check files; the mapping of the P02 check's omission O-03 is added above. The file holds 155 statements; none is added.
**Purpose and scope:** Part P03 of the A09 STUDY fieldwork: `capital/risk_engine.py` in full (`ApprovalResult`, the constructor and `_require_delivery`, `approve` and `_approve` with their reads, the ten checks of `_run_checks` in execution order, the hardened sector figure, the trailing-loss count, the sector lookup, failure and exception behaviour); the decision content of the signal processor's per-strategy position cap, `_pipeline_for_intent` and the one-trade-per-symbol-direction rule (A06's file; A09 decision content, D-44 P1); the order cap, direction rule, approval and reservation under `portfolio_lock` on the three admission paths as the A09 contract (A06 keeps the sequencing, the in-flight counter, the statuses and the exception routing); the construction in `main.py` (A01's file, interface only); the configuration keys read, with code defaults; the A09 side of the inherited items; the UNKNOWNs; and the points the AUDIT may examine. It classifies nothing and contains no design for the new system.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21; Source Inventory, SRC-10), read on 01-Dec-2026 from the local read-only clone with Read, grep, `git grep` and sed; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json`, none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted. Worked numbers are arithmetic from the code's formulas: INTERPRETATION, never runtime evidence. Project records: the algocore_system repository, branch `main`, commit `a4a2c12`, read only (the Decision Register, D-44; the Master System Investigation Index, entry A09; the approved A01 to A08 records, cited by ID).
**Related documents:** the A09 STUDY (`A09_STUDY_2026-12-01.md`); the Decision Register, D-21, D-25 and D-44; the Master System Investigation Index, entry A09; the Topic Completion Register, entry A09; Documents 04, 07 and 08; the approved A01 to A08 RECONCILED TOPIC RECORDS and AUDITs (cited by ID); the other A09 evidence files (listed in the STUDY, section 17.2).

## 0. Conventions (from the part's header)

- **Legacy baseline:** `trading-system-prod-snapshot` at commit 970aabf3c78d777d9d34549e021f7c8e756c7bdb (local
  read-only clone; shallow, one commit, so no `git blame` history: dates come from the code's own comments or from
  earlier topics' records and are marked as such).
- **Governing:** Decision Register D-44 (P1, P5 and the working method); Master System Investigation Index, entry A09;
  the approved A01 to A08 RECONCILED TOPIC RECORDS and AUDITs for the inherited items; Document 08 (method); the P03
  brief. Context only (not repeated): part P01 (price derivation) and part P02 (the position sizer), as checked (their evidence files `A09_PRICE_DERIVATION_AND_PRICE_MATH_2026-12-01.md` and `A09_POSITION_SIZER_2026-12-01.md`); statement IDs P01-Sxxx and P02-Sxxx are cited where useful.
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

**P03-S010** — FACT. (corrected at check) RE3 states the constructor as "RiskEngine(fund_manager, state_store,
max_open_positions, max_daily_trades, max_sector_exposure_pct, max_consecutive_losses, daily_loss_limit_pct,
sector_lookup_fn, logger, kill_switch=None)": ten parameters. INTERPRETATION: RE3 lists the first ten parameters only.
Of the seven later ones (the two delivery count caps, the unrealized switch, the sector mode, the direction flag and
the two delivery percentages), the two delivery percentages are also described by RE18 (L41 to L48, the gating on
`delivery_daily_loss_limit_pct` and `delivery_max_sector_exposure_pct`) and by the class docstring's usage example,
which passes both with a comment (L132 to L135); the other five are described only by their own comments (L157 to
L180). Evidence: `capital/risk_engine.py` L14 to L17, L41 to L48, L132 to L135, L157 to L190.

**P03-S011** — FACT. (corrected at check) Against the class docstring's "takes NO defaults — all caps are required":
the five global limits, the three collaborators (`fund_manager`, `state_store`, `sector_lookup_fn`) and `logger` have
no default (nine parameters); eight parameters have one: the four delivery limits default to `None` and refuse on use
through `_require_delivery` (comments BUG-NI9, 23-Aug-2026, L158 to L165, and fix item 1, 22-Aug-2026, L181 to L188,
quoted at L184 to L185: "They default to None only so an intraday-only caller need not supply delivery config it will
never use"); `kill_switch` defaults to `None` (check skipped, P03-S017); the three switches default to
`daily_loss_include_unrealized=False` ("SHADOW", L169), `sector_cap_mode="observe"` (log-only) and
`one_trade_per_symbol_direction_per_day=False` ("OFF") (switch comments L168 to L180). INTERPRETATION: the "NO
defaults" statement holds for the caps in the sense the comments give (a missing delivery cap raises on use rather
than borrowing a value). The observe mode and the direction rule's `False` are the less restrictive settings of their
switches. `daily_loss_include_unrealized=False` is not uniformly the less restrictive setting: with `True` and a fresh
MTM the gate tests `daily_pnl + unrealized_mtm` (L699 to L700, L722), so open positions in profit offset realized
losses and `True` is then the looser setting; only a net unrealized loss makes `True` stricter. `main.py` passes all
three switches (section 8). Evidence: `capital/risk_engine.py` L125 to L126, L156 to L190, L699 to L700, L722.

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

**P03-S016** — HISTORICAL / FACT. (corrected at check) The class docstring and RE1 call the engine "stateless" and a
"Pure decision function" with "No side effects" (L10 to L11, L116 to L117). FACT: every `approve` call that returns a
verdict mutates the process-wide verdict counter (and, on the branches above, the two gamma counters) and writes at
least one log line (INFO always, WARNING on some branches). When `_approve` raises, `approve` neither increments
`_fx_verdict` (L254 to L255) nor reaches the INFO line (L408 to L414), as P03-S020 and P03-S034 state; a raising call
may still log (for example the CRITICAL at L233). INTERPRETATION: the decision has no state effect on capital, store
or kill switch; the side effects are telemetry and logging only (the sizer has the same character, P02-S191, added at
the P02 check). Evidence: `capital/risk_engine.py` L10 to L11, L116 to L117, L233, L254 to L255, L408 to L414, L725,
L742.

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

## 2. `approve` and `_approve`: inputs and reads

### 2.1 The entry point and the arguments

**P03-S020** — FACT. `approve(self, *args, **kwargs)` passes its arguments unchanged to `_approve`, increments
`_fx_verdict` after `_approve` returns, and returns the result; an exception raised inside `_approve` propagates
without the increment. Its docstring says "`_approve` returns via the reject() closure at five sites plus the final
approval; all funnel here". INTERPRETATION: the count is stale (twelve `return reject(` sites in `_run_checks`,
P03-S006); no behavioural effect, since every verdict passes through `approve`. Evidence: `capital/risk_engine.py`
L248 to L256, L506 to L803.

**P03-S021** — FACT. (corrected at check) `_approve(self, symbol, side, intent, sizing_result, signal_id,
processor_in_flight_count=0)` (L258 to L266). Use of each argument: `symbol` for the sector lookup (L353), the
duplicate read (L361), the direction read (L364), the observe-mode WARNING (L758), check 9's WARNING and reason text
(L780, L785) and the INFO verdict line (L411); `side` only in check 9 (and the INFO log); `intent` and `signal_id`
only in the INFO log (L409 to L411); `sizing_result` as in P03-S035; `processor_in_flight_count` only in check 4's
intraday branch (L585, L616). INTERPRETATION: the engine decides the book from `sizing_result.bucket` (L316), not from
`intent` (P03-S036). Evidence: `capital/risk_engine.py` L258 to L266, L293 to L416 (text search for `intent`: L262,
L277, L409, L411 and comments), L758, L778 to L785.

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

**P03-S024** — FACT. (corrected at check: the "Used by" cell of the L349 row) The reads in `_approve`, in order (store methods are A03's; interface only):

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
| L349 | `recent_trade_pnls(max_consecutive_losses + 1, today=today)` | `net_pnl` of the most recently closed trades, newest first, `net_pnl IS NOT NULL` | CLOSED, CLOSED_MANUAL | `SUBSTR(exit_time,1,10) = today` | check 6; snapshot (`consecutive_losses`, L386) |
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
L540, L737). It does not read `qty`, `risk_amount`, `constraint` or `breakdown` (as P02-S144, corrected at check,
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

## 3. The checks, one by one (`_run_checks`, in execution order)

Each check appends its name to `checks_run` before testing; a failure returns `reject(check, reason)` at once. The
callers turn a rejection into `_PipelineReject(failed_check, reason)` (P03-S067).

### 3.1 Check 1 — KILL_SWITCH

**P03-S037** — FACT. Run only when a kill switch is injected. Condition: `kill_active` (read once before the checks,
P03-S029). Reason: "Kill switch is active; no new trades permitted". Threshold source: the kill switch's state
(A13's); no configuration key of this engine. Evidence: `capital/risk_engine.py` L515 to L519.

### 3.2 Check 2 — SIZING_VALID

**P03-S038** — FACT. Condition: `not sizing_result.success`. Reason: "Sizing failed: {sizing_result.reason}".
INTERPRETATION: through the non-test callers this check cannot fail: each of the three paths raises
`SIZING_{constraint}` on a failed sizing before the lock is taken (P02-S110), and the allocator's enforce payload is
built only after a successful sizing on the FCFS path and passed unchanged by `admit_prepared`; the check fails only
for a direct call with a failed result. Evidence: `capital/risk_engine.py` L521 to L527; `signals/signal_processor.py`
L1127 to L1128, L1147 to L1160, L1634 to L1638, L1646 to L1660, L2123 to L2124, L2464 to L2465.

### 3.3 Check 3 — CAPITAL

**P03-S039** — FACT. `bucket_avail` is `snap.intraday_avail` when `sizing_result.bucket == "intraday"`, otherwise
`snap.positional_avail`. Condition: `bucket_avail < sizing_result.margin_required` (strict: equality passes). Reason:
"Insufficient {bucket} capital: available={:.2f}, required={:.2f}". Units: rupees; the margin is the sizer's
`qty × entry / leverage` (P02-S007). Threshold source: the fund manager's bucket availability (parts P04 and P05); no
key of this engine. Evidence: `capital/risk_engine.py` L529 to L541.

**P03-S040** — INTERPRETATION. The reservation that follows inside the same `portfolio_lock` needs the base margin
plus the SL-M buffer (`base_margin × (1 + slm_margin_buffer_pct)`; 0.05, the fund manager's constructor default, equal
to the committed `capital.slm_margin_buffer_pct`, which `main.py` does not pass: A02 K-08) against the same bucket
availability, and no other thread can change that availability while the lock is held. So every entry check 3 rejects
would also fail the reservation, and an entry whose availability lies between the margin and 1.05 times the margin
passes check 3 and is then refused as `RESERVE_FAILED` (P02-S120's interface, from the engine's side). Check 3 is the
weaker of the two tests; it gives an earlier rejection under its own label, before checks 4 to 10 run. With the
sizer's live-margin branch wired (not in the `main.py` build) the two margins would also differ by leverage (P02-S192,
added at the P02 check). Evidence: `capital/risk_engine.py` L531 to L541; `capital/fund_manager.py` L309, L341, L557 to L576;
`config/system_config.yaml` L203; `main.py` L2718 to L2735 (no `slm` argument).

### 3.4 Check 4 — OPEN_POSITIONS

**P03-S041** — FACT. Delivery branch (`sizing_result.bucket == "positional"`): condition `open_delivery_count >=
eff_max_open_delivery`; reason "Delivery position cap reached: {n} open delivery (CNC), max={m}". The count is the
database count of trades in OPEN, PARTIAL or PENDING_FILL whose ENTRY order has product 'CNC' (P03-S024); it has no
processor in-flight term, no live-reservation term and no "+1" (the candidate is not counted, hence `>=`). The comment
records "A5 -- INTENTIONAL asymmetric coupling" and NI-3 (22-Aug-2026): "This branch is LIVE and rejects real delivery
entries." Threshold source: `risk.max_open_delivery_positions` (P03-S019). Evidence: `capital/risk_engine.py` L543 to
L570.

**P03-S042** — FACT. Intraday branch (any other bucket): `legacy_total = active_count + processor_in_flight_count`;
`reserved_inflight = count_live_reservations()` if the fund manager has that method, else 0; `authoritative_total =
max(open_count + reserved_inflight, active_count) + 1`; `effective_total = max(legacy_total, authoritative_total)`;
condition `effective_total > self._max_open`; reason "Position cap reached: {effective_total} active
(db_active[open+partial+pending_fill]={active_count}, open_partial={open_count}, live_reservations={reserved_inflight},
processor_in_flight={processor_in_flight_count}), max={max}". Threshold source: `risk.max_open_positions` (`_max_open`).
Evidence: `capital/risk_engine.py` L571 to L618.

**P03-S043** — HISTORICAL. The comments give the history of the formula: FIX-018, the processor's in-flight count
against concurrent signals; Bug E (P0, 2026-06-15), the single `active_count` query; FIX-181 (off-by-one): the
processor's count already includes the candidate, so "active_total == max_open means 'candidate + (max_open - 1)
existing' = max_open total -> ALLOW ... The previous `>=` rejected the legitimate final slot (max=3 only ever held
2)"; FIX-185: the in-flight snapshot "is taken in signal_processor at increment time, BEFORE the candidate acquires
portfolio_lock, so a burst of signals admitted at restart could under-count it ... (observed: 6 open vs max 5 on the
18-Jun restart)", hence the reservation-based authoritative count, "+1 for THIS candidate", and "max() with
legacy_total => can only ever HARDEN the cap, never loosen it". The incidents are runtime claims not examined here.
Evidence: `capital/risk_engine.py` L572 to L604.

**P03-S044** — INTERPRETATION (arithmetic). At the committed cap of 5, with no other signal in flight (processor count
1, the candidate): 4 open or reserved entries give `authoritative_total` 5 and `legacy_total` 5, so the candidate
passes as the fifth; 5 give 6 and it is rejected. The branch therefore holds at most `max_open_positions` open,
pending or reserved entries counted together, of either book, at the moment of each intraday decision (P03-S046).
Evidence: `capital/risk_engine.py` L585, L607 to L610; `config/system_config.yaml` L271.

**P03-S045** — INTERPRETATION. `legacy_total` can count one entry twice. The processor increments its counter before
the lock and decrements it only in the path's `finally`, after `place()` returns; `place()` writes the PENDING_FILL
trade row outside the lock (the engine's own comment, L623 to L625). An entry that has written its row but not yet
left its pipeline is then in `active_count` and in the processor count read by a later signal; the processor count
also includes signals that will be rejected after their increment (for example by the per-strategy cap). Because
`effective_total` takes the larger total, such an over-count can reject a candidate at the boundary that
`authoritative_total` alone would admit; it cannot admit beyond `authoritative_total`. Whether this occurred in
production is UNKNOWN / NOT ESTABLISHED. (The counter itself and its timing are A06's.) Evidence:
`capital/risk_engine.py` L585, L607, L609, L621 to L627; `signals/signal_processor.py` L1248 to L1258, L1302 to
L1307, L1446.

**P03-S046** — INTERPRETATION (arithmetic). The A5 asymmetry: the intraday branch counts every position and
reservation of both books (`count_active_positions`, `count_open_positions` and `count_live_reservations` have no
product filter), so delivery holdings, including CNC positions held over several days, occupy intraday slots, while
the delivery branch counts only CNC positions and ignores both the intraday positions and `max_open_positions`. At the
committed caps (5 and 3): with 3 delivery positions open, at most 2 intraday entries pass (5 in total); with 5 intraday
positions open, up to 3 delivery entries still pass (8 in total). The maximum number of concurrent positions thus
depends on arrival order (5 to 8), while the YAML calls `max_open_positions` the "PORTFOLIO-wide cap" and "portfolio-wide
cap on concurrent open positions". HISTORICAL: the comment says "at current capital, capital binds long before these
counts, so the coupling is academic" (not examined). Evidence: `capital/risk_engine.py` L545 to L556, L564 to L618;
`core/state_store.py` L618 to L656, L867 to L877; `capital/fund_manager.py` L1562 to L1576;
`config/system_config.yaml` L267 to L271, L283.

**P03-S047** — INTERPRETATION. The delivery branch reads database rows only. The trade row and its ENTRY order row are
written by the order placer after the lock is released (the engine's comment L623 to L625; the ENTRY rows at
`orders/order_placer.py` L1617 and L4669, A03 P-09; A10's), so two delivery entries admitted close together can both
read the same count and both pass; the count also misses a trade whose CNC ENTRY row is not yet written (inner join).
This is the window FIX-185 closed for the intraday branch with the live reservations. Whether it occurred in
production is UNKNOWN / NOT ESTABLISHED. Evidence: `capital/risk_engine.py` L564 to L570, L587 to L602;
`core/state_store.py` L867 to L877.

### 3.5 Check 5 — DAILY_TRADES

**P03-S048** — FACT. Delivery branch: condition `daily_delivery_count >= eff_max_daily_delivery`; reason "Delivery
daily trade limit reached: {n} delivery (CNC) today, max={m}". The count is today's executed trades (by
`created_at`) whose ENTRY order is CNC; no reservation term. Threshold source: `risk.max_daily_delivery_trades`.
Evidence: `capital/risk_engine.py` L644 to L658; `core/state_store.py` L879 to L893.

**P03-S049** — FACT. Intraday branch: `reserved_inflight_daily = count_live_reservations()` if present, else 0;
`authoritative_daily = settled_today + reserved_inflight_daily`; `effective_daily = max(daily_count,
authoritative_daily)`; condition `effective_daily >= self._max_daily` (the candidate is not counted, no "+1"); reason
"Daily trade limit reached: {effective_daily} (db_today={daily_count}, settled_today={settled_today},
live_reservations={reserved_inflight_daily}), max={max}". Threshold source: `risk.max_daily_trades`. HISTORICAL: the
Bug B comment (2026-06-19) cites "the 18-Jun 8-vs-5 burst" and says "REJECTED/FAILED/CANCELLED enter NEITHER term ...
so a rejection frees the slot and the next signal retries to reach max -- Rama's requirement" (an attribution by the
comment, not a statement of Rama recorded by this project). Evidence: `capital/risk_engine.py` L620 to L643, L659 to
L671.

**P03-S050** — INTERPRETATION. (a) The comment describes the live reservations as "all today's: intraday, reset daily";
`count_live_reservations()` has no product or date filter, so it also counts delivery reservations and any
reservation still live from an earlier day. (b) `daily_count` and `settled_today` have no product filter either, so
delivery entries count toward the intraday daily cap (the same asymmetry as P03-S046), while the delivery cap counts
CNC entries only. (c) The day key is the trade row's `created_at` date: a trade created today counts for the rest of
the day whatever its later status, unless it becomes CANCELLED, FAILED or REJECTED (outside the executed set), which
frees the slot. (d) Arithmetic at the committed 10: 9 counted entries pass the candidate as the tenth; 10 reject it.
Evidence: `capital/risk_engine.py` L630 to L638, L659 to L664; `core/state_store.py` L734 to L756, L831 to L853;
`capital/fund_manager.py` L1562 to L1576.

**P03-S051** — INTERPRETATION. The delivery daily branch has no reservation term, so the burst window that Bug B
closed for the intraday cap (rows written after the lock) is open for delivery entries in the same way as P03-S047.
Whether it occurred in production is UNKNOWN / NOT ESTABLISHED. Evidence: `capital/risk_engine.py` L621 to L627,
L652 to L658.

### 3.6 Check 6 — CONSECUTIVE_LOSSES

**P03-S052** — FACT. Condition: `consec >= self._max_consec`, where `consec` is the trailing loss count of today's
closed trades (P03-S053, section 4). Reason: "Consecutive loss limit reached: {consec} straight losses, max={max}". The
comment says the check is "deliberately SHARED — no delivery variant. The streak breaker is a portfolio-wide circuit
and applies to delivery entries too." FIX-183 scoped the streak to today ("A cross-day streak was a deadlock"). Threshold
source: `risk.max_consecutive_losses`. INTERPRETATION: at the committed 4, the fourth loss in a row today blocks every
new entry; the streak can end later that day only when a trade still open closes with a result that is not a loss
(the newest closed trade decides). Evidence: `capital/risk_engine.py` L345 to L350, L673 to L682.

**P03-S053** — INTERPRETATION. What the streak counts (the store read is A03's): trades with status CLOSED or
CLOSED_MANUAL, `net_pnl IS NOT NULL`, `SUBSTR(exit_time,1,10)` equal to today, newest `exit_time` first; trades of
every strategy and both books, including delivery trades entered on an earlier day and closed today. A closed row whose
`net_pnl` is NULL is skipped, neither breaking nor extending the streak; EXITING trades are not counted until they
close. Ties in `exit_time` have no secondary order. The read asks for `max_consecutive_losses + 1` rows, one more than
the decision needs (harmless). Evidence: `core/state_store.py` L972 to L1009; `capital/risk_engine.py` L349 to L350,
L805 to L817.

### 3.7 Check 7 — DAILY_LOSS

**P03-S054** — FACT. `limit = eff_daily_loss_pct * snap.total`; `daily_pnl = snap.daily_realized_pnl`;
`unrealized_mtm, mtm_fresh = self._fm.get_unrealized_mtm_status()`; `use_unrealized =
self._daily_loss_include_unrealized and mtm_fresh`; `enforced_pnl = daily_pnl + (unrealized_mtm if use_unrealized
else 0.0)`; `shadow_pnl = daily_pnl + (unrealized_mtm if mtm_fresh else 0.0)`. Condition: `enforced_pnl < 0 and
snap.total > 0 and abs(enforced_pnl) >= limit`; then `_fx_daily_loss.inc()` and the reason "Daily loss limit hit:
total_pnl={enforced_pnl:.2f} (realized={daily_pnl:.2f}{u_note}), limit={limit:.2f}", with `u_note` " +
unrealized=..." or " (realized-only)". Units: rupees; the limit is a fraction of total capital (both buckets).
Threshold source: `risk.daily_loss_limit_pct` (intraday) or `risk.delivery_daily_loss_limit_pct` (delivery).
Evidence: `capital/risk_engine.py` L684 to L731.

**P03-S055** — FACT. Logs of check 7: with the unrealized switch on and the MTM not fresh, a WARNING
"risk_engine.daily_loss.mtm_unavailable: enforcing realized-only (unrealized MTM stale/unavailable) realized=%.2f
limit=%.2f" on every call; with total above 0, a fresh MTM and the switch off, an INFO
"risk_engine.daily_loss.would_reject_with_unrealized ..." on every call where the shadow sum would reject and the
enforced sum would not. Freshness is the fund manager's: the last refresh succeeded and is at most
`_MTM_STALE_AFTER_SEC = 45.0` seconds old; the MTM values are written by the reconciler's refresh (A12's) through
`update_unrealized_mtm` and `mark_unrealized_mtm_refreshed`. Evidence: `capital/risk_engine.py` L684 to L720;
`capital/fund_manager.py` L1615 to L1625, L1648 to L1672.

**P03-S056** — INTERPRETATION. `daily_realized_pnl` is `SUM(pnl_delta) FROM fm_ledger WHERE date = today` (A03 Q-42):
net of costs, wins and losses together, so a profitable earlier trade offsets later losses before the limit is
tested, and every RESET_PNL counter-entry of the date is included (P03-S058). Arithmetic: at the committed 0.03 and a
total capital of 10,000, the limit is 300 rupees of net realized loss. HISTORICAL: the dashboard's daily-loss figure
uses only the negative `RELEASE_USED` deltas and excludes this reader because of RESET_PNL (A15's decision D2,
`ops_dashboard/docs/G2a_capacity_inventory.md` L53, L278), so the dashboard and the gate measure the day's loss
differently. Evidence: `core/state_store.py` L2646 to L2679; `capital/fund_manager.py` L1596 to L1599;
`config/system_config.yaml` L316 to L317.

**P03-S057** — INTERPRETATION. "Per book" (RE18) means a per-book percentage only: both books compare the same
account-wide realized P&L (and the same account-wide MTM) with a percentage of the same total capital. With both
committed at 0.03, the split has no effect at the committed files; it would matter only if the two values differed.
RE18's scope note says the fund manager's post-close circuit breaker stays global; that breaker is parts P04 and
P05's. Evidence: `capital/risk_engine.py` L41 to L48, L327 to L339, L693 to L695; `config/system_config.yaml` L309 to
L317.

**P03-S058** — INTERPRETATION. `reset_daily_pnl` writes a RESET_PNL row with `pnl_delta = -old_pnl`, which brings the
date's sum back to 0; the EOD job runs it at `eod_squareoff_time` 15:17 (comment: "it also does ... fund_manager.reset_daily_pnl",
committed), and a partial-failure retry can write a second RESET_PNL row (`orders/eod_squareoff.py` L253 to L255). An
entry gated after a reset on the same date would see only the realized P&L booked after the reset. The committed
`eod_entry_cutoff` is 15:15 and `entry_end` 15:00; whether any admission can reach the gate after the reset (a manual
EOD fire, the gate or retest paths) is the callers' (A06, A12) to establish. Evidence: `capital/fund_manager.py`
L1686 to L1715; `config/system_config.yaml` L47 to L53; `core/state_store.py` L2663 to L2665.

**P03-S059** — INTERPRETATION. When `snap.total <= 0`, check 7 never rejects and check 8 is skipped. Check 3 runs first
and rejects any sized entry whose bucket availability is below its margin, so these two guards decide only if a
bucket's availability can exceed a non-positive total (the fund manager's invariant, part P05's subject). Evidence:
`capital/risk_engine.py` L531 to L541, L711, L722, L736.

### 3.8 Check 8 — SECTOR_EXPOSURE

**P03-S060** — FACT. Run only when `snap.total > 0`: `projected = effective_sector_margin +
sizing_result.margin_required`; if `projected > eff_max_sector_pct * snap.total` (strict), `_fx_sector_cap.inc()`,
then in mode "enforce" a rejection "Sector exposure would exceed limit: projected={:.2f} ({:.1f}%), max={:.1f}%", and
in mode "observe" a WARNING "risk_engine.sector_cap_would_reject mode=observe verdict=WOULD_REJECT symbol=%s sector=%s
current_pct=%.1f%% projected_pct=%.1f%% threshold_pct=%.1f%% projected=%.2f total=%.2f", after which the checks
continue. The committed mode is `observe`, so the check rejects nothing at the committed files; the would-reject
WARNING is logged on every call above the threshold. Threshold source: `risk.max_sector_exposure_pct` (intraday) or
`risk.delivery_max_sector_exposure_pct` (delivery); mode `risk.sector_cap_mode`. Evidence: `capital/risk_engine.py`
L733 to L763; `config/system_config.yaml` L313 to L314, L322.

**P03-S061** — INTERPRETATION. The cap's unit is margin, not position value: the trade rows' `margin_reserved` is the
placer's `required_margin(qty, entry_price, intent)` (`qty × price / leverage`, no SL-M buffer; A10's write), the live
reservations' `margin` includes the SL-M buffer, and the candidate's `margin_required` excludes it. For an intraday
entry (leverage 5.0) a sector at the 0.40 threshold holds positions worth about twice the total capital; for a
delivery entry (leverage 1.0), 40 percent. The YAML describes the key as "max 40% of total capital in one sector" and
the schema as "max fraction of capital in one sector", without saying margin or value. Evidence:
`capital/risk_engine.py` L733 to L738; `orders/order_placer.py` L965 to L973, L1001 to L1007;
`capital/fund_manager.py` L557 to L612; `config/system_config.yaml` L208 to L210, L313; `core/config_loader.py` L785.

**P03-S062** — INTERPRETATION. As for check 7, "per book" is a per-book threshold applied to one account-wide figure:
`effective_sector_margin` sums trade rows of every product and reservations of both books in the sector. With both
thresholds committed at 0.40, the split has no effect at the committed files. Evidence: `capital/risk_engine.py`
L327 to L339, L354 to L358; `core/state_store.py` L909 to L932.

**P03-S063** — INTERPRETATION (arithmetic). (corrected at check) At the committed sizing limits a position's value is
at most 10 percent of total capital (the concentration rung, P02-S117) only because the committed tier weights are
at most 1.0 (`config/system_config.yaml` L238 to L240) and no performance weights reach the processor, so the weight
is 1.0 on every call (P02-S066, P02-S136: `signals/signal_processor.py` L236, L1120; `main.py` L3575 to L3623 passes
no `perf_weights`). The sizer applies the tier × performance multiplier after `min(risk, capital, concentration)` and
allows up to twice the rung (`capital/position_sizer.py` L602 to L605, `tiered_qty = max(1, min(tiered_qty, raw_qty *
2))`; BUG-NI17 comment L644 to L645, "can reach 2x the tightest rung"), and the YAML sets `dynamic_by_winrate: true`,
`max_multiplier: 2.0` (L241 to L243). Under the committed weights a position's margin is at most 2 percent (intraday,
leverage 5) or 10 percent (delivery, leverage 1) of total capital. With at most 5 intraday and 3 delivery positions
(P03-S046), a sector's margin sum is at most about 5 × 2 + 3 × 10 = 40 percent, plus the 5 percent buffer on any
unfilled reservation, so `projected > 0.40 × total` needs nearly every slot in one sector, including all three
delivery slots. This agrees in substance with the registry's "cap unapproachable at current sizing" (HISTORICAL,
P03-S015); total capital moving between entry and check, and the buffers, decide the edge cases. With a weight above
1.0 a HIGH-tier position could reach 20 percent of total capital in value (4 percent intraday margin, 20 percent
delivery margin), and the registry's statement would no longer follow from the counts; the same premise carries into
P03-S127 and P03-S142. Whether the threshold was ever crossed in production is UNKNOWN / NOT ESTABLISHED. Evidence:
`config/system_config.yaml` L208 to L210, L226, L238 to L243, L254, L271, L283, L313; `capital/position_sizer.py`
L494 to L500, L602 to L605, L644 to L645 (P02-S117).

### 3.9 Check 9 — CONTRARY_POSITION

**P03-S064** — FACT. When `active_direction` is not `None`: `incoming_direction = "LONG" if side == "BUY" else
"SHORT"`; contrary when incoming LONG meets active SHORT or incoming SHORT meets active LONG; then a WARNING
"CONTRARY_POSITION wash trade blocked: symbol=%s incoming=%s conflicting_position=%s" and the reason "Cannot open
{incoming} position: active {active} position exists for {symbol} (wash trade prevention)" (FIX-019). A stored
direction other than LONG or SHORT is never contrary, and any side other than exactly "BUY" counts as SHORT; the
processor always passes "BUY" or "SELL" (P02-S135). Threshold source: none (a state test). Evidence:
`capital/risk_engine.py` L765 to L786.

### 3.10 Check 10 — DUPLICATE_SYMBOL

**P03-S065** — FACT. Condition: `has_dup` (any trade of the symbol in PENDING_FILL, OPEN or PARTIAL). Reason: the
f-string "Active position or in-flight order already exists for symbol", which has no placeholder, so the symbol does
not appear in the reason. The test has no product filter and no date term. Threshold source: none. Evidence:
`capital/risk_engine.py` L788 to L794; `core/state_store.py` L934 to L948.

**P03-S066** — INTERPRETATION. Checks 9 and 10 read one predicate: both store reads select trades of the symbol in
the same three statuses, so `active_direction is not None` exactly when `has_dup` is true (barring a row change between
the two reads). Together they reject any entry on a symbol with an active trade: check 9 takes the opposite-direction
case and check 10 the rest. By code order check 9 can fire whenever an opposite-direction active trade exists.
HISTORICAL: a legacy document records "`CONTRARY_POSITION` has fired ZERO times in 109,254 signals" and, as its
OPEN-4, that "gate 3 makes gate 2 unreachable"; the code order (check 9 before check 10) does not support
"unreachable", and the count is a runtime claim not examined here (UNKNOWN / NOT ESTABLISHED). The three statuses
leave out EXITING, PENDING and UNKNOWN_IN_FLIGHT (A03 P-07, section 10). Evidence: `capital/risk_engine.py` L361 to
L364, L765 to L794; `core/state_store.py` L934 to L970; `docs/audit/rulings_1_2_verification_07aug2026.md` L80 to
L86, L397.

### 3.11 Results and summary

**P03-S067** — FACT. On a rejection the callers raise `_PipelineReject(approval.failed_check, approval.reason)`, and
A06's handlers write the signal status `REJECTED_<check>` with the reason: `REJECTED_KILL_SWITCH`,
`REJECTED_SIZING_VALID`, `REJECTED_CAPITAL`, `REJECTED_OPEN_POSITIONS`, `REJECTED_DAILY_TRADES`,
`REJECTED_CONSECUTIVE_LOSSES`, `REJECTED_DAILY_LOSS`, `REJECTED_SECTOR_EXPOSURE`, `REJECTED_CONTRARY_POSITION` or
`REJECTED_DUPLICATE_SYMBOL`; the delivery and intraday branches of checks 4 and 5 share one status each and differ
only in the reason text. The statuses of the processor's two rules are `REJECTED_STRATEGY_POSITION_LIMIT` and
`REJECTED_SYMBOL_DIRECTION_DAILY_LIMIT` (section 6). The status write and the release are A06's. Evidence:
`signals/signal_processor.py` L94 to L100, L1193 to L1217, L1324 to L1325, L1661 to L1677, L2154 to L2155, L2488 to
L2489.

**P03-S068** — FACT. Summary of the checks at the committed files (code-effective values under the `main.py` wiring;
production values UNKNOWN / NOT ESTABLISHED):

| # | Check | Threshold (key) | Committed / code-effective | Test | Books | Mode |
|---|---|---|---|---|---|---|
| 1 | KILL_SWITCH | kill-switch state (A13) | runs (switch injected) | SOFT_KILL or HARD_KILL | shared | enforce |
| 2 | SIZING_VALID | sizer result | n/a | `success` false | shared | enforce (unreachable via callers) |
| 3 | CAPITAL | bucket availability (FM) | n/a | avail < margin | bucket of the sizer | enforce |
| 4 | OPEN_POSITIONS | `risk.max_open_positions`; `risk.max_open_delivery_positions` | 5; 3 | intraday: effective total > 5; delivery: CNC open ≥ 3 | split (A5 asymmetry) | enforce |
| 5 | DAILY_TRADES | `risk.max_daily_trades`; `risk.max_daily_delivery_trades` | 10; 5 | intraday: effective daily ≥ 10; delivery: CNC today ≥ 5 | split (A5 asymmetry) | enforce |
| 6 | CONSECUTIVE_LOSSES | `risk.max_consecutive_losses` | 4 | today's trailing losses ≥ 4 | shared | enforce |
| 7 | DAILY_LOSS | `risk.daily_loss_limit_pct`; `risk.delivery_daily_loss_limit_pct`; `risk.daily_loss_include_unrealized` | 0.03; 0.03; false | net loss ≥ pct × total (realized only) | per-book pct, account-wide P&L | enforce (unrealized in shadow) |
| 8 | SECTOR_EXPOSURE | `risk.max_sector_exposure_pct`; `risk.delivery_max_sector_exposure_pct`; `risk.sector_cap_mode` | 0.40; 0.40; observe | projected margin > pct × total | per-book pct, account-wide sum | observe (logs only) |
| 9 | CONTRARY_POSITION | none | n/a | opposite-direction active trade | product-blind | enforce |
| 10 | DUPLICATE_SYMBOL | none | n/a | any active trade of the symbol | product-blind | enforce |

Evidence: sections 3.1 to 3.10; `config/system_config.yaml` L271 to L272, L283 to L284, L313 to L317, L322, L324;
`main.py` L2896 to L2925.

## 4. Helpers: the hardened sector figure, the trailing-loss count and the sector lookup

### 4.1 `_effective_sector_margin`

**P03-S069** — FACT. `_effective_sector_margin(sector, existing_sector_margin)`: `get_res = getattr(self._fm,
"get_live_reservations", None)`; if it is not callable, a WARNING "risk_engine.sector_toctou_degraded sector=%s
reason=no_get_live_reservations -- SECTOR_EXPOSURE using DB truth only; reserved-not-placed window NOT closed" and
`existing_sector_margin` is returned. Otherwise, inside `try`: `reserved = sum(r.margin for r in get_res().values() if
self._resolve_sector(r.symbol) == sector)`; `open_partial = self._store.sector_exposure(sector, statuses=("OPEN",
"PARTIAL"))`; return `max(existing_sector_margin, open_partial + reserved)`. Any exception logs the same event with
`reason=%r` and returns `existing_sector_margin`. Evidence: `capital/risk_engine.py` L422 to L468.

**P03-S070** — HISTORICAL. The docstring's design claims (FIX-185 class): `existing_sector_margin` "sums TRADE ROWS
only, so a RESERVED-NOT-PLACED reservation — fund_manager.reserve() succeeded but its PENDING_FILL trade row is written
later, OUTSIDE portfolio_lock — is invisible here"; "approve() runs inside portfolio_lock ... so the live reservation
set is a consistent read"; the partition counts "every unit ... EXACTLY ONCE": OPEN and PARTIAL rows (reservation
popped at fill) plus live reservations (reserved-not-placed plus PENDING_FILL), "open_partial + reserved therefore
never double-counts a PENDING_FILL"; the result is "floored by DB truth (covers a restart that lost in-memory
reservations but kept PENDING_FILL rows) and can ONLY harden, never loosen", and it "Degrades to DB truth — but LOUDLY
(never silently)". Evidence: `capital/risk_engine.py` L425 to L446.

**P03-S071** — INTERPRETATION. The two terms count entries once each but in different rupee bases: a live reservation's
`margin` includes the SL-M buffer (0.05 of the base margin, P03-S040), while the trade rows' `margin_reserved` is the
placer's unbuffered margin (P03-S061), and on the gate path the placer computes it from the FIX-025-adjusted entry
price (P02-S190, added at the P02 check). So `open_partial + reserved` is up to 5 percent higher, for each live reservation, than the
same entries' trade-row figures, and `max()` keeps the higher sum. The effect is a slightly stricter figure, never a
looser one; in observe mode it changes only when the WARNING of P03-S060 is logged. Evidence:
`capital/risk_engine.py` L456 to L461; `capital/fund_manager.py` L557 to L612; `orders/order_placer.py` L965 to L973.

**P03-S072** — INTERPRETATION. The reserved term resolves each reservation's sector at check time through
`_resolve_sector`, while trade rows carry the sector the placer froze at insert from the same cache method; in the
`main.py` build both use the cache loaded at boot (the lambda closes over that object, and `InstrumentCache.reload`,
which returns a new instance, has no non-test caller), so the two attributions agree for the session. `_resolve_sector`
runs once per live reservation on every approval. The degrade on a missing `get_live_reservations` logs on every call,
not once; the `main.py` fund manager has the method, so that branch is not reached there. Evidence:
`capital/risk_engine.py` L447 to L459; `orders/order_placer.py` L709 to L728; `core/instrument_cache.py` L188 to L200;
`main.py` L2439 to L2441, L2908 (text search for `.reload(`: no non-test call on the cache).

### 4.2 `_count_trailing_losses`

**P03-S073** — FACT. `_count_trailing_losses(pnls)` walks the list from its first item, counts items below
`_LOSS_THRESHOLD` (-1e-6) and stops at the first item that is not; it returns the count. Its docstring says the list
is "most-recent first" and "Breakeven trades (pnl in [-1e-6, 0]) break the streak"; any non-loss (a profit too)
breaks it. The list comes from `recent_trade_pnls(..., today=today)`, ordered by `exit_time DESC` (P03-S053).
Evidence: `capital/risk_engine.py` L805 to L817; `core/state_store.py` L988 to L998.

### 4.3 `_resolve_sector` and the sector source

**P03-S074** — FACT. `_resolve_sector(symbol)` calls `self._sector_fn(symbol)`; it returns the result when it is a
non-empty `str`; otherwise it logs a WARNING "RiskEngine: sector_lookup_fn(%r) returned %r (not a non-empty str);
using UNKNOWN" and returns "UNKNOWN"; on any exception it logs a WARNING "RiskEngine: sector_lookup_fn(%r) raised %s:
%s; using UNKNOWN" and returns "UNKNOWN". RE9: "sector_lookup_fn exception: treat as 'UNKNOWN', log WARNING"; the
caller's comment adds "do not reject". Evidence: `capital/risk_engine.py` L29, L352 to L353, L819 to L839.

**P03-S075** — FACT. `main.py` passes `sector_lookup_fn=lambda sym: instrument_cache.sector(sym)` (comment "HIGH #2:
sector from instrument_cache (was lambda: 'UNKNOWN')"); `instrument_cache` is the local bound at the pre-load (L2439 to
L2441), `None` if the load raised. `InstrumentCache.sector` returns "UNKNOWN" when the symbol is not in the cache or
its sector is blank and never raises (IC8). INTERPRETATION: (a) a symbol missing from the cache, or with a blank
sector, resolves to "UNKNOWN" with no WARNING: RE9's WARNING covers only an exception or a non-string or empty
result; (b) with `instrument_cache` `None`, every lookup raises `AttributeError` inside the lambda and is logged and
resolved to "UNKNOWN"; whether the startup checks always prevent a run without a cache is A01's (P02-S128). Evidence:
`main.py` L2432 to L2449, L2907 to L2908; `core/instrument_cache.py` L20, L257 to L267.

**P03-S076** — INTERPRETATION. "UNKNOWN" is one pooled sector for check 8: `sector_exposure("UNKNOWN")` sums every
trade row stored with that sector, and every live reservation whose symbol resolves to it, so all symbols without
sector data share one threshold. The placer stores "UNKNOWN" on a miss, a blank or a lookup error ("a distinct
bucket, never NULL, never pooled into a real sector") and raises a one-shot data-quality alert when the UNKNOWN share
of inserted trades exceeds `risk.sector_unknown_alert_pct` (committed 0.20; A10's). Rows with a NULL sector match no
sector (A03 P-14). How many traded symbols fall into UNKNOWN depends on the sector data in `config/instruments.csv`
(A05 IR-06, section 10). At the committed `observe` mode the pooled bucket only logs. Evidence:
`core/state_store.py` L909 to L932; `orders/order_placer.py` L705 to L728, L1001; `main.py` L3086;
`config/system_config.yaml` L323.

**P03-S077** — FACT. The class has eight methods (`__init__`, `_require_delivery`, `approve`, `_approve`,
`_effective_sector_margin`, `_run_checks`, `_count_trailing_losses`, `_resolve_sector`) and one closure (`reject` in
`_run_checks`); none writes to the store, the fund manager or the kill switch. Evidence: `capital/risk_engine.py` L145,
L222, L248, L258, L422, L470, L506, L805, L819.

## 5. Failure and exception behaviour

**P03-S078** — FACT. The engine's only exception handlers are in `_effective_sector_margin` (L455 to L468) and
`_resolve_sector` (L824 to L839). Everything else raised during an approval propagates out of `approve`, without the
verdict increment and without the INFO line: an exception from `get_snapshot()` (which reads the day's realized P&L from
the database), from any of the store reads (for example a database error), from `_require_delivery` (`ValueError`),
from `count_live_reservations()` or `get_unrealized_mtm_status()` (the latter is called directly, with no `getattr`
guard), or a `TypeError` from comparing a `None` or non-numeric limit (the constructor does not check the limits; the
loader does, section 9). Evidence: `capital/risk_engine.py` L248 to L256, L293 to L416, L455 to L468, L506 to L803,
L824 to L839.

**P03-S079** — FACT (the callers' routing; A06's). (corrected at check) Each of the three call sites wraps `approve` in
`try ... except BrokerError` only (L1314 to L1322, L2144 to L2152, L2480 to L2487): on a `BrokerError` it calls
`self._ks.record_api_failure(be)` (when a kill switch is set) and raises `_PipelineReject("RISK_BROKER_ERROR",
str(be))`. Any other exception leaves the path's `try` and is caught by its outer `except Exception` (L1233 to L1246,
L2340 to L2355, L2616 to L2628), which logs at ERROR with the traceback (`traceback.format_exc()`, L1236, L2343,
L2619), writes the signal status `PLACEMENT_FAILED` with the exception text (L1238, L2345, L2620), releases a
reservation only when one is set (none exists at approval, which precedes `reserve`) and, in `finally`, decrements the
processor's in-flight counter only when it was incremented (L1248 to L1258, L2357 to L2364, L2630 to L2636).
`admit_prepared` makes the same status write, release (L1684 to L1688) and decrement (L1693 to L1698), but its ERROR
line carries no traceback (L1682, `f"allocator admit exception for ...: {exc}"`). INTERPRETATION: an exception in the
engine refuses the entry (no reservation, no order) but is recorded as a placement failure, not as a risk rejection.
Evidence: `signals/signal_processor.py` L1233 to L1258, L1314 to L1322, L1681 to L1698, L2144 to L2152, L2340 to
L2364, L2480 to L2487, L2616 to L2636.

**P03-S080** — INTERPRETATION. `RISK_BROKER_ERROR` cannot be produced by the engine's code at the baseline: the engine
makes no broker call (no adapter is passed to it), and none of its dependencies raises `BrokerError` (text search:
no occurrence in `capital/risk_engine.py`, `capital/fund_manager.py`, `core/state_store.py` or
`core/instrument_cache.py`; the two occurrences in `capital/kill_switch.py`, L813 and L836, are comments in another
method). So the `record_api_failure` call tied to the risk approval is not reached (as P02-S111 records for the
sizing call). Evidence: the text searches named; `capital/risk_engine.py` L145 to L191.

**P03-S081** — INTERPRETATION. Direction of each failure or absence in the engine (processor rules: section 6):

| Element | Behaviour on failure or absence | Direction | In the `main.py` build |
|---|---|---|---|
| a store read, the snapshot, the reservation count or the MTM status raises | exception; entry recorded `PLACEMENT_FAILED` | closed (no trade) | possible (database errors); occurrence UNKNOWN |
| a delivery limit is `None` | CRITICAL log, `ValueError`; `PLACEMENT_FAILED` | closed | not reached (schema requires the keys) |
| `kill_switch` is `None` | check 1 skipped; one WARNING at construction | open | not reached (switch built; live boot refuses without it) |
| `count_live_reservations` missing | 0, silently; checks 4 and 5 fall back to the pre-FIX-185 and pre-Bug B counts | open (less strict), no log | not reached (method exists) |
| `get_live_reservations` missing, or the hardened read raises | the DB-truth sector figure; WARNING each time | open (less strict), logged | missing: not reached; a raise (for example from the OPEN/PARTIAL read) is possible |
| sector lookup raises or returns a non-string or empty value | "UNKNOWN", WARNING; entry continues | open (pooled bucket) | reached only without a cache (P03-S075) |
| a symbol missing from the cache or with a blank sector | "UNKNOWN", no WARNING | open (pooled bucket) | depends on `config/instruments.csv` (A05 IR-06) |
| MTM stale with the unrealized switch on | realized-only, WARNING ("never block-all") | open for the unrealized term | not reached at the committed `false` |
| `sector_cap_mode` not "observe" or "enforce" at the constructor | "observe", no log | open | not reached (loader rejects other values) |

Evidence: P03-S017, P03-S019, P03-S027, P03-S069, P03-S074, P03-S075; `capital/risk_engine.py` L202, L605 to L606,
L660 to L661, L690 to L691, L704 to L709; `core/config_loader.py` L869 to L874.

**P03-S082** — FACT. What reaches the kill switch from this part: the engine only reads `is_active()`; it calls no
kill-switch method that changes state. Checks 6 and 7 refuse entries; they do not trip the kill switch (RE7: "risk_engine
is a gate, not a monitor"). The only kill-switch write tied to the risk call is the processor's `record_api_failure` on
`RISK_BROKER_ERROR` (P03-S079), which is not reached (P03-S080). The fund manager's post-close daily-loss breach, with
its `on_daily_loss_breach` callback built with the kill switch in `main.py`, is parts P04 and P05's, and the kill
switch's implementation is A13's. Evidence: `capital/risk_engine.py` L25 to L26, L366 to L369; `main.py` L2727 to
L2735; `capital/kill_switch.py` L510 to L526, L791 to L803.

**P03-S083** — FACT. (corrected at check) Log events of the engine (logger `get_logger("risk_engine")`, `main.py`
L2912; %-style messages, no `extra` fields): eleven log calls (`self._log.` at L217, L233, L408, L449, L463, L705,
L715, L754, L777, L828, L835): CRITICAL `risk_engine.delivery_limit_missing`; WARNING at construction for a missing
kill switch; WARNING `risk_engine.sector_toctou_degraded` (two forms); WARNING `RiskEngine: sector_lookup_fn(...)` (two
forms); WARNING `risk_engine.daily_loss.mtm_unavailable`; WARNING `risk_engine.sector_cap_would_reject`; WARNING
`CONTRARY_POSITION wash trade blocked`; INFO `risk_engine.daily_loss.would_reject_with_unrealized`; INFO
`risk_engine.approve` on every verdict. None is rate-limited: each per-call WARNING repeats on every call that reaches
its logging point while its condition holds, whatever the final verdict (the sector would-reject WARNING in observe
mode is also logged on calls that checks 9 or 10 then reject, and not on calls rejected at checks 1 to 7; the MTM
WARNING is reached only by calls that pass checks 1 to 6). Evidence: `capital/risk_engine.py` L217 to L220, L233 to
L236, L449 to L453, L463 to L467, L705 to L709, L715 to L720, L754 to L763, L777 to L781, L408 to L414, L828 to
L838.

**P03-S084** — FACT. (corrected at check) Apart from check 9's WARNING (L777 to L781), the engine logs a rejection
only in the INFO verdict line (`approved=False failed_check=<name>`, L408 to L414). The processor logs the rejection
at INFO on each of the three paths, with its own text (FCFS "Signal ... rejected at {check}: {reason}", L1194 to
L1196; gate "Gate signal ... rejected at ...", L2310 to L2312; retest "Retest signal ... rejected at ...", L2595), and
stores it as the signal status; `admit_prepared` writes the status (L1662) with no INFO line (A06's). Evidence:
`capital/risk_engine.py` L408 to L414, L777 to L781; `signals/signal_processor.py` L1193 to L1201, L1662, L2310 to
L2312, L2595.

## 6. The processor's cap and direction rules (`signals/signal_processor.py`, A06's file; A09 decision content, D-44 P1)

### 6.1 `_enforce_strategy_position_cap` (L744 to L780)

**P03-S085** — HISTORICAL. The docstring (H-7, Wave-5) states that the method "MUST be called while holding
self._fm.portfolio_lock, immediately before reserve(), so the count reflects every reservation already committed under
the lock — closing the TOCTOU where a Chartink burst (one webhook -> N symbols -> up to `worker_count` workers on the
SAME strategy) each read the same stale outside-lock count and all passed, blowing a cap of N"; that the count
"mirrors risk_engine's global FIX-185 OPEN_POSITIONS": the strategy's OPEN and PARTIAL trades plus its live
reservations, floored by the database active count including PENDING_FILL, "+1 for THIS candidate"; and that it
"De-duplicates the three former outside-lock copies". Evidence: `signals/signal_processor.py` L745 to L759.

**P03-S086** — FACT. `max_strat_pos = getattr(strategy_obj, "max_concurrent_positions", 2)`. One raw SQL read through
`self._store.fetch_one`: `SELECT SUM(CASE WHEN status IN ('OPEN','PARTIAL') THEN 1 ELSE 0 END) AS open_partial,
SUM(CASE WHEN status IN ('OPEN','PARTIAL','PENDING_FILL') THEN 1 ELSE 0 END) AS active FROM trades WHERE strategy = ?`
(the strategy name); a NULL sum (no rows) is taken as 0. `reserved = self._fm.count_live_reservations_for_strategy(
strategy_name)` (live reservations whose `strategy` tag equals the name, counted under the fund manager's lock).
`effective = max(open_partial + reserved, active_incl_pending) + 1`; when `effective > max_strat_pos` it raises
`_PipelineReject("STRATEGY_POSITION_LIMIT", f"{strategy_name} at cap: {effective - 1}/{max_strat_pos} open+in-flight
(open_partial=..., reserved=..., active_incl_pending=...)")`. Evidence: `signals/signal_processor.py` L760 to L779;
`capital/fund_manager.py` L1578 to L1589; `core/state_store.py` L564 to L574.

**P03-S087** — INTERPRETATION (arithmetic). At a cap of 2: one open, pending or reserved entry of the strategy gives
`effective` 2 and the candidate passes as the second; two give 3 and it is rejected. The rule therefore holds at most
`max_concurrent_positions` such entries per strategy, with no date filter (active statuses only), counted by the
strategy name stored on the trade row and by the reservation tag that each path passes to `reserve`
(`strategy=strategy_name`). Unlike the engine's intraday cap it has no processor in-flight term; it relies on the
reservations made under the same lock. A strategy has one intent, so each count stays within one book. Evidence:
`signals/signal_processor.py` L768 to L773, L1328 to L1331, L2158 to L2161, L2491 to L2493.

**P03-S088** — FACT. (corrected at check) The `getattr` default 2 equals the schema default
(`max_concurrent_positions: int = 2`, "FIX-135 Item 42: per-strategy position cap", `strategies/schema.py` L127); the
processor's strategy objects are the loader's `StrategyConfig` instances (`strategies/loader.py` L102 to L110), which
always carry the field, so the `getattr` default is not reached in the `main.py` build. No validator in
`strategies/schema.py` names the field (the field validators run from L143 to L286, with a `model_validator` at L300):
a value of 0 or below would reject every signal of that strategy (the effective count is at least 1). Committed
values, over sixteen strategy files: 2 in twelve (eleven enabled ones and `pb01_breakout_retest`, `enabled: false`,
L30, `max_concurrent_positions: 2`, L65) and 3 in four (`gap_fade_long`, `gap_fade_short`, `gap_go_long`,
`gap_go_short`, all enabled, INTRADAY); over the 15 enabled strategies the caps sum to 28 for the 12 intraday
strategies (eight at 2, four at 3) and 6 for the 3 delivery strategies (arithmetic). INTERPRETATION: the global caps
(5 open positions; 3 delivery positions) bind before the per-strategy caps in aggregate; a per-strategy cap binds for
a burst from one strategy. Evidence: `strategies/schema.py` L127, L143 to L300 (validators); `strategies/loader.py`
L102 to L110; `config/strategies/*.yaml` (`max_concurrent_positions:`, `enabled:`, `intent:`);
`config/system_config.yaml` L267 to L271.

**P03-S089** — FACT (cross-part pointer, part P04). `FundManager.release_slm_buffer` rebuilds the reservation without
passing `strategy`, so the rebuilt reservation's tag is `None` and it would drop out of the per-strategy count; the
method has no non-test caller at the baseline (text search), so this is not reached in the `main.py` build. Evidence:
`capital/fund_manager.py` L689 to L760 (rebuild L744 to L756), L230 to L241; `git grep release_slm_buffer` outside
tests and documents: only `capital/fund_manager.py`.

**P03-S090** — FACT. The cap's status sets are literals in the processor (OPEN, PARTIAL; OPEN, PARTIAL,
PENDING_FILL), the same three-value "active" set as the store's methods (A03 P-07), so EXITING, PENDING and
UNKNOWN_IN_FLIGHT trades of the strategy are not counted. The cap runs before `approve`, so a signal it rejects is not
counted by the engine's verdict counter and leaves no engine log line. Evidence: `signals/signal_processor.py` L762 to
L765, L1311, L1315.

### 6.2 `_pipeline_for_intent` (L781 to L800)

**P03-S091** — FACT. A `@staticmethod` that imports `_INTRADAY_INTENTS` and `_POSITIONAL_INTENTS` from
`capital.fund_manager` inside a `try` and returns "delivery" for an intent in the positional set (DELIVERY),
"intraday" for one in the intraday set (INTRADAY, COVER_ORDER, BRACKET_ORDER), and `None` for any other intent or on
any exception ("never break admission"). Its docstring: "Imported from `capital.fund_manager`, NOT re-declared: those
sets are what `reserve()` itself branches on ... An UNKNOWN intent returns None, which scopes the gate ACCOUNT-WIDE --
i.e. it falls back to the stricter pre-Tick-2 behaviour. Fail-closed." Evidence: `signals/signal_processor.py` L781
to L800; `capital/fund_manager.py` L100 to L101.

**P03-S092** — INTERPRETATION. A strategy's intent can only be INTRADAY or DELIVERY (P02-S138), so `None` can arise in
the `main.py` build only from a failed import. The book named here, the sizer's `bucket` and the fund manager's
reservation bucket agree at the baseline (P03-S036). Evidence: `strategies/schema.py` L152 to L158;
`signals/signal_processor.py` L792 to L800.

### 6.3 `_enforce_one_trade_per_symbol_direction` (L802 to L865)

**P03-S093** — FACT. The rule first evaluates `bool(getattr(self._risk, "_one_trade_per_symbol_direction", False))`
and returns at once, before any store read, when it is false ("DEFAULT OFF ... byte-identical"). The flag is the risk
engine's private attribute (P03-S013), set from `risk.one_trade_per_symbol_direction_per_day`, committed `true`
(section 9). INTERPRETATION: at the committed files the rule is on; a renamed attribute would turn it off without
notice (A06 EV-10 records this private read; section 10). Evidence: `signals/signal_processor.py` L804 to L807, L834
to L835; `capital/risk_engine.py` L203; `config/system_config.yaml` L302.

**P03-S094** — FACT. When on: `direction = "LONG" if str(side).upper() == "BUY" else "SHORT"`; `today =
now_ist().date().isoformat()`; `pipeline = SignalProcessor._pipeline_for_intent(intent)` (class-qualified, with the
comment that an instance lookup on the tests' minimal stub raised `AttributeError`); `n =
self._store.count_executed_trades_today_for_symbol_direction(symbol, direction, today, pipeline=pipeline)`; when `n >=
1` it raises `_PipelineReject("SYMBOL_DIRECTION_DAILY_LIMIT", f"{symbol} {direction} already traded today in the
{book} book ({n} executed trade(s)); one completed trade per symbol+direction per day, per pipeline")`, with `book =
pipeline or "account-wide"`. The three paths pass `intent=getattr(strategy_obj, "intent", None)`. Evidence:
`signals/signal_processor.py` L836 to L864, L1312 to L1313, L2142 to L2143, L2478 to L2479.

**P03-S095** — FACT (the store's query; A03's, interface only). `SELECT COUNT(DISTINCT t.trade_id) FROM trades t LEFT
JOIN orders o ON o.trade_id = t.trade_id AND o.leg = 'ENTRY' WHERE t.symbol = ? AND t.direction = ? AND
SUBSTR(t.created_at, 1, 10) = ? AND t.status IN (<executed set>)`, plus, for `pipeline="delivery"`, `AND (o.product IS
NULL OR o.product = 'CNC')` and, for `pipeline="intraday"`, `AND (o.product IS NULL OR o.product <> 'CNC')`; no scope
for `None`. The executed set is `_EXECUTED_TRADE_STATUSES` (PENDING_FILL, OPEN, PARTIAL, EXITING, CLOSED,
CLOSED_MANUAL), reused "deliberately". The docstring explains the fail-closed NULL handling ("a trade whose product
cannot be resolved (no ENTRY order row) matches BOTH pipelines"), the delivery closed set with intraday as its
complement, and `COUNT(DISTINCT ...)` against several ENTRY legs. Evidence: `core/state_store.py` L734 to L736, L758
to L822.

**P03-S096** — INTERPRETATION. (corrected at check) Effect at the committed files: once a symbol has one entry in the
executed set (a placed PENDING_FILL entry counts, as do OPEN, PARTIAL, EXITING, CLOSED and CLOSED_MANUAL) in one
direction, created on the IST date and in the same book, every further entry on that symbol, direction and book is
refused for the rest of the date; an entry that ends CANCELLED, FAILED or REJECTED leaves the set and frees the slot;
the opposite direction is not affected ("a REVERSAL ... a different bet"); a delivery trade does not spend the intraday
slot or the reverse (TICK 2), while the account-wide DUPLICATE_SYMBOL check still refuses any entry while either trade
is active (P03-S066). The processor docstring says "at most ONE executed trade per symbol+DIRECTION per trading day"
(L804); the "COMPLETED" wording is in the engine's parameter comment (`capital/risk_engine.py` L175), the YAML comment
(`config/system_config.yaml` L285) and the loader comment (`core/config_loader.py` L778), and in lower case in the
rejection reason ("one completed trade per symbol+direction per day, per pipeline", L862 to L863) and the TICK 2
comment ("DAY-scoped completed-trade rule", L844). That "completed" label is looser than the code, which counts
executed entries, filled or not; since an active entry is already refused by check 10, the difference concerns only
the label under which a second attempt is refused. Evidence: `signals/signal_processor.py` L804 to L823, L841 to
L848, L857 to L864; `core/state_store.py` L775 to L800.

**P03-S097** — HISTORICAL. The docstring's rationale: on 27-Jul a symbol "entered 10:02:17 @418.75, exited TGT 10:13:31
@425.05, and re-entered 80 SECONDS later ... then stopped out", because "the open-position guard is a QUEUE, not a
filter"; "SCOPE IS symbol + DIRECTION, not symbol alone"; it is called inside `portfolio_lock` beside the H-7 cap "so
the rejection is recorded the same way ... under its OWN code". The TICK 2 comment (09-Aug-2026) says "Ruling 2's
account-wide simultaneous-OPEN rule is gate 3 and is UNCHANGED" and that the day-scoped change implements "Ruling 2's
own second clause ('eligible again the instant it is flat')". The YAML comment says "27-Jul EVENING: TURNED ON by Rama.
Earliest LIVE = MON 3-Aug 08:15" and calls the rule "a JUDGEMENT, not a measured optimum". These are the legacy's
statements and attributions; the incident and the dates were not examined. Evidence: `signals/signal_processor.py`
L804 to L833, L841 to L853; `config/system_config.yaml` L285 to L302.

**P03-S098** — INTERPRETATION. The day key is the trade row's `created_at` date, not its exit date: a delivery
position entered on an earlier day and still held does not count for today under this rule (check 10 still refuses
the symbol while it is active), and a trade created today keeps counting after it closes. Evidence:
`core/state_store.py` L816 to L818; `capital/risk_engine.py` L788 to L794.

**P03-S099** — INTERPRETATION. The rule, like checks 9 and 10, reads trade rows only. A concurrent entry on the same
symbol that has reserved but not yet written its trade row (written by the placer after the lock is released) is
invisible to all three; the live reservations, which checks 4, 5 and 8 add for this window, are not consulted here.
Whether the receiver's per-symbol in-flight claim (A06) covers that window on every path is A06's to establish
(pointer: the gate and retest paths do not call `_in_flight_release`; the FCFS path and `admit_prepared` do).
Evidence: `signals/signal_processor.py` L855 to L856, L1267 to L1269, L1699 to L1701; `capital/risk_engine.py`
L361 to L364, L621 to L627.

**P03-S100** — FACT. Neither rule catches an exception (apart from the import in `_pipeline_for_intent`): a store or
fund-manager exception inside `portfolio_lock` propagates to the path's outer handler and is recorded as
`PLACEMENT_FAILED` (A06's routing, P03-S079); `count_live_reservations_for_strategy` is called directly, with no
`getattr` guard, unlike the engine's FIX-185 reads. Evidence: `signals/signal_processor.py` L744 to L780, L802 to
L865.

### 6.4 Other reads of the engine's private attributes in the processor

**P03-S101** — FACT. The processor's metrics gauges read `int(getattr(self._risk, "_max_daily", 0) or 0)` and recompute
the intraday daily usage as `max(daily_count, settled_today + in_flight)` with `in_flight =
count_live_reservations()`, mirroring check 5's intraday branch ("identical to risk_engine's effective_daily"); the
comment calls the maximum "the configured daily cap (live_test override aware)", while the live-test overrides were
deleted in BUILD 1 (24-Jun). INTERPRETATION: a renamed attribute would show a maximum of 0 (display only; the block is
guarded by `except Exception: pass`); the "live_test" wording is stale. Evidence: `signals/signal_processor.py` L711
to L737; `core/config_loader.py` L818 to L822.

## 7. The admission order under `portfolio_lock` (the A09 contract; A06 keeps the sequencing, counter, statuses and routing)

**P03-S102** — FACT. On each path the admission steps after a successful sizing are, in order: the in-flight increment
under `_in_flight_lock`, keeping `processor_in_flight = self._in_flight_count` (the value after this admission's own
increment); `with self._fm.portfolio_lock:`; the per-strategy cap; the symbol-direction rule; `self._risk.approve(symbol,
side, strategy_obj.intent, sizing, signal_id, processor_in_flight_count=processor_in_flight)` inside `try ... except
BrokerError` (`RISK_BROKER_ERROR`); `if not approval.approved: raise _PipelineReject(approval.failed_check,
approval.reason)`; `self._fm.reserve(symbol, sizing.qty, <price>, strategy_obj.intent, signal_id,
strategy=strategy_name)` inside `try ... except BrokerError` (`RESERVE_BROKER_ERROR`); `if not reservation.success:
raise _PipelineReject("RESERVE_FAILED", reservation.reason_if_failed)`; keeping the reservation id; and the status
`RESERVED`, written inside the lock.

| Step | FCFS and enforce (`_admit_and_place`) | Gate (`continue_from_gate`) | Retest (`continue_from_retest`) |
|---|---|---|---|
| in-flight increment | L1302 to L1305 | L2133 to L2136 | L2469 to L2472 |
| `portfolio_lock` | L1307 | L2138 | L2474 |
| per-strategy cap | L1311 | L2141 | L2477 |
| symbol-direction rule | L1312 to L1313 | L2142 to L2143 | L2478 to L2479 |
| `approve` (+ `BrokerError`) | L1314 to L1322 | L2144 to L2152 | L2480 to L2487 |
| rejection raised | L1324 to L1325 | L2154 to L2155 | L2488 to L2489 |
| `reserve` (+ `BrokerError`) | L1327 to L1335 (price `entry_price`) | L2157 to L2165 (stored `entry_price`) | L2490 to L2497 (`entry_est`) |
| reservation failure raised | L1337 to L1338 | L2167 to L2168 | L2498 to L2499 |
| reservation id kept | L1340 | L2170 | L2500 |
| status `RESERVED` | L1344 | L2171 | L2501 |

The three paths are the same at every step except the price passed to `reserve` (P02-S147). Evidence:
`signals/signal_processor.py` lines in the table.

**P03-S103** — FACT. `portfolio_lock` is the fund manager's internal `RLock` (`self._lock`). Its docstring: the
processor "wraps RiskEngine.approve + FundManager.reserve in `with fm.portfolio_lock:` so two concurrent signals
targeting the same sector/bucket cannot both pass approve and then both reserve ... It is an RLock, so
reserve()/release() (which take the same lock internally) can be called by code holding portfolio_lock without
deadlock." The fund-manager methods read by the engine (`get_snapshot`, `count_live_reservations`,
`get_live_reservations`, `get_unrealized_mtm_status`) and by the cap (`count_live_reservations_for_strategy`) take the
same lock re-entrantly. The FCFS comment: "Audit 1.2 / Portfolio Lock: approve + reserve must be a single critical
section." Evidence: `capital/fund_manager.py` L426 to L443, L1543 to L1560, L1562 to L1591, L1596, L1665;
`signals/signal_processor.py` L1290 to L1301.

**P03-S104** — INTERPRETATION. Within one admission, under the lock, the capital buckets and the live reservations
read by the cap, the engine and `reserve` cannot be changed by another admission or by any fund-manager mutation, all
of which take the same lock. Trade rows are written by the placer, the order monitor and other components without
that lock, so each store read sees the rows that exist at that moment (A03 P-13). The decisions that add the live
reservations (checks 4 and 5 on the intraday branch, the check 8 hardening, the per-strategy cap) are therefore
consistent with the reservation step; the decisions that read trade rows only (checks 4 and 5 on the delivery branch,
checks 9 and 10, the symbol-direction rule) can miss an entry that has reserved but not yet written its row
(P03-S047, P03-S051, P03-S099). Evidence: as cited; `capital/risk_engine.py` L621 to L627.

**P03-S105** — FACT (count from the code). Database reads made while `portfolio_lock` is held, per admission at the
committed files (symbol-direction rule on): the cap's SQL (1); the rule's query (1); in the engine the snapshot's
realized-P&L read (1), the five unconditional counts (5), the streak read (1), the two sector reads (2) and the
duplicate and direction reads (2); for a delivery entry the two delivery counts (2). That is 13 reads for an intraday
entry and 15 for a delivery entry, followed by `reserve`'s ledger write and the `RESERVED` status write. A03 P-12
records that store waits can occur while this lock is held; contention at run time is UNKNOWN / NOT ESTABLISHED.
Evidence: `signals/signal_processor.py` L761 to L767, L855 to L856; `capital/risk_engine.py` L296 to L364, L460;
`capital/fund_manager.py` L1599; `core/state_store.py` L564 to L586.

**P03-S106** — FACT. The `processor_in_flight_count` contract: the value is the processor's counter immediately after
this admission's own increment, read under `_in_flight_lock` before `portfolio_lock` is taken, so it includes the
candidate (FIX-181's premise, P03-S043); each path decrements the counter in its `finally` only if it incremented it
(FIX-165c). The counter and its maintenance are A06's; the engine uses the value only in check 4's intraday branch
(P03-S021). Evidence: `signals/signal_processor.py` L1248 to L1258, L1302 to L1305, L2133 to L2136, L2357 to L2364,
L2469 to L2472, L2630 to L2636; `capital/risk_engine.py` L578 to L585.

**P03-S107** — FACT. A refusal inside the lock (cap, symbol-direction rule, engine, reservation failure) raises
`_PipelineReject`, which leaves the `with` block (the lock is released) and reaches the path's handler, which writes
`REJECTED_<check>` and releases a reservation only if the reservation id is set; the id is set only after a successful
`reserve` (L1340, L2170, L2500). INTERPRETATION: a refused admission holds no capital, and its status is written after
the lock is released. Evidence: `signals/signal_processor.py` L1193 to L1217, L1307 to L1344, L2138 to L2171, L2309
to L2333, L2474 to L2501, L2594 to L2615.

**P03-S108** — FACT (A06's sequencing, listed only as the points where an approved and reserved entry can still be
refused). After the lock: the FIX-070 kill-switch re-check (`is_active("entry")`, `KILL_SWITCH_LATE`) and the shutdown
check (`SHUTDOWN`), each releasing the reservation; the entry throttle (`ENTRY_THROTTLED`, releasing it; A06 ET-06);
then placement, after which the reservation belongs to the placer ("placer owns it now"), or, on a placement timeout,
stays with the reconciler's recovery. INTERPRETATION: an approval is not a guarantee of an order; a refused approved
entry's reservation is released, so it drops out of the live-reservation terms of checks 4, 5 and 8 and never reaches
the trade-row counts, while the engine's verdict counter has already counted the approval. Evidence:
`signals/signal_processor.py` L1384 to L1418, L1461, L1464 to L1483, L2206 to L2232, L2267, L2519 to L2536, L2563.

## 8. The construction in `main.py` (A01's file; interface only)

**P03-S109** — FACT. `main.py` imports `RiskEngine` (L55) and builds it once, after the Q4(b) kill-switch check
(L2881 to L2889): `risk_cfg = app_config.system.risk` (L2891), then `risk_engine = RiskEngine(...)` with every
argument by keyword (L2896 to L2925):

| Parameter | Value passed | Source | `main.py` line |
|---|---|---|---|
| `fund_manager` | the `FundManager` built at L2718 | wiring | L2897 |
| `state_store` | the `StateStore` built at L2233 | wiring | L2898 |
| `max_open_positions` | `risk_cfg.max_open_positions` | `risk.max_open_positions` | L2899 |
| `max_daily_trades` | `risk_cfg.max_daily_trades` | `risk.max_daily_trades` | L2900 |
| `one_trade_per_symbol_direction_per_day` | `risk_cfg.one_trade_per_symbol_direction_per_day` | `risk.one_trade_per_symbol_direction_per_day` | L2901 |
| `max_sector_exposure_pct` | `risk_cfg.max_sector_exposure_pct` | `risk.max_sector_exposure_pct` | L2902 |
| `max_consecutive_losses` | `risk_cfg.max_consecutive_losses` | `risk.max_consecutive_losses` | L2903 |
| `daily_loss_limit_pct` | `risk_cfg.daily_loss_limit_pct` | `risk.daily_loss_limit_pct` | L2904 |
| `daily_loss_include_unrealized` | `risk_cfg.daily_loss_include_unrealized` | `risk.daily_loss_include_unrealized` | L2906 |
| `sector_lookup_fn` | `lambda sym: instrument_cache.sector(sym)` | the pre-loaded cache (file `config/instruments.csv`, not a key) | L2908 |
| `sector_cap_mode` | `risk_cfg.sector_cap_mode` | `risk.sector_cap_mode` | L2911 |
| `logger` | `get_logger("risk_engine")` | wiring | L2912 |
| `kill_switch` | the `KillSwitch` built at L2243 | wiring | L2913 |
| `max_open_delivery_positions` | `risk_cfg.max_open_delivery_positions` | `risk.max_open_delivery_positions` | L2918 |
| `max_daily_delivery_trades` | `risk_cfg.max_daily_delivery_trades` | `risk.max_daily_delivery_trades` | L2919 |
| `delivery_max_sector_exposure_pct` | `risk_cfg.delivery_max_sector_exposure_pct` | `risk.delivery_max_sector_exposure_pct` | L2923 |
| `delivery_daily_loss_limit_pct` | `risk_cfg.delivery_daily_loss_limit_pct` | `risk.delivery_daily_loss_limit_pct` | L2924 |

Evidence: `main.py` L55, L2233, L2243, L2718, L2881 to L2925.

**P03-S110** — FACT. All seventeen constructor parameters are passed; no constructor default is left in place. The
comment at L2892 to L2895 records that the FIX-190 `live_test_mode` swap was removed in BUILD 1 (#3, 24-Jun) and that
"The base caps below are now the sole authority in both paper and live". No `try` surrounds the construction; the
constructor raises nothing itself. Evidence: `main.py` L2891 to L2925; `capital/risk_engine.py` L145 to L220.

**P03-S111** — HISTORICAL / FACT. The NI-12 comment (23-Aug-2026) at the delivery count caps says "force_intraday_only
is FALSE (:89), CNC entries DO reach the positional branch, and these caps are LIVE"; the YAML comment above the
delivery caps cites the master switches as ":89", ":102" and ":96". FACT: at the baseline `force_intraday_only: false`
is at `config/system_config.yaml` L142, `trade_type: BOTH` at L149 and `delivery_enabled: true` at L155.
INTERPRETATION: the values stated in the comments match the committed file; their line references are stale.
Evidence: `main.py` L2914 to L2917; `config/system_config.yaml` L142, L149, L155, L276 to L277.

**P03-S112** — FACT. The same key `risk.daily_loss_limit_pct` is also passed to the fund manager for its post-close
daily-loss breach (L2727; parts P04 and P05), and `risk.sector_unknown_alert_pct` to the order placer (L3086; A10's).
No other `risk.*` key is read by `main.py`. Evidence: `main.py` L2727, L2891 to L2925, L3086 (text search for
`risk_cfg.` and `system.risk.`).

**P03-S113** — FACT. Hand-offs of the engine: `risk_engine=risk_engine` to the `SignalProcessor` (L3581), stored as
`self._risk` (`signals/signal_processor.py` L204); and, when `portfolio_allocator.allocator_mode` is not "off"
(committed "shadow", P02-S150, corrected at check), `max_open=int(getattr(risk_engine, "_max_open", 5))` to the
`PortfolioAllocator` (L3639, A01 C36d), which computes free slots as `max(0, max_open - active_count_fn())` with
`active_count_fn=store.count_active_positions` (A18's). No other non-test code receives the engine (text search for
`risk_engine` in `main.py`). INTERPRETATION: the allocator's free-slot figure uses the global cap against the database
active count of both books, without the reservations or the processor's in-flight count that check 4 adds (A18's
logic; interface only). Evidence: `main.py` L3575 to L3581, L3631 to L3651; `allocation/portfolio_allocator.py` L41,
L52, L162 to L172.

**P03-S114** — FACT. The engine is built after the fund manager (L2718) and its rehydration (L2815 to L2825,
P02-S127), and after the sizer (L2839 to L2863), before the signal processor (L3575). The lambda reads `main`'s local
`instrument_cache`, bound at L2439 (`None`) and L2441 (the load) and not rebound later (text search). INTERPRETATION:
the engine's sector lookup uses the cache loaded at boot for the whole session (P03-S072). Evidence: `main.py` L2439
to L2441, L2718, L2815 to L2825, L2839 to L2863, L2896 to L2925, L3575.

## 9. Configuration keys read by this part, with code defaults

Committed values are from `config/system_config.yaml` and `config/strategies/*.yaml` at the baseline; the loader is
`core/config_loader.py` (`RiskConfig` L747 to L881, `model_config = ConfigDict(extra="forbid")` L748;
`SystemConfig.risk` L2000). Production values are UNKNOWN / NOT ESTABLISHED for every key (no production file
examined).

**P03-S115** — FACT. The `risk:` keys:

| Key (YAML line) | Committed value | Schema (loader lines): type, validation, schema default | Reaches | Constructor default | Code-effective value (`main.py` build) |
|---|---|---|---|---|---|
| `risk.max_open_positions` (L271) | 5 | `int`, required; at least 1 (L749, L824 to L829) | engine `_max_open` (`main.py` L2899); allocator via `_max_open` (L3639) | none | 5 |
| `risk.max_daily_trades` (L272) | 10 | `int`, required; at least 1 (L750, L824 to L829) | engine `_max_daily` (L2900); processor metrics via `_max_daily` | none | 10 |
| `risk.max_open_delivery_positions` (L283) | 3 | `Optional[int]`, no default; `null` rejected; at least 1 (L776, L831 to L846) | engine (L2918) | `None` (refuses on use) | 3 |
| `risk.max_daily_delivery_trades` (L284) | 5 | as above (L777, L831 to L846) | engine (L2919) | `None` (refuses on use) | 5 |
| `risk.one_trade_per_symbol_direction_per_day` (L302) | true | `bool`, default `False` (L784) | engine attribute (L2901), read by the processor's rule | `False` | true (rule on) |
| `risk.max_sector_exposure_pct` (L313) | 0.40 | `float`, required; 0 < x ≤ 1 (L785, L848 to L853) | engine (L2902) | none | 0.40 (observe mode) |
| `risk.delivery_max_sector_exposure_pct` (L314) | 0.40 | `Optional[float]`, no default; `null` rejected; 0 < x ≤ 1 (L799, L855 to L867) | engine (L2923) | `None` (refuses on use) | 0.40 (observe mode) |
| `risk.max_consecutive_losses` (L315) | 4 | `int`, required; at least 1 (L786, L824 to L829) | engine (L2903) | none | 4 |
| `risk.daily_loss_limit_pct` (L316) | 0.03 | `float`, required; 0 < x ≤ 1 (L787, L848 to L853) | engine (L2904); fund manager (L2727) | none | 0.03 |
| `risk.delivery_daily_loss_limit_pct` (L317) | 0.03 | `Optional[float]`, no default; `null` rejected; 0 < x ≤ 1 (L800, L855 to L867) | engine (L2924) | `None` (refuses on use) | 0.03 |
| `risk.sector_cap_mode` (L322) | observe | `str`, default "observe"; "observe" or "enforce" (L815, L869 to L874) | engine (L2911) | "observe" (and coercion) | observe |
| `risk.sector_unknown_alert_pct` (L323) | 0.20 | `float`, default 0.20; 0 to 1 (L816, L876 to L881) | order placer (L3086), not the engine | n/a | 0.20 (A10's) |
| `risk.daily_loss_include_unrealized` (L324) | false | `bool`, default `False` (L806) | engine (L2906) | `False` | false (shadow) |
| `risk.price_drift_threshold` (L325) | 0.005 | `float`, default 0.005 (L807) | not passed by `main.py` (A02 K-08, K-49); the placer's own default 0.005 applies (A10's) | n/a | not used by the engine |

Evidence: `config/system_config.yaml` L261 to L325; `core/config_loader.py` lines cited; `main.py` L2727, L2891 to
L2925, L3086, L3639; `signals/signal_processor.py` L730, L834.

**P03-S116** — FACT. Strategy and master keys used in this part: per strategy, `max_concurrent_positions` (schema
default 2, no validator; committed 2 or 3, P03-S088), `intent` (INTRADAY or DELIVERY; the book) and `name` (the cap's
SQL key and the reservation tag); the master switches `force_intraday_only: false` (L142), `trade_type: BOTH` (L149)
and `delivery_enabled: true` (L155), under which delivery entries reach the delivery branches (P02-S138). The YAML
comment at `max_open_positions` says it "binds alongside each strategy's own max_concurrent_positions (default 2, in
the strategy YAMLs) — different scopes (global vs per-strategy), both apply." Evidence: `strategies/schema.py` L127,
L152 to L158; `config/strategies/*.yaml`; `config/system_config.yaml` L142, L149, L155, L267 to L270.

**P03-S117** — FACT. Keys of other blocks that shape the engine's inputs without being risk keys: the bucket split
`capital.intraday_bucket_pct` 0.70 and `capital.positional_bucket_pct` 0.30 (check 3's availability; P02-S116); the
`capital.leverage_map` (the margins of checks 3 and 8; P02-S151); `capital.slm_margin_buffer_pct` 0.05, not passed by
`main.py` (the reservation margins in check 8 and the `reserve` after check 3; A02 K-08); the `position_sizing.*` keys
(the sizer's `margin_required`; P02 section 7); `trading_hours.eod_squareoff_time` 15:17 (the RESET_PNL behind check
7) with `entry_end` 15:00 and `eod_entry_cutoff` 15:15; `signal_processor.worker_count` 5 (how many admissions can
contend for the lock); `signal_processor.per_symbol_cooldown_sec` 300 (A06's throttle; ET-05, section 10). Evidence:
`config/system_config.yaml` L47 to L49, L197 to L211, L203, L345, L353.

**P03-S118** — INTERPRETATION. Defaults against the committed values: every constructor parameter is passed (P03-S110),
so no constructor default is in effect. At the loader, the caps and the four delivery limits are required (a missing
key stops the boot, as the NI-4 and fix item 1 comments intend), while the three switches and the two other risk keys
have schema defaults: a key deleted from the YAML would load silently as `one_trade_per_symbol_direction_per_day:
false` (rule off, against the committed true), `sector_cap_mode: observe`, `daily_loss_include_unrealized: false`,
`sector_unknown_alert_pct: 0.20` or `price_drift_threshold: 0.005`. A02 L-42 records the differing schema default of
the direction flag. Evidence: `core/config_loader.py` L762 to L784, L788 to L816; A02 AUDIT, L-42.

**P03-S119** — FACT. Validation limits at load: no upper bound on any count cap; no cross-field check that a delivery
cap stays below or equal to its global twin (the YAML calls the delivery caps "Deliberately TIGHTER", L281 to L282, and
the loader's comment says the same, without a check); the percentage validators accept 1.0. The auditor (A02's): its
stale-default guard has no `RiskEngine` row (its rows are `PositionSizer.max_position_value_pct` and
`FundManager.daily_loss_limit_pct`); check C5 warns when `max_open_positions × risk_per_trade_pct > 2 ×
daily_loss_limit_pct`, which at the committed values is 0.05 against 0.06, so no warning (arithmetic). The pre-flight's
literal caps 5 and 10 duplicate `max_open_positions` and `max_daily_trades` (A02 F-41). Evidence:
`core/config_loader.py` L772 to L777, L824 to L881; `core/config_auditor.py` L175 to L180, L513 to L523;
`config/system_config.yaml` L281 to L284.

**P03-S120** — FACT (pointers; other topics' readers, not studied). (corrected at check) Other non-test files that
read the risk keys or the engine's figures: `core/config_auditor.py` (A02); `scripts/preflight/checks/config_integrity.py`
(A02 F-41); `scripts/system_manager.py`; `reports/daily_trade_review.py`; the dashboard
(`ops_dashboard/backend/api/risk_capital.py`, `api/trading.py`, `services/capacity.py`, `services/config_view.py`,
`services/controls.py`, `services/operations.py`, `services/strategy_tower.py`; A15); `allocation/portfolio_allocator.py`
(the `max_open` hand-off, A18); and `scripts/revert_temp_config.py`, which holds "prod_value" 4 for
`risk.max_consecutive_losses` (L41) and 0.05 for `risk.daily_loss_limit_pct` (L50; against the committed 0.03) and
whose "TEMP" substring test (L125) matches the word "ATTEMPT". Records: A02 F-20 (the "ATTEMPT" match); A02 F-22 and
Open Issues A02-01 (b) (the 0.05); A02 K-49 (the `risk` block). None of these files is in the engine's construction
path. Evidence: `git grep -l` for the risk key names with the mandatory exclusions (tests excluded; the remaining hits
are the construction path, the fund manager, the placer and two state-store comments, L733 and L2731);
`scripts/revert_temp_config.py` L36 to L52, L118 to L166.

## 10. Inherited items: the A09 side (facts only; IDs, owners, classifications, treatments and statuses unchanged)

Each item keeps its record in the earlier topic (D-44: "A09 records its own side only"). The statements named are this
part's facts on the A09 side.

**P03-S121** — FACT. A01 C36d (private members across owners; A01 AUDIT C36d, "ISSUE (minor; a design coupling)";
owners "A01 wiring; A04, A14 and A09 for the attributes"; Rama not needed). The record names one engine attribute:
`getattr(risk_engine, "_max_open", 5)` (`main.py` L3639). Engine side: `_max_open` exists (`capital/risk_engine.py`
L194) and holds `risk.max_open_positions`, so the allocator receives the configured value; the fallback 5 equals the
committed value, so a renamed attribute would not show at the committed files and would diverge only if the key
changed (INTERPRETATION). The brief's second private read, `_one_trade_per_symbol_direction`, is in the processor
(`signals/signal_processor.py` L834, default `False`), as is a third, `_max_daily` (L730, default 0); both are recorded
by A06 EV-10, not by C36d (P03-S134). The engine offers no public accessor for any of the three; it holds the direction
flag expressly for the processor (P03-S013). Statements: P03-S013, P03-S093, P03-S101, P03-S113, P03-S115.

**P03-S122** — FACT. A03 P-07 (the "active" trade set excludes EXITING, PENDING and UNKNOWN_IN_FLIGHT, although its
docstring claims all live exposure; A03 AUDIT P-07, ISSUE (documentation against code); owners "A03 (the SQL sets); A09
(risk engine, capital); A01 (EOD self-exit gate); A18 (allocator)"; Rama needed for treatment, question 16; Open Issues
A03-32). Engine and processor side: the three-value set (PENDING_FILL, OPEN, PARTIAL) feeds check 4 (both branches),
the check 8 floor, checks 9 and 10, and the processor's cap (literal sets); the executed set, which includes EXITING,
feeds check 5 and the symbol-direction rule. On the capital side (the engine's reservation terms): the fund manager's
docstring says a reservation lives from `reserve` until the entry fills (commit) or fails (release); on a placement
timeout the processor keeps the reservation for the reconciler's recovery while the trade is UNKNOWN_IN_FLIGHT.
INTERPRETATION: (a) an EXITING trade has passed its fill, so it is in neither the active set nor the live reservations:
it holds no slot in check 4 or the cap, no share in check 8, and does not block checks 9 and 10, but it counts in check 5
and the symbol-direction rule; (b) an UNKNOWN_IN_FLIGHT trade after a timeout stays in the live reservations, so check 4
and check 5 on the intraday branch, the check 8 reserved term and the cap's reserved count include it, while check 4 on
the delivery branch, checks 9 and 10, check 5 on the delivery branch and the symbol-direction rule do not; (c) whether a
PENDING trade holds a live reservation depends on the route that left it (parts P04 and P05; A10 and A12), UNKNOWN /
NOT ESTABLISHED here. Statements: P03-S024, P03-S041, P03-S042, P03-S049, P03-S066, P03-S090, P03-S095, P03-S108;
`capital/fund_manager.py` L1562 to L1589; `signals/signal_processor.py` L1464 to L1483.

**P03-S123** — FACT. A03 P-12 (UNKNOWN: store waits of up to 30 seconds while the fund manager's re-entrant lock is
held; A03 AUDIT P-12, UNKNOWN / NOT ESTABLISHED; owners "A03 (lock wait); A06, A09 (lock scope)"). Engine and processor
side: per admission, 13 database reads (intraday) or 15 (delivery) run inside `portfolio_lock` before `reserve` writes
its ledger row and the processor writes `RESERVED` (P03-S105); the engine bounds none of them in time; the fund-manager
reads in the engine re-enter the same lock. Whether the reads wait in practice is UNKNOWN / NOT ESTABLISHED, as P-12
records for the writes. Statements: P03-S027, P03-S103, P03-S105.

**P03-S124** — FACT. A03 P-13 (UNKNOWN: the risk engine's composite reads are not one snapshot; A03 AUDIT P-13, UNKNOWN /
NOT ESTABLISHED; owners "A09; A03 (snapshot semantics only)"; it leaves to A09 "whether the fund-manager lock and the
order of the status write and the reservation pop prevent it"). Engine side: (1) the reservation set cannot change
during an approval, because every fund-manager mutation takes the lock that the approving thread holds (P03-S027,
P03-S103); (2) trade rows can change between the separate store reads, which do not take that lock; (3) each composite
takes the maximum with a database floor read earlier in the same call, `active_count` (check 4), `daily_count` (check
5) and `existing_sector_margin` (check 8), each of which counts PENDING_FILL. INTERPRETATION: an entry whose reservation
was popped before its row left PENDING_FILL is still counted by the floor, and an entry counted in both terms makes the
figure stricter; a miss remains possible only if the row changed status between the floor read and the composite read
in the direction that leaves both. The order of the status write and the reservation pop at a fill belongs to parts P04
and P05 and to the fill handlers (A10, A11): not established here. Statements: P03-S024, P03-S027, P03-S042, P03-S049,
P03-S069, P03-S104.

**P03-S125** — FACT. (corrected at check) A03 P-14 (UNKNOWN: `sector_exposure` cannot see rows whose `sector` is
NULL; A03 AUDIT P-14, UNKNOWN / NOT ESTABLISHED; owners "A09; A03 (SQL)"). Engine side: the engine always passes a
non-empty sector string (the resolved sector or "UNKNOWN"), so its `sector = ?` reads never match a NULL row. At the
committed observe mode, NULL rows change the logged would-reject figure and the snapshot's `sector_exposure_pct`,
which no caller reads, and they can also keep the `risk.sector_cap_bound` counter at zero: in observe mode the same
branch increments that counter (`capital/risk_engine.py` L742, before the mode test at L746), which the registry
treats as the soak's evidence ("acted>0 = the soak finally has evidence", `config/expected_managers.yaml` L246).
Statements: P03-S007, P03-S028, P03-S060, P03-S074, P03-S075, P03-S076.

**P03-S126** — FACT. A03 Q-42 (daily realized P&L; A03 AUDIT Q-42, MATCH; owners "A09; A03"; "the effect of the EOD
RESET_PNL counter-entry on this sum is A09's meaning"). Engine side: `get_snapshot()` reads
`get_daily_realized_net_pnl(today)` under the fund manager's lock on every approval, and check 7 uses it as the realized
term: net of costs, wins and losses together, and every RESET_PNL row of the date included, so after the EOD reset at
15:17 the gate sees only the P&L booked after the reset (P03-S058). Statements: P03-S023, P03-S054, P03-S056,
P03-S058.

**P03-S127** — FACT. A05 IR-06 (missing sector files, a missing F&O list or a missing `index_members/` directory are
skipped with no message; A05 AUDIT IR-06, ISSUE (latent); owners "A05 (the refresh); A02 (the files; F-35 unchanged);
A09, A18 (consumers of the sector)"; Open Issues A05-47). Engine side: a blank sector becomes "UNKNOWN" in the cache
accessor and is pooled by check 8 into one "UNKNOWN" sector with no engine warning; at the committed observe mode this
only logs. INTERPRETATION (arithmetic, P03-S063): if every sector were blank, the whole book would form one sector, and
in enforce mode the 0.40 threshold would apply to the margin of all open, pending and reserved entries together; at the
committed sizing it would bind only with nearly all slots used. The placer's UNKNOWN-share alert (0.20) is A10's.
Statements: P03-S063, P03-S075, P03-S076.

**P03-S128** — FACT. A06 ET-05 (the same-symbol cooldown runs from entry to entry and has no exit input; the later
07-Aug ruling, as the legacy documents attribute it, says a flat symbol "immediately becomes eligible again"; A06 AUDIT
ET-05, ISSUE with MATCH part; owners "A06 (the cooldown); A09 (the symbol-direction rule and the ruling it concerns)";
"the intended rule is OPEN FOR RAMA (STUDY question 42; the legacy's OPEN-2)"). A09 side: the symbol-direction rule is
on at the committed files and refuses a second entry on the same symbol, direction and book for the rest of the IST
date (P03-S096); check 10 refuses any entry while a position on the symbol is active, account-wide; the cooldown (300 s,
symbol text only) is applied after approval and reservation, the rule before approval inside the lock. INTERPRETATION:
at the committed values a symbol that has just gone flat is refused again for the rest of the day in the same direction
and book, and in either direction until 300 s after its last entry; a reversal after 300 s is allowed. HISTORICAL: the
legacy ruling document (07-Aug-2026) says "The loosening half of Ruling 2 is `risk.one_trade_per_symbol_direction_per_day:
false`" and, as its OPEN-1, that this flip is "NOT authorised"; the TICK 2 comment (09-Aug-2026) relates only the
per-book scope to "Ruling 2's own second clause". These are the legacy's attributions; this part decides nothing
(OPEN FOR RAMA as ET-05 records). Statements: P03-S093 to P03-S098, P03-S108; `signals/entry_throttle.py` L97 to L113
(A06's); `config/system_config.yaml` L302, L353; `docs/audit/rulings_1_2_verification_07aug2026.md` L127, L394.

**P03-S129** — FACT. A07 RP-18 (the decision handed to A09 and what A07 does not decide; A07 AUDIT RP-18, MATCH; owners
"A07; A09"). P03 side: the engine receives no tier or score; its inputs are the symbol, the side, the intent (logged
only), four fields of the sizing result, the signal id (logged only) and the in-flight count; the portfolio checks, the
per-strategy cap and the symbol-direction rule are A09 decisions taken after A07's pass, and none reads an A07 output
except through the sizer's quantity and margin, which used the tier (P02's subject). Statements: P03-S021, P03-S035,
P03-S102.

**P03-S130** — FACT. Open Issues A03-32 (P-07; history OPEN QUESTION; treatment AGREED in part, OPEN QUESTION in part).
The risk-engine point in it is the record's "whether the capital side covers it through its reservations is A09's";
the engine-side facts are P03-S122 (EXITING not covered; UNKNOWN_IN_FLIGHT after a timeout covered by the reservation
terms only; PENDING not established). No answer, status or input is changed. Statements: P03-S122.

**P03-S131** — FACT. Open Issues A03-33 (P-17, P-19, P-16, P-24, P-36; all MATCH; history OPEN QUESTION for (b), (c) and
(d)). Engine and processor use of the three sets: (b) the executed set feeds check 5 (`count_trades_today`,
`count_daily_delivery_trades`), the symbol-direction rule and the processor's metrics; (c) the settled set feeds check
5's intraday branch and the metrics; (d) the open set (OPEN, PARTIAL) feeds check 4's authoritative total and the check 8
partition, and the snapshot's `open_count`. No answer, status or input is changed. Statements: P03-S024, P03-S025,
P03-S042, P03-S049, P03-S069, P03-S095, P03-S101.

**P03-S132** — FACT. Open Issues A05-47 (IR-06, part a; history OPEN QUESTION; treatment AGREED in part). The engine
side is P03-S127. No answer, status or input is changed. Statements: P03-S075, P03-S076, P03-S127.

**P03-S133** — FACT. Open Issues A06-02 (ET-06, part a: which simultaneous signal the entry throttle admits; history OPEN
QUESTION; owner field "A06 (the throttle's admission order); A07 and A09 (the admission decisions before it, decision
B); A18 (the allocator's ranked admission, interface only)"). A09 side: the cap, the symbol-direction rule, the engine
and the reservation decide inside `portfolio_lock`, a `threading.RLock`, in the order in which threads acquire it; no
receipt time, trigger time or score enters any of these decisions, and the in-flight value passed to the engine is
taken at the increment, before the lock. INTERPRETATION: when several signals compete for the last slot of a cap, the
A09 decisions admit whichever acquires the lock first, as the throttle does after them; in allocator enforce mode
(not at the committed "shadow") the allocator's ranking would order its batch (A18's). Statements: P03-S102,
P03-S103, P03-S106; `capital/fund_manager.py` L354.

**P03-S134** — FACT (related records, not in the P03 brief's list; unchanged). A06 EV-10 records
the processor's reads of `_one_trade_per_symbol_direction` and `_max_daily` as a latent weakness at the interface
(ISSUE (minor); owner A09 for "the rule and the private names"). A06 XA-01 records that the status
`REJECTED_DUPLICATE_SYMBOL` (check 10's label) is read as a duplicate by two A15 readers; the allocator's within-batch
pre-check emits the same label `DUPLICATE_SYMBOL` in enforce mode (`allocation/portfolio_allocator.py` L182 to L183;
A18's). A02 K-49 records the `risk` block as MATCH (13 keys) with the two private reads and `price_drift_threshold`
(K-08). A02 L-42 records the direction flag's differing schema default. A02 F-20 and F-41 concern the revert script and
the pre-flight's literal caps (P03-S119, P03-S120). Statements: P03-S093, P03-S101, P03-S115, P03-S118 to P03-S120.

**P03-S135** — FACT. Summary map:

| Inherited item | Earlier record (unchanged) | Statements in this part |
|---|---|---|
| A01 C36d | A01 AUDIT C36d | S013, S093, S101, S113, S115, S121 |
| A03 P-07 | A03 AUDIT P-07; OIR A03-32 | S024, S041, S042, S049, S066, S090, S095, S108, S122, S130 |
| A03 P-12 | A03 AUDIT P-12 | S027, S103, S105, S123 |
| A03 P-13 | A03 AUDIT P-13 | S024, S027, S042, S049, S069, S104, S124 |
| A03 P-14 | A03 AUDIT P-14 | S007, S028, S060, S074 to S076, S125 |
| A03 Q-42 | A03 AUDIT Q-42 | S023, S054, S056, S058, S126 |
| A05 IR-06 | A05 AUDIT IR-06; OIR A05-47 | S063, S075, S076, S127, S132 |
| A06 ET-05 | A06 AUDIT ET-05 | S093 to S098, S108, S128 |
| A07 RP-18 | A07 AUDIT RP-18 | S021, S035, S102, S129 |
| OIR A03-33 | A03 AUDIT P-16, P-17, P-19, P-24, P-36 | S024, S025, S042, S049, S069, S095, S101, S131 |
| OIR A06-02 | A06 AUDIT ET-06 | S102, S103, S106, S133 |
| related: A06 EV-10, XA-01; A02 K-49, L-42, F-20, F-41 | as named | S093, S101, S115, S118 to S120, S134 |

(Statement numbers abbreviated: S013 means P03-S013.) Evidence: the earlier records named; this part's statements.

## 11. UNKNOWNs and points for the AUDIT (no classification)

### 11.1 UNKNOWN / NOT ESTABLISHED

**P03-S136** — UNKNOWN / NOT ESTABLISHED. The production-effective value of every key in section 9 and of each
strategy's `max_concurrent_positions`; the production distribution of the risk statuses (`REJECTED_<check>`,
`REJECTED_STRATEGY_POSITION_LIMIT`, `REJECTED_SYMBOL_DIRECTION_DAILY_LIMIT`). HISTORICAL: legacy documents carry runtime
counts (for example "`CONTRARY_POSITION` has fired ZERO times in 109,254 signals", P03-S066; the registry's "0 ever" for
the daily-loss gate, P03-S015); none was examined. Evidence: none examined (no production configuration, database or
log in scope).

**P03-S137** — UNKNOWN / NOT ESTABLISHED. Whether, in production: the double count of P03-S045 rejected an entry; the
delivery-branch windows of P03-S047 and P03-S051 let a delivery cap be exceeded; the sector threshold was ever crossed
and how often the would-reject WARNING was logged (P03-S060, P03-S063); the MTM was fresh when the gate ran
(P03-S055); an exception inside the engine produced `PLACEMENT_FAILED` (P03-S079); an admission reached the gate after
the EOD reset (P03-S058); traded symbols lacked sector data (P03-S076; A05 IR-06); a PENDING trade held a live
reservation (P03-S122). Evidence: as cited.

**P03-S138** — UNKNOWN / NOT ESTABLISHED. The change history of the engine's lines and of the two processor rules
(FIX-018, FIX-019, FIX-181, FIX-183, FIX-185, Bug B, Bug E, B-1, F1, H-7, BUG-NI9, NI-3, NI-12, fix item 1, TICK 2):
the local clone is shallow, so only the dates written in comments are available here. Evidence: the clone has one
commit (as P02-S176 records).

### 11.2 Points for the AUDIT (not classified)

**P03-S139** — INTERPRETATION (point). Code-carried descriptions that the code does not match: RE2 and the `_approve`
docstring on `risk_amount` (P03-S035); RE3's constructor list (P03-S010); RE14's imports (P03-S002); "takes NO
defaults" (P03-S011); "Shorter than 9 on rejection" (P03-S006); "five sites" (P03-S020); the `processor_in_flight_count`
docstring (P03-S022); the Bug E comment "kept only for the observability snapshot" (P03-S025); "Reads ... once at the
start" (P03-S027); `_require_delivery`'s "both keys" (P03-S019); "stateless" and "No side effects" against the
telemetry (P03-S016); the rule's "one COMPLETED trade" (P03-S096); the metrics comment "live_test override aware"
(P03-S101); the stale line references ":89", ":102", ":96" (P03-S111); the legacy document's "unreachable" for check 9
(P03-S066). Smaller items: the unused `datetime` import and the unused `in_flight_count` parameter (P03-S002,
P03-S025); a snapshot that omits the values the checks decide on (P03-S031); check 10's reason without the symbol
(P03-S065). Evidence: as cited.

**P03-S140** — INTERPRETATION (point). Book scope of the caps: `max_open_positions` is not portfolio-wide for delivery
entries, so concurrent positions can reach 5 to 8 depending on arrival order (P03-S046); delivery entries count toward
the intraday daily cap but not the reverse (P03-S050); the per-book daily-loss and sector limits are per-book
percentages over account-wide figures, equal at the committed values (P03-S057, P03-S062); no load-time check keeps a
delivery cap tighter than its global twin (P03-S119). The asymmetry is stated as intentional ("A5 -- INTENTIONAL
asymmetric coupling", L549 to L556), while the YAML calls the global cap "portfolio-wide". A02 also records LOCKED-YAML
Q1's "Default value: 10" for `max_open_positions` against the file's 5 (A02 AUDIT L-13, table row 4). OPEN QUESTION:
whether the A09 AUDIT should put the intended scope of the global cap to Rama (OPEN FOR RAMA
candidate). Evidence: as cited; `docs/locked_decisions.yaml` L187 to L193.

**P03-S141** — INTERPRETATION (point). Concurrency: the delivery branches of checks 4 and 5 have no reservation term
(P03-S047, P03-S051); checks 9 and 10 and the symbol-direction rule read trade rows only (P03-S099); the intraday cap's
`legacy_total` can count one entry twice (P03-S045); 13 to 15 database reads run under `portfolio_lock` per admission
(P03-S105; A03 P-12); the composite reads rely on database floors (P03-S124; A03 P-13); the A09 decisions admit by lock
acquisition order (P03-S133; A06-02). Evidence: as cited.

**P03-S142** — INTERPRETATION (point). Units and thresholds: check 3 is weaker than the reservation's buffered test
and duplicates it under another label (P03-S040); the sector cap measures margin, not value (about twice the total
capital in position value for intraday at the threshold, P03-S061), mixes buffered and unbuffered margins (P03-S071)
and appears unreachable at the committed sizing (P03-S063); the daily-loss figure is net realized P&L, reset by the
EOD RESET_PNL row (P03-S056, P03-S058), and the dashboard measures the day's loss differently (losses only, P03-S056);
the streak counts trades closed today across books and skips rows with a NULL `net_pnl` (P03-S053); no check uses the
trade's rupee risk (P03-S035). Evidence: as cited.

**P03-S143** — INTERPRETATION (point). Silent or permissive defaults and fallbacks: the switches' schema defaults (the
direction flag loads as false if its key is deleted, against the committed true; P03-S118); the constructor's silent
coercion of `sector_cap_mode` (P03-S012); `count_live_reservations` absent gives 0 with no log (P03-S081); the private
reads with defaults (`_one_trade_per_symbol_direction` False, `_max_daily` 0, `_max_open` 5; P03-S093, P03-S101,
P03-S113); symbols without sector data pooled into "UNKNOWN" with no engine warning (P03-S075, P03-S076);
`max_concurrent_positions` has no validator (P03-S088). In the `main.py` build at the committed files none of these
defaults is in effect except the "UNKNOWN" pooling, whose extent depends on the sector data. Evidence: as cited.

**P03-S144** — INTERPRETATION (point). Controls in observe or shadow mode at the committed files: check 8
(`sector_cap_mode: observe`) rejects nothing, and the YAML, the loader and `main.py` comments say "Flip to `enforce`
ONLY after an observe soak (>=1 session) + Rama's EXPLICIT approval" (HISTORICAL; `config/system_config.yaml` L318 to
L321; `core/config_loader.py` L808 to L812; `main.py` L2909 to L2910), while the registry calls the soak "structurally
eventless" (P03-S015, P03-S063); check 7's unrealized term is in shadow (`daily_loss_include_unrealized: false`, B-1).
The allocator's comment "per-sector 0.40 is enforced there" (`allocation/portfolio_allocator.py` L181; A18's text) does
not match the committed observe mode. OPEN QUESTION: whether the AUDIT should put the observe and shadow
states of these two controls to Rama, given that the comments make his approval the condition for enforcement (OPEN
FOR RAMA candidate). Evidence: as cited.

**P03-S145** — INTERPRETATION (point). Failure routing and logging: an exception inside the engine or the two rules is
recorded as `PLACEMENT_FAILED`, not as a risk rejection (P03-S079, P03-S100); `RISK_BROKER_ERROR` cannot occur
(P03-S080); per-call WARNINGs are not rate-limited (P03-S083). OPEN QUESTION: as for the sizer
(P02-S183), whether the engine-side part of the `PLACEMENT_FAILED` routing belongs to A09's AUDIT or stays with A06
under D-44 P1 and P5. Evidence: as cited.

**P03-S146** — INTERPRETATION (point). The symbol-direction rule and Ruling 2 (A06 ET-05): at the committed files the
rule is on, per book and day-scoped, and overlaps the 300 s cooldown and check 10 (P03-S096, P03-S128); the legacy
documents attribute to Rama a ruling that a flat symbol becomes eligible again at once, and call the flag's flip to
false its "loosening half", not authorised (HISTORICAL). ET-05 already marks the intended rule OPEN FOR RAMA; the A09
AUDIT may need to carry the rule's side (the committed true, the per-book scope, the `created_at` day key) into that
question. Evidence: as cited.

**P03-S147** — INTERPRETATION (point; cross-part and cross-topic pointers). Part P04: `release_slm_buffer` drops the
strategy tag (P03-S089); the SL-M buffer against check 3 and inside check 8 (P03-S040, P03-S071); the reservation life
cycle that the authoritative counts rely on (P03-S122, P03-S124). Part P05: the realized P&L and RESET_PNL (P03-S056,
P03-S058); availability against total (P03-S059). Part P02: the sizer's `bucket` decides the engine's book (P03-S036).
A18 and A06: the allocator's free-slot count uses the database active count without reservations (P03-S113); the
processor's `_sector_for`, which feeds the allocator candidate's sector, looks for the cache methods `sector_for` and
`get_sector`, which `InstrumentCache` does not define, so it returns "UNKNOWN" for every symbol, unlike the engine's
lookup (`signals/signal_processor.py` L1605 to L1617; `core/instrument_cache.py` L219 to L295; A06's and A18's
subject). A15: the dashboard's daily-loss source differs from the gate's (P03-S056). A10: the placer's kill-switch
re-checks and its sector and margin writes (P03-S017, P03-S061, P03-S076). Evidence: as cited.

### 11.3 Statement count

**P03-S148** — FACT. This draft holds 148 numbered statements, P03-S001 to P03-S148: section 1, 19 (S001 to S019);
section 2, 17 (S020 to S036); section 3, 32 (S037 to S068); section 4, 9 (S069 to S077); section 5, 7 (S078 to S084);
section 6, 17 (S085 to S101); section 7, 7 (S102 to S108); section 8, 6 (S109 to S114); section 9, 6 (S115 to S120);
section 10, 15 (S121 to S135); section 11, 13 (S136 to S148).

### 11.4 Statements added at check

The checker's omissions (O-01 to O-07), each added as a new statement numbered after the last (P03-S148 above
counts the draft's 148 statements; with these seven, this file holds 155).

**P03-S149** — FACT. (added at check, O-01) (code-carried descriptions not in P03-S139's list) (1) Check 4's header comment, L543: "OPEN_POSITIONS — active
(OPEN+PARTIAL+PENDING_FILL) + processor_in_flight < cap", the pre-FIX-181 strict rule; the code admits at equality and
adds the authoritative term (`effective_total > self._max_open` rejects, L585 to L610). (2) Check 7's header, L684:
"abs(realized + unrealized_mtm) >= limit_pct * total"; at the committed `false` the unrealized term is shadow only
(L699 to L702). (3) RE4, L18 to L19: `approve(symbol, side, intent, sizing_result, signal_id)` without the
`processor_in_flight_count` keyword (L265) that every caller passes. (4) The class docstring's "(RE1-RE17)", L114,
while RE18 exists (L41). Bears on P03-S022, P03-S042, P03-S054 and P03-S139. Evidence: `capital/risk_engine.py` the
lines named.

**P03-S150** — FACT. (added at check, O-02) (the observe-mode WARNING mixes bases) Its `current_pct` is the DB-truth `sector_exposure_pct` (L759; no
reservations, P03-S030), while `projected_pct` is the hardened figure plus the candidate (L737, L760; reservations with
the SL-M buffer, P03-S071). When live reservations exist in the sector, `projected_pct - current_pct` exceeds the
candidate's share, so the logged pair cannot be read as "before" and "after" the candidate. Bears on P03-S028,
P03-S030 and P03-S060. Evidence: `capital/risk_engine.py` L737, L759 to L760.

**P03-S151** — FACT. (added at check, O-03) (related records naming A09, not listed in section 10; unchanged) A03 AUDIT P-22 "Delivery counts" (L1778),
P-23 "Duplicate and contrary checks" (L1779) and P-25 "Consecutive-loss streak (FIX-183)" (L1781), each MATCH with owner
"A03; A09" (they concern P03-S041, P03-S048; P03-S065, P03-S066; P03-S052, P03-S053); A06 AUDIT EV-20 "The `RESERVED`
write and `portfolio_lock`" (L4919), MATCH, owner "A06; A09 (the lock); A03" (it concerns P03-S102, P03-S105,
P03-S123). Bears on P03-S134 and P03-S135.

**P03-S152** — FACT. (added at check, O-04) (interface; A18's and A06's subject) In allocator enforce mode (not at the committed "shadow",
`config/system_config.yaml` L565) `PortfolioAllocator` holds `portfolio_lock` for its whole batch
(`allocation/portfolio_allocator.py` L302) and calls `admit_prepared` inside it (L318). The re-entrant lock is then not
released when `_admit_and_place` leaves its own `with` block (`signals/signal_processor.py` L1307 to L1344): the refusal
status writes (P03-S107), the post-lock re-checks and throttle, and the placement (P03-S108) run with the lock still
held, after the 13 or 15 reads of P03-S105. Section 7 describes the committed mode only, without this qualification.
Bears on P03-S104, P03-S105, P03-S107, P03-S108 and P03-S133.

**P03-S153** — FACT. (added at check, O-05) (cost of an early rejection) All the store reads and sector lookups of `_approve` (P03-S105: 13 or 15 reads;
one `_resolve_sector` call per live reservation, L456 to L459) run before `_run_checks` (L392), so an entry that check 1
(KILL_SWITCH) or check 2 rejects still makes the full set inside `portfolio_lock`. Implicit in P03-S019 (b) and
P03-S105, not stated there. Bears on P03-S105 and P03-S123. Evidence: `capital/risk_engine.py` L392, L456 to L459.

**P03-S154** — HISTORICAL. (added at check, O-06) (pointer; A15's subject) The dashboard document cited at P03-S056 also defines the consecutive-loss streak
differently from check 6: row 5 (`ops_dashboard/docs/G2a_capacity_inventory.md` L55) counts trailing `net_pnl<0` over
all closed trades with no day term (the engine's streak is today-only since FIX-183, `core/state_store.py` L993) and a
zero threshold (the engine's is -1e-6, `capital/risk_engine.py` L76), and its headroom formula reads "max(0, 5 −
streak)" against the committed 4 (`config/system_config.yaml` L315), though the same row records the 4. Whether the
dashboard code follows the document was not examined. Bears on P03-S053, P03-S056 and P03-S147.

**P03-S155** — FACT. (added at check, O-07) (interface; A13's implementation) `KillSwitch.record_api_failure` counts only `BrokerTimeoutError` and
`BrokerRateLimitError`; any other exception is logged as "NOT counted toward auto-trip" and the method returns
(`capital/kill_switch.py` L842 to L850). So even if `RISK_BROKER_ERROR` were raised with a generic `BrokerError`, the
call would not move the auto-trip counter. Strengthens P03-S080 and P03-S082.
