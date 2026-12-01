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
