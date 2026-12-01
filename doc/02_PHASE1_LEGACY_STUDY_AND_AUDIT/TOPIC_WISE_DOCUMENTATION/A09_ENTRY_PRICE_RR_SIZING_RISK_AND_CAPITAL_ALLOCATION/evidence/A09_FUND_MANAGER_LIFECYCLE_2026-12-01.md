# A09 evidence: the fund manager's reservation, commit and release (part P04)

**Status:** DRAFT — evidence for the A09 STUDY (Document 04, section 4; Document 07, section 5; D-25); checked by the assembly checker and independently by Claude, 01-Dec-2026; reviewed with the STUDY by ChatGPT, step-5 review passed on 2026-12-01 (Document 04, section 4, step 5); not approved by Rama
**Date:** 2026-12-01
**Revision history:** First version, 2026-12-01: assembled from part P04 of the A09 fieldwork (D-44, working method). The part was written by one read-only helper and checked statement by statement against the baseline by a second read-only helper; where the check corrects or adds, the check governs. 124 statements are carried as written; 12 are carried with the check's correction applied, each marked "(corrected at check)" (P04-S027, S030, S041, S093, S096, S104, S108, S111, S114, S116, S117, S124); the check's 7 omissions are added as P04-S137 to P04-S143, each marked "(added at check)" with the check's omission number (section 13); no statement was dropped (the check found none NOT SUPPORTED). Not carried: the helpers' header table and draft status, and point 22 of the section 12.2 table (a note on the helper brief's file grouping addressed to the lead; the fact stays in P04-S115). Point 18's owner cell names A12 as the script's owner (`scripts/eod_broker_reconcile.py`, A12 in the index's Appendix A; P04-S030, corrected at check). A cross-reference to the P02 check's omission O-02 is written as P02-S190, the statement added for it in the P02 evidence file. Assembled by a read-only assembly helper on Rama's decision of 01-Dec-2026; to be checked by a second helper and then independently by Claude. Checked by a second helper (A09_ASSEMBLY_CHECK, not kept, D-17) and corrected by Claude in the independent check, 01-Dec-2026 18:42 (IST): P04-S046 names P02-S120 as corrected at check; the section 0 note on the context parts and the section 13 preface name the parts' evidence files instead of the check files; four facts that the part's check noted on confirmed statements, found in no evidence statement, are added as P04-S144 to P04-S147, each marked "(added at check)". The file holds 147 statements.
**Purpose and scope:** Part P04 of the A09 STUDY fieldwork: the capital lifecycle of a trade in `capital/fund_manager.py` (D-44 P5: every A09 function studied fully, including the methods called only from other topics' files): the module level (imports, constants, intent sets, `resolve_bucket_allocation`, the result dataclasses, the reservation record, `required_margin`); the constructor, the lock, the invariant call and the violation route (the invariant itself is part P05's), the ledger write and the buckets; `reserve` with the SL-M buffer; `release` and `release_slm_buffer`; `top_up_reservation`; `commit_to_used`, the BL-4 hard-kill wrapper and the adopted-entry methods; `release_used` and the committed-release margin, its bucket and the post-trade daily-loss check with its callback; the live-reservation reads, the snapshot, the unrealized MTM and the daily reset; the call-site map (interface only; the callers' sequencing stays with their topics); the configuration keys read; the A09 side of the inherited items; the UNKNOWNs; and the points the AUDIT may examine. It classifies nothing and contains no design for the new system.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21; Source Inventory, SRC-10), read on 01-Dec-2026 from the local read-only clone with Read, grep, `git grep` and sed; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json`, none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted. Worked numbers are arithmetic from the code's formulas: INTERPRETATION, never runtime evidence. Project records: the algocore_system repository, branch `main`, commit `a4a2c12`, read only (the Decision Register, D-44; the Master System Investigation Index, entry A09; the approved A01 to A08 records, cited by ID).
**Related documents:** the A09 STUDY (`A09_STUDY_2026-12-01.md`); the Decision Register, D-21, D-25 and D-44; the Master System Investigation Index, entries A09, A11 and A12 and Appendix A; the Topic Completion Register, entry A09; Documents 04, 07 and 08; the approved A01 to A08 RECONCILED TOPIC RECORDS and AUDITs (cited by ID); the other A09 evidence files (listed in the STUDY, section 17.2).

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
- Parts used for context: P01 and P02 as checked (their evidence files `A09_PRICE_DERIVATION_AND_PRICE_MATH_2026-12-01.md` and `A09_POSITION_SIZER_2026-12-01.md`). Cross-references name their statement IDs.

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
  costs (caller passes net values)". Whether each claim holds is tested in the statements cited: FM2 (P04-S025,
  P04-S026), FM3 (P04-S039), FM4 (P04-S013), FM5 (P04-S024), FM6 (P04-S037), FM7 (P04-S095), FM10 (P04-S028), FM12
  (P04-S017), FM14 (P04-S109), FM20 (P04-S073); the cost wording (P04-S091). Evidence: L1-75.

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
  L1337-1340, L2167-2170, L2498-2500). Evidence: the lines named.
- **P04-S012** | FACT, HISTORICAL | `_Reservation` (L229-241) is a plain (not frozen) dataclass: `reservation_id`,
  `symbol`, `qty`, `price`, `intent`, `margin`, `bucket`, `signal_id`, `ts`, `slm_buffer` (default 0.0, FIX-090) and
  `strategy` (default `None`, H-7, "tag for the per-strategy cap count"). It is built in three places: `_apply_reserve`
  (L2177-2189, all eleven fields), `release_slm_buffer` (L744-755) and `top_up_reservation` (L858-869); the last two
  pass no `strategy`, so the rebuilt record's `strategy` is `None` (P04-S053, P04-S061). HISTORICAL:
  `top_up_reservation`'s comment says "dataclass is frozen, so create a new instance" (L856) and
  `get_live_reservations`' docstring says the records "are treated as immutable in this codebase" (L1552-1553);
  `release_slm_buffer`'s comment says "Update the reservation in-place" (L743) while it builds a new record. Evidence:
  the lines named.

### 1.5 The module-level `required_margin`

- **P04-S013** | FACT, HISTORICAL | `required_margin(qty, price, intent, leverage_map)` (L248-268) returns `(qty * price) /
  leverage` with `leverage = leverage_map.get(intent, 1.0)`: no validation, no rounding, no buffer; an intent absent
  from the map is priced at 1.0x leverage without a log or an error. Units: rupees, from shares and rupees per share.
  It is called by `reserve` (L558), `commit_to_used` (L941-943), `_committed_release_margin`'s fallback (L1409) and
  the method `required_margin` (L519). No non-test module imports the function (grep for `from capital.fund_manager import`: the importers take
  `FundManager`, `CapitalSnapshot`, `resolve_bucket_allocation` or the two intent sets; `main.py` L52). FM4 (P04-S002) holds: the formula divides the notional by the
  leverage. The method `required_margin(qty, price, intent)` (L497-519) is a thin wrapper over the function with the
  constructor's copy of the map; it takes no lock and checks nothing. HISTORICAL: its docstring (H-3): "Thin wrapper
  over the module-level required_margin() free function so callers (e.g. order_placer for trades.margin_reserved
  metadata) do not reach into self._leverage_map ... Intents absent from _leverage_map fall back to 1.0x via
  required_margin()'s .get() default (FM4)" (L503-518). Evidence: the lines named; grep for `required_margin(`.
- **P04-S014** | INTERPRETATION | The silent 1.0x default contrasts with `_bucket_for_intent`, which raises `ValueError`
  for an intent outside the two sets (L2337-2342): `reserve` and `release_used` call `_bucket_for_intent` before any
  margin is used (L557, L1263), so an unknown intent stops them, while the method `required_margin` (used by A10 for
  the trade row's `margin_reserved` and the drift top-up, section 5) prices an unknown intent at 1.0x. At the baseline
  the constructor guarantees that the four known intents are in the map (P04-S017), so the default applies only to
  unknown intents. Evidence: the lines named.

## 2. The constructor, the lock, the ledger write and the buckets

### 2.1 Constructor parameters, defaults and validation

- **P04-S015** | FACT | `FundManager.__init__` (L294-310) takes `state_store`, `bus`, `logger` and the keyword
  defaults `intraday_bucket_pct=0.70`, `positional_bucket_pct=0.30`, `daily_loss_limit_pct=0.03`,
  `leverage_map=None`, `on_daily_loss_breach=None`, `on_critical_failure=None`, `kill_switch=None`,
  `slm_margin_buffer_pct=0.05` (FIX-090). Evidence: L294-310.
- **P04-S016** | FACT | A `None` leverage map becomes `{"INTRADAY": 5.0, "COVER_ORDER": 6.0, "DELIVERY": 1.0,
  "BRACKET_ORDER": 5.0}` (L312-318). The map is stored as a shallow copy, `dict(leverage_map)` (L340), so a later
  change to the caller's dict does not reach the fund manager; `main.py` passes the same dict object to the fund
  manager and the sizer, which copies it too (P02-S119). Evidence: the lines named.
- **P04-S017** | FACT | Validation (FM12): a map missing any of the four intents raises `ValueError` (L319-323); a
  bucket pair whose sum differs from 1.0 by more than 1e-9 raises `ValueError` (L324-328); a
  `daily_loss_limit_pct` outside `(0, 1]` raises `ValueError` (L329-332). FM12 (P04-S002) holds as stated.
  Evidence: the lines named.
- **P04-S018** | FACT, INTERPRETATION | FACT: not validated by the constructor: the leverage values (zero, negative or
  non-finite values are accepted here; the loader bounds them, section 10), extra keys in the map, the sign or range
  of each bucket percentage (only their sum is tested), and `slm_margin_buffer_pct` (any number, including a negative
  one). INTERPRETATION: a leverage of 0 would make `required_margin` raise `ZeroDivisionError` inside `reserve`, and a
  negative buffer would reserve less than the margin; neither is reachable through `main.py` at the committed files
  (the loader's bounds; the buffer not passed, P04-S020). Evidence: L311-341; `core/config_loader.py` L292-322,
  L382-409.
- **P04-S019** | FACT | The constructor stores its arguments (L334-344), resolves five telemetry counters
  (`fund_manager`, `fm.daily_loss_post_trade`, `fm.invariant_violation`, `fm.bucket_overflow`, `fm.commit_hard_kill`;
  L348-352), creates `self._lock = threading.RLock()` (L354), sets a per-instance session id `"fm_" +
  uuid4().hex[:12]` that is logged (L358-362) and stamped on every ledger row (L2566), zeroes the total and the six
  bucket fields (L365-375) and the two carry fields (L397-398, part P05), sets `_initialized = False` (L401), an empty
  `_reservations` dict (L404), an empty `_commit_claims` set (L412) and the three MTM fields (L420-422). `self._bus` is
  used only by `sync_from_broker` (L1532, part P05): no lifecycle method publishes an event. Evidence: the lines
  named; text search for `self._bus`.
- **P04-S020** | FACT | Interface (A01's wiring): `main.py` L2718-2736 passes `state_store`, `bus`, `logger`, the
  effective bucket pair (P04-S007), `daily_loss_limit_pct=app_config.system.risk.daily_loss_limit_pct`, the
  `leverage_map` built from `capital.leverage_map` (L2677-2683), `on_daily_loss_breach=_make_daily_loss_cb(...)` and
  `kill_switch`; it passes neither `on_critical_failure` (so `self._on_critical` is `None`; the two other
  `on_critical_failure=` arguments in `main.py`, L2930 and L3006, belong to other constructors) nor
  `slm_margin_buffer_pct` (the default 0.05 applies; A02 K-08). Evidence: the lines named.

### 2.2 The lock

- **P04-S021** | FACT, HISTORICAL | FACT: one re-entrant lock, `self._lock` (L354); the property `portfolio_lock`
  returns that same object (L426-443). HISTORICAL: its docstring says `signal_processor` wraps `RiskEngine.approve` and
  `FundManager.reserve` in `with fm.portfolio_lock:` so that two concurrent signals cannot both pass approval and both
  reserve, and that, being an RLock, `reserve()`/`release()` "can be called by code holding portfolio_lock without
  deadlock" (L428-442). The callers' use of it is A06's and A18's sequencing (P02-S121; section 9). Evidence: the
  lines named.
- **P04-S022** | FACT | Every public method except the method `required_margin` (L497-519) and
  `today_realized_pnl_carryover` (L1938-1965, part P05) takes `self._lock` for its body: `initialize` L456, `reserve`
  L540, `release` L648, `release_slm_buffer` L703, `top_up_reservation` L810 (after its `additional_margin <= 0` test
  outside the lock, L807-808), `commit_to_used` L933, `commit_adopted_entry` L1099 and L1141, `restore_adopted_reservation`
  L1154, `release_adopted_reservation` L1191, `release_used` L1261 (after its direction test outside the lock,
  L1256-1260), `sync_from_broker` L1420, `get_live_reservations` L1559, `count_live_reservations` L1575,
  `count_live_reservations_for_strategy` L1588, `get_snapshot` L1596, the six MTM methods L1624, L1634, L1645, L1656,
  L1665, L1681, `reset_daily_pnl` L1693, `rehydrate_from_open_trades` L1767. The private helpers `_write_ledger`,
  `_check_invariant`, `_apply_*`, `_restore_reserve_from_ledger` and the bucket helpers are reached only with the lock
  held. Evidence: the lines named.
- **P04-S023** | FACT | Two methods release the lock on purpose between a guard step and the mutation:
  `commit_adopted_entry` (guard, restore and claim under the lock, L1099-1128; `commit_to_used` outside it, L1133-1134;
  the claim released under the lock in a `finally`, L1135-1142) and `release_adopted_reservation` (resolve and restore
  under the lock, L1191-1200; `release()` outside it, L1201-1202, with no claim). Their comments give the reason: the
  hard-kill path that `commit_to_used` may take must not run under the capital lock (C.1, L1129-1132, L1201).
  Evidence: the lines named.
- **P04-S024** | FACT, INTERPRETATION | FACT: inside the lock the methods also perform database I/O: every mutator's
  `_write_ledger` transaction (`BEGIN IMMEDIATE`, `core/state_store.py` L531); the reads in `get_snapshot` (L1599),
  `release_used` (L1275 through `_committed_release_margin`, L1397; L1346), `commit_adopted_entry` (L1105 `_commit_exists`,
  L1112 `_restore_reserve_from_ledger`), `restore_adopted_reservation` (L1156), `release_adopted_reservation`
  (L1193-1199) and `reset_daily_pnl` (L1697, then its write); and `release_used` calls the `on_daily_loss_breach`
  callback inside the lock (L1356-1361; P04-S096). INTERPRETATION: FM5 (P04-S002) holds in the sense that one RLock
  guards every capital mutation; the lock's hold time includes these database waits (A03 P-12, UNKNOWN, A03's record
  unchanged) and, on a breach, the whole callback. Evidence: the lines named.

### 2.3 The invariant call and the violation route (contract only; the invariant itself is part P05's)

- **P04-S025** | FACT | Each bucket-changing public method calls `_check_invariant(mutation_type, context_id)` after
  its ledger write and its in-memory mutation, still under the lock: `reserve` L616 ("reserve", rid),
  `release` L677, `release_slm_buffer` L760, `top_up_reservation` L873 ("TOP_UP"), `commit_to_used` L978,
  `restore_adopted_reservation` L1162, `release_used` L1331 ("release_used", symbol); `commit_adopted_entry` and
  `release_adopted_reservation` reach it through `commit_to_used` and `release()`. `initialize` (L456-495) and
  `reset_daily_pnl` (L1693-1716) make no call; neither changes a reservation or a used amount. Evidence: the lines
  named.
- **P04-S026** | FACT, INTERPRETATION | FACT (C.1): a `CapitalInvariantViolation` is captured inside the lock and
  `_handle_invariant_violation` (kill switch `hard_kill`, then the `on_critical_failure` callback, each in its own
  `try`; L2473-2516) runs after the lock is released, then the exception is re-raised: `reserve` L615-634, `release`
  L676-686, `release_slm_buffer` L759-769, `top_up_reservation` L872-891, `restore_adopted_reservation` L1161-1169,
  `release_used` L1330-1373; `commit_to_used` does the same in its outer `except` (L994-995). Nothing is rolled back:
  the ledger row stays committed and the in-memory mutation stays applied. INTERPRETATION: FM2's "Checked inside
  EVERY mutation before commit" (P04-S002) holds for the in-memory state only after the ledger transaction has
  committed, not before it; after a violation in `reserve` the new reservation stays in `_reservations` while the
  caller receives the exception instead of its ID (P04-S041). With `main.py`'s wiring the kill switch is set and the
  critical callback is `None` (P04-S020). Evidence: the lines named.

### 2.4 The ledger write (FM10, BL-5)

- **P04-S027** | FACT | (corrected at check) `_write_ledger` (L2520-2574) inserts one `fm_ledger` row of fifteen columns
  (L2555-2567: `ts`, `entry_type`, `amount`, `bucket`, `balance_before`, `balance_after`, `signal_id`,
  `reservation_id`, `reason`, `session_id`, `direction`, `trade_id`, `margin_delta`, `pnl_delta`, `costs`) inside
  `self._store.transaction()` (L2552); the telemetry count follows the commit (L2571); any exception is logged and
  re-raised (L2572-2574). The schema's CHECK admits eight entry types: INIT, RESERVE, RELEASE, COMMIT, RELEASE_USED,
  SYNC, RESET_PNL, TOP_UP (the table is `core/schema.sql` L518-542; `entry_type` is L521 and its CHECK spans L522-524,
  the eight values on L523-524), and all eight are written by the fund manager (L470, L586, L660, L729, L840, L956,
  L1302, L1440, L1704). Evidence: the lines named.
- **P04-S028** | FACT | FM10 (P04-S002) holds for every public mutator: the ledger row is written before the
  in-memory change (INIT L468 then L477; RESERVE L584 then L600; RELEASE L658 then L673; buffer RELEASE L727 then
  L740; TOP_UP L838 then L852; COMMIT L954 then L972; RELEASE_USED L1300 then L1323; SYNC L1438 then L1449; RESET_PNL
  L1702, no in-memory change), and an exception from the INSERT leaves memory unchanged. The two restore paths
  (`_restore_reserve_from_ledger`, L2237-2307, and the replay, part P05) re-apply an existing RESERVE row and write
  none, by design (L2246-2248). Evidence: the lines named.
- **P04-S029** | FACT | The rows the lifecycle methods write (amount, bucket and balances as computed in each
  method; "—" = not passed, so NULL or the 0.0 default):

| Entry type (method, lines) | `amount` | `bucket` | `balance_before` → `balance_after` | `signal_id` | `reservation_id` | `reason` | `direction`, `trade_id` | `margin_delta` | `pnl_delta` | `costs` |
|---|---|---|---|---|---|---|---|---|---|---|
| INIT (`initialize`, L468-476) | +balance | both | 0.0 → balance | — | — | `initialize with broker_balance=<b>` | — | 0.0 | 0.0 | 0.0 |
| RESERVE (`reserve`, L584-595) | +total margin | intent's bucket | availability → availability − total | caller's | new rid | `<symbol> qty=<q> @ <price> intent=<i> (base=<m> buffer=<b>)` | — | +total margin | 0.0 | 0.0 |
| RELEASE (`release`, L658-669) | −reservation margin | reservation's | availability → + margin | reservation's | rid | caller's reason, else `released` | — | −margin | 0.0 | 0.0 |
| RELEASE (`release_slm_buffer`, L727-737) | +buffer | reservation's | availability → + buffer | — | rid | caller's reason, else `SL-M buffer released` | — | −buffer | 0.0 | 0.0 |
| TOP_UP (`top_up_reservation`, L838-849) | +additional | reservation's | availability → − additional | reservation's | rid | caller's reason, else `price drift top-up` | — | +additional | 0.0 | 0.0 |
| COMMIT (`commit_to_used`, L954-968) | +actual margin | reservation's | availability → + excess | reservation's | rid | `fill: qty=<q> price=<p> excess_returned=<x>` | — | 0.0 | 0.0 | 0.0 |
| RELEASE_USED (`release_used`, L1300-1320) | −released margin | caller's intent's bucket | availability → + margin + net P&L | — | — | `<symbol> exit: qty=<q> price=<p> pnl=<n> costs=<c>` | direction, trade_id | −margin | net P&L | costs |
| RESET_PNL (`reset_daily_pnl`, L1702-1711) | 0.0 | both | day's net P&L → 0.0 | — | — | `EOD reset: previous pnl=<n>` | — | 0.0 | −day's net P&L | 0.0 |

  (SYNC, L1438-1446, is part P05's.) Evidence: the lines named.
- **P04-S030** | FACT, INTERPRETATION | (corrected at check) FACT: against the schema's column comments: `amount`
  "positive = into reserved/used; negative = release" (`core/schema.sql` L525), but the buffer release writes a
  positive amount (L730) while `release` writes a negative one (L661); `balance_before`/`balance_after` "available
  before/after mutation (bucket-scoped)" (L527-528), but INIT and SYNC write totals and RESET_PNL writes the day's P&L
  and 0.0 (L1707-1708); `trade_id` "set on COMMIT/RELEASE_USED when known" (L535), but `commit_to_used` passes no
  `trade_id` (L954-968), so every COMMIT row has a NULL `trade_id` and the store reaches it through
  `trades.reservation_id` (P04-S090); `pnl_delta` "nonzero on RELEASE_USED only" (L537), but RESET_PNL writes
  `-old_pnl` (L1710; the store's own docstring names both, `core/state_store.py` L2664-2666). INTERPRETATION: a reader
  that takes the latest row's `balance_after` as a capital figure gets an availability, a total or a P&L figure
  depending on the entry type; one standalone script does so (`scripts/eod_broker_reconcile.py` L441-457: the query at
  L450, "total" = the latest row's `balance_after` at L452), and after a RESET_PNL row that figure is 0.0 (the reading
  is P05's and the script owner's, A12 by the index's Appendix A; pointer only). Evidence: the lines named.

### 2.5 `initialize`, the bucket helpers and the guard

- **P04-S031** | FACT | `initialize(broker_balance)` (L445-495): under the lock, a second call logs a WARNING and
  returns (H-4, L457-465); otherwise it writes the INIT row (P04-S029), then sets `_total = broker_balance`, each
  bucket's availability to `broker_balance × pct` (L478, L481), reserved and used to 0.0, both carries to 0.0
  (L484-486; rehydrate may set them later, part P05) and `_initialized = True` (L488), and logs the split. It does not
  validate `broker_balance` and calls no invariant check. Its only non-test caller is `main.py` L2761 (the seed is the
  account's paper capital or `compute_live_seed`, L2754-2760; A01's and part P05's). Evidence: the lines named; grep
  for `.initialize(`.
- **P04-S032** | FACT | `_bucket_for_intent` (L2337-2342) maps the three intraday intents to "intraday", DELIVERY to
  "positional", and raises `ValueError(f"Unknown intent: {intent!r}")` otherwise. `_bucket_avail` (L2344-2345) and the
  six add/deduct helpers (L2353-2387) test only `bucket == "intraday"` and apply any other string to the positional
  fields. `_bucket_reserved` (L2347-2348) and `_bucket_used` (L2350-2351) are never called (text search: definitions
  only). `_bucket_base` (L2311-2335) is used by `sync_from_broker` and `_check_invariant` only (part P05). FM3's "no
  cross-bucket borrowing" is tested at P04-S039. Evidence: the lines named.
- **P04-S033** | INTERPRETATION | In the lifecycle the bucket string comes from `_bucket_for_intent` (`reserve`,
  `release_used`) or from a stored reservation, and RESERVE rows are written only with "intraday" or "positional"
  (L587-588); so the "any other string is positional" rule is reached only if a ledger row read by the restore path
  (L2270) held another value, which no writer produces. Evidence: the lines named.
- **P04-S034** | FACT, INTERPRETATION | FACT: `_assert_initialized` (L2578-2583) raises `RuntimeError` until
  `initialize` has run. It is called by `reserve` L541, `release` L649, `release_slm_buffer` L704,
  `top_up_reservation` L811, `commit_to_used` L934, `commit_adopted_entry` L1100, `restore_adopted_reservation`
  L1155, `release_adopted_reservation` L1192, `release_used` L1262, `sync_from_broker` L1421 and
  `rehydrate_from_open_trades` L1768; not by the counts, `get_snapshot`, the MTM methods or `reset_daily_pnl`.
  INTERPRETATION: before `initialize`, `get_snapshot` returns zero balances and `reset_daily_pnl` would write a
  RESET_PNL row; `main.py` initializes the fund manager at boot before the components that call these are started
  (A01's sequencing, not examined further). Evidence: the lines named.

## 3. `reserve` (L521-635), including the SL-M buffer at reservation

- **P04-S035** | FACT, HISTORICAL | FACT: `reserve(symbol, qty, price, intent, signal_id=None, strategy=None)` returns
  a `ReservationResult` (L521-529). HISTORICAL: its docstring: "Atomically compute margin and reserve it from the
  appropriate bucket (FM5) ... Does NOT raise on insufficient capital -- returns failure gracefully. Raises:
  CapitalInvariantViolation ... RuntimeError: if not initialized" (L530-539). Evidence: the lines named.
- **P04-S036** | FACT | The steps, in order, all under the lock (L540): (1) `_assert_initialized` (L541); (2) if
  `qty` or `price` is not an `int` or `float`, return a failure "Invalid numeric input: qty=..., price=..." (L543-547);
  (3) if either is NaN or infinite, the same failure (L548-553), inside `try ... except TypeError: pass` (L554-555);
  (4) `bucket = self._bucket_for_intent(intent)` (L557); (5) `base_margin = required_margin(qty, price, intent,
  self._leverage_map)` (L558); (6) `slm_buffer = base_margin * self._slm_buffer_pct`, `total_margin = base_margin +
  slm_buffer` (L562-563); (7) `avail_before = self._bucket_avail(bucket)` (L565); (8) if `total_margin > avail_before`,
  return a failure "Insufficient <bucket> capital: need <total:.2f>, have <avail:.2f>" with `margin=total_margin` and
  the bucket (L567-577); (9) `rid = uuid.uuid4().hex[:16]`, `ts = now_ist().isoformat()` (L581-582); (10) the
  RESERVE ledger row (L584-595; P04-S029); (11) `_apply_reserve` (L600-612): availability minus the total, reserved
  plus the total, and the `_Reservation` record with `slm_buffer` and `strategy` (L2175-2189); (12) the invariant
  call (L615-620; P04-S025); (13) success with `margin=total_margin` ("FIX-090: includes buffer", L626) (L622-629);
  after the lock, a captured violation is handled and re-raised (L631-634). Evidence: the lines named.
- **P04-S037** | FACT, INTERPRETATION | FACT: FM6 (P04-S002) holds: the ID is the first 16 hex characters of a random
  UUID (L581); `_apply_reserve` stores it without testing whether the ID is already present (L2177).
  INTERPRETATION: with 64 random bits a clash is negligible. Evidence: the lines named.
- **P04-S038** | FACT, INTERPRETATION | FACT (formula and units): total reserved = qty × price ÷ leverage(intent) ×
  (1 + `slm_margin_buffer_pct`), rupees, unrounded; the stored `margin` and the ledger `amount` are this total; the
  base and the buffer appear separately only in the reason text (`base=<m:.2f> buffer=<b:.2f>`, L593) and in
  `_Reservation.slm_buffer`. Code-effective factors: leverage 5.0 (INTRADAY), 6.0 (COVER_ORDER), 1.0 (DELIVERY), 5.0
  (BRACKET_ORDER) (`config/system_config.yaml` L207-211, passed by `main.py`); buffer 0.05 (constructor default,
  P04-S020). INTERPRETATION (arithmetic): 10 shares at 2,500 INTRADAY reserve 5,000.00 + 250.00 = 5,250.00, that is
  21 % of the notional; the same order as DELIVERY reserves 26,250.00. Evidence: L558-563, L593.
- **P04-S039** | FACT, HISTORICAL | FACT: FM3 (P04-S002) holds for the reservation: `reserve` reads only the intent's
  bucket availability (L557, L565) and fails against it alone; the other bucket is never consulted. HISTORICAL:
  `resolve_bucket_allocation`'s docstring states the same ("the no-borrow guarantee is already in reserve(): it
  consults ONLY the intent's bucket", L134-136). A bucket's availability can still become negative later through a
  commit with a negative excess (P04-S072), which no other bucket absorbs. Evidence: the lines named.
- **P04-S040** | FACT, INTERPRETATION | FACT: not validated: the sign or zero of `qty` and `price`; whether `qty` is a
  whole number (a float passes the type test); `bool` values (they are `int`s); an upper bound on quantity or margin;
  the symbol (any string, including empty). The `except TypeError` (L554-555) cannot be reached by `int` or `float`
  inputs, which are the only ones past step (2); an `int` too large for a float raises `OverflowError` from
  `math.isnan`, which is not caught. INTERPRETATION: a zero quantity or price gives a zero-margin reservation that
  succeeds, writes a RESERVE row and counts as a live reservation; a negative quantity or price gives a negative
  margin that passes the availability test, raises the availability and makes `reserved` negative, which the
  per-bucket guard (part P05) turns into a violation and a hard kill once below −1.0. Through the three call sites the
  quantity is the sizer's (at least 1 on success, part P02) and the price is the path's entry or estimate (P01-S103),
  so these inputs are not produced at the committed files. A04 OA-10 gives the quantity ceiling to A09's sizing
  (part P02; `reserve` adds none). Evidence: L543-558.
- **P04-S041** | FACT, INTERPRETATION | (corrected at check) FACT: exceptions not named in the docstring:
  `ValueError` from `_bucket_for_intent` for an unknown intent (L557, before any state change); any exception from
  `_write_ledger` (L584-595, before the state change); `ZeroDivisionError` for a zero leverage (not reachable,
  P04-S018). After a `CapitalInvariantViolation` the reservation is in `_reservations` (L600-612) and in the ledger,
  the kill switch's `hard_kill` has been called (L632-633, L2493-2498) and the caller receives the exception, not the
  ID (L634; P04-S026); A06's handler then has no ID to release (`signals/signal_processor.py` L1340 is not reached).
  INTERPRETATION: such a reservation holds availability and counts in both reservation counts, and no non-test code
  releases it in the running process. The processor cannot (it never received the ID), and the ledger lookup by
  signal (`get_reservation_id_for_signal`, P04-S125) is not a route back in practice: every non-test caller of that
  lookup starts from a `trades` row (the EOD cancel's pending trades, `orders/eod_squareoff.py` L864-910;
  `_resolve_reservation_id`'s trade row, L2214-2224; the replay's open trades, L2002), and no trade row is created for
  a signal whose `reserve` raised (the placer, which creates it, is never called). The record holds availability and
  both counts until the next restart, when it leaves memory (P04-S102). BL-3 check 7 sees it among the live
  reservations but only compares margins (`orders/order_reconciler.py` L4016-4039; part P05). Evidence: the lines
  named.
- **P04-S042** | FACT, INTERPRETATION | FACT (interface): the three call sites wrap `reserve` in `try ... except
  BrokerError` and map an unsuccessful result to `_PipelineReject("RESERVE_FAILED", reservation.reason_if_failed)`
  (`signals/signal_processor.py` L1327-1338, L2157-2168, L2490-2499), which the processor stores as
  `REJECTED_RESERVE_FAILED` (its `f"REJECTED_{rej.check}"`, L1201; A06's); the ops dashboard counts that status among
  capital rejects (`ops_dashboard/backend/readers/db_reader.py` L53-57; A15's). INTERPRETATION: `reserve` makes no
  broker call and raises no `BrokerError`, so the `RESERVE_BROKER_ERROR` branch cannot be reached at the baseline; the
  exceptions of P04-S041 leave the `try` and follow A06's routing. Evidence: the lines named.
- **P04-S043** | FACT | `reserve` writes no log line, on success or on failure (no `self._log` call in L521-635): a
  success is recorded by the RESERVE row; an insufficient-capital or invalid-input failure leaves no fund-manager
  record (the caller's status and reason carry it, P04-S042). Evidence: L521-635.
- **P04-S044** | FACT, INTERPRETATION | FACT: the strategy tag is kept in memory only (`_Reservation.strategy`,
  L611, L2188); the RESERVE row has no strategy column (P04-S027). The restore path and the replay re-create
  reservations without `strategy` or `slm_buffer` (L2288-2298; L2105-2115, part P05). INTERPRETATION: after a restart
  a restored or replayed reservation is invisible to `count_live_reservations_for_strategy` (P04-S103), and a
  restored reservation shows no separate buffer (its margin, read from the RESERVE row, still includes it). Evidence:
  the lines named.
- **P04-S045** | FACT, HISTORICAL | FACT: the SL-M buffer is computed on every reservation, whatever the intent and
  whatever the protection the trade will use (L562), and stored in `_Reservation.slm_buffer` (L610, L2187).
  HISTORICAL: its comment: "FIX-090: Add SL-M margin buffer (5% for unknown fill price risk) / Buffer is held until
  SL-M is accepted, then released via release_slm_buffer()" (L560-561); the committed key's comment: "5% buffer for
  SL-M margin (unknown fill price risk)" (`config/system_config.yaml` L203), beside the `sl_limit_offset_pct` comment
  "SL legs are SL (stop-limit) ... (Zerodha rejects SL-M via API)" (L204). Where the buffer goes afterwards: P04-S051
  (the named release has no caller) and P04-S070 (it returns at the commit as part of the excess). Evidence: the
  lines named.
- **P04-S046** | INTERPRETATION | The sizer's capital rung uses the unbuffered margin while `reserve` tests the
  buffered total against the same bucket availability, so a size at or just under the capital rung can fail here with
  `RESERVE_FAILED` instead of being reduced (P02-S120 as CORRECTED: the case is not limited to a binding capital
  rung; with a weight of 1.0 any binding rung within about 5 % of the capital rung gives it). The risk engine's
  comparison of the availability with the sizer's unbuffered `margin_required` is part P03's. Evidence: L562-567;
  P02-S120 (corrected at check).

## 4. `release` (L637-687) and the SL-M buffer release (`release_slm_buffer`, L689-779)

### 4.1 `release`

- **P04-S047** | FACT, HISTORICAL | FACT: `release(reservation_id, reason="")` returns a `bool` (L637). Under the lock
  and after `_assert_initialized` (L648-649) it peeks the reservation (`self._reservations.get`, L651; "Peek (not pop)
  — BL-5 write-ahead commits before in-memory change", L650); for an unknown ID it returns `False` (L652-653);
  otherwise it writes the RELEASE row (amount and `margin_delta` = −margin, reason as given or "released"; L655-669),
  calls `_apply_release` (pop the record, availability plus its margin, reserved minus its margin; L673,
  L2191-2195), calls the invariant check (L676-681) and returns `True` (L687), handling a captured violation after the
  lock (L683-686). HISTORICAL: the docstring: "Return reserved margin to available. Used on cancellation / rejection
  (FM5) ... False -- reservation_id not found (already released or unknown). Idempotent" (L638-647). Evidence: the
  lines named.
- **P04-S048** | FACT | What is released is the record's current `margin`: the reserved total including the SL-M
  buffer and any top-up (P04-S036, P04-S057); `qty`, `price` and `intent` are not used. `release` writes no log line
  (no `self._log` call in L637-687); the RELEASE row is the record. Evidence: the lines named.
- **P04-S049** | FACT | Idempotence: an unknown or already released ID returns `False` with no log line, no ledger row
  and no state change (L651-653). So a second release of one reservation (A06 EV-05) is a no-op that returns `False`.
  Of the non-test callers only the EOD cancel reads the result (it logs a WARNING on `False`,
  `orders/eod_squareoff.py` L910-916); the processor's, the placer's and the reconciler's calls ignore it
  (section 9). Evidence: the lines named; grep for `= self._fm.release(`.
- **P04-S050** | FACT, INTERPRETATION | FACT: `release` checks only that the record is present: it does not know whether
  an order for the reservation is live at the broker. After a release the record is gone, so a later
  `commit_to_used` for the same ID raises `ValueError` and trips the hard kill (P04-S075), while the recovery path's
  `commit_adopted_entry` first re-creates the record from the RESERVE row, testing only for an existing COMMIT row,
  not for a RELEASE row (L1105-1112, L2237-2307; P04-S081). INTERPRETATION: a release followed by a fill (A06 EV-04's
  "second capital owner" case) therefore ends in a hard kill on the normal fill path and in a re-reservation plus
  commit on the recovery path; which path a late fill takes is A10's and A12's. Evidence: the lines named.

### 4.2 `release_slm_buffer` and where the buffer goes

- **P04-S051** | FACT | `release_slm_buffer` has no non-test caller. A repository-wide search finds the name in
  `capital/fund_manager.py` (definition, docstring and log keys), three legacy documents and one test file
  (`tests/unit/test_phase19_batch2.py`, L83, L177, L181). Evidence: `git grep -c release_slm_buffer` (whole
  repository, mandatory exclusions).
- **P04-S052** | HISTORICAL | The legacy records describe the method as dead: the 02-Jul-2026 security audit:
  "`release_slm_buffer()` is dead code ... no caller; the 5% SL-M buffer is reclaimed only implicitly at
  `commit_to_used`. Harmless but over-reserves during PENDING_FILL" (`docs/audit/system_security_audit_02jul2026.md`
  L152); the integrity audit's IA-P6-07b: "`slm_margin_buffer_pct` is HALF-dead -- the 5% buffer is still levied on
  every reservation ... while its named release path (`release_slm_buffer`, fired on SL-M accept) is unreachable since
  P0 removed SL-M -- the buffer silently rides into commit-excess or release instead" (`docs/audit/integrity_audit_2026.md`
  L2049-2052). Against them, the ops dashboard's docstring says the buffer "is held in fm_ledger's BUCKET availability
  and released once the SL-M is accepted" (`ops_dashboard/backend/readers/db_reader.py` L501-503; A15's). A04 OA-10
  records that no non-test caller sends an "SL-M" order (A04's record, unchanged). Evidence: the lines named.
- **P04-S053** | FACT | Its logic, were it called (L689-779): under the lock, an unknown ID or a record whose
  `slm_buffer <= 0.0` returns `False` with a DEBUG line (L705-718); otherwise it writes a RELEASE row with
  `amount=+buffer`, `margin_delta=-buffer`, reason as given or "SL-M buffer released" and no `signal_id` (L727-737),
  adds the buffer to availability and deducts it from reserved (L740-741), replaces the record with one whose margin
  is reduced by the buffer and whose `slm_buffer` is 0.0, passing no `strategy` (L744-756), calls the invariant check
  (L759-764), and after the lock logs INFO `fund_manager.slm_buffer_released` and returns `True` (L766-779).
  Evidence: the lines named.
- **P04-S054** | INTERPRETATION | Latent effects of that logic if the method were wired: the rebuilt record loses its
  strategy tag (P04-S012), so the per-strategy count would stop counting it; the buffer row shares the entry type
  RELEASE with full releases, and the replay treats any RELEASE row in an open trade's chain as an anomaly that is
  not applied (L2134-2144, part P05), so a replayed commit computed after a buffer release would leave the buckets
  short by the buffer (arithmetic, as in P04-S062 with the opposite sign). Not reachable at the baseline (no caller).
  Evidence: the lines named.
- **P04-S055** | INTERPRETATION | Where the buffer goes in practice: it stays in `reserved` from the reservation until
  the record is committed or released. At the commit the full margin (buffer included) leaves `reserved` and the
  excess (margin minus the fill's margin) returns to availability, so at a fill at the reserved price the buffer comes
  back at the fill (P04-S070); at a release the whole margin returns (P04-S048). So the buffer is held during
  placement and the wait for the fill, as the 02-Jul audit says, and it also absorbs a fill up to 5 % above the
  reserved price before the excess turns negative (P04-S072). Evidence: L562-563, L941-947, L2197-2210.

## 5. `top_up_reservation` (L781-892) and its caller

- **P04-S056** | FACT, HISTORICAL | FACT: `top_up_reservation(reservation_id, additional_margin, reason="")` returns a
  `ReservationResult` (L781-786). HISTORICAL: its docstring: "FIX-075: Increase an existing reservation's margin. Used
  when price drift detection requires more margin than originally reserved. Atomically checks available capital and
  increases the reservation if sufficient funds exist ... Raises: ValueError: if reservation_id not found or
  additional_margin <= 0; CapitalInvariantViolation" (L787-806). Evidence: the lines named.
- **P04-S057** | FACT | The steps: `additional_margin <= 0` raises `ValueError` before the lock (L807-808); under the
  lock (L810-811) an unknown ID raises `ValueError` (L812-817), unlike `release`, which returns `False`; if
  `additional_margin` exceeds the reservation's bucket availability the method returns a failure with the existing ID,
  `margin=additional_margin`, the bucket and "insufficient <bucket> capital for top-up: need ₹<x>, avail ₹<y>", with
  no state change and no log (L819-833); otherwise it writes the TOP_UP row (`amount` and `margin_delta` =
  +additional, reason as given or "price drift top-up", the reservation's `signal_id`; L835-849), deducts the amount
  from availability and adds it to reserved (L851-853), replaces the record with `margin + additional`, keeping
  `slm_buffer` and passing no `strategy` (L855-869), calls the invariant check inside the lock (FIX-165a, L871-877) and
  returns success with the new total margin (L879-886); a captured violation is handled after the lock (L888-891).
  No buffer is added to the extra amount. Evidence: the lines named.
- **P04-S058** | FACT | Interface (A10's file; sequencing A10's): the only non-test caller is `OrderPlacer.place`
  (`orders/order_placer.py` L1194-1290). With an adapter wired (`main.py` passes `broker_adapter`, L3081) and a
  positive LTP from `_fetch_ltp` (L4036-4058), it computes `drift_pct = |ltp - entry| / entry`; above
  `self._price_drift_threshold` (constructor default 0.005, L585, L668; the committed `risk.price_drift_threshold:
  0.005` is not passed, A02 K-08) it computes `additional = fm.required_margin(qty, ltp, intent) -
  fm.required_margin(qty, entry, intent)` (L1224-1226) and, only when positive, calls `top_up_reservation(...,
  reason=f"price drift {pct:.2f}% → ₹{ltp:.2f}")` (L1228-1234). A failed top-up raises `OrderRejectedError` after
  `_handle_placement_failure(..., final_status="REJECTED_PRICE_DRIFT")` (L1236-1258), which releases the reservation
  (L4452); a successful one sets `entry_price = ltp` (L1261). The PENDING_FILL trade row, with `margin_reserved` from
  the unbuffered `required_margin` at the pre-drift entry, is written before this check (L971-1010). Evidence: the
  lines named.
- **P04-S059** | FACT, INTERPRETATION | FACT (interface): the top-up call sits in a `try` whose handlers re-raise only
  `OrderRejectedError` and log every other exception as `order_placer.price_drift_check_failed` with the note
  "proceeding with original price" (`orders/order_placer.py` L1274-1290). INTERPRETATION: a `ValueError` (unknown
  reservation) or a `CapitalInvariantViolation` raised by `top_up_reservation`, the latter after the kill switch's
  `hard_kill` has run (P04-S026), is treated by the placer as a failed quote and placement continues; what the kill
  switch then allows is A13's, the routing A10's. Evidence: the lines named.
- **P04-S060** | INTERPRETATION | The fund manager's margin is direction-blind (FM4: price × quantity ÷ leverage), so a
  price rise needs more margin for a BUY and for a SELL alike; the placer's comment on the no-top-up branch, "drift
  increased price but less margin needed (e.g., SHORT position)" (`orders/order_placer.py` L1272), does not match that
  formula (the branch is reached when the LTP is below the entry, for either side). The comment is A10's; the formula
  is P04-S013. Evidence: L267-268; `orders/order_placer.py` L1224-1272.
- **P04-S061** | FACT, INTERPRETATION | FACT: the rebuilt record has `strategy=None` (L858-869), so after a top-up
  `count_live_reservations_for_strategy` no longer counts it (L1588-1589). INTERPRETATION (A06's cap, interface): the
  per-strategy cap computes `max(open_partial + reserved, active_incl_pending) + 1` (`signals/signal_processor.py`
  L760-772); the topped-up trade is PENDING_FILL, so the database term still sees it, but with a second reservation of
  the same strategy still reserved-not-placed the two are no longer added: arithmetic, one topped-up PENDING_FILL
  trade, one tagged reservation without a trade row, none open: `max(0 + 1, 1) + 1 = 2` instead of 3, so a cap of 2
  would admit a third entry in that window. The cap logic is A06's; the tag loss is the fund manager's. Evidence: the
  lines named.
- **P04-S062** | INTERPRETATION | The TOP_UP row joins the reservation's ledger chain, but the replay applies only
  RESERVE and COMMIT rows and records any other entry type in an open trade's chain as an anomaly (L2096-2144, part
  P05), while the COMMIT row's excess (`balance_after - balance_before`) was computed from the topped-up margin
  (L947, L952). Arithmetic: 10 shares at 2,500 INTRADAY reserve 5,250.00; a drift to 2,520 tops up 40.00 (record
  5,290.00); a full fill at 2,520 commits 5,040.00 with excess 250.00. Live: availability −5,040.00 and used +5,040.00,
  which balance. Replayed: availability −5,250.00 + 250.00 = −5,000.00 and used +5,040.00, so the three balances exceed
  the total by 40.00, the top-up, above the 1.0 tolerance: the end-of-replay check would fail and
  `rehydrate_from_open_trades` would raise `CapitalStateInconsistent` (L1874-1893) for any trade topped up by more
  than 1.0 rupee and still OPEN or PARTIAL at a restart. The crash route (record restored from the RESERVE row, then
  committed) has no such offset, because the restored record also lacks the top-up (excess 210.00; replay −5,250.00 +
  210.00 = −5,040.00). Whether such a restart occurred: UNKNOWN / NOT ESTABLISHED. The replay is part P05's to
  confirm. Evidence: the lines named.

## 6. Commit: `commit_to_used` (L894-1040) and the adopted-entry methods (L1042-1202)

### 6.1 `commit_to_used`

- **P04-S063** | FACT, HISTORICAL | FACT: `commit_to_used(reservation_id, actual_fill_price, actual_qty)` returns a
  `CommitResult` (L894-899). HISTORICAL: its docstring: "Move margin from reserved to used on order fill (FM5). Handles
  partial fills: excess margin returns to available. BL-4 (Phase C.1): ANY exception raised inside this method ...
  implies the broker has confirmed the fill but capital accounting is inconsistent -- an unrecoverable state. Before
  re-raising, the method fires kill_switch.hard_kill() so callers cannot accidentally swallow the corruption by
  catching Exception broadly (OrderPlacer._handle_entry_fill does exactly that today)"; the scoping note keeps
  `reserve()` failures "recoverable via signal rejection" and `release_used()` failures with "the existing
  swallow+reconciler backstop" (L900-931). Evidence: the lines named.
- **P04-S064** | FACT | The steps, inside `try:` and the lock (L932-934): `_assert_initialized` (L934); an unknown ID
  raises `ValueError("reservation_id ... not found in active reservations")` (L935-939); `actual_margin =
  required_margin(actual_qty, actual_fill_price, res.intent, self._leverage_map)` (L941-943); `excess = res.margin -
  actual_margin`, negative allowed (comment L944-946; L947); the COMMIT row (`amount=actual_margin`, `margin_delta=0.0`
  "COMMIT is a bucket-internal reshape", reason `fill: qty=<actual_qty> price=<actual_fill_price>
  excess_returned=<excess:.2f>`, the reservation's `signal_id`, no `trade_id`; L949-968); `_apply_commit` (pop the
  record, reserved minus the record's margin, used plus `actual_margin`, availability plus `excess` when non-zero;
  L972-976, L2197-2210); `_check_invariant` called directly, not captured (L978); return `CommitResult(reservation_id,
  actual_margin, excess, res.bucket)` (L980-985). Evidence: the lines named.
- **P04-S065** | FACT, INTERPRETATION | FACT (formula and units): used grows by `actual_qty × actual_fill_price ÷
  leverage(res.intent)`, rupees, unrounded, with no buffer; the excess is the record's whole margin (buffer and any
  top-up included) minus that amount. INTERPRETATION (arithmetic): 10 shares at 2,500 INTRADAY reserved 5,250.00; a
  full fill at 2,500 moves 5,000.00 to used and returns 250.00 (the buffer); a partial fill of 6 at 2,500 moves
  3,000.00 and returns 2,250.00. Evidence: L941-947, L2206-2210.
- **P04-S066** | FACT, INTERPRETATION | FACT: not validated: `actual_qty` against the reserved quantity (more, less,
  zero or negative), `actual_fill_price` (zero, negative, non-finite), and the types of both. INTERPRETATION: a zero
  quantity pops the record, returns the whole margin and adds nothing to used; a non-finite price makes used
  non-finite, which the invariant's guards would reject (part P05) and BL-4 would turn into a hard kill. The callers
  pass the broker's filled quantity and average price (section 9; A10's and A12's). Evidence: L932-985.
- **P04-S067** | FACT | The commit prices the fill with the leverage map current at the commit and the record's
  intent, not with the reservation-time figures; the resulting `actual_margin` is the COMMIT row's `amount`, which
  `release_used` later reverses (M-C7; P04-S089). Evidence: L941-943, L957; L1264-1277.
- **P04-S068** | FACT, INTERPRETATION | FACT: the COMMIT reason begins `fill: qty=<actual_qty> ` (L963-966); the store
  parses `qty=(\d+)` from it (`core/state_store.py` L2715-2718), and its docstring asks to "keep that token
  parse-stable" (L2691-2693); A03 Q-43 records this text contract as a MATCH (A03's record, unchanged).
  INTERPRETATION: the contract rests on Python's formatting of `actual_qty`: an `int` gives `qty=10`; a float `10.0`
  gives `qty=10.0`, parsed as 10; a negative number does not match `\d+`, so the store returns `None` and the release
  falls back to the recompute (P04-S090). Evidence: the lines named.
- **P04-S069** | FACT, OPEN QUESTION | FACT: one commit consumes the record (L2206): after a partial fill the unfilled
  part's margin has returned as excess and any later commit for the same ID finds no record and trips the hard kill
  (P04-S075). The normal fill path commits from three handlers (`orders/order_placer.py` `_on_order_partially_terminated`
  L1849, `_on_order_status_changed` L2040 "FIX-028: fallback path (normally OrderPartiallyTerminated)",
  `_handle_entry_fill` L2118). OPEN QUESTION (A10's): whether two of these can run for one reservation, or a commit
  run while the order is still working at the broker. Evidence: the lines named.
- **P04-S070** | INTERPRETATION | Because the record's margin includes the SL-M buffer, a fill at the reserved price
  returns exactly the buffer as excess (250.00 of 5,250.00 in the example of P04-S065); with `release_slm_buffer`
  never called (P04-S051) this is the only route by which the buffer of a filled trade returns to availability.
  Evidence: L562-563, L947, L2209-2210.
- **P04-S071** | FACT | The non-test callers do not use the `CommitResult`: the three placer handlers call
  `commit_to_used` as a statement (`orders/order_placer.py` L1849, L2040, L2118); `commit_adopted_entry` returns it to
  the reconciler, which does not assign it (`orders/order_reconciler.py` L4447, L4501). Evidence: the lines named.
- **P04-S072** | INTERPRETATION | A negative excess lowers the bucket's availability by the deficit (comment L944-946).
  If the bucket has less slack than the deficit, availability falls below −1.0 and the per-bucket guard raises (part
  P05), which BL-9 and BL-4 turn into a hard kill. Arithmetic: 10 shares at 100 INTRADAY reserve 210.00 from a bucket
  with exactly 210.00 available; a full fill at 106 needs 212.00, excess −2.00, availability −2.00. A fill above the
  reserved price is reachable: on the retest path the reservation price is an estimate and the entry a MARKET order
  (P01-S103), and on the gate path the placer may move a BUY limit up to 2.00 rupees above the reserved price
  (P02-S190, added at the P02 check). Whether a fill ever exceeded the buffer in a bucket without slack: UNKNOWN / NOT ESTABLISHED.
  Evidence: L941-947, L2427-2454.

### 6.2 The BL-4 hard-kill wrapper (FM20)

- **P04-S073** | FACT | The whole body sits in `try ... except Exception` (L932, L986-1040). On any exception (unknown
  ID, ledger failure, apply failure, invariant violation) the handler: for a `CapitalInvariantViolation`, calls
  `_handle_invariant_violation` (BL-9: `hard_kill` with `triggered_by="fund_manager._check_invariant"`, then the
  critical callback; L994-995); logs CRITICAL `commit_to_used_failed_hard_kill` with the ID, error, error type, price
  and quantity (L1006-1019); with a kill switch wired, increments the telemetry counter and calls
  `hard_kill(reason="commit_to_used failed for reservation_id=<rid>: <exc>", triggered_by="fund_manager.commit_to_used")`,
  logging CRITICAL if that fails (L1020-1034); without one, logs CRITICAL "escalation not possible" (L1035-1039); then
  re-raises (L1040). FM20 (P04-S002) holds: the policy is specific to this method (no other method has such a
  handler; P04-S026). On an invariant violation `hard_kill` is called twice; the docstring relies on it being
  idempotent (L926-928), which is A13's. Evidence: the lines named.
- **P04-S074** | FACT | The `with self._lock` block is inside the `try`, so the lock is released before the handler
  runs (L932-933; comment L987-988), as C.1 requires. Evidence: the lines named.
- **P04-S075** | INTERPRETATION | Under BL-4 a commit for a record that is absent, because it was already committed or
  released, counts as corruption: `ValueError`, then the hard kill. The recovery path guards against this with the
  COMMIT-row test and the claim (P04-S078); the normal fill path has no such guard in the fund manager (its
  exactly-once rule is A10's). Evidence: L935-939, L986-1040.
- **P04-S076** | FACT | Interface: every caller catches `Exception` around the call and logs it: the placer at
  `orders/order_placer.py` L1848-1863, L2039-2054 and L2117-2135 (the last with the comment that the hard kill "has
  already fired", so the rest is a wind-down), the reconciler at `orders/order_reconciler.py` L4446-4451 and L4500-4503.
  The docstring's "OrderPlacer._handle_entry_fill does exactly that today" (L910) holds. Evidence: the lines named.

### 6.3 The adopted-entry methods (A-1/E-1 recovery)

- **P04-S077** | HISTORICAL | The block comment (L1042-1050): an entry "that reached the broker but whose local orders
  row never persisted (timeout / crash) is recovered by the reconciler's tag-correlation pass. These three methods are
  the ONLY capital touch-points for that recovery ... All three are crash-aware: rehydrate_from_open_trades replays
  only OPEN/PARTIAL trades, so a crashed PENDING/UNKNOWN_IN_FLIGHT entry's reservation is NOT in memory at startup — it
  must be reconstructed from the durable fm_ledger RESERVE row". The replay's selection is part P05's. Evidence: the
  lines named.
- **P04-S078** | FACT | `commit_adopted_entry(trade_row, actual_fill_price, actual_qty)` returns
  `Optional[CommitResult]` (L1052-1142). Under the lock: `_assert_initialized` (L1100); `rid =
  _resolve_reservation_id(trade_row)` (the row's `reservation_id`, else the latest RESERVE row for its `signal_id`;
  L1101, L2214-2224); if a COMMIT row exists for `rid` (L1105, `_commit_exists`, L2226-2235) it logs INFO and returns
  `None`; `rid = _restore_reserve_from_ledger(trade_row)` (L1112); `None` gives a CRITICAL log and `None`
  (L1113-1118); an ID already in `_commit_claims` gives INFO and `None` (L1122-1127); otherwise the ID is claimed
  (L1128). Outside the lock it returns `commit_to_used(rid, actual_fill_price, actual_qty)` and discards the claim
  under the lock in a `finally` (L1133-1142). The docstring names three exactly-once gates: the caller's atomic
  trade-state transition, the durable COMMIT-row test and the M-C5 claim (L1070-1092); the fund manager implements the
  last two. Evidence: the lines named.
- **P04-S079** | FACT | `_restore_reserve_from_ledger(trade_row)` (L2237-2307) returns the ID unchanged if the record
  is in memory (L2256-2257); otherwise it reads the first RESERVE row for the ID (L2259-2266; `None` if absent) and
  re-applies it through `_apply_reserve` without writing a row: margin = the row's `amount`, bucket = the row's
  bucket, intent = "INTRADAY" for the intraday bucket else "DELIVERY" (L2275), symbol, `qty_planned` and
  `entry_target_price` from the trade row with 0 or 0.0 on a bad value (L2278-2286), no `slm_buffer`, no `strategy`;
  it logs WARNING `fund_manager.reserve_restored_for_recovery` (L2299-2306). Evidence: the lines named.
- **P04-S080** | INTERPRETATION | The restored record's margin is the RESERVE amount (buffer included, any top-up
  excluded), and its intent is derived from the bucket, so an original COVER_ORDER or BRACKET_ORDER reservation is
  committed as INTRADAY: arithmetic, 10 shares at 600 commit 1,200.00 at INTRADAY's 5.0 against 1,000.00 at
  COVER_ORDER's 6.0. Whether any strategy used those intents at the baseline is not examined here (A07's and
  A02's). Evidence: L2271-2298, L941-943.
- **P04-S081** | FACT | `_restore_reserve_from_ledger` tests only memory and the RESERVE row: it does not test
  whether a RELEASE or a COMMIT row already closed the reservation. `commit_adopted_entry` adds the COMMIT-row test
  before it (L1105); `release_adopted_reservation` adds none (L1193-1200). Evidence: L2253-2268, L1101-1112,
  L1193-1200.
- **P04-S082** | FACT | `restore_adopted_reservation(trade_row)` (L1144-1170): under the lock, `_assert_initialized`,
  then `_restore_reserve_from_ledger`; `None` returns `False`; otherwise the invariant check (captured, handled after
  the lock) and `True`. It is idempotent while the record is present. Evidence: the lines named.
- **P04-S083** | FACT, HISTORICAL | FACT: `release_adopted_reservation(trade_row, reason="")` (L1172-1202): under the
  lock, `_assert_initialized`, resolve the ID (`None` or empty returns `False`); if the record is absent, restore it
  (`None` returns `False`); then, outside the lock, `return self.release(rid, reason=reason)`. HISTORICAL: its
  docstring: "Restore the reserve, THEN release() — net in-memory change is ZERO and a balancing RELEASE row is written
  so the ledger chain (RESERVE -> RELEASE) is consistent. No double-release (memory nets to zero; the ledger balances
  once)" (L1183-1187). Evidence: the lines named.
- **P04-S084** | INTERPRETATION | "The ledger balances once" holds only while no RELEASE or COMMIT row exists for the
  reservation. Arithmetic: if a RELEASE row already exists (RESERVE +R, RELEASE −R), restore and release write a
  second RELEASE −R: memory nets to zero but the signed margin sum of the chain is −R; if a COMMIT row exists, a
  RELEASE row follows the COMMIT while the committed margin stays in `used`. Likewise `commit_adopted_entry` after an
  earlier RELEASE re-reserves from the RESERVE row and commits, leaving the chain RESERVE, RELEASE, COMMIT. Whether the
  recovery path can reach these cases is A12's: it gates each call on its own trade-state transition
  (`fail_recovery_trade`, `adopt_recovery_trade_to_open`; `orders/order_reconciler.py` L4329-4332, L4436-4442).
  Evidence: the lines named.
- **P04-S085** | FACT | Between the end of `release_adopted_reservation`'s locked block (L1201) and `release()` taking
  the lock again there is no claim: another thread may release or commit the same ID first, after which `release()`
  returns `False` (P04-S049). Evidence: L1191-1202.

## 7. `release_used` (L1204-1374) and `_committed_release_margin` (L1376-1409)

### 7.1 Contract, steps, formula

- **P04-S086** | FACT, HISTORICAL | FACT: `release_used(symbol, exit_price, exit_qty, intent, entry_price, direction,
  costs=0.0, trade_id=None)` returns a `ReleaseResult` (L1204-1214). HISTORICAL: its docstring: "Release used margin on
  position close (FM5). Updates daily_realized_pnl (FM7)"; `costs` "E4 (2026-07-17): EVERY production caller must pass
  the REAL costs from the shared CostCalculator. Passing 0.0 writes a GROSS pnl_delta ... The 0.0 default is retained
  only for tests"; "CONTRACT — pnl_delta is NET (E4/W10, 2026-07-17): pnl_delta := gross_pnl - costs, and that same
  NET number is what is credited to bucket avail and to _total. `costs` is written to the ledger ALONGSIDE, for
  observability only; readers must NEVER subtract it again"; EF-3: LONG profits when exit > entry, SHORT when exit <
  entry; "Raises: ValueError: direction not in {LONG, SHORT}. CapitalInvariantViolation" (L1215-1255). Evidence: the
  lines named.
- **P04-S087** | FACT | The steps: a direction outside {LONG, SHORT} raises `ValueError` before the lock
  (L1256-1260); under the lock (L1261-1262): `bucket = self._bucket_for_intent(intent)` from the caller's intent
  (L1263); `margin = self._committed_release_margin(trade_id, exit_qty, entry_price, intent)` (L1275-1277); gross P&L
  `(exit_price - entry_price) * exit_qty` for LONG, `(entry_price - exit_price) * exit_qty` for SHORT (L1281-1284);
  `pnl = gross_pnl - costs` (L1285); the RELEASE_USED row (`amount` and `margin_delta` = −margin, `pnl_delta=pnl`,
  `costs`, `direction`, `trade_id`, reason `<symbol> exit: qty=<q> price=<p> pnl=<n:.2f> costs=<c:.2f>`, no
  `signal_id` or `reservation_id`; L1299-1320); used minus `margin`, availability plus `margin + pnl`, `_total` plus
  `pnl` (L1323-1326); the invariant check, captured (L1330-1334); when it passed, the post-trade daily-loss check
  (L1337-1361; P04-S094) and the result `ReleaseResult(reservation_id="", margin_released=margin, bucket=bucket,
  pnl_delta=pnl)` (L1363-1368); after the lock a captured violation is handled and re-raised (L1370-1373). Evidence:
  the lines named.
- **P04-S088** | FACT, INTERPRETATION | FACT (formula and units): released margin = committed margin × `exit_qty` ÷
  committed quantity (or the fallback, P04-S089); net P&L = direction-signed price difference × `exit_qty` − `costs`;
  rupees, unrounded; the same net figure is added to the bucket's availability and to `_total` and stored as
  `pnl_delta`; `costs` is stored beside it. INTERPRETATION (arithmetic): LONG 10 shares, entry 2,500, exit 2,520, costs
  30.00, committed 5,000.00 for 10: gross 200.00, net 170.00; used −5,000.00, availability +5,170.00, total +170.00.
  The same prices for a SHORT give gross −200.00 and net −230.00. Evidence: L1275-1326.

### 7.2 The committed-release margin (M-C7)

- **P04-S089** | FACT, HISTORICAL | FACT: `_committed_release_margin(trade_id, exit_qty, entry_price, intent)`
  (L1376-1409): with a `trade_id`, it asks the store for `get_entry_commit_margin(trade_id)` (L1396-1397); if that
  returns `(committed_margin, committed_qty)` with `committed_qty > 0`, it returns `committed_margin * exit_qty /
  committed_qty` (L1398-1401); otherwise it logs WARNING `fund_manager.release_used_commit_unresolved` (L1402-1408).
  In every other case it returns `required_margin(exit_qty, entry_price, intent, self._leverage_map)` (L1409); with
  `trade_id=None` that fallback is taken without a log line. HISTORICAL: the comment and docstring: the persisted
  committed margin is "leverage-change-invariant: a full close ... frees exactly M1; partials (M-O2) free their slice"
  (L1264-1274), and "A release must never raise here (the position is already realised at the broker; capital
  cleanup proceeds)" (L1383-1395). Evidence: the lines named.
- **P04-S090** | FACT, INTERPRETATION | FACT: the store method (`core/state_store.py` L2682-2722) reads
  `trades.reservation_id` for the trade, then every COMMIT row of that reservation, sums their `amount`s and the
  quantities parsed from `qty=(\d+)` in their reasons, and returns `None` for: no trade row or a NULL
  `reservation_id`, no COMMIT row, a reason without the token, or a total quantity of 0; it has no `try`, so a database
  error propagates through `release_used` (A03 Q-18, A03's record unchanged). The route goes through
  `trades.reservation_id` because COMMIT rows carry no `trade_id` (P04-S030); the placer writes that column when it
  creates the trade (`orders/order_placer.py` L996-1010, `reservation_id=reservation_id`). INTERPRETATION: the
  fallback equals the committed margin only if the leverage map is unchanged and the caller's `entry_price` equals the
  commit's fill price; the docstring's "must never raise" holds for the data cases, not for a database error.
  Evidence: the lines named.
- **P04-S091** | FACT, INTERPRETATION | FACT: the method subtracts the caller's `costs` (L1285). All four non-test
  callers pass `costs=charges` and `trade_id` (`orders/order_placer.py` L2449-2458; `orders/order_reconciler.py`
  L1366-1375, L2470-2479; `orders/cnc_gtt_monitor.py` L582-587); the charges come from the shared cost calculator,
  with a fail-open zero on a costing failure (A04 CG-07) and as estimates from configured rates (A04 CG-15).
  INTERPRETATION: the module docstring's "Does not deduct broker costs (caller passes net values)" (L73) and FM17's
  "NOT in scope: ... cost deduction" (L38) are not literal: the caller passes the cost, the fund manager deducts it;
  the E4 docstring (P04-S086) states the actual contract. Evidence: the lines named.
- **P04-S092** | INTERPRETATION | The proportional release frees exactly the committed margin only when the exit
  quantities of a trade sum to the committed quantity (the docstring's "denominator is always the ORIGINAL
  committed_qty", L1386-1388). An exit quantity above the committed one frees more than was committed; `used` can then
  fall below zero, which the per-bucket guard turns into a violation and a hard kill (part P05), or, while other
  trades' margin sits in the same bucket's `used`, the excess is taken from theirs without any signal. Evidence:
  L1396-1401, L1323.

### 7.3 The bucket of the release

- **P04-S093** | FACT, INTERPRETATION | (corrected at check) FACT: the released bucket comes from the caller's
  `intent` (L1263), not from the COMMIT row's or the reservation's bucket; nothing compares the two.
  `_check_invariant`'s own comment names the consequence of a mismatch, "a wrong-bucket release drives positional_used
  < 0 while its avail stays >= 0" (L2417-2418), which M-C3's per-bucket guard turns into a violation (part P05).
  Interface: the placer's exit path derives the intent from the order protocol (`_PROTOCOL_TO_PRODUCT`: `CO_PLUS_TGT`
  → CO, `LIMIT_TRIPLE` → MIS; unknown protocol → "MIS" with a WARNING; then `PRODUCT_TO_INTENT.get(product,
  "INTRADAY")`; `orders/order_placer.py` L425-428, L2326-2338); the reconciler from the trade's product, with "" and a
  skip when the intent is empty (`orders/order_reconciler.py` L1283, skip condition L1345, CHECK1; L2437, skip
  condition L2449, CHECK4, whose warning is at L2496-2498); the GTT monitor uses the CNC intent
  (`orders/cnc_gtt_monitor.py` L584). INTERPRETATION: the placer's map has no delivery product, so its exit path can
  release only from the intraday bucket; delivery trades are protected by a GTT and, by the placer's comment, are not
  registered for that exit path ("NO _fill_map OCO registration", `orders/order_placer.py` L2947-2953), so the
  mismatch is not reached there; whether any other route releases a delivery trade with an intraday intent is A10's
  and A12's. Evidence: the lines named.

### 7.4 The post-trade daily-loss check (FM7) and its callback

- **P04-S094** | FACT | After a passed invariant check (L1335-1361): `today = now_ist().date().isoformat()`;
  `daily_pnl = self._store.get_daily_realized_net_pnl(today)`, the sum of `pnl_delta` over the day's rows, RESET_PNL
  rows included (`core/state_store.py` L2647-2680); `loss_limit = self._daily_loss_limit_pct * self._total`, the
  current total after this trade's P&L; if `self._total > 0 and daily_pnl <= -loss_limit`, a CRITICAL log
  `fund_manager.daily_loss_breach` and, when a callback is wired, the telemetry count and `self._on_loss_breach()`
  (L1348-1361). No check runs after a violation (the comment says the state is then corrupt, L1337-1339). Evidence:
  the lines named.
- **P04-S095** | FACT, INTERPRETATION | FACT: FM7 (P04-S002) holds: the callback is fired after a close, from the SQL
  sum, not from an in-memory figure (FIX-051, L1340). INTERPRETATION (arithmetic): the limit is taken on the current
  total, which already contains the day's losses: from an opening of 10,000.00 at 3 % the breach fires at a cumulative
  net loss of 291.27 (2.9126 % of the opening), not 300.00. HISTORICAL: the BUILD 1 comment calls it "the SAME pct
  the pre-trade gate uses, just on a realized (post-close) basis" (L1341-1344); the pre-trade gate's basis is part
  P03's. The check runs at every close, so the callback can fire again later in the day if the realized sum again
  crosses the limit (after a reset, P04-S096). Evidence: L1345-1361.
- **P04-S096** | FACT, INTERPRETATION | (corrected at check) FACT (interface): the wired callback (`main.py`
  `_make_daily_loss_cb`, L756-817) logs CRITICAL (L775-778), sends a notifier message (L780-792), calls the late-bound
  `EodSquareoff.fire_now(reason="daily_loss_limit_breached", triggered_by="fund_manager")` (L794-809) and then
  `kill_switch.soft_kill(...)` (L811-814, not wrapped in a `try`; P04-S137); `fire_now` runs `_fire`, whose step 7
  calls `self._fm.reset_daily_pnl()` (`orders/eod_squareoff.py` L238-288, L529-534). INTERPRETATION: all of this runs
  on the thread that called `release_used` while it holds the fund manager's RLock (the call at L1361 is inside the
  `with` block opened at L1261; re-entrant, so the nested `reset_daily_pnl` and any `release` in the EOD sequence
  proceed); other threads needing the lock (reservations, commits, other closes, snapshot reads) wait until the
  callback returns, broker cancels and exits and the notifier's send included; the EOD sequence includes a fixed
  2-second sleep (`orders/eod_squareoff.py` L417-424) meant to let phantom fills arrive and be processed by other
  threads, whose fund-manager calls then wait on the lock (P04-S138). C.1's rule of acting only after the lock is
  released (P04-S026) is applied to invariant violations, not to this callback. Step 7 writes a RESET_PNL row of minus
  the day's sum (L1702-1711), so the day's realized sum read by `get_snapshot` and by this check restarts at 0.0 and
  from then on equals the net P&L of the closes booked after the reset (including the exits of the EOD sequence
  itself); the losses booked before the reset no longer count in that figure for the rest of the day (P04-S111). The
  callback's content is A01's (wiring), A12's (EOD) and A13's (kill switch); whether a breach ever fired: UNKNOWN /
  NOT ESTABLISHED. Evidence: the lines named; L1356-1361.

### 7.5 Failure routes, callers' handling, exactly-once

- **P04-S097** | FACT | Failure routes: `ValueError` for a bad direction (before the lock) or an unknown intent (L1263,
  before any state change); a database error from `_committed_release_margin` (P04-S090) or `_write_ledger` (before
  the state change); a `CapitalInvariantViolation` after the mutation (state stays mutated, hard kill, no daily-loss
  check). Interface: every caller catches `Exception` and logs (`orders/order_placer.py` L2459-2469, "Continue: trade
  is CLOSED in DB; reconciler's CAPITAL_DRIFT check is the backstop"; `orders/order_reconciler.py` L1380-1384 and
  L2485-2495, the latter "Conservative under-release (margin stays in ``used``)"; `orders/cnc_gtt_monitor.py`
  L594-596), as the docstring's "swallow+reconciler backstop" describes (L914-916). Evidence: the lines named.
- **P04-S098** | FACT | The result's `pnl_delta` is read by the reconciler (step texts, `orders/order_reconciler.py`
  L1376-1379, L2480-2483) and by the GTT monitor, which records net = `pnl_delta` and gross = `pnl_delta + charges`
  (`orders/cnc_gtt_monitor.py` L588-593); `reservation_id` is always "" and no caller reads `margin_released`.
  Evidence: the lines named.
- **P04-S099** | INTERPRETATION | `release_used` is not tied to a reservation and has no exactly-once guard of its own:
  two calls for one close release twice and book the P&L twice; the second can drive `used` below zero (violation,
  hard kill) or take margin silently from other trades in the same bucket (P04-S092). Exactly-once is the callers'
  (for example the GTT monitor's gate, A03 Q-06; CHECK1's claim, A03 P-11). Evidence: L1204-1374.

## 8. Live-reservation reads, the snapshot, the unrealized MTM and the daily reset (L1543-1716)

### 8.1 `get_live_reservations` and the two counts

- **P04-S100** | FACT, HISTORICAL, INTERPRETATION | FACT: `get_live_reservations()` (L1543-1560) returns
  `dict(self._reservations)` under the lock: a shallow copy whose values are the live record objects. HISTORICAL: its
  docstring says the records "are treated as immutable in this codebase" (L1551-1554); the methods do replace records
  rather than change them in place (P04-S012). Callers (interface): the reconciler's BL-3 check 7
  (`orders/order_reconciler.py` L4016; part P05) and the risk engine's sector check, which sums `r.margin` of the live
  records whose symbol maps to the sector (`capital/risk_engine.py` L447-458; part P03). INTERPRETATION: that margin
  includes the SL-M buffer and any top-up, while the store's sector exposure sums the trade rows' unbuffered
  `margin_reserved` (part P03's comparison). Evidence: the lines named.
- **P04-S101** | FACT, HISTORICAL | FACT: `count_live_reservations()` (L1562-1576) returns `len(self._reservations)`
  under the lock. HISTORICAL: its docstring: "Every accepted entry holds exactly one reservation from reserve() until
  the entry FILLS (commit pops it as the trade flips to OPEN) or fails (release pops it). So this count is the
  authoritative number of in-flight positions that have reserved capital but are NOT yet OPEN/PARTIAL ... The
  risk_engine OPEN_POSITIONS check uses it as a TOCTOU-proof hard-cap input" (L1563-1574). Callers: the risk engine's
  OPEN_POSITIONS and DAILY_TRADES checks through `getattr` (`capital/risk_engine.py` L605, L660; part P03) and the
  processor's runtime gauges (`signals/signal_processor.py` L727). Evidence: the lines named.
- **P04-S102** | INTERPRETATION | The "authoritative" claim holds only while every reservation is popped at its fill
  or failure. Reservations can stay held with no holder: after a violation in `reserve` (P04-S041), after a failing
  status write in the processor (A06 EV-03), after a stop between the EOD cancel's commit and its release (A03 P-11
  point (4)), or after a manual database cleanup (A03 U-01). They stay counted, and hold availability, until a release
  or a restart; the fund manager has no expiry or sweep of stale records (no code path other than release and commit
  pops one; grep for `_reservations`). At a restart every record not belonging to an OPEN or PARTIAL trade leaves
  memory (initialize plus the replay of open trades, part P05). Evidence: L404, L2193, L2206; grep.
- **P04-S103** | FACT, HISTORICAL | FACT: `count_live_reservations_for_strategy(strategy)` (L1578-1589) counts the
  records whose `strategy` equals the argument, under the lock. HISTORICAL: its docstring (H-7): OPEN/PARTIAL trades
  and live reservations "partition the strategy's positions with no overlap and no gap ... so the signal_processor
  per-strategy cap check + reserve() is ONE atomic critical section (the H-7 TOCTOU fix)" (L1579-1587). Caller:
  `signals/signal_processor.py` `_enforce_strategy_position_cap` L770, inside `portfolio_lock` before `reserve`
  (A06's). Evidence: the lines named.
- **P04-S104** | INTERPRETATION | (corrected at check) Records whose `strategy` is `None` are not counted (L1589): a
  topped-up record (L858-869; P04-S061), a restored record (L2288-2298) and a replayed one (L2105-2115; P04-S044), and
  a buffer-released one (L744-755, dead code, P04-S054). The effect on A06's per-strategy cap
  (`signals/signal_processor.py` L760-772; floor statuses OPEN, PARTIAL and PENDING_FILL at L763-764) differs by kind.
  (a) A topped-up record belongs to a PENDING_FILL trade, which the floor counts; the cap undercounts only while at
  least one reservation of the same strategy without a trade row (reserved, not yet placed) is held at the same time,
  by min(number of untagged records, number of reserved-not-placed reservations) (P04-S061's example: 1). (b) A
  replayed record belongs to an OPEN or PARTIAL trade (the replay walks only those, `core/state_store.py`
  L1432-1434), which the `open_partial` term already counts, so its missing tag causes no gap (a tag would count it
  twice). (c) A restored record (the crash case of the recovery path; in the timeout case the original tagged record
  is kept, L2256-2257) belongs to a trade in UNKNOWN_IN_FLIGHT, PENDING or PENDING_FILL (`core/state_store.py` L1577,
  L1609, L1628); for UNKNOWN_IN_FLIGHT and PENDING neither term counts it, so the cap undercounts by one per such
  record even with no other reservation in flight; for PENDING_FILL case (a) applies. So the docstring's "no gap"
  fails after a top-up (with a reserved-not-placed reservation of the same strategy in flight) and after a crash-case
  recovery restore whose trade is UNKNOWN_IN_FLIGHT or PENDING; replayed records cause no gap. Evidence: L1589; the
  lines named.

### 8.2 `get_snapshot`

- **P04-S105** | FACT | `get_snapshot()` (L1591-1613), under the lock and without `_assert_initialized`, reads the
  day's realized net P&L from the store for today's IST date (L1598-1599) and returns the frozen `CapitalSnapshot`
  with the in-memory total, the six bucket values, that P&L, `ts=now_ist().isoformat()` and both carries (L1601-1613).
  Callers (interface): `allocation/portfolio_allocator.py` L164 (`_capacity_snapshot`) and L305 (`_run_enforce_batch`;
  A18's); `capital/position_sizer.py` L357 (P02-S112 to P02-S114); `capital/risk_engine.py` L296 (`_approve`; RE7
  reads `daily_realized_pnl`; part P03); `main.py` L1015 (in `_run`, before `sync_from_broker`; part P05) and L2832
  (boot; A01's); `orders/order_reconciler.py` L3801 (`_g3_capital_drift`; part P05); `utils/startup_checks.py` L994
  (`check_paper_capital_consistency`; A01's). Evidence: the lines named; grep for `get_snapshot`.
- **P04-S106** | INTERPRETATION | The in-memory fields of one snapshot come from one lock hold and are mutually
  consistent; the P&L field is the day's ledger sum, RESET_PNL rows included, read in the same hold. Each call costs
  one database read under the lock (P02-S122). Evidence: L1596-1613.

### 8.3 The unrealized MTM (advisory)

- **P04-S107** | FACT, HISTORICAL | FACT: three fields (`_unrealized_mtm` per trade ID, `_mtm_refreshed_at`
  monotonic time, `_mtm_available`; L420-422) and six methods, each under the lock, none writing the ledger, checking
  the invariant or testing initialization: `update_unrealized_mtm` sets one entry (L1615-1625); `remove_unrealized_mtm`
  pops one (L1627-1635); `get_total_unrealized_mtm` sums (L1637-1646); `mark_unrealized_mtm_refreshed(available)`
  stamps the time and the flag (L1652-1658); `get_unrealized_mtm_status()` returns `(sum, fresh)` with `fresh` true only
  if the flag is set, a stamp exists and its age is at most `_MTM_STALE_AFTER_SEC = 45.0` (a class constant, no
  key; L1649-1650, L1660-1672); `prune_unrealized_mtm(keep)` drops entries whose trade ID is not in `keep` and returns
  the count (L1674-1685). HISTORICAL: "ADVISORY ONLY — this dict is NOT part of the 3-balance invariant ... read by the
  pre-trade daily-loss gate ... Freshness is stamped so the gate can fall back to realized-only when the MTM is
  stale/unavailable (never silently)" (L414-419). Evidence: the lines named.
- **P04-S108** | FACT, INTERPRETATION | (corrected at check) FACT (interface): the reconciler's
  `_refresh_unrealized_mtm` (`orders/order_reconciler.py` L3621-3690) writes `(ltp - avg) * qty * sign` per open trade
  (L3676), skipping a trade without a usable quote "(leave last-known)" (L3673-3674), and prunes with the open set
  (L3647). It stamps the map fresh (`available=True`) at L3653 when no trade is open ("Nothing open → MTM is trivially
  0 and fresh", L3652) and at L3686 when at least one trade was updated (L3685-3686); it stamps it unavailable at
  L3640 (the open-trade read failed), L3663 (the quote call failed) and L3682 (open trades but no usable quote), and
  `_reconcile` does so at L1062 after an unhandled refresh error. The risk engine reads `get_unrealized_mtm_status()`
  (`capital/risk_engine.py` L695; part P03). `remove_unrealized_mtm` and `get_total_unrealized_mtm` have no non-test
  caller (grep: a design document only). INTERPRETATION: the freshness stamp covers the whole map, not each entry, so a
  map stamped fresh can hold entries left from earlier refreshes; the MTM figures are gross of costs while the
  realized figure is net (P04-S086); how the gate combines them is part P03's. Evidence: the lines named.

### 8.4 `reset_daily_pnl` (FM14)

- **P04-S109** | FACT, HISTORICAL | FACT: `reset_daily_pnl()` (L1687-1716), under the lock and without
  `_assert_initialized`, reads the day's sum (`old_pnl`, L1695-1697), writes a RESET_PNL row (amount 0.0, bucket
  "both", balances `old_pnl` → 0.0, `pnl_delta=-old_pnl`, reason "EOD reset: previous pnl=<n:.2f>"; L1699-1711) and
  logs INFO (L1713-1716). It changes no in-memory field: reserved, used, availability and `_total` (which keeps the
  realized P&L) are untouched. HISTORICAL: "Reset daily realized PnL to 0 at EOD. reserved/used NOT reset (FM14) ...
  The RESET_PNL ledger entry with negative pnl_delta brings the SQL sum back to 0" (L1688-1691). Evidence: the lines
  named.
- **P04-S110** | FACT, HISTORICAL | FACT: its only non-test caller is `EodSquareoff._fire`, step 7
  (`orders/eod_squareoff.py` L529-534, errors logged), which runs from the scheduled check, the restart recovery fires
  (L1785-1788, L1885-1887) and `fire_now` (L238-288), the last also from the daily-loss callback (P04-S096);
  `orders/mis_autosquareoff.py` L10 names it in a docstring only. HISTORICAL: `fire_now`'s docstring: a partial-failure
  retry "re-runs reset_daily_pnl(), producing a SECOND RESET_PNL ledger row for the day (its pnl_delta is
  -current_net, NOT zero) — so any RESET_PNL verification must SUM pnl_delta, never read a single row" (L252-256).
  Evidence: the lines named; grep for `reset_daily_pnl`.
- **P04-S111** | INTERPRETATION | (corrected at check) Each reset writes minus the current sum, so after any number of
  resets the day's sum is the P&L booked since the last one; nothing is counted twice. A reset in mid-session through
  the daily-loss callback brings the day's sum to 0.0 at that moment (L1702-1711); from then on the realized figure
  that `get_snapshot` gives the pre-trade gate, and that the post-trade check reads, is the net P&L of the closes
  booked after the reset, so the pre-reset losses drop out of it for the rest of the day; what the gate then allows
  under the soft kill is part P03's and A13's. RESET_PNL rows affect only this sum: the replay's carry-over selects
  RELEASE_USED rows with a non-zero `pnl_delta` only (L1918-1936), so a reset does not change what the replay
  re-applies (part P05). Evidence: L1697-1711; `core/state_store.py` L2676-2680.

## 9. Call-site map (interface only; sequencing stays with each caller's topic, D-44 P5)

- **P04-S112** | FACT | Every non-test call site of the lifecycle methods (grep over non-test Python files, the
  fund manager itself excluded; enclosing function from the nearest preceding `def`). Owners from the Master System
  Investigation Index (A06 the processor; A10 the placer; A11 `orders/cnc_gtt_monitor.py`; A12 the reconciler and
  the EOD module; A18 the allocator; A01 `main.py` and `utils/startup_checks.py`).

| Method | Call sites (file Lline, function) | Owner of the call |
|---|---|---|
| `reserve` | `signals/signal_processor.py` L1328 `_admit_and_place` (FCFS, and enforce through `admit_prepared`); L2158 `continue_from_gate`; L2491 `continue_from_retest` | A06 |
| `release` | `signals/signal_processor.py` L1215, L1241 `_process_one`; L1356, L1394, L1403, L1413, L1523 `_admit_and_place`; L1675, L1686 `admit_prepared`; L2180, L2211, L2220, L2228, L2331, L2348 `continue_from_gate`; L2505, L2521, L2526, L2533, L2609, L2623 `continue_from_retest` | A06 |
| `release` | `orders/order_placer.py` L1991 `_on_order_status_changed` (zero fill); L4452 `_handle_placement_failure` | A10 |
| `release` | `orders/eod_squareoff.py` L910 `_cancel_pending_entries` (ID from `get_reservation_id_for_signal`, L908); `orders/order_reconciler.py` L2660 `_check6_orphan_orders` (ID from the trade row) | A12 |
| `release_slm_buffer` | none (test only, P04-S051) | — |
| `top_up_reservation` | `orders/order_placer.py` L1230 `place` | A10 |
| `commit_to_used` | `orders/order_placer.py` L1849 `_on_order_partially_terminated`; L2040 `_on_order_status_changed`; L2118 `_handle_entry_fill`; and internally from `commit_adopted_entry` (L1134) | A10 |
| `commit_adopted_entry` | `orders/order_reconciler.py` L4447 `_recovery_adopt_filled`; L4501 `_recovery_flatten_under_kill` | A12 |
| `restore_adopted_reservation` | `orders/order_reconciler.py` L4390 `_recovery_defer_resting` | A12 |
| `release_adopted_reservation` | `orders/order_reconciler.py` L4334 `_recovery_absent`; L4362 `_recovery_fail_dead` | A12 |
| `release_used` | `orders/order_placer.py` L2449 `_handle_exit_fill` | A10 |
| `release_used` | `orders/order_reconciler.py` L1366 `_check1_manual_close`; L2470 `_check4_partial_close` | A12 |
| `release_used` | `orders/cnc_gtt_monitor.py` L582 `_finalize_gtt_exit` | A11 |
| `required_margin` (method) | `orders/order_placer.py` L971 `place` (the trade row's `margin_reserved`); L1224-1225 `place` (the drift top-up) | A10 |
| `get_live_reservations` | `capital/risk_engine.py` L447 `_effective_sector_margin` (through `getattr`); `orders/order_reconciler.py` L4016 `_check7_capital_accounting_drift` | A09 (P03); A12 (meaning P05) |
| `count_live_reservations` | `capital/risk_engine.py` L605, L660 `_run_checks` (through `getattr`); `signals/signal_processor.py` L727 `get_runtime_metrics` | A09 (P03); A06 |
| `count_live_reservations_for_strategy` | `signals/signal_processor.py` L770 `_enforce_strategy_position_cap` | A06 |
| `get_snapshot` | `allocation/portfolio_allocator.py` L164 `_capacity_snapshot`, L305 `_run_enforce_batch`; `capital/position_sizer.py` L357; `capital/risk_engine.py` L296 `_approve`; `main.py` L1015 `_run`, L2832 `_main_locked`; `orders/order_reconciler.py` L3801 `_g3_capital_drift`; `utils/startup_checks.py` L994 `check_paper_capital_consistency` | A18; A09 (P02, P03); A01; A12 (meaning P05); A01 |
| `update_unrealized_mtm` | `orders/order_reconciler.py` L3676 `_refresh_unrealized_mtm` | A12 |
| `mark_unrealized_mtm_refreshed` | `orders/order_reconciler.py` L1062 `_reconcile`; L3640, L3653, L3663, L3682, L3686 `_refresh_unrealized_mtm` | A12 |
| `prune_unrealized_mtm` | `orders/order_reconciler.py` L3647 `_refresh_unrealized_mtm` | A12 |
| `get_unrealized_mtm_status` | `capital/risk_engine.py` L695 `_run_checks` | A09 (P03) |
| `remove_unrealized_mtm`, `get_total_unrealized_mtm` | none | — |
| `reset_daily_pnl` | `orders/eod_squareoff.py` L531 `_fire` (step 7) | A12 |
| `portfolio_lock` | `signals/signal_processor.py` L1307 `_admit_and_place`, L2138 `continue_from_gate`, L2474 `continue_from_retest`; `main.py` L3643 passes it to the allocator, which takes it at `allocation/portfolio_allocator.py` L302 `_run_enforce_batch` | A06; A01; A18 |
| `initialize` | `main.py` L2761 `_main_locked` | A01 |

  Evidence: the lines named; grep for each method name (the reconciler's L656 and the retry manager's L267
  `.release()` calls are lock releases, not fund-manager calls).
- **P04-S113** | FACT | Part P05's methods, for reference only: `sync_from_broker` (`main.py` L1016),
  `rehydrate_from_open_trades` (`main.py` L2815), `today_realized_pnl_carryover` (`main.py` L2075-2078, the return
  expression of `compute_live_seed`: broker net minus the carry-over). No script under `scripts/` and no dashboard module calls a fund-manager
  method; the readers outside the running process read `fm_ledger` directly (for example
  `scripts/eod_broker_reconcile.py` L441-457, `scripts/preflight/checks/engine.py` L140 onwards), which is part P05's
  ledger subject. Evidence: grep over `scripts/`, `ops/`, `ops_dashboard/`, `gui/`, `utils/` (one hit, `utils/startup_checks.py`
  L994, listed above).
- **P04-S114** | FACT, INTERPRETATION | (corrected at check) FACT: arguments passed (interface): `reserve` receives
  the sizer's quantity, the path's entry price or estimate (P01-S103), the strategy's intent, the signal ID and
  `strategy=strategy_name` (`signals/signal_processor.py` L1328-1331, L2158-2161, L2491-2493); `commit_to_used`
  receives the event's average fill price and filled quantity (`orders/order_placer.py` L1849-1853, L2040-2044,
  L2118-2122); `commit_adopted_entry` the broker order's filled quantity (`filled_qty` at `orders/order_reconciler.py`
  L4414: `filled_quantity`, falling back to `quantity` when the former is missing or zero) and average price
  (`avg_price` at L4415: `average_price`); `release_used` the exit price, exit quantity, intent, entry price,
  direction, charges and trade ID (P04-S091, P04-S093). INTERPRETATION: on the gate path the placer may place a BUY
  limit above the price that was reserved (P02-S190, added at the P02 check), and on the retest path the reservation
  price is an estimate for a MARKET entry (P01-S103), so the commit's price can differ from the reservation's;
  P04-S072 gives the effect. Evidence: the lines named.
- **P04-S115** | FACT | Brief alignment: the P04 brief groups `orders/cnc_gtt_monitor.py` with A12; the approved
  Master System Investigation Index lists it under A11 ("Paths: ... `orders/cnc_gtt.py`; `orders/cnc_gtt_monitor.py`",
  entry A11), and A03 Q-06 names A11 for the GTT exit sequence. This draft follows the index. Evidence:
  `doc/01_PRE_PHASE/04_MASTER_SYSTEM_INVESTIGATION_INDEX/MASTER_SYSTEM_INVESTIGATION_INDEX_2026-11-04.md` (A11 entry,
  Paths); A03 AUDIT Q-06 (Owner).

## 10. Configuration keys read by this part (committed values only; production values UNKNOWN / NOT ESTABLISHED)

- **P04-S116** | FACT | (corrected at check: the loader line of `conditional_allocation_enabled`) The keys behind the lifecycle, with the loader's rule, the fund manager's code default, the
  wiring and the code-effective value at the committed files:

| Key (file line) | Committed | Loader (`core/config_loader.py`) | Fund-manager default | Reaches the fund manager | Code-effective |
|---|---|---|---|---|---|
| `capital.intraday_bucket_pct` (`config/system_config.yaml` L197) | 0.70 | required float, `0 < x < 1` (L332, L382-387) | 0.70 (L299) | through `resolve_bucket_allocation` (`main.py` L2702-2708, L2722) | 0.70 |
| `capital.positional_bucket_pct` (L198) | 0.30 | as above (L333, L382-387) | 0.30 (L300) | as above (`main.py` L2723) | 0.30 |
| `capital.conditional_allocation_enabled` (L199) | false | bool, default false (L340) | — (read in `main.py` only, L2703) | selects the branch of `resolve_bucket_allocation` | fixed split |
| `capital.slm_margin_buffer_pct` (L203) | 0.05 | float, default 0.05, no validator (L345) | 0.05 (L309) | not passed (`main.py` L2718-2736; A02 K-08) | 0.05 (the constructor default; a file edit has no effect) |
| `capital.leverage_map.INTRADAY` (L208) | 5.0 | required, finite, within `leverage_safety` (L307-315, L389-409) | 5.0 (L314) | dict built at `main.py` L2677-2683 | 5.0 |
| `capital.leverage_map.COVER_ORDER` (L209) | 6.0 | as above | 6.0 (L315) | as above | 6.0 |
| `capital.leverage_map.DELIVERY` (L210) | 1.0 | as above, and pinned to exactly 1.0 (L317-322, `_DELIVERY_PINNED_LEVERAGE` L232) | 1.0 (L316) | as above | 1.0 |
| `capital.leverage_map.BRACKET_ORDER` (L211) | 5.0 | as above | 5.0 (L317) | as above | 5.0 (A02 K-06: the product has no broker code, so the value cannot apply) |
| `capital.leverage_safety.min_allowed` / `max_allowed` (L213-214) | 1.0 / 10.0 | required; the map must lie within (L389-409); hard cap `ABSOLUTE_MAX_LEVERAGE = 20.0` (L229) | — | not read by the fund manager | bound only |
| `risk.daily_loss_limit_pct` (L316) | 0.03 | required, `0 < x <= 1` (L787, L848-853) | 0.03 (L304; validated `(0, 1]`, L329-332) | `main.py` L2727 | 0.03 |
| `risk.price_drift_threshold` (L325) | 0.005 | float, default 0.005 (L807) | — (the placer's) | not passed to the placer (A02 K-08); placer default 0.005 (`orders/order_placer.py` L585) | 0.005 (top-up trigger, P04-S058) |

  Evidence: the lines named.
- **P04-S117** | FACT, INTERPRETATION | (corrected at check) FACT: the fund manager itself reads no configuration file:
  every value comes through its constructor (P04-S015, P04-S020). Not read by it: `capital.sl_limit_offset_pct`,
  `capital.gtt_sl_limit_offset_pct` and `capital.emergency_exit_buffer_pct` (L204-206), consumed elsewhere
  (`sl_limit_offset_pct` at `main.py` L3021, L3030, L3829-3830; `gtt_sl_limit_offset_pct` at `main.py` L3029, passed to
  `orders/cnc_gtt.py` L62-74; `emergency_exit_buffer_pct` at `main.py` L2250, L3084; A02 K-07 covers
  `emergency_exit_buffer_pct` and `sl_limit_offset_pct` only); `product_map` (L157-162, `BRACKET_ORDER: ""` at L162;
  the product resolver's); and the delivery flags, which reach it only through `resolve_bucket_allocation` when the
  conditional split is enabled (P04-S009). INTERPRETATION: of the two capital keys the fund manager's lifecycle depends
  on beyond the map and the buckets, one (`slm_margin_buffer_pct`) has no runtime effect (A02 K-08), and the
  daily-loss percentage is shared with the pre-trade gate (part P03). Evidence: the lines named.
- **P04-S118** | FACT, HISTORICAL | Code constants of the lifecycle with no key: `_INVARIANT_TOLERANCE = 1.0` (L157;
  part P05); the 1e-9 sum tolerance of FM12 (L324); the ID length 16 (L581) and the session-ID length 12 (L358);
  `_MTM_STALE_AFTER_SEC = 45.0` (L1649); the 1.0x leverage fallback of `required_margin` (L267). HISTORICAL: the
  legacy pending list holds "Make _INVARIANT_TOLERANCE configurable via system_config.yaml" and a change of its value
  (`docs/pending_skipped_items.txt` L35, L42), neither done at the baseline. Evidence: the lines named.
- **P04-S119** | FACT | The YAML's own comments on the buckets ("70% of total capital for intraday (MIS/CO)", "30% of
  total capital for positional (CNC)", L197-198) match the intent sets (P04-S003): COVER_ORDER is intraday;
  BRACKET_ORDER is intraday in the set but has no product code (A02 K-06). Evidence: the lines named.

## 11. Inherited items: the A09 side in this part (facts only; IDs, owners, classifications, treatments and statuses unchanged)

- **P04-S120** | FACT | Item by item, the A09-side facts this part records and where; "P05" marks an item whose A09
  side lies mainly in the ledger replay, the invariant or the drift checks.

| Item (record) | What the record hands to A09 | A09-side facts in this part | P05? |
|---|---|---|---|
| A01 M-28 | the fund manager's fallback for an unknown product (`capital/fund_manager.py` L2066, None then the RESERVE row's bucket) | L2066 is in `_replay_open_trade` (P05). In the lifecycle: `reserve` and `release_used` raise `ValueError` for an unknown intent (P04-S014, S041, S097); the method `required_margin` prices it at 1.0x silently (P04-S013, S014); the restore path derives the intent from the bucket (P04-S079, S080); the release callers' fallbacks: placer "MIS"/INTRADAY, reconciler "" and skip, GTT monitor CNC (P04-S093) | mainly P05 |
| A02 K-08 | `capital.slm_margin_buffer_pct` validated and configured, not passed | not passed; the constructor default 0.05 equals the file value; a file edit changes nothing (P04-S020, S116); the top-up trigger `risk.price_drift_threshold` likewise (A10's side, P04-S058) | no |
| A03 H-04 | `fm_ledger` replay over a window longer than retention | the fund manager only INSERTs into `fm_ledger` (L2555); its lifecycle reads of the ledger and their retention effect: P04-S121 | replay: P05 |
| A03 H-10 | item 3 (`shadow_trades.live_status`, `capital/shadow_engine.py`), "A09 or A18" | no fund-manager content: item 3 is part P06's subject. The fund manager's own column-comment differences are recorded as facts at P04-S030 | no (P06) |
| A03 P-11 | the capital consequences of points (1), (2) and (4); the reservation's two transactions (3) | P04-S122 (point 1), P04-S123 (point 2), P04-S124 (point 4); point (3): the RESERVE row commits before the processor's RESERVED write (P04-S028; the status is A06's) | point 2: P05 |
| A03 P-12 | the fund-manager lock's scope during store waits | the database I/O under the lock, method by method (P04-S024), and the daily-loss callback under the lock (P04-S096); hold times UNKNOWN (A03's) | no |
| A03 P-28 | whether "active" reservations exclude released ones | P04-S125 | no |
| A03 Q-06 | capital release in the GTT exit | `release_used`'s failure routes and state after a failure (P04-S097); no exactly-once guard of its own (P04-S099); the caller is A11's (P04-S115) | no |
| A03 Q-18 | the caller of `get_entry_commit_margin`, which raises on a database error | no `try` in `_committed_release_margin` or `release_used`; the error leaves before any state change; the docstring's "must never raise" holds for the data cases only (P04-S089, S090, S097) | no |
| A03 Q-43 | the committed-margin text contract (MATCH) | the writer's `qty=` token and its formatting behaviour (P04-S068) | no |
| A03 R-05 | the release after an EOD cancel whose database write failed | the record stays live (counted, holding availability) until a later release or a restart (P04-S102, S124) | no |
| A03 R-07 | check 6 releases whether or not the FAILED mark was written | `release` removes the record whatever the trade's status; a repeat is a no-op; a later fill then meets no record: `ValueError` and a hard kill on the normal path (P04-S049, S050, S075) | no |
| A03 U-01 | the manual cleanup's effect on capital | the running process's records stay live until a restart, with no ledger row written (P04-S102, S124) | restart: P05 |
| A03 U-08 | dangling `fm_ledger.signal_id` after the prune | the lifecycle's lookups by signal read `fm_ledger.signal_id` itself (`core/state_store.py` L1281-1298), not the `signals` table, so the prune does not reach them (INTERPRETATION; A03 records "no established functional effect") | no |
| A04 CG-07 | the NET contract's readers under the fail-open zero cost | with `costs` 0.0 the stored `pnl_delta` is gross; the fund manager has no mark for it (P04-S086, S091) | no |
| A04 CG-15 | the use of estimated charges in capital and the daily-loss limit | the charge enters `pnl_delta`, the bucket availability, `_total` and the post-trade check (P04-S088, S094) | no |
| A04 RL-16 | the fund manager's C.1 fix keeps its lock outside the limiter's waits | holds for invariant violations and the adopted-entry commits (P04-S023, S026, S074); not for the daily-loss callback (P04-S126) | no |
| A04 OA-10 | a quantity ceiling (A09's sizing) | `reserve` adds no upper bound and no positivity check (P04-S040); the sizer's ceiling is part P02's | no |
| A06 PQ-02 | durations of the calls made by drained signals; their reservations | P04-S127 | restart: P05 |
| A06 EV-03 | the fate of a reservation left held after a failing status write | stays live and counted until a release or a restart; no sweep (P04-S102) | no |
| A06 EV-04 | a reservation released on a timeout's failure path | a later fill: hard kill on the normal path, re-reservation and commit on the recovery path (P04-S050, S081, S084) | no |
| A06 EV-05 | what a second release of one reservation does | returns `False`, writes nothing, changes nothing (P04-S049) | no |
| A06 ET-03 | the throttled signal's reservation and what other signals see while it is held | P04-S128 | no |
| A06 ET-13 | the release on a refusal | `release(reservation_id, "entry_throttled")`: a RELEASE row with that reason; idempotent (P04-S047, S049) | no |
| A06 XA-01 | the risk engine's check-10 label | part P03's subject; the fund manager's analogue: a failed reservation is stored by A06 as `REJECTED_RESERVE_FAILED` with the fund manager's reason, and `RESERVE_BROKER_ERROR` cannot arise (P04-S042) | no (P03) |
| A08 RT-05 | the sizing and reservation of a second entry for one symbol | `reserve` has no per-symbol guard: any number of records per symbol; the symbol is informational (P04-S040); the per-symbol rules are A06's and part P03's | no |

  Evidence: the records named (A01 AUDIT M-28; A02 AUDIT K-08; A03 AUDIT H-04, H-10, P-11, P-12, P-28 row, Q-06,
  Q-18, Q-43 row, R-05, R-07, U-01, U-08; A04 AUDIT CG-07, CG-15, RL-16, OA-10; A06 AUDIT PQ-02, EV-03, EV-04, EV-05,
  ET-03, ET-13 row, XA-01; A08 AUDIT RT-05) and the statements cited.
- **P04-S121** | FACT, INTERPRETATION | FACT (A03 H-04, A09 side): the fund manager only INSERTs into `fm_ledger`
  (L2555; no UPDATE or DELETE in the file); retention deletes rows older than 365 days (`scripts/db_retention.py` L59,
  L69; A03's). The lifecycle reads the ledger in `_commit_exists` (L2230-2234), `_restore_reserve_from_ledger`
  (L2259-2266), the store's `get_entry_commit_margin` (COMMIT rows) and `get_reservation_id_for_signal` (RESERVE rows),
  and the day's sum. INTERPRETATION: for a position held longer than the window (delivery) the COMMIT row is gone, so
  `release_used` falls back to the recompute with a WARNING (P04-S089, S090); an adopted entry older than the window
  would have no RESERVE row to restore (`None`, CRITICAL log, P04-S078). The replay over the window is part P05's.
  Evidence: the lines named.
- **P04-S122** | INTERPRETATION | A03 P-11 point (1), the CHECK1 stop after the claim and before `release_used`: no
  RELEASE_USED row is written, so within the session the trade's committed margin stays in `used` and the day's
  realized sum misses its P&L. After a restart the trade is not OPEN or PARTIAL, so the replay does not re-apply its
  commit (part P05) and the seed comes from the broker (`compute_live_seed`, part P05 and A01): the margin leaves the
  fund manager's books, but the day's realized sum, which the daily-loss checks read (P04-S094; part P03), never
  receives that P&L. Evidence: L1204-1374; `orders/order_reconciler.py` L1230, L1365 (A03's citation).
- **P04-S123** | INTERPRETATION | A03 P-11 point (2), the recovery stop after the adopt and before
  `commit_adopted_entry`: the trade is OPEN with no COMMIT row, and the recovery feed no longer selects it (it is not
  in a recovery state). After a restart the replay would apply its RESERVE row only (L2096-2133; part P05 to confirm),
  leaving a live record in `reserved` for an OPEN trade that no commit will consume; at the close `release_used` finds
  no COMMIT row and falls back to the recompute, deducting from `used` a margin that was never added there (P04-S089,
  P04-S092), which can drive the bucket's `used` below zero (violation, hard kill) or take it from other trades' `used`.
  Evidence: the lines named.
- **P04-S124** | INTERPRETATION | (corrected at check) A03 P-11 point (4) and A03 U-01 share one A09 consequence: a
  reservation whose trade has left PENDING_FILL without a release stays live in memory, counted by both counts and
  holding availability, until a release or a restart; after a restart it is gone from memory (initialize and the
  replay of OPEN/PARTIAL trades only, part P05) and its RESERVE row has no RELEASE row; in the EOD and U-01 cases the
  trade is CANCELLED, which the reconciler's check 6 does not select. A03 R-05 differs: in its case (i) the database
  failure after the accepted broker cancel rolls back both rows, so the trade stays PENDING_FILL (it has not left
  PENDING_FILL); its record stays live until the reconciler's check 6 releases it (a PENDING_FILL trade whose broker
  order is absent from the open-order list for three consecutive cycles, `orders/order_reconciler.py` L2616-2665,
  release L2657-2663; A12's) or until a restart. Evidence: L404, L2191-2195; the lines named.
- **P04-S125** | FACT, INTERPRETATION | FACT (A03 P-28, A09 side): `get_reservation_id_for_signal` returns the latest
  RESERVE row's ID for a signal (`ORDER BY ledger_id DESC LIMIT 1`), whether or not a RELEASE or COMMIT row followed
  (`core/state_store.py` L1281-1298); its docstring's "most recent active reservation_id" (L1283-1284) is not a
  release check. The fund manager's docstrings call the same lookup "first RESERVE row" (L1730-1731, L1995,
  L2216-2217). The lifecycle uses it in `_resolve_reservation_id` when the trade row has no `reservation_id`
  (L2221-2223), and the EOD cancel uses it before `release` (`orders/eod_squareoff.py` L908-910). INTERPRETATION:
  "first" and "latest" differ only when a signal has several RESERVE rows, for example after a FIX-069 re-queue, which
  releases and later reserves again for the same signal (A06 EV-05 (c)); then the latest is the live one. A released
  ID makes the EOD cancel's `release` return `False` (its WARNING), while the adopted-entry path re-creates the
  released reservation from its RESERVE row (P04-S081, S084). Whether "active" was meant to exclude released ones is
  A03's question handed to A09 (P-28 row); this part does not answer it. Evidence: the lines named.
- **P04-S126** | INTERPRETATION | A04 RL-16, A09 side: C.1 keeps the kill path outside the capital lock for invariant
  violations (P04-S026), for the commit failure (P04-S074) and for the adopted-entry commit and release
  (P04-S023); the daily-loss callback is the exception: it runs inside `release_used`'s lock and includes the EOD
  module's broker cancels and exits and the notifier's send (P04-S096), so any limiter or broker wait in that sequence
  holds the fund manager's lock. Evidence: L1356-1361; `main.py` L756-817.
- **P04-S127** | FACT, INTERPRETATION | FACT (A06 PQ-02, A09 side): a drained signal that reaches `reserve` and then
  the processor's shutdown reject writes a RESERVE row and then a RELEASE row with the reason
  "shutdown_before_placement", "shutdown_before_gate_placement" or "shutdown_before_retest_placement"
  (`signals/signal_processor.py` L1403, L2220, L2526). INTERPRETATION: the fund manager's
  share of each such run is a lock acquisition and one database transaction per call, whose durations are UNKNOWN /
  NOT ESTABLISHED; if the process stops between the two rows, the RESERVE row stays without a RELEASE row and the record
  leaves memory at the restart (part P05). Evidence: the lines named; L584-595, L658-669.
- **P04-S128** | INTERPRETATION | A06 ET-03, A09 side: from `reserve` to the throttle's `release(...,
  "entry_throttled")` (A06's order: reservation, alert, late checks, throttle) the record lowers its bucket's
  availability and counts in `count_live_reservations` (the risk engine's OPEN_POSITIONS and DAILY_TRADES checks), in
  `count_live_reservations_for_strategy` (A06's per-strategy cap) and in the sector sum of `get_live_reservations`
  (part P03), so other signals' checks inside `portfolio_lock` see it as an in-flight position until the release.
  Evidence: L1562-1589; P04-S100 to P04-S103.

## 12. UNKNOWNs and points for the AUDIT (no classification)

### 12.1 UNKNOWNs

- **P04-S129** | UNKNOWN / NOT ESTABLISHED | The production-effective values of the keys in section 10 (bucket split,
  leverage map, daily-loss percentage, drift threshold) and whether production ran the conditional split. Evidence:
  no runtime configuration snapshot was examined in this part.
- **P04-S130** | UNKNOWN / NOT ESTABLISHED | The runtime contents of `fm_ledger`: how many rows of each entry type
  exist, whether any TOP_UP row exists, and whether any reservation chain is RESERVE without a closing row. Evidence:
  no database was examined; the rows a run would leave are described at P04-S029.
- **P04-S131** | UNKNOWN / NOT ESTABLISHED | Whether any reservation was ever left held with no holder (after a
  violation in `reserve`, a failing status write, an EOD stop or a manual cleanup) and for how long. Evidence:
  P04-S041, P04-S102, P04-S124; code only.
- **P04-S132** | UNKNOWN / NOT ESTABLISHED | Whether a top-up ever occurred and was followed by a restart while its
  trade was OPEN or PARTIAL (the replay offset of P04-S062). The INFO line `order_placer.price_drift_top_up_success`
  and the TOP_UP rows would show the first part. Evidence: code only.
- **P04-S133** | UNKNOWN / NOT ESTABLISHED | Whether a commit ever had a negative excess larger than its bucket's slack
  (P04-S072), and whether any `commit_to_used` ever failed and fired BL-4 (the CRITICAL line
  `commit_to_used_failed_hard_kill` would show it). Evidence: code only.
- **P04-S134** | UNKNOWN / NOT ESTABLISHED | Whether the post-trade daily-loss callback ever fired, and how long the
  fund manager's lock was then held (P04-S096); the CRITICAL line `fund_manager.daily_loss_breach` would show the
  first. Evidence: code only.
- **P04-S135** | UNKNOWN / NOT ESTABLISHED | Whether two commit paths ever ran for one reservation (A10's, P04-S069),
  whether the adopted-entry path ever re-created a released or committed reservation (A12's gates, P04-S084), and
  whether any `release_used` ran with an intent of the other bucket or an exit quantity above the committed one
  (P04-S092, P04-S093). Evidence: code only.
- **P04-S136** | UNKNOWN / NOT ESTABLISHED | Whether the recompute fallback of `_committed_release_margin` was ever
  taken (the WARNING `fund_manager.release_used_commit_unresolved` would show it) and, if so, with what difference from
  the committed margin. Evidence: code only.

### 12.2 Points for the AUDIT

Pointers only: each names what the AUDIT may examine and the statements that hold the facts; no point is classified
here, and points in other topics' files are listed for their owners.

| Point | What the AUDIT may examine | Statements | Owner of the code |
|---|---|---|---|
| 1 | A topped-up reservation's chain (RESERVE, TOP_UP, COMMIT) replayed without the TOP_UP row while the COMMIT excess includes it: an offset equal to the top-up and a failed end-of-replay check | P04-S062, P04-S132 | A09 (P04 writer, P05 replay) |
| 2 | The SL-M buffer: levied on every reservation; its named release has no caller; the key is not passed; the buffer returns only through the commit's excess or a release | P04-S045, P04-S051 to P04-S055, P04-S070, P04-S116 | A09; A02 K-08 |
| 3 | The strategy tag lost on a top-up, a restore and a replay, against H-7's "no overlap and no gap" | P04-S044, P04-S061, P04-S103, P04-S104 | A09; the cap A06's |
| 4 | `reserve`'s validation: no positivity or upper bound, negative inputs ending in a hard kill, undocumented exceptions, the unreachable `except TypeError`; a violation leaving a reservation no caller can release; the unreachable `RESERVE_BROKER_ERROR` branch | P04-S040, P04-S041, P04-S042 | A09; A06 (branch) |
| 5 | The result dataclasses' field comments against the failure returns; `ReleaseResult.reservation_id` always empty | P04-S010, P04-S011 | A09 |
| 6 | `commit_to_used` single-shot per reservation: a commit for an absent record is treated as corruption (hard kill); partial fills; a fill after a release | P04-S050, P04-S069, P04-S075 | A09; the commit paths A10's |
| 7 | A negative commit excess beyond the bucket's slack ending in a per-bucket violation and a hard kill | P04-S072, P04-S133 | A09 |
| 8 | The restored record's intent derived from the bucket (COVER_ORDER or BRACKET_ORDER committed at INTRADAY leverage); the restore not testing for RELEASE or COMMIT rows; "the ledger balances once"; the unclaimed window in `release_adopted_reservation` | P04-S079 to P04-S081, P04-S084, P04-S085 | A09; the gates A12's |
| 9 | `release_used`: the bucket from the caller's intent, unchecked against the commit; exit quantity above the committed one; no exactly-once guard; the recompute fallback; a database error against "must never raise" | P04-S089, P04-S090, P04-S092, P04-S093, P04-S099; A03 Q-18 | A09; callers A10, A11, A12 |
| 10 | The post-trade daily-loss limit taken on the current total; the callback (full EOD sequence and `reset_daily_pnl`) run inside the fund manager's lock; the day's realized sum zeroed mid-session | P04-S094 to P04-S096, P04-S111, P04-S126 | A09; A01 (wiring), A12 (EOD), A13 (kill switch); the gate P03 |
| 11 | Stated design against code: FM2 "before commit"; FM17 and "does not deduct broker costs"; "first RESERVE row" against the latest; "frozen" and "in-place" comments; the schema's column comments against the rows written; the placer's "SHORT position" comment against the direction-blind margin | P04-S012, P04-S026, P04-S030, P04-S060, P04-S091, P04-S125 | A09; A03 (schema comments); A10 (placer comment) |
| 12 | Reservations held with no holder and no sweep, against the counts' "authoritative" claim | P04-S101, P04-S102, P04-S124, P04-S131 | A09 |
| 13 | The placer treating a `ValueError` or `CapitalInvariantViolation` from the top-up as a failed quote and placing anyway | P04-S059 | A10 (routing); A09 (exceptions) |
| 14 | The unrealized MTM: one freshness stamp for the whole map; gross MTM beside a net realized figure; two methods with no caller | P04-S107, P04-S108 | A09; A12 (refresh); P03 (gate) |
| 15 | Dead code: `release_slm_buffer`, `_bucket_reserved`, `_bucket_used`, `remove_unrealized_mtm`, `get_total_unrealized_mtm` | P04-S032, P04-S051, P04-S108 | A09 |
| 16 | `resolve_bucket_allocation` ignoring `intraday_pct` on the enabled two-book branch; the sum checked only on the disabled branch (dormant at the committed files) | P04-S007, P04-S008 | A09; A01 (call) |
| 17 | Database I/O and the breach callback inside the capital lock | P04-S024, P04-S096; A03 P-12 | A09 |
| 18 | The standalone EOD script reading the latest `balance_after` as the total | P04-S030 | the script's owner (A12, index Appendix A); P05 (ledger meaning) |
| 19 | A03 P-11 points (1) and (2): realized P&L missing from the day's sum after a CHECK1 stop; a replayed RESERVE without COMMIT for an adopted OPEN trade | P04-S122, P04-S123 | A09 (with P05); A12 |
| 20 | The intent sets held in two files and imported privately by a third | P04-S004 | A09; A06 |
| 21 | `reset_daily_pnl` and `get_snapshot` without the initialization guard | P04-S034 | A09 |

## 13. Statements added at check

The checker's omissions (O-01 to O-07), each added as a new statement numbered after the last.

- **P04-S137** | FACT, INTERPRETATION | (added at check, O-01) (`release_used` failure routes; adds to P04-S097) FACT: the daily-loss callback is called without a `try`
  (L1356-1361), after the RELEASE_USED row and the in-memory change (L1300-1326). In the wired callback the notifier
  and `fire_now` are wrapped (`main.py` L780-792, L794-809) but the final `kill_switch.soft_kill(...)` is not
  (L811-814). INTERPRETATION: an exception there would leave `release_used` after the mutation, with no
  `ReleaseResult`, and reach the callers' broad `except` (P04-S097), where the reconciler's CHECK4 handler would log
  "margin NOT freed" although it was freed (`orders/order_reconciler.py` L2490-2495). Whether `soft_kill` can raise is
  A13's. Evidence: the lines named.
- **P04-S138** | FACT, INTERPRETATION | (added at check, O-02) (precision to P04-S096 and P04-S126) FACT: the EOD sequence that the callback runs under the fund-manager lock
  contains a fixed `time.sleep(2)` (`orders/eod_squareoff.py` L417-424) whose stated purpose is to let phantom fills
  "Arrive via order_monitor poll ... Update the state_machine and DB" on other threads. INTERPRETATION: any
  fund-manager call those threads make in that window (for example `commit_to_used` for a phantom entry fill, which
  takes the lock at L933) waits until the callback returns. FACT: the EOD module's own lock is held only around its
  flag updates (`orders/eod_squareoff.py` L270-271, L221-227), so no lock-order cycle was found there. The sequencing
  is A12's. Evidence: the lines named.
- **P04-S139** | FACT, INTERPRETATION | (added at check, O-03) (restore path; adds to P04-S079 and P04-S082) FACT: `_restore_reserve_from_ledger` re-applies the RESERVE
  amount through `_apply_reserve` (L2288-2298) without the availability test that `reserve` makes (L565-577).
  INTERPRETATION: a restore can take the bucket's availability below zero. FACT: `restore_adopted_reservation` checks
  the invariant at once (L1161-1162): availability below −1.0 trips the per-bucket guard (L2427-2454) and the hard kill
  runs after the lock (L1167-1169); `commit_adopted_entry` and `release_adopted_reservation` check only at the end of
  the commit or release (L978; L677). Evidence: the lines named.
- **P04-S140** | FACT, INTERPRETATION | (added at check, O-04) (pointer to part P05; bears on P04-S079 and P04-S084) FACT: a restored record's margin is the RESERVE amount,
  while BL-3 check 7 compares each live record's margin with the signed sum of its chain's `margin_delta`
  (`orders/order_reconciler.py` L4026-4039) and publishes a `CapitalDriftDetected` with source
  `fund_manager_self_check` beyond its tolerance (L4047-4053). INTERPRETATION: a chain with a TOP_UP row (+top-up) or
  an earlier RELEASE row (−R, P04-S084) differs from the restored margin by that amount. The check and its tolerance
  are P05's. Evidence: the lines named.
- **P04-S141** | HISTORICAL | (added at check, O-05) (bears on P04-S130 and P04-S131) The `main.py` comment at L2793-2800 (A01's file; its truth is not assumed)
  states that 10 reservations dated 15 to 18 Jun 2026, totalling Rs1,628.13, "carry NO terminating row and never will",
  all on CANCELLED or CLOSED_MANUAL trades, deliberately left unreconciled; its rule is said to live in
  `docs/04_db_schema_reference.md`. So a legacy record claims that RESERVE chains without a closing row existed; the
  runtime UNKNOWN of P04-S130 stands. Evidence: `main.py` L2793-2800.
- **P04-S142** | INTERPRETATION | (added at check, O-06) (with arithmetic; adds to P04-S039 and P04-S092) `release_used` adds the released margin plus the net P&L to the
  bucket's availability (L1324) and the P&L to `_total` (L1326). A net loss larger than the released margin plus the
  bucket's free availability drives the availability below −1.0; the global sum still balances, but the per-bucket
  guard (L2427-2454) raises, so the close ends in a violation and a hard kill after the lock (L1371-1373). Arithmetic:
  INTRADAY bucket with availability 0.00, a SHORT of 10 at 100 (committed 200.00) closed at 120 with costs 30.00: gross
  −200.00, net −230.00, availability 0.00 + 200.00 − 230.00 = −30.00 < −1.0. Whether such a close occurred: UNKNOWN /
  NOT ESTABLISHED. Evidence: L1324, L1326, L1371-1373, L2427-2454.
- **P04-S143** | FACT | (added at check, O-07) (configuration; adds to P04-S116 and P04-S117; A02's file) The configuration auditor's stale-default guard
  (group F) imports `capital.fund_manager` and reads `FundManager.__init__`'s default for `daily_loss_limit_pct` by
  `inspect.signature`, warning when it differs from `risk.daily_loss_limit_pct` (`core/config_auditor.py` L171-180,
  L617-644); the guard does not cover `slm_margin_buffer_pct`, the one fund-manager key that relies on the constructor
  default (A02 K-08). The auditor's G2 also warns when `leverage_map.INTRADAY` or `COVER_ORDER` exceeds 10 (L696-702),
  which the loader's committed `max_allowed: 10.0` already prevents. Evidence: the lines named.

Added in the independent check (Claude, 01-Dec-2026): facts that the part's check noted on confirmed statements and that
no evidence statement held, each added as a new statement numbered after the last, marked "(added at check)" and naming
the statement it adds to.

- **P04-S144** | INTERPRETATION | (added at check) (A03 P-11 point (4); adds to P04-S102) For A03 P-11 point (4), the
  record stays held in the running process only when the step between the CANCELLED commit and the release fails by an
  exception (for example in the lookup at `orders/eod_squareoff.py` L908, caught at L937-940); after a process stop the
  restart rebuilds memory at once. Evidence: the lines named.
- **P04-S145** | FACT, HISTORICAL | (added at check) (the initialisation guard; adds to P04-S034)
  `get_live_reservations` (L1543-1560) and `today_realized_pnl_carryover` (L1938-1965; by design, docstring L1953-1954)
  also skip the initialisation guard. Evidence: the lines named.
- **P04-S146** | FACT, HISTORICAL | (added at check) (a comment in A01's file; adds to P04-S009) The `main.py` comment
  at L2692 ("While force_intraday_only=true (current state)") is stale against the committed file (HISTORICAL; A01's
  file). Evidence: `main.py` L2692; the committed value at P04-S009.
- **P04-S147** | INTERPRETATION | (added at check) (arithmetic; adds to P04-S080) With the buffer, the original
  COVER_ORDER RESERVE row holds 1,050.00, so the restored commit at the same price has an excess of 1,050.00 − 1,200.00
  = −150.00, which reaches the per-bucket guard if the bucket has less than about 149.00 of slack (P04-S072's
  mechanism). Evidence: P04-S080 and P04-S072.
