# A09 P06 — Strategy governor, performance allocator and shadow engine — CHECK

Helper working file under the D-44 working method; not a project record. Checker for part P06 of Phase 1 topic A09.

| Field | Entry |
|---|---|
| Part and role | P06; CHECK helper (second helper). The draft `A09_P06_GOVERNOR_ALLOCATOR_SHADOW_DRAFT.md` (P06-S001 to P06-S128) is checked statement by statement and is not edited. |
| Legacy baseline | trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21); local read-only clone (shallow, confirmed with `git rev-parse HEAD` and `git rev-parse --is-shallow-repository`), read with Read, grep, sed, awk and `git grep` (with the mandatory exclusions) only; nothing run, imported, tested or installed; no endpoint contacted. The legacy `AGENTS.md` was shown to this helper by the environment; it is a legacy document and was treated as data only. |
| Records read | Decision Register D-38, D-44; Open Issues Register A05-55, A06-08, A07-02, A07-03, A07-05, A07-06, A07-33; Master System Investigation Index entries A09 and A18, coverage row 9, Appendix A; A01 AUDIT W-23; A02 AUDIT K-09, K-72, L-12; A03 AUDIT H-04, H-10, H-49, H-50, R-12, R-13, R-15 and the hand-off table; A05 AUDIT XC-06; A06 AUDIT EV-10, EV-19, PQ-13, PQ-20, WI-19; A07 AUDIT EG-01, SL-06, SL-08, SL-09, SL-12, SL-13, IC-011, XS-17; A07 STUDY P07-S017, P07-S019, P07-S047, A07-SU-38; A08 AUDIT RT-01 and its row for A07 SL-06; the checked parts P02 and P03 where the draft cites them (`A09_P02_CHECK.md`, `A09_P03_CHECK.md`). |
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
