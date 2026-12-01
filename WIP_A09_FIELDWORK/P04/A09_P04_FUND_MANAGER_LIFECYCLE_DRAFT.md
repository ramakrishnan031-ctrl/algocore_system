# A09 P04 — Fund manager: reservation, commit and release — DRAFT

Helper working file under the D-44 working method; not a project record. Part P04 of Phase 1 topic A09 (entry price,
R:R, sizing, risk and capital allocation).

| Field | Entry |
|---|---|
| Part and role | P04 (the fund manager's capital lifecycle of a trade: reservation, SL-M buffer, top-up, commit, release, release of used margin, counts, snapshot, MTM, daily reset); DRAFT helper. The checker writes `A09_P04_CHECK.md`; Claude assembles and checks. |
| Legacy baseline | trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21); local read-only clone; nothing run, imported, tested or installed; no endpoint contacted. |
| Governing | D-44 (P1, P2, P4, P5 and the working method); Master System Investigation Index, entry A09; the approved A01 to A08 records, cited by ID; the P04 brief. |
| Scope boundary | Part P05 covers the ledger replay (`rehydrate_from_open_trades`, `_replay_open_trade`, `today_realized_pnl_carryover`), the carry fields, the invariant (`_check_invariant`, `capital/invariant.py`), drift (`sync_from_broker`, BL-3 check 7) and the broker sync. This part points to P05 for those and describes only how the lifecycle methods call them. |
| Started | 01-Dec-2026 13:31 IST |

## 0. Conventions

- Labels: FACT; INTERPRETATION; UNKNOWN / NOT ESTABLISHED; HISTORICAL (what a legacy comment, docstring or record
  says; its truth is not assumed); OPEN QUESTION. No finding is classified in this part (no ISSUE, MATCH or KNOWN
  DEFECT); section 12 lists points for the AUDIT.
- Evidence: repository-relative path and line numbers at the baseline (Lx or Lx-Ly). Lines without a path are in
  `capital/fund_manager.py`. "grep" means `git grep -n` over non-test files with the mandatory exclusions of the
  common brief (tests excluded unless stated).
- "Arithmetic" means plain numbers computed by hand or with plain Python numbers outside the legacy clone (no legacy
  code imported, no file kept). It is INTERPRETATION, never runtime evidence.
- Values: committed value (the text of a configuration file at the baseline); code default (a constructor, loader or
  schema default); code-effective value (what the code would use with the committed files and the `main.py` wiring);
  production-effective value: UNKNOWN / NOT ESTABLISHED throughout this part (no production configuration, log or
  database was examined).
- Units: money in rupees (float, no rounding anywhere in the lifecycle methods except the two-decimal formatting of
  reason and log texts); quantities in shares (int by annotation, not enforced); percentages as fractions.
- Owners (index): A01 `main.py`, `core/constants.py`, `utils/startup_checks.py`; A02 `config/`, `core/config_loader.py`;
  A03 `core/schema.sql`, `core/state_store.py`; A04 `broker/`; A06 `signals/signal_processor.py` (orchestration and
  sequencing); A10 `orders/order_placer.py`; A11 `orders/cnc_gtt_monitor.py` (the GTT close sequence, A03 Q-06); A12
  `orders/order_reconciler.py`, `orders/eod_squareoff.py`; A13 `capital/kill_switch.py`; A15 `ops_dashboard/`,
  `reports/`; A18 `allocation/`. Within A09: part P02 the sizer, part P03 the risk engine, part P05 the ledger replay,
  invariant, drift and broker sync.
- Boundaries kept (D-44): callers' sequencing stays with their topic (P5): call sites are listed as interface only;
  A06 keeps orchestration, statuses, exception routing and which branch calls `release()`; earlier topics' IDs,
  owners, classifications, treatments and statuses are unchanged; A06-09 stays OPEN (P2). No V2 design, no
  recommendation.
- Checked parts used for context (the CHECK governs where it corrects): P01 (`A09_P01_CHECK.md`) and P02
  (`A09_P02_CHECK.md`). Cross-references name their statement IDs.

## 1. Module level (`capital/fund_manager.py` L1-269)

### 1.1 The module, its imports and its stated design

- **P04-S001** | FACT | The file has 2,583 lines. Standard-library imports: `math`, `threading`, `time`, `uuid`,
  `dataclasses.dataclass`, `typing` (L78-83). Project imports: `capital.invariant.assert_capital_invariant` (L85),
  `core.effect_telemetry.handle` (L86), `core.events` `CapitalDriftDetected` and `EventBus` (L87), `core.exceptions`
  `CapitalInvariantViolation` and `CapitalStateInconsistent` (L88), `core.logger.log_exception` (L89),
  `core.state_store.StateStore` (L90), `core.time_authority.now_ist` (L91), `KillSwitch` for type checking only
  (L93-94), and `core.constants.PRODUCT_TO_INTENT` as `_PRODUCT_TO_INTENT` (L160, placed after the constants).
  Evidence: the lines named; `wc -l`.
- **P04-S002** | HISTORICAL | The module docstring calls the file the "Single source of truth for all capital state.
  Every capital mutation (reserve, release, commit, release_used) flows through this module" (L4-7) and lists locked
  decisions FM1 to FM20 (L9-68), among them: FM2 "Three-balance invariant ... Checked inside EVERY mutation before
  commit"; FM3 "Two independent buckets ... Cross-bucket borrowing is FORBIDDEN"; FM4 "required_margin = qty * price /
  leverage. NOT notional"; FM5 "Atomic reserve/release/commit via single threading.RLock"; FM6 "reservation_id (16
  hex chars) per reserve() call"; FM7 "daily_realized_pnl tracked; on_daily_loss_breach fired post-trade"; FM10 "Every
  mutation writes to fm_ledger ... BL-5: ledger row is written BEFORE the in-memory mutation"; FM12 "Constructor
  validates bucket pcts sum to 1.0 and leverage_map covers all 4 intents"; FM14 "reset_daily_pnl() called at EOD";
  FM17 "NOT in scope: position sizing, risk per trade, cost deduction"; FM20 (BL-4) the hard-kill wrapper of
  `commit_to_used`, "Scope: commit_to_used only; reserve() and release_used() keep their existing (recoverable /
  reconciler-backstopped) error policies". "What This Module Does NOT Do" (L70-74) includes "Does not deduct broker
  costs (caller passes net values)". Whether each claim holds is tested in the statements cited: FM2 (P04-S022,
  P04-S106), FM3 (P04-S028), FM4 (P04-S013), FM5 (P04-S024), FM6 (P04-S036), FM7 (P04-S095), FM10 (P04-S026), FM12
  (P04-S017), FM14 (P04-S117), FM20 (P04-S077); the cost wording (P04-S091). Evidence: L1-75.

### 1.2 Constants and the intent sets

- **P04-S003** | FACT | `_INTRADAY_INTENTS = frozenset({"INTRADAY", "COVER_ORDER", "BRACKET_ORDER"})` (L100);
  `_POSITIONAL_INTENTS = frozenset({"DELIVERY"})` (L101); `_ALL_INTENTS` is their union (L102) and is read only by the
  constructor's leverage-map check (L319). `_VALID_DIRECTIONS = frozenset({"LONG", "SHORT"})` (L106) is read only by
  `release_used` (L1256-1260). `_INTRADAY_BUCKET = "intraday"` and `_POSITIONAL_BUCKET = "positional"` (L108-109).
  Evidence: the lines named; text search in the file.
- **P04-S004** | FACT, INTERPRETATION | FACT (interface): the two private intent sets are also imported by A06's
  `_pipeline_for_intent` (`signals/signal_processor.py` L782-800, inside a `try` that returns `None` on any exception,
  whose docstring says they are imported "NOT re-declared: those sets are what `reserve()` itself branches on"), and
  the sizer holds its own copies (P02-S118). INTERPRETATION: the same membership is held in two files and read
  privately by a third; at the baseline the three agree. Evidence: the lines named; P02-S118 (CONFIRMED).
- **P04-S005** | FACT, HISTORICAL | `_INVARIANT_TOLERANCE = 1.0` (rupees, L157). HISTORICAL: the FIX-113 comment
  (L149-156) explains the value by paper-fill rounding and broker-reported margin noise of 0.05 to 0.50 rupees and
  says 1.0 "catches genuine errors (10+ rupee drift)". It is read by `sync_from_broker`'s overflow test (L1500-1501) and
  by `_check_invariant` (L2427-2464), both part P05's subject; `capital/invariant.py` has its own default of 0.01
  (L49), overridden by every fund-manager call. Evidence: the lines named; grep for `_INVARIANT_TOLERANCE` (the
  fund manager only).
- **P04-S006** | FACT | `_row_get(row, key)` (L163-175) returns `None` for a `None` row, else `row[key]`; on
  `KeyError`, `IndexError` or `TypeError` it tries `row.get(key)` and returns `None` on `AttributeError`. It is used
  only by the adopted-entry helpers (L1116, L2218, L2221, L2278-2285). Evidence: the lines named; grep (a separate
  function of the same name exists in `orders/mis_autosquareoff.py` L134, unrelated).

### 1.3 `resolve_bucket_allocation`

- **P04-S007** | FACT | `resolve_bucket_allocation(*, conditional_enabled, delivery_active, intraday_active,
  intraday_pct, positional_pct)` (L112-146) is a pure function: with `conditional_enabled` false it returns
  `(intraday_pct, positional_pct)` unchanged (L138-139); with it true it returns `(0.0, 1.0)` when only delivery is
  active (L140-141), `(1.0 - positional_pct, positional_pct)` when both are active (L142-143), and `(1.0, 0.0)`
  otherwise, including when neither is active (L144-146). Its only non-test caller is `main.py` L2702-2708, which
  passes the result to the constructor (L2718-2723; A01's wiring, P02-S116). Evidence: the lines named; grep for
  `resolve_bucket_allocation`.
- **P04-S008** | INTERPRETATION | On the enabled branch with both books active the configured `intraday_pct` is not
  used: the intraday share is derived as `1.0 - positional_pct`, so every enabled result sums to 1.0 by construction
  and the constructor's sum check (L324-328) can fail only on the disabled branch. The loader checks each percentage
  only for `0 < x < 1` (`core/config_loader.py` L382-387); no sum check was found in the loader or in
  `core/config_auditor.py` (grep for `bucket_pct`), so the constructor's FM12 check is the only one. At the committed
  values (0.70 and 0.30, `config/system_config.yaml` L197-198) both branches give (0.70, 0.30). Evidence: the lines
  named.
- **P04-S009** | FACT | Code-effective split at the committed files: `conditional_allocation_enabled: false`
  (`config/system_config.yaml` L199), so `main.py` passes (0.70, 0.30). For context, the flags `main.py` turns into
  `delivery_active` and `intraday_active` (L2695-2701) are committed as `force_intraday_only: false` (L142),
  `trade_type: BOTH` (L149) and `delivery_enabled: true` (L155), so both books are active and the positional bucket
  is reachable at the committed files (the delivery flow itself is other topics'). Evidence: the lines named.

### 1.4 The result dataclasses and the reservation record

- **P04-S010** | FACT | `ReservationResult` (frozen, L182-188): `success`, `reservation_id` ("16 hex chars; empty
  string on failure"), `margin` ("required margin; 0.0 on failure"), `bucket` ("empty on failure"),
  `reason_if_failed`. `CommitResult` (frozen, L191-196): `reservation_id`, `actual_margin`, `excess_returned`
  ("positive=returned, negative=deficit"), `bucket`. `ReleaseResult` (frozen, L199-204): `reservation_id`,
  `margin_released`, `bucket`, `pnl_delta` ("0 for plain release"). `CapitalSnapshot` (frozen, L207-222): eleven
  fields (P02-S113), `ts` commented "ISO-8601 IST string", the two carry fields defaulted to 0.0. Evidence: the lines
  named.
- **P04-S011** | FACT, INTERPRETATION | FACT: the field comments do not match every return: the insufficient-capital
  failure of `reserve` returns `margin=total_margin` and `bucket=bucket` (L568-577), not 0.0 and empty; a failed
  `top_up_reservation` returns the existing `reservation_id`, `margin=additional_margin` and the bucket (L824-833);
  only the invalid-number failures of `reserve` return 0.0 and empty (L543-553). `ReleaseResult` is returned only by
  `release_used`, always with `reservation_id=""` (L1363-1368); `release()` returns a `bool`. INTERPRETATION: a
  caller that read `margin` on a failed reservation would get the margin that did not fit, not zero; the three
  `reserve` call sites read only `success`, `reason_if_failed` and `reservation_id` (`signals/signal_processor.py`
  L1337-1340, L2167-2169, L2498-2500). Evidence: the lines named.
- **P04-S012** | FACT, HISTORICAL | `_Reservation` (L229-241) is a plain (not frozen) dataclass: `reservation_id`,
  `symbol`, `qty`, `price`, `intent`, `margin`, `bucket`, `signal_id`, `ts`, `slm_buffer` (default 0.0, FIX-090) and
  `strategy` (default `None`, H-7, "tag for the per-strategy cap count"). It is built in three places: `_apply_reserve`
  (L2177-2189, all eleven fields), `release_slm_buffer` (L744-755) and `top_up_reservation` (L858-869); the last two
  pass no `strategy`, so the rebuilt record's `strategy` is `None` (P04-S046, P04-S053). HISTORICAL:
  `top_up_reservation`'s comment says "dataclass is frozen, so create a new instance" (L856) and
  `get_live_reservations`' docstring says the records "are treated as immutable in this codebase" (L1552-1553);
  `release_slm_buffer`'s comment says "Update the reservation in-place" (L743) while it builds a new record. Evidence:
  the lines named.

### 1.5 The module-level `required_margin`

- **P04-S013** | FACT | `required_margin(qty, price, intent, leverage_map)` (L248-268) returns `(qty * price) /
  leverage` with `leverage = leverage_map.get(intent, 1.0)`: no validation, no rounding, no buffer; an intent absent
  from the map is priced at 1.0x leverage without a log or an error. Units: rupees, from shares and rupees per share.
  It is called by `reserve` (L558), `commit_to_used` (L941-943), `_committed_release_margin`'s fallback (L1409) and
  the method `required_margin` (L519). No non-test module imports the function (grep: `main.py` imports only
  `FundManager` and `resolve_bucket_allocation`, L52). FM4 (P04-S002) holds: the formula divides the notional by the
  leverage. Evidence: the lines named; grep for `required_margin(`.
- **P04-S014** | INTERPRETATION | The silent 1.0x default contrasts with `_bucket_for_intent`, which raises `ValueError`
  for an intent outside the two sets (L2337-2342): `reserve` and `release_used` call `_bucket_for_intent` before any
  margin is used (L557, L1263), so an unknown intent stops them, while the method `required_margin` (used by A10 for
  the trade row's `margin_reserved` and the drift top-up, section 5) prices an unknown intent at 1.0x. At the baseline
  the constructor guarantees that the four known intents are in the map (P04-S017), so the default applies only to
  unknown intents. Evidence: the lines named.

<!-- END OF SECTION 1 -->
