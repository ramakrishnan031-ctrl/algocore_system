# A11 Round 1 — Claude's check notes (working file; plan E4)

## A. Mechanical checks (12:51-12:56 IST)
- Remote copies on wip/a11-fieldwork @ e50c562 byte-identical to local: P1 draft b44a1652..., P2 draft 9bdb3487..., both logs.
- Numbering: P1 S001-S164, P2 S001-S210; no gaps, no duplicates; every statement carries one allowed label.
  P1 labels: FACT 157, INTERPRETATION 2, HISTORICAL 1, UNKNOWN 1, OPEN QUESTION 2, KNOWN DEFECT (provisional) 1.
  P2 labels: FACT 170, INTERPRETATION 35, HISTORICAL 3, UNKNOWN 2.
- References: 940 (P1) and 1,026 (P2) explicit file/abbreviation line references parsed; 40 flags, all parser artefacts
  (bare "Lnnn" = the sub-section's file per the drafts' convention; "price_math.py" without folder; ZA lines after "ZA";
  one project-record line). No reference beyond its file's end.
- Identifier scan (backup script): 0 findings at every save.

## B. Writers' open points verified against the code
- P1-OP1 FH-08 DELIVERY branch: FEE L151-177 (comment L146-150). CONFIRMED -> ledger REV2.
- P1-OP2 FH-03 exit-leg skip (route c): OP L1948-1959 (docstring L1931-1933); ledger had L1955-1966 / L1925-1928.
  CONFIRMED -> ledger REV2 (P4's brief to use it). FH-03 first range OP L1817-1830 is right.
- P1-OP3 FH-38: L4677-4701 = SL and TGT blocks in _persist_entry_orders (method L4637-4706). CONFIRMED; D-52 wording
  ("branches") accurate; no change.
- P1-OP4 Ledger L1-093 fields shifted. CONFIRMED. Root cause: builder split AFR rows on every '|' including '\|'.
  Re-check of all 163 ledger entries: 4 affected (L1-057, L1-062, L1-090, L1-093), display fields only. Owner scan
  (179 records) identical with a pipe-safe split; RTR owner rows have no escaped pipes; OIR has none. Counts unchanged.
  -> ledger REV2 (round1/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt).
- P1-OP5 P1-S055: _cancel_broker_orders(self, broker_order_ids, reason) has no default for reason (OP L4576-4579);
  L3267 passes one argument -> TypeError when reached. CONFIRMED (reachability per P1-S012 to be checked).
- P1-OP6 emergency_exit_buffer_pct read only at OP L3905 (in _emergency_market_exit, P2). CONFIRMED.
- P2-OP10 FH-21 _ExitRetryParams OP L453-472. CONFIRMED -> ledger REV2.

## C. Sample check against the code (plan E4) — verdicts so far (all CONFIRMED unless noted)
Sample plan: claude_checks/r1_sample_plan.json (seed 20261211; every KNOWN DEFECT, UNKNOWN, OPEN QUESTION, INTERPRETATION,
HISTORICAL and handoff statement, the writers' defect-type statements, and a random 1-in-10 of the rest).
- P2 open points 1-8 (S011-S013, S085-S087, S097/S099/S188, S113-S115, S141-S142, S146-S147, S163-S164): CONFIRMED.
  S113-S115: OM L387 `spec.price if spec.price > 0` with price=None (OP L3686; OrderInsertSpec has no __post_init__) ->
  TypeError -> L3692 branch cancels [SL id, None] and fires hard kill; P1 path handles SL-only at OP L2961-2965.
  S011-S013: TRM L275 is_active() default intent "entry" -> True under SOFT_KILL (KS L510-526); fail-open L277-278.
  S146: marketable_limit_price (OP L3904-3906) outside the try (L3926); raise skips caller's hard kill (L3643->L3647).
  S147: SELL ltp*(1-buf) rounded down may be 0.0; ZA L2106-2109 refuses LIMIT price<=0; caught L3938; no MARKET retry.
  S085-S087: get_by_symbol raises InstrumentNotFoundError (core/instrument_cache.py L230-235); loop OP L3450-3453.
  S141-S142: ZA L1277 returns [] for a non-dict/no "net" payload; broker_net_qty -> 0 -> (None, 0) -> L3889-3895.
- P1: S012 (LIMIT_TRIPLE on committed wiring: OP L572/L617/L961; main.py L3061-3086 passes no protocol), S028,
  S037/S078 (LIM catches only BrokerError, L392/L475), S055 (signature), S085, S100, S101, S117, S118, S124, S128,
  S137, S158, S159, S163, S164: CONFIRMED.
- P1 (continued, 12:59-13:08 IST): S131, S143-S156 (all handoff answers), S160-S164: key facts re-read in the code.
  CONFIRMED except the smart_tgt.enabled point below. Checked on the way: S144 (OP L3267 one-argument call inside the
  except at L3254, no enclosing try; L3190 try closes at L3220); S148 (resolve at OP L2994 and L3235 outside any try;
  _persist_sl_only_protected called at L2962 before the try at L2969); S149 (broker/order_monitor.py L999-1012,
  L1037-1051 publish with no try; poll cycle catches per order L623-631; core/events.py L325-345 collect-all then
  EventDispatchError); S151/S152 (LIM L341 SLUnplaceableError before any order; L350 clamped stop; L375-379
  calc_sl_limit_price with no tick, outside the try at L381; ZA L2106-2109 refuses price <= 0 with ValueError);
  S153 (calc_tgt_price at OP L2872 and L3166 are P1's; L2715 and L3565 are P2's; L4389 _compute_tgt, called from
  place() at L935, is A10's entry planning; no calc_sl_price or calc_gtt_limit_price in OP, LIM, CO, FEE, OM);
  S155 (_FillEntry __slots__ OP L498-503 has no strategy_obj; main.py passes no breakeven_manager).
- P1 FINDING (substantive, FACT error): `SmartTgtConfig.enabled` IS read by code: OP L1746-1750, in place(), sets
  smart_on = manager is not None and config is not None and getattr(self._smart_tgt_config, "enabled", False); the
  ORDER PLACED body then says "Smart TGT monitoring: ACTIVE (FIXED mode)" or "... disabled" (OP L860-863, L1751-1755).
  main.py passes the manager (L3071), the config (L3072) and the notifier (L3078); committed enabled: true (SYS L642).
  So on the committed wiring every ORDER PLACED alert says monitoring ACTIVE, while no LIMIT_TRIPLE trade is registered
  with the manager (P1-S028). This is the only non-test read (git grep of "enabled" with smart: OP L1749 only). The
  registration gate (OP L2204-2208) still does not test the key. Affected P1 statements: S120 ("OP reads only
  trigger_pct and step_pct"), S123 (table row "no reader in OP or main.py"), S124 ("no code reads the key"),
  S154 ("read by no code"), S159 (j); S145 omits the alert's monitoring line. Cause: the writer's grep looked for
  attribute reads ("_smart_tgt_config.") and missed the getattr string read. Held by Claude (plan E3: a checker
  receives none of Claude's conclusions); after the P1 check Claude compares it with the checker's verdicts and records
  the resolution by the code (plan E4).
- Similar absence claims re-checked with fuller searches (getattr strings included): P1 L41 ("EXPIRED" no caller:
  order_monitor L780, L783, L930, L968 pass CANCELLED/FAILED only), P1 L734 (record_exits_verification callers OP L2547,
  L2970, L4348 only), P1 L1324 (tgt_ok assigned at OP L4301-4324, never read), P2-S010 (run_once caller TRM L133 only),
  P2-S120 (13 callers of the hard-kill helper, all in OP). All CONFIRMED.
- Minor (not substantive; held by Claude for the E4 resolution, not given to the checkers): P2-S129 names the structure-exit manager's method as the "same name";
  it is `_mark_exiting` (orders/structure_exit_manager.py L349). P2-S139's example "a CNC holding row": Kite's positions
  "net" list carries one row per margin product, and "Equity positions carried overnight move to the holdings portfolio
  the next day" (kite.trade/docs/connect/v3/portfolio), so the example should be a same-day CNC position row; the point
  (the net mixes product rows, ZA L1277-1288; position_helpers L39-41) stands. P1-S123's delivery_enabled row lists only
  the CncGttPlacer reader; the adapter also reads it (main.py L2406 -> ZA L420, L593: CNC refused when false).
  Cosmetic, no action: P2-S079 (docs/ files also name _pending_exit_retry; the statement is about code); P2-S125 (a
  case-insensitive grep also finds a comment at ZA L1237).
- P2 (continued, 12:59-13:08 IST): every remaining planned statement checked: interpretations S037, S039, S041, S046,
  S062, S070, S082, S093, S102, S126, S130, S139, S149, S151, S164, S166, S167, S173-S175, S178, S181, S191, S194, S200;
  defect-type S199; random S017, S025, S045, S051, S054, S063, S078, S079, S090, S091, S095, S112, S116, S117, S158,
  S161; handoff S205; and the facts they rest on (S010, S036, S040, S061, S069, S081, S101, S125, S129, S138, S148,
  S150, S165). All CONFIRMED (minor notes above). S200's language rule was also confirmed by running Python's decimal
  module alone (not legacy code): quantize of Infinity raises InvalidOperation, whose MRO is DecimalException,
  ArithmeticError (not ValueError).

## D. Result of the sample check
- Planned sample: P1 47 statements, P2 72 statements (r1_sample_plan.json), plus the statements they rest on.
- P2: no error found. P1: one substantive FACT error (smart_tgt.enabled read at OP L1746-1750), carried into five
  statements (S145 omits the alert line); three minor wording points. Both are held by Claude, not given to the
  checkers (E3), and resolved after Round 2 (E4).
