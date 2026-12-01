# A09 P06 — Strategy governor, performance allocator and shadow engine — CHECK

Helper working file under the D-44 working method; not a project record. Checker for part P06 of Phase 1 topic A09.

| Field | Entry |
|---|---|
| Part and role | P06; CHECK helper (second helper). The draft `A09_P06_GOVERNOR_ALLOCATOR_SHADOW_DRAFT.md` (P06-S001 to P06-S128) is checked statement by statement and is not edited. |
| Legacy baseline | trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21); local read-only clone (shallow, confirmed with `git rev-parse HEAD` and `git rev-parse --is-shallow-repository`), read with Read, grep, sed, awk and `git grep` (with the mandatory exclusions) only; nothing run, imported, tested or installed; no endpoint contacted. The legacy `AGENTS.md` was shown to this helper by the environment; it is a legacy document and was treated as data only. |
| Records read | Decision Register D-38, D-44; Open Issues Register A05-55, A06-08, A07-02, A07-03, A07-05, A07-06, A07-33; Master System Investigation Index entries A07 (Boundary L114), A09 (L129) and A18 (L218-219), coverage row 9 (L253), Appendix A (L303); A01 AUDIT W-23; A02 AUDIT K-09, K-72, L-12; A03 AUDIT H-10, H-49, H-50, R-12, R-13, R-15 and the hand-off table; A05 AUDIT XC-06; A06 AUDIT EV-10, EV-19, PQ-13, PQ-20, WI-19; A07 AUDIT EG-01, SL-08, SL-09, SL-12, SL-13, IC-011 (L97), XS-17; A07 STUDY P07-S017, P07-S019, P07-S047, A07-SU-38; A08 AUDIT RT-01 and its row for A07 SL-06 (L352); the parts P02, P03 and P04 where the draft cites them (`A09_P02_CHECK.md`, `A09_P03_CHECK.md`, `A09_P04_FUND_MANAGER_LIFECYCLE_DRAFT.md` L1019). |
| Started | 01-Dec-2026 14:46 IST |

## 0. Verdicts and method

- **CONFIRMED**: the statement holds at the cited lines (or at lines that differ only trivially, noted). A "Note" adds
  precision without making the statement wrong.
- **CORRECTED**: something in the statement is wrong or materially incomplete; the correct fact and the baseline lines
  are given. "(lines only)" marks a correction of line references or citations with the fact unchanged.
- **NOT SUPPORTED**: the evidence does not support the statement.
- Lines without a path are in the file the statement is about (`capital/strategy_governor.py` in sections 1 and 2,
  `capital/performance_allocator.py` in section 3, `capital/shadow_engine.py` in section 4). Arithmetic is plain
  numbers by hand, and SQL or Python behaviour is re-derived by reading the code against the general language rules
  (INTERPRETATION, never runtime evidence). Item (f) of the task: every statement the drafter says it checked with plain
  Python or an in-memory SQLite database (P06-S008, S018, S020, S021, S053 to S055, S058, S072, S078, S096) is
  re-derived here by reading and arithmetic; the drafter's scratch checks re-stated the formulas and did not import or
  execute legacy code (draft header, method notes; P06-S128), and no statement of the draft relies on executing legacy
  code.

<!-- END OF SECTION 0 -->

## 1. Statements P06-S001 to P06-S025

**P06-S001** — CONFIRMED. `wc -l` gives 196. L2 ("FIX-130 Item 6"), L4-7 (the pause sentence, with
"–(loss_multiplier × |avg_daily_loss|)" at L6 and "(default 12:00 IST)" at L7), L9 (the pause-state sentence). The
quotations match the text.

**P06-S002** — CONFIRMED. L11, L13, L14 (`from datetime import time as _time`), L15; local imports L92 and L106
(`today_ist`), L107 (`datetime`, `timedelta`); comments L28-29. Note: `logger` and `mode` are annotated
(`Optional[logging.Logger]`, `str`; L31-32); only `store` and `config` are untyped, as stated.

**P06-S003** — CONFIRMED. L22-23, inside the class docstring L19-24.

**P06-S004** — CONFIRMED. L26-42 (the draft's signature omits the annotations; immaterial).

**P06-S005** — CONFIRMED. L35-38 are the only reads; `config` itself is not kept (L34-42). Schema
`core/config_loader.py` L1838-1844 (L1840 `extra="forbid"`; defaults L1841-1844); field L2023; committed
`config/system_config.yaml` L732-736 (values L733-736). INTERPRETATION sound: `load_all` validates
`system_config.yaml` with `SystemConfig.model_validate` (`core/config_loader.py` L2441-2442, L2480-2507), so the
attribute is a model instance carrying all four fields.

**P06-S006** — CONFIRMED. `core/config_loader.py` L1838-1844 has no validator (the next class starts at L1847); a text
search of `core/config_loader.py` and `core/config_auditor.py` for `loss_multiplier`, `cutoff_time` and `lookback_days`
finds, for this block, only the field lines L1842-1844 (the other `lookback_days` hits are fields of unrelated
classes). Conversions L35-38.

**P06-S007** — CONFIRMED. L191-196.

**P06-S008** — CONFIRMED (re-derived by reading). "9:5": `split(":")` gives two parts, `_time(9, 5)`. " 9 : 30 ":
`int()` accepts surrounding white space, 09:30. "12:00:00": three parts, the two-name unpacking raises `ValueError`.
"25:00" and "12:60": `datetime.time` raises `ValueError` (hour 0-23, minute 0-59). "-1:00": `int("-1")` is −1, then
`ValueError` from `time`. "1200", `None` (`str(None)` is "None") and 720 (`str(720)` is "720"): one part, unpacking
raises `ValueError`. "0:0": 00:00, and L64 `now_time >= 00:00` is always true, so L65 returns before any query and no
pause can be created. Committed value quoted at L735. Note (precision, loader side; A02's loader): through `load_all`
a non-string never reaches `_parse_hhmm`: PyYAML 6.0.3 (`requirements.txt` L6) resolves an unquoted `12:00` as the
YAML 1.1 base-60 integer 720, and Pydantic 2.13.0 (`requirements.txt` L7) does not convert an integer into a `str`
field by default (the class sets no `coerce_numbers_to_str`), so such a file fails the load (`ConfigSchemaError`,
`core/config_loader.py` L2506-2514) instead of becoming 12:00. "A wrongly written cutoff ... becomes 12:00 without any
log line" therefore holds for any quoted string, which is how the committed value is written (library behaviour as
documented; INTERPRETATION; nothing run).

**P06-S009** — CONFIRMED. L46-47. `git grep "is_paused("` (mandatory exclusions) finds the definition L46 and two
legacy documents, not one: `docs/audit/ledger_3a_9_5_step1_03aug2026.md` L527 (text as quoted) and
`docs/MASTER_PENDING_01-Aug-2026.md` L1662. Note: no code or test calls the method.

**P06-S010** — CONFIRMED. (1) L57-58; (2) L60-61; (3) L63-65; (4) L67-72; (5) L74-75; (6) L77; (7) L79-85, the reason
built at L80-83 before the `_pause_strategy` call at L84; (8) L87. Texts and comments as quoted.

**P06-S011** — CONFIRMED. Docstring L55; the `try` (L67-69) covers both helper calls, whose `float()` conversions are
L102 and L127 (their local imports L92, L106-107 too); `except Exception` L70-72.

**P06-S012** — CONFIRMED. L57-69; INTERPRETATION sound (`_enabled` is fixed at construction, L35).

**P06-S013** — CONFIRMED. L121 (`HAVING SUM(gross_pnl) < 0`), L125-127, L74-75 (comment). The average of values all
below zero is below zero; over no row it is NULL, which L125-126 turn into 0.0.

**P06-S014** — CONFIRMED. Arithmetic: 2.0 × (−100) = −200; −250 < −200 pauses; −200 < −200 and −150 < −200 are false.
Multiplier 0: 0.0 × (−100) = −0.0, and `today_pnl < -0.0` holds for every negative figure (0.0 does not pause).
Multiplier −1.0: (−1.0) × (−100) = +100, so a day at +50 pauses. L4-7, L77-79.

**P06-S015** — CONFIRMED. L80-83 (`:.0f` on both amounts; the float 2.0 prints as "2.0"); L61.

**P06-S016** — CONFIRMED. L64; `signals/signal_processor.py` L910 (`now = now_ist()`), L986-988 (`now.time()`), L2042,
L2089-2091, L2399, L2428; `core/time_authority.py` L94-99 (`datetime.now(tz=_IST)`), L107-109 (`today_ist`).
`datetime.time()` returns a time without `tzinfo` (Python semantics). A06 PQ-20 (A06 AUDIT L3997) records "the
governor gets `now.time()` (L987)", as cited.

**P06-S017** — CONFIRMED. L91-102; `core/time_authority.py` L107-109.

**P06-S018** — CONFIRMED (re-derived by reading). SQL rules: `SUM` skips NULL and gives NULL over no row or only
NULLs; `COALESCE` turns that into 0.0; an aggregate without `GROUP BY` returns exactly one row, and `fetch_one`
returns `cur.fetchone()` (`core/state_store.py` L564-574), so `row` is never None here. No `mode` term (L95-99).
`core/schema.sql` L147-149, L182.

**P06-S019** — CONFIRMED. L104-127 (docstring L105; `start` L109; SQL L111-122; parameters L123; returns L125-127).

**P06-S020** — CONFIRMED (re-derived). With today D and 10, `start` is D−10 (L109); the lower bound
`updated_at >= 'D−10T00:00:00'` admits every "T"-form stamp of D−10 onward and the upper bound
`SUBSTR(updated_at, 1, 10) < D` stops at D−1: dates D−10 to D−1, ten calendar dates. At 0 the bounds are
`>= 'DT00:00:00'` and first ten characters `< D`; a row whose first ten characters sort below D sorts below
'DT00:00:00' (the strings differ inside the first ten characters), so no row meets both; a negative value narrows
further. Text order: a space (0x20) sorts below "T" (0x54), so "D−10 10:00:00" < "D−10T00:00:00" and is left out.
Note: A03 R-13 states its FACT for "all runtime raw writers in scope" (A03 part R, raw SQL outside the store: "write
`updated_at` as `now_ist().isoformat()` (R-35)"); the store's own close writers (P06-S024) use `_now_ist_iso()`, which
is `datetime.now(_IST).isoformat()` (`core/state_store.py` L70-74), the same "T" form, so the conclusion holds while
"the runtime writers" is slightly wider than R-13's wording.

**P06-S021** — CONFIRMED. Arithmetic: `HAVING` keeps −100 and −300 and drops +500; (−100 − 300) / 2 = −200;
2.0 × (−200) = −400. L111-127, L74-75.

**P06-S022** — CONFIRMED. L99, L113, L118-119; `core/schema.sql` L140 (`created_at TEXT NOT NULL`), L142 (`exit_time
TEXT -- when position was fully closed`, no NOT NULL), L252 (`updated_at TEXT NOT NULL`).

**P06-S023** — CONFIRMED. L98, L117; `core/schema.sql` L158-161 (CHECK with CLOSED_MANUAL), L291-300 (`BEFORE UPDATE OF
status`, aborting when `NEW.status <> OLD.status`). Note: the guard also locks FAILED, CANCELLED and `REJECTED*`
(L294-295), and its comment (L282-285) states that the financial back-fills, which do not write `status`, pass
through.

**P06-S024** — CONFIRMED. L95, L114, L121. `orders/order_manager.py` `close_trade` (def L508): L613
(`net_pnl = gross_pnl - charges`), L614 (`now`), one UPDATE L640-673 writing status 'CLOSED', `exit_time`,
`gross_pnl`, `charges`, `net_pnl` and `updated_at`, both time columns `now` (L663, L672). `core/state_store.py`
L1794-1822 (status 'CLOSED_MANUAL', `exit_reason` 'MANUAL', `updated_at`), L1824-1873 (money fields and `updated_at`;
guarded `status = 'CLOSED_MANUAL'`), L2423-2437 (`mark_trade_closed_gtt`) and L2439-2468
(`record_gtt_close_financials`); `orders/order_reconciler.py` L1231, L1392-1398. Note: both financial writers set
`gross_pnl` to `net_pnl` when no gross is passed ("a zero-cost close", `core/state_store.py` L1846-1850, L1857,
L2454-2457); the reconciler's manual-close call passes `gross_pnl = pnl_delta + charges` (L1396).

**P06-S025** — CONFIRMED. L131-143 (add L132; WARNING with `extra` L133-141, rounding L137-138), L175-188 (send
L175-186; handler L187-188). Note: the `try` (L143) also covers the body formatting (L159-174).

<!-- END OF SECTION 1 -->

## 2. Statements P06-S026 to P06-S050

**P06-S026** — CONFIRMED. L159 (`strftime("%H:%M")`), L160-174 (the five parts as quoted; the two restart lines begin
with "  - ").

**P06-S027** — CONFIRMED. L144-150 (the quotation; the draft's single quotes stand for the code's double quotes, and
"..." leaves out ", so it states the conditional. ⛔"), L152-158 (rest of the comment), L176-181 (severity comment).
The FACT clause rests on P06-S028 and P06-S012, both confirmed.

**P06-S028** — CONFIRMED. L131-188 hold no SQL, no bus publish and no file write. `git grep _paused_today` (mandatory
exclusions): code hits only L42, L47, L60, L132 and the comment L153; the one test hit is a docstring
(`tests/unit/test_fix130_strategy_governor.py` L226); the rest are legacy documents. `main.py` L846-862, L3618, inside
`_main_locked` (def L2193; `app_config = load_all(config_dir)` at L2198). INTERPRETATION sound and hedged (A01's and
A16's lifecycle).

**P06-S029** — CONFIRMED. `alerts/telegram_notifier.py` L348-356 (signature), L375-382 (disabled: INFO log, audit,
`SendResult(success=True, ..., delivered_to=[])`), L384-396 (routing; comment L392 "INFO or WARN: attempt, drop on
failure (TG4)"; docstring L360-363). The governor discards the return value (L175-186).

**P06-S030** — CONFIRMED. No lock (no `threading` import, L11-15). `config/system_config.yaml` L344-345
(`worker_count: 5`); `main.py` L865-867 (`max_workers=2`, prefix "gate-release"), L870-887 (the worker calls
`continue_from_gate`; submitted at L887), L3786 (`on_confirm=signal_processor.continue_from_retest`);
`signals/signal_processor.py` L2381-2382; `core/state_store.py` L107-113 (`busy_timeout = 30000`), L215-249 (one
connection per thread, `timeout=30`). INTERPRETATION sound: two threads can both pass L60 before either reaches L132.

**P06-S031** — CONFIRMED. L40, L71, L133-141, L188; `main.py` L860. `core/logger.py` L266-275: `get_logger` returns a
plain cached `logging.Logger` (handlers attached elsewhere).

**P06-S032** — CONFIRMED. `core/schema.sql` L257-268 are the only index definitions on `trades` (text search of
`*.py` and `*.sql`, tests excluded); governor L97-99, L116-119.

**P06-S033** — CONFIRMED. `wc -l` gives 274; one class (L88) with nine tests at L90, L100, L110, L128, L145, L161,
L180, L201, L222, as described; helper L59-85 (status 'CLOSED', `gross_pnl`, `created_at` and `updated_at` both `ts`).
No test passes `lookback_days` (the fake's default is 10, L32-38), and none writes `net_pnl`, `exit_time`,
CLOSED_MANUAL or a separate `updated_at` (text search).

**P06-S034** — CONFIRMED. `docs/audit/ledger_3a_9_5_step1_03aug2026.md` L350-360 (header "×2 on 03-Aug"; "Fired live
today", 11:09 and 11:56), L443-460 (restart table: [10:00, 12:00) re-pauses, [12:00, 15:00) resumes), L524-527
("writes NO DB row"; "exist only in logs"); `docs/audit/rulings_1_2_verification_07aug2026.md` L272 (columns "value
@07-Aug" and "(P) rejections all-time") and L277 (4,433); `ops_dashboard/docs/G2a_capacity_inventory.md` L143 ("4,433
rejections", `REJECTED_STRATEGY_CIRCUIT_BREAKER`; values re-read on 07-Aug-2026, L111). The UNKNOWN is kept.

**P06-S035** — CONFIRMED. `main.py` L846-862 (import L848; `getattr` L849; None L850-851; telemetry L855; construction
L856-862). `_build_strategy_governor` occurs in non-test code only at `main.py` L846 and L3618.

**P06-S036** — CONFIRMED. `core/config_loader.py` L1987-1988, L2023, L2420-2426, L2441-2450 (system file L2442),
L2457-2516 (`model_validate` L2507; an empty file becomes `{}`, L2503-2504); `main.py` L2198 (`load_all`), L849-851;
A01 AUDIT L532 (table row: MATCH; FACT; owners "A01 (call site); A09, A07") and L2006 (detail row: "returns None when
`strategy_circuit_breaker` is absent ..."). Item (g): W-23 is cited unchanged and the reading is left to A01
(P06-S122); no statement of the draft alters W-23's owner cells (D-44 P3).

**P06-S037** — CONFIRMED. `main.py` L2233-2237 (`StateStore`), L2628-2642 (`TelegramNotifier` in `_main_locked`, def
L2193), L2645 (`mode_label`), L860, L3618; governor L41, L183.

**P06-S038** — CONFIRMED. `signals/signal_processor.py` L191, L235; calls L985-990, L2085-2093 (comment L2085-2087),
L2427-2430; docstring L2377-2378. `git grep _strategy_governor` (mandatory exclusions, tests excluded): the seven
processor hits (L235, L985-986, L2088-2089, L2427-2428) and the builder's name in `main.py` (L846, L3618).

**P06-S039** — CONFIRMED. FCFS: L906-907, L910-912, L915-921, L928, L933-953, L959-972, L977-982, governor L985-990,
screening L998. Gate: L2038-2039, L2042-2044, L2048, L2051-2057, L2062-2075, L2078-2083, governor L2088-2093, stored
prices from L2095. Retest: L2397-2398, L2399-2401, L2405, L2407-2409, L2411-2418, L2420-2425, governor L2427-2430,
structure prices from L2432. Reservations L1328, L2158, L2491. Note (lines): `reservation_id = None` is at L890, L2030
and L2389 (the draft's L2029 and L2388 are the `start_mono` lines just above). A06 EV-19 (A06 AUDIT L4918) records the
FCFS order with the governor between the lookup and the screener.

**P06-S040** — CONFIRMED. `_PipelineReject` L94-100; FCFS handler L1193-1220 (INFO L1194-1196; `entries_rejected`
L1199-1200; status and reason L1201; P2_REJECT L1202-1211; release only `if reservation_id`, L1213-1217; tally
L1218-1220); gate L2309-2338; retest L2594-2614; `core/schema.sql` L60-70 (`OR status GLOB 'REJECTED*'`, L66). Note:
the gate and retest INFO lines begin "Gate signal ..." and "Retest signal ..." (L2311, L2595).

**P06-S041** — CONFIRMED. `config/expected_managers.yaml` L4, L25-27 (frozen 2026-08-01 against `297b587`), L380 (as
quoted); builder at `main.py` L846. Stored traces: status and reason (L1201), P2_REJECT capture (L1202-1211).

**P06-S042** — CONFIRMED. `git grep STRATEGY_CIRCUIT_BREAKER` (mandatory exclusions): in code only
`signals/signal_processor.py` L990, L2093, L2430 and `ops_dashboard/backend/readers/db_reader.py` L50; the rest are
legacy documents.

**P06-S043** — CONFIRMED. L57-87, L131-188; the `extra` keys (`strategy`, `today_pnl`, `avg_daily_loss`,
`loss_multiplier`) are not attributes of a standard log record and `get_logger` returns a standard `logging.Logger`
(`core/logger.py` L266-275), so the WARNING call raises nothing for them. Outer handlers `signals/signal_processor.py`
L1233-1238, L2340-2345, L2616-2620 (status PLACEMENT_FAILED).

**P06-S044** — CONFIRMED. `signals/signal_processor.py` L213-216 (the comment; the draft's L212 is the line before);
A07 AUDIT EG-01 (L3172: "no route sends a screened signal to `add()`"); A03 AUDIT H-50 (L1031: only rehydrated
`gate_state` rows can reach the path); A08 AUDIT L352 (the row for A07 SL-06: "at the committed values nothing is
built; with the switch on, `continue_from_retest` ... is not reached through the monitor at the baseline wiring") and
RT-01 (L2232); A06 AUDIT PQ-13 (L3990: "a runtime claim, UNKNOWN as a fact"). Item (b): the INTERPRETATION that at the
baseline wiring only the FCFS call is reachable follows from these owners' records, and the draft keeps production use
of the other two calls UNKNOWN.

**P06-S045** — CONFIRMED. Decision Register D-38 (reading (b)); Open Issues Register A06-08, Owner ("A09 (the strategy
governor)") and Next action; `signals/signal_processor.py` L985-998.

**P06-S046** — CONFIRMED. INTERPRETATION sound from P06-S010, S012, S018 and S039 (the governor precedes screening
L998, sizing and the reservations L1328, L2158, L2491 on each path).

**P06-S047** — CONFIRMED. `wc -l` gives 174; L2, L5-6, L9-18; all ten quotations match.

**P06-S048** — CONFIRMED. L20-24; `Optional` occurs only at L24 (text search).

**P06-S049** — CONFIRMED. L27-33.

**P06-S050** — CONFIRMED. L52-54; docstring L37-50 (L40, L41-49). INTERPRETATION sound: every call with names logs at
least once (L90-93, or L118-125; on a read failure L153-156 and then L90-93).

<!-- END OF SECTION 2 -->

## 3. Statements P06-S051 to P06-S075

**P06-S051** — CONFIRMED. L70-71, L73-74, L76, L81-86 (comment L84), L88-94 (`extra` keys `reason`, `strategies`),
L97-99, L101-102, L104-110, L112-116, L118-126.

**P06-S052** — CONFIRMED. L73-74; `core/time_authority.py` L94-99 (quotation L96-97), L107-109; governor L92-93.

**P06-S053** — CONFIRMED (re-derived by arithmetic). A 0.9 and B 0.1: `avg_win_rate` 0.5 (L97); raw A
min(2.0, 1.8) = 1.8, B max(0.5, 0.2) = 0.5, C 1.0 (L84, L102); `mean_w` (1.8 + 0.5 + 1.0) / 3 = 1.1 (L105-106);
normalised 1.636, 0.455, 0.909 (L108); re-clamp of B to 0.5 (L113-116); final mean (1.636 + 0.5 + 0.909) / 3 =
1.015. Note: a fallback strategy ends at 1 / `mean_w`, which is 1.0 when the raw weights already average 1.0 (for
example one sufficient strategy with at least one win, P06-S054); "not at 1.0" holds whenever `mean_w` differs from
1.0.

**P06-S054** — CORRECTED (substantive; edge case). The second and third sentences re-derive correctly (two zero-win
strategies and one fallback: raw 0.5, 0.5, 1.0; `mean_w` 2/3; 0.75, 0.75, 1.5; without a fallback 0.5 / 0.5 = 1.0).
The first and last sentences fail when the single sufficient strategy has no win: a win rate of 0.0 makes
`avg_win_rate` 0.0, which L98-99 replace by 0.5, so its raw weight is max(0.5, min(2.0, 0.0 / 0.5)) = 0.5, not 1.0
(L102). Correct fact: with exactly one sufficient strategy its raw weight is 1.0 when its win rate is above zero
(`avg_win_rate` is its own rate, L97) and the floor 0.5 when the rate is zero; at zero wins beside one fallback
strategy, `mean_w` = (0.5 + 1.0) / 2 = 0.75 and the final weights are 0.5 / 0.75 = 0.667 and 1.0 / 0.75 = 1.333
(L105-116, inside the clamp), so a single sufficient strategy without a win is weighted apart from the fallback
strategies; "separates strategies only among two or more with sufficient history" holds only for win rates above
zero. Baseline lines: L83-86, L97-99, L101-102, L104-116 (unreachable at the baseline, P06-S061).

**P06-S055** — CONFIRMED. No check (L56-63). Minimum 1.5 and maximum 1.2: L102 and L114 give max(1.5, min(1.2, w)) =
1.5 for every w, and the all-fallback return (L94) is 1.0 unclamped. `min_history_days` at 0 or below: L83's
`trading_days < min_history_days` is never true, so any strategy with a row and `closed_trades > 0` is sufficient.
Negative `lookback_days`: L74 gives a future `since`, L146 then matches no row created up to today, and every name
falls back (L88-94).

**P06-S056** — CONFIRMED. No INSERT, UPDATE or DELETE in the file and no cache (instance state L52-54 only);
`git grep` finds neither `performance_allocator` nor `PerformanceAllocator` in `main.py`.

**P06-S057** — CONFIRMED. L134 (placeholders), L136-151 (SQL L138-148; parameters L150), L152-157, L159-174
(L163-166).

**P06-S058** — CONFIRMED (re-derived by reading). Population L144-147 (no upper bound); win L141; days L142. SQLite's
date functions read a "+05:30" suffix and subtract it to compute UTC, and accept the six-digit fractions that
`isoformat()` writes, so a stamp before 05:30 IST dates to the previous day (A03 R-12, A03 AUDIT L2560-2572: ISSUE
(latent), "none at the documented hours"); `COUNT(DISTINCT ...)` skips the NULL of `DATE(NULL)` while `COUNT(*)` counts
the row. `core/schema.sql` L140, L142.

**P06-S059** — CONFIRMED. L152-157, then L83-94 (every name falls back; the INFO line says "no_sufficient_history").

**P06-S060** — CONFIRMED. L10 and L18 against L144; L17, with `git grep CapitalAllocationConfig` (mandatory
exclusions) giving the single hit L17; L15 against the database read (L76, L136) and the log lines (L90-93,
L118-125).

**P06-S061** — CONFIRMED. `git grep` (mandatory exclusions): `compute_weights` occurs only in the module (three
hits); outside the module the non-document hits are `capital/position_sizer.py` L561 (comment L561-564),
`config/system_config.yaml` L241, `core/evidence_artefact_manifest.txt` L30 and
`ops_dashboard/backend/services/capacity.py` L275; tests name the class only in docstrings, comments and the regex
search at `tests/integration/test_q9_sizing_floors_caps_wired.py` L899. `capital/__init__.py` is 0 bytes;
`core/config_auditor.py` L175-180, L620-628. Note: one more legacy document outside `docs/` names the class,
`ops_dashboard/docs/G2a_capacity_inventory.md` (immaterial).

**P06-S062** — CONFIRMED. `signals/signal_processor.py` L192, L236, L1120, L2116, L2458; `main.py` L3575-3623 (no
`perf_weights`). `git grep _perf_weights` (mandatory exclusions): the only non-test write is L236; tests write it at
`tests/integration/test_q9_sizing_floors_caps_wired.py` L527, L569 and `tests/unit/test_sr_v2_continue.py` L109.

**P06-S063** — CONFIRMED. `config/system_config.yaml` L241-243; `core/config_loader.py` L476-478 (the class's
validators, L501-561, cover other fields); `main.py` L2867-2873; `core/config_auditor.py` L401-413 (L412), L448-452
(L449); `capital/position_sizer.py` L545, L561-564; `ops_dashboard/backend/services/capacity.py` L272-275;
`ops_dashboard/backend/services/config_view.py` L825-831. The one other non-document hit is a test fixture
(`ops_dashboard/tests/conftest.py` L204).

**P06-S064** — CONFIRMED. L113-116, L126; `signals/signal_processor.py` L1120; `capital/position_sizer.py` L545
(`max(0.0, perf_weight)`), L602-605 (`max(1, min(tiered_qty, raw_qty * 2))`). Stated as a contract only.

**P06-S065** — CONFIRMED. `tests/integration/test_q9_sizing_floors_caps_wired.py` L64-70 (module docstring;
quotation L67-68), L874-912 ((a) L884; (b) L889-906, excluded folders L894; (c) L908-912);
`docs/decisions/06_performance_allocator.md` L1-3; `docs/decisions/00_INDEX.md` L16.

**P06-S066** — CONFIRMED. `wc -l` gives 271; L2, L5-8, L10, L11, L14-19. A05 AUDIT XC-06 (L3187; intent source
"(31-May-2026, `25c4a77`; A09's file)") and A06 AUDIT EV-10 (L4675; "`25c4a77`, 2026-05-31").

**P06-S067** — CONFIRMED. L21-29; `math` occurs only at L24.

**P06-S068** — CONFIRMED. L33-39 (17 names), L41-48, L49-50, L61-65.

**P06-S069** — CONFIRMED. L71-82, L84-85, L87-89.

**P06-S070** — CONFIRMED. The only switch is `_enabled` (L79), tested at L109, L144, L169; no `mode` in the class.
Note: `get_daily_summary` has no `enabled` test (L182-189).

**P06-S071** — CONFIRMED. L91-140 (L109-110, L112-123, L125-126, L128, L130-139, L140); defaults L103 and L46;
`core/schema.sql` L969; A03 H-10 item 3 (A03 AUDIT L861).

**P06-S072** — CONFIRMED (re-derived). L142-165 (L144-145, L146-147, L148-149, L151-153, L155-165). `dict.get`
returns None when the key is present with None, and `None <= 0` raises `TypeError` in Python 3; the method has no
handler. L81, L84-85.

**P06-S073** — CONFIRMED. L191-202; `core/schema.sql` L963.

**P06-S074** — CONFIRMED. L167-180 (price L177, close L178); (entry − entry) × qty = 0; `config/system_config.yaml`
L492-503 (quoted text L497-501).

**P06-S075** — CONFIRMED. L182-189.

<!-- END OF SECTION 3 -->

## 4. Statements P06-S076 to P06-S100

**P06-S076** — CONFIRMED. L204-229 (L207-209, L211-213, L215-218, L220, L221-229); both callers hold `_lock`
(L155-165, L172-179); `_active` is only read or added to (L80, L89, L126, L157, L173-174, L207), never pruned.

**P06-S077** — CONFIRMED. L231-250 (13 columns L236-239, 13 placeholders L240), L252-271; `core/state_store.py`
L505-544.

**P06-S078** — CONFIRMED (re-derived by reading). `core/state_store.py` L110 with L241-242 (`PRAGMA foreign_keys =
ON` on every connection); `core/schema.sql` L957-979 (foreign keys L977-978, not deferrable, so a violation fails the
statement; NOT NULL L959-967 and L973; `qty` DEFAULT 0 at L965 applies only when the column is omitted, and the INSERT
names it, L236-240). The entry is added before the write (L125-128); failures are only logged (L249-250, L270-271);
the UPDATE's row count is not read (L252-271). A NULL child key satisfies a foreign key (SQL rule). The fixture's
comment (`tests/unit/test_fix135_shadow_engine.py` L17-19) gives the v26 foreign keys as the reason for seeding.

**P06-S079** — CONFIRMED. `core/schema.sql` L951-955 (banner), L957-973 (the 16 columns as listed), L975-978 (foreign
keys, "O1 (v26)"), L981-985 (indexes), L1638 (v21), L1646-1649 (v26); no CHECK in L957-979. Note: the draft's L1645
belongs to the v25 entry (immaterial).

**P06-S080** — CONFIRMED. `git grep` (mandatory exclusions): `ShadowEngine` only in the module (L68) and
`tests/unit/test_fix135_shadow_engine.py`; `set_shadow_engine` only at L14; `shadow_trades`, outside the module and
the schema, only in `core/migrations.py` L40 and L117, `scripts/backup_restore_drill.py` L66, `scripts/eod_cleanup.py`
L197 and L201 (list L198-204; child delete L258-263), the test file and legacy documents; nothing under `reports/`.
`core/evidence_artefact_manifest.txt` L33; `main.py` L2963-2971; no `shadow_engine` or `ShadowEngine` in
`signals/signal_processor.py`. A03 H-49, A06 EV-10 and A05 XC-06 as cited.

**P06-S081** — CONFIRMED. `wc -l` gives 279; the only construction is `_make_engine` (L43-44); classes L54, L110,
L206, L260 with 4, 7, 4 and 2 tests; L80 (`today_ist()`), L92-104 (REJECTED), L125, L154, L238 (gross results);
fixture L15-41 with the comment at L17-19.

**P06-S082** — CONFIRMED. Index L129, L218, L219, L253; A03 AUDIT L1017-1029 (H-49; Owner L1027) and L1092 (hand-off
row); A05 AUDIT XC-06 Owner ("A09 (the shadow engine)"); A06 AUDIT EV-10 Owner ("A09 (the shadow engine; ...)"); Open
Issues Register A05-55 Owner ("XC-06: A09 (the shadow engine)").

**P06-S083** — CONFIRMED. `git grep -i` for `shadow_trades`, `shadow_engine` and `ShadowEngine` in `allocation/`,
`regime/` and `v3_chain/`: no match; `allocation/models.py` L67-70; `allocation/portfolio_allocator.py` L276-283;
`docs/audit/regime_phase1_investigation_18jul2026.md` L261-270 (JSONL chosen; `shadow_trades` named as a "precedent"
at L268-270). Item (d): the ownership stays open and no reading is adopted. Note: H-49 records the ownership in its
Owner field as "A09 or A18 (index question)" under the classification ISSUE; the label OPEN QUESTION is the draft's
own label for that open point (likewise "(OPEN QUESTION; not decided here)" in P06-S105), and no register entry holds
the question (the Open Issues Register names the shadow engine only in A05-55, a different question).

**P06-S084** — CONFIRMED. `docs/audit/mk3_fk_enforcement_25jul2026.md` L105, L7-12 (date L8; method L11-12);
`docs/audit/fixes_15jul2026.md` L50-56 (BEFORE and AFTER both 0); `docs/decisions/DESIGN_09_prune_retention.md` L103;
A05 XC-06 (the deployed-variant UNKNOWN).

**P06-S085** — CONFIRMED. Open Issues Register A07-06 (the note of 24-Nov-2026 quoted in its Question; Status OPEN
QUESTION; Resolution as quoted); A07 AUDIT SL-12 (L944); A07 STUDY L1041 (P07-S047).

**P06-S086** — CONFIRMED. Each cell checked. Governor L91-127; allocator L56-74, L130-174. Script `compute_sharpe`:
CLOSED L95, `SUM(net_pnl)` per date L91-92, `net_pnl IS NOT NULL` L96, bounds L97-98 with the start D − lookback
(L85-87), None below two dates (L105-106), 0.0 at zero spread (L113-114); `compute_win_rate`: L137, L140-143, win
`p > 0` L153, count L148; `_get_active_strategies`: L162-164, L167-169, no money condition; `--lookback` 30 (L60);
`--date` or `today_ist()` (L35, L315). D − 30 to D inclusive is 31 dates. No `mode` term in any of the six queries.

**P06-S087** — CONFIRMED. Governor L98, L117; allocator L144; script L95, L140, L168; `core/state_store.py` L1794-1822
(quotation L1799-1802; "..." stands for "(Task 4, 2026-06-19)"), L1824-1873. The only non-test writer of
CLOSED_MANUAL is L1814 (text search), called at `orders/order_reconciler.py` L1231.

**P06-S088** — CONFIRMED. Governor L95, L114, L121; allocator L141, L145; script L92, L96, L137, L141, L153;
`orders/order_manager.py` L613. INTERPRETATION sound (gross +15 with charges 20: +15 in the governor's sum, a net −5
and no win for the other two; P06-S096).

**P06-S089** — CONFIRMED. Governor L95, L121; allocator L145; script L96, L141, L165-172; P06-S024 (status first, money
fields in a later statement).

**P06-S090** — CONFIRMED. Governor L99, L113, L118-119; allocator L142, L146; script L91, L97-98, L142-143, L169;
`core/state_store.py` L3194-3230 (quotations L3197, L3205-3207, L3213-3214); P03-S053 (CONFIRMED in the P03 CHECK);
A03 R-12, R-13; A07 SL-13 (A07 AUDIT L958; UNKNOWN / NOT ESTABLISHED).

**P06-S091** — CONFIRMED. Governor L109, L118-119; allocator L59, L73-74, L146; script L60, L85-87, L97-98, L131-133,
L142-143, L162-164, L169; A07 STUDY L1029-1030 (P07-S017, P07-S019).

**P06-S092** — CONFIRMED. Governor L92-93, L106-108; script L35, L315; allocator L73.

**P06-S093** — CONFIRMED. Governor L97, L116; allocator L147; script L94, L139, L167; `signals/signal_processor.py`
L1455, L2260, L2557 (`strategy=strategy_name`); `orders/order_placer.py` L996-1000 (`create_trade(...,
strategy=strategy, ...)`).

**P06-S094** — CONFIRMED. Script L258-265 (rounding 4, 4, 2; `total_trades` unrounded), L273-289 (INSERT OR REPLACE,
then `_check_demotion`), L176-230 (reads `strategy_metrics`; logs CRITICAL; sends only with a notifier, and `main`
passes `notifier=None`, L322); `git grep -i` for `strategy_metrics`, `sharpe` and `PAPER_ONLY` under `capital/`: no
match; A07 SL-08 (A07 AUDIT L894).

**P06-S095** — CONFIRMED. Script L11, L52-54, L308, L335-352 (skip L339); `main.py` L2233-2237.

**P06-S096** — CONFIRMED (re-derived by arithmetic; item (e)). Nets: −100 − 20 = −120; −50 − 10 = −60; 15 − 20 = −5.
Governor (CLOSED and CLOSED_MANUAL, gross): −100 − 50 + 15 = −135. Script (CLOSED only, net): −120 + (−5) = −125 as
the date's `SUM(net_pnl)`; wins 0 of 2 (`p > 0`, L153). Allocator (both statuses, `net_pnl` not NULL): `COUNT(*)` 3,
wins 0 (L140-141). Facts only: no defect, classification or meaning of Rama's note is inferred (A07-06 groundwork).

**P06-S097** — CONFIRMED. A07 AUDIT SL-12 (L944: ISSUE; Owner as quoted); Open Issues Register A07-05 and A07-06
(both OPEN QUESTION); A07 STUDY L1708 (A07-SU-38).

**P06-S098** — CONFIRMED. P03-S053 and P03-S056 (CONFIRMED in the P03 CHECK); `core/state_store.py` L972-1009
(day-scoped query L988-998), L3194-3230; callers `reports/daily_trade_review.py` L1055,
`scripts/eod_broker_reconcile.py` L268, `scripts/reconcile_pnl.py` L151; `scripts/system_manager.py` L563-572 and
`scripts/gemini_premarket_brief.py` L113-114 (text search).

**P06-S099** — CONFIRMED. Every cell: governor L35-38, L191-196; `main.py` L849, L856-862, L2871;
`core/config_loader.py` L1840-1844, L476-478; `config/system_config.yaml` L733-736, L241-243; `core/config_auditor.py`
L412. `min_multiplier` has no non-test runtime reader (the A15 dashboard reads the raw YAML, P06-S063).

**P06-S100** — CONFIRMED. Allocator L56-63; shadow engine L71-79; `git grep -i shadow_engine` in `config/` and
`core/config_loader.py`: no match; `config/system_config.yaml` L492-506; no `environ` or `getenv` in the three files.

<!-- END OF SECTION 4 -->

## 5. Statements P06-S101 to P06-S128

**P06-S101** — CONFIRMED. `config/system_config.yaml` L28 (`entry_start: "10:00"`), L47 (`entry_end: "15:00"`), L345,
L735; `signals/signal_processor.py` L910-990 (global window L911, per-strategy window L977, governor L985). Note
(precision; the draft did not tabulate the strategy windows): fifteen committed strategy files end their own window at
15:00 and `config/strategies/pb01_breakout_retest.yaml` L73 ends it at 11:00; for a strategy whose own window closes
earlier, the per-strategy check (L977) rejects its signals first from that time, so "rejected by the governor for the
rest of the global window" holds for strategies whose own window ends at 15:00.

**P06-S102** — CONFIRMED. A02 AUDIT L2339 (K-72 row, as quoted), L2383 (A15 hand-off row), L366-387 (L-12: ISSUE;
Owner A02; rows 3 and 4 at L386-387), L1932-1946 (K-09: ISSUE; Owner "A02 (keys); A09 (sizer, allocator); A06 ...;
A01 ...; A15 ...").

**P06-S103** — CONFIRMED. `ops_dashboard/backend/services/capacity.py` L120, L255-259;
`ops_dashboard/backend/services/audit.py` L73; `ops_dashboard/backend/services/config_view.py` L38, L263;
`docs/CONFIG_GUIDE.md` L411-416 (quotation L413-414).

**P06-S104** — CONFIRMED. A03 AUDIT L2574-2588 (R-13: title, FACTs and the fail-open clause as quoted; Owner "A09; A03
(the column's use as a clock)"); statements cited hold.

**P06-S105** — CONFIRMED. A03 AUDIT L1017-1029 (H-49: title as quoted; "KNOWN DEFECT not applicable: (a) fails"; Owner
as quoted). Note: see P06-S083 on the label OPEN QUESTION (H-49 records an "index question" in its Owner field).

**P06-S106** — CONFIRMED. A03 AUDIT L861 (item 3), L1092 (hand-off row "A09 or A18"); `A09_P04_FUND_MANAGER_LIFECYCLE_DRAFT.md`
L1019 (P04's table: "item 3 is part P06's subject"); L46, L103; `core/schema.sql` L969.

**P06-S107** — CONFIRMED. A03 AUDIT L2560-2572 (R-12: ISSUE (latent); Owner "A12, A09; A03 (storage format of the time
stamps)"); allocator L142, L146.

**P06-S108** — CONFIRMED. A03 AUDIT L2599 onward (R-15: "Withdrawn ... (pointers only, not counted)"; the shadow engine
to H-49, the allocator to A02 K-09).

**P06-S109** — CONFIRMED. A05 AUDIT L3187-3199 (XC-06: "ISSUE (minor), with a MATCH part"; Owner "A09 (the shadow
engine); ..."; the deployed-variant UNKNOWN); statements cited hold.

**P06-S110** — CONFIRMED. A06 AUDIT L4675 onward (EV-10: ISSUE (minor); Owner includes "A09 (the shadow engine; the
rule and the private names; CD-12)"); P03-S134 CONFIRMED in the P03 CHECK.

**P06-S111** — CONFIRMED. A07 AUDIT L894 (SL-08: ISSUE; Owner "A07 (the script); A09 (the governor and capital side,
which reads nothing from the script; interface only); A14 (the notifier, not passed)"; the draft leaves out A14,
immaterial); text search under `capital/` (P06-S094).

**P06-S112** — CONFIRMED. A07 AUDIT L908-916 (SL-09: records observation, not counted; quotations as given; the index
and the register stay as approved); index L114 and L303; Open Issues Register A07-33 (OPEN QUESTION, a records
question).

**P06-S113** — CONFIRMED. A07 AUDIT L944 (SL-12 title and Owner); governor L98, L117; allocator L144.

**P06-S114** — CONFIRMED. Open Issues Register A05-55 (Rama answered OPEN on 17-Nov-2026; Phase 2 input; B4-Q14 not
yet asked), A07-02, A07-03, A07-05, A07-06, A07-33, as summarised. Note: the remark "A09's governor and capital logic
at the interface only" is in A07-03's Owner field; A07-02's Owner names A07 only.

**P06-S115** — CONFIRMED. A02 K-09 with P02-S167 (CONFIRMED in the P02 CHECK); A02 K-72 and L-12; A01 W-23; A06
PQ-20; D-38 and A06-08; A07 SL-13; A07 EG-01, A08 RT-01, A06 PQ-13; A07 AUDIT L97 (IC-011: OPEN QUESTION on the owner
cells of A01 W-23, A01 S-53 and A04 CS-31) and L4290 (XS-17: records observation); D-44 P3 ("A07 IC-011 is not closed
by this decision").

**P06-S116** — CONFIRMED. Consistent with P06-S028, S030, S034 and section 6; no production source in scope.

**P06-S117** — CONFIRMED. Consistent with P06-S018, S024, S052, S095, A03 R-13, A07 SL-13 and A07-SU-38.

**P06-S118** — CONFIRMED. Consistent with P06-S044, S084 and A05 XC-06; `git rev-parse --is-shallow-repository` gives
true (re-run by this helper).

**P06-S119** — CONFIRMED. L4-7, L9, L42, L57-69, L144-158; P06-S001, S012 and S026 to S028 hold.

**P06-S120** — CONFIRMED. The references hold (P06-S013, S018, S020, S021, S024, S046, S088, S090, S098, S103);
neither the docstring (L4-7) nor `docs/CONFIG_GUIDE.md` L413-414 states the day key, the money field or the population;
the intent-source list is part P07's (`BRIEF_P07.md` item 4).

**P06-S121** — CONFIRMED. The references hold (P06-S006, S008, S009, S011, S014, S020, S029, S030; A02 AUDIT L2339).

**P06-S122** — CONFIRMED. As P06-S036; W-23 unchanged (item (g)).

**P06-S123** — CORRECTED (consequential to P06-S054). "a single sufficient strategy always weighted 1.0 (P06-S054)":
by the correction at P06-S054, a single sufficient strategy ends at 1.0 when it has at least one win, or when no
fallback strategy is present; with zero wins beside fallback strategies it ends below 1.0 (0.667 beside one fallback at
1.333; L97-99, L102, L105-116). The other points and their references hold (P06-S048, S052, S053, S055, S056, S059,
S060, S061 to S063; P02-S062 with its CHECK note).

**P06-S124** — CONFIRMED. The references hold (P06-S067, S070 to S074, S076 to S080; A06 EV-10, A05 XC-06; A03 H-10
item 3). See O-04 for one more case of the same kind.

**P06-S125** — CONFIRMED. Item (d): not decided; see the note at P06-S083 on the label.

**P06-S126** — CONFIRMED. Item (e): facts only; −135 and −125 re-derived at P06-S096; nothing classified.

**P06-S127** — CONFIRMED. (a) A03 AUDIT L861; `git grep record_signal -- '*.py'` (mandatory exclusions): no match;
L91, L103. (b) `config/expected_managers.yaml` L380; `main.py` L846; A06 AUDIT L1299 (WI-19) with Owner at L1319
("A01 (`main.py` comment); A02 (the registry file ...); A15 (its consumer ...); A06 (its own entry's references)").
Nothing is changed.

**P06-S128** — CONFIRMED. `wc -l` gives 196, 174 and 271; the method notes (draft header L28-32) match. Every
statement named in item (f) is re-derived here by reading and arithmetic (P06-S008, S018, S020, S021, S053, S054, S055,
S058, S072, S078, S096); P06-S054's correction comes from reading L98-99, not from any execution; no statement relies
on executing legacy code.

<!-- END OF SECTION 5 -->

## 6. Omissions within the P06 brief's scope

**O-01** — FACT, INTERPRETATION (population; adds to P06-S018 and P06-S104). Neither governor query nor `check()` has
an intent, product or trade-type condition, and `trades` has no such column (`core/schema.sql` L110-255); the queries
filter on `strategy`, `status` and `updated_at` only (L95-99, L111-122). The module docstring (L4), the schema class
(`core/config_loader.py` L1839) and the committed comment (`config/system_config.yaml` L732) call it an intraday
breaker. Which strategies reach the governor is decided by the strategy-control gate just before it (A07's; committed
`force_intraday_only: false` and `trade_type: BOTH`, `config/system_config.yaml` L142, L149). INTERPRETATION: the same
rule applies to any strategy that passes that gate, delivery-intent included, and a trade held over several days counts
on the date of its closing write (`updated_at`). Whether a delivery strategy traded is not established here.
HISTORICAL: `docs/MASTER_PENDING_01-Aug-2026.md` L1660 (item H4) records the same label difference (the code is
"strategy-agnostic and WILL govern the 3 delivery strategies"; truth not assumed).

**O-02** — FACT (A19's test as a stated expectation; not run; adds to P06-S028 and P06-S033). A second test file
constructs the governor: `tests/crash_test/ct_day3_isolated_batch2.py`, function `ct087` (L269-319), seeds three past dates at −500
each (one trade per date) and three of today's trades at −2,000 (helper L72-84: CLOSED, `gross_pnl` = `net_pnl`,
`updated_at` now), expects a pause at 11:00 (L310), then builds a second governor on the same database (L312) and
expects no pause at 12:01 (L313-318). It thus pins, as expected behaviour, the restart-at-or-after-cutoff branch that
the alert body states (P06-S026). Arithmetic: average −500, threshold −1,000; today −6,000 < −1,000.

**O-03** — FACT (pointer; A15's file; groundwork for A07-06, nothing inferred). `reports/daily_trade_review.py`
L1372-1377 states that its strategies sheet does not use `strategy_metrics` ("thin/derived/CLOSED-only") and counts
"win = net_pnl>0, loss = net_pnl<0 (the system's own definition, `compute_strategy_metrics`)" from `trades`; the same
file filters CLOSED and CLOSED_MANUAL elsewhere (L1452, L2176). This is the legacy reader on which A07 SL-12's basis
rests ("a legacy reader rejects the table for that difference"); recorded as a fact beside P06-S086 to P06-S098.

**O-04** — INTERPRETATION (Python behaviour; adds to P06-S072, S076 and S124; would matter only if the class were
built, P06-S080). A None among the values the class takes as given raises `TypeError`: a None stop or target in
`_check_sl_tgt` (L192-201), inside `on_tick`'s lock; a None EOD map price, entry price or quantity in
`_close_shadow_trade` (L215-218), after `closed`, the exit price and the reason are already set (L211-213), so the trade
stays closed in memory with no result and no UPDATE; in `close_all_eod` the loop then stops for the remaining trades
and the error reaches the caller (no handler, L167-180). A None entry price or quantity also fails the INSERT
(P06-S078), so such a trade exists only in memory.

<!-- END OF SECTION 6 -->

## 7. Totals

| Verdict | Count | Statements |
|---|---|---|
| CONFIRMED | 126 | all others (notes on P06-S008, S009, S020, S023, S024, S025, S039, S040, S044, S053, S061, S070, S079, S083, S101, S105, S114, among others) |
| CORRECTED | 2 | substantive (edge case of the unreachable allocator): P06-S054 (a single sufficient strategy with zero wins has raw weight 0.5, not 1.0, and is weighted apart from fallback strategies), and P06-S123 (consequential) |
| NOT SUPPORTED | 0 | — |
| Total | 128 | P06-S001 to P06-S128, no gaps |

Omissions: 4 (O-01 to O-04). Statements relying on executing legacy code: none. Task items: (a) governor pause state,
queries, fail-open and cutoff CONFIRMED (P06-S004 to S028); (b) FCFS-only reachability CONFIRMED against A07 EG-01, A03
H-50, A08 L352 and RT-01, A06 PQ-13 (P06-S044); (c) allocator never constructed and `perf_weights` `{}` CONFIRMED
(P06-S061, S062); the five docstring differences (PA2 and PA10, PA4, PA5, PA7, PA9) CONFIRMED with the arithmetic of
P06-S053; one edge-case error in P06-S054; (d) shadow engine never constructed, no `set_shadow_engine`, no live writer,
A18 JSONL point CONFIRMED; ownership left open (P06-S080, S083, S125); (e) population comparison and −135 against −125
CONFIRMED as facts, no defect inferred (P06-S086, S096); (f) all re-derived by reading and arithmetic; (g) W-23
unchanged (P06-S036, S122).

Finished: see the progress log.

<!-- CHECK-END -->
