@@ PLAIN AU3/START_LOG.md => the part's start log
@@ PLAIN briefs/BRIEF_AUDIT_COMMON.md => the common brief
@@ PLAIN briefs/BRIEF_AU3.md => the writer's brief
@@ PLAIN BRIEF_AUDIT_COMMON => the common brief
@@ PLAIN BRIEF_AU3 => the writer's brief

@@ OP
target: SB-02
ref: AU3 check A, SB-02; RESOLUTION 2.2, 8.6
kind: MOVE
find: scope
mark: none
@@ NEW
@@ END

@@ OP
target: SB-02
ref: AU3 check A, SB-02; RESOLUTION 2.2, 8.4, 8.6
kind: ADD
pos: after
scope: SB-43
nl_before: 2
@@ FIND
SB-04, SB-18, SB-24, SB-29 |
@@ NEWFILE AU3/A11_AU3_SMART_TARGET_BREAKEVEN_SL_BREACH_AUDIT_DRAFT.md 323-371
@@ SUB no restart route adds one (ISSUE) => no restart route adds one (MATCH with a recorded conflict) (result changed at check: AU3 check A, SB-02; RESOLUTION 2.2; the block moved from draft section 3 to this table's section, ID kept) Draft wording: «(ISSUE)»
@@ SUB running-but-starved"). => running-but-starved"). Added at check (the decisive later sources; AU3 check A, SB-02; RESOLUTION 2.2): AU3C-IS-005, docs/audit/forward_shadow_scoping_2026-07-24.md L17-19 ("§1 — Exits thread CLOSED"; "Agreed by Rama + ChatGPT, 24-Jul. No further exit test / mechanism / Cover-Order / order-modification work; the trailing stop, breakeven manager, and structure-exit manager all stay exactly as-is"), later-dated than every activation source (AU3C-IS-001, P8_P13 of 14-Apr-2026; ST1; BL-7d; the strategy fields; audit L706 of 5-Jul; D4 of 19-Jul, AU3C-IS-007; the v2 design specification, AU3C-IS-017) and naming the trailing stop and Cover-Order work; AU3C-IS-006 (the same day: the trailing stop is unreachable by construction, so "as-is" meant starved); AU3C-IS-009 (25-Jul: smart_tgt named among the starved consumers; "THIS DOES NOT REOPEN THE EXITS THREAD"); AU3C-IS-010 L204-L206 (the registry's `reason:` encodes "dormant-by-decision" or "dormant-by-registered-finding"; STM's reason, EM L190, cites the closure: "exits thread CLOSED"); AU3C-IS-012 (STM L118-L120 "Starved today"). A dated record of a decision on what the system is to be is an intent source (documents family; RESOLUTION 8.4). (added at check: AU3 check A, SB-02; RESOLUTION 2.2)
@@ SUB (section 12). => (section 12). Corrected at check (AU3 check A, SB-02; RESOLUTION 2.2): the writer's ground for ISSUE (the registry waits for "the decision that makes the new behaviour intended", EM L11-L13) does not hold once the 24-Jul decision is found: the decision keeps the starved state, and rule 3 governs a future activation, not the present dormancy; a later-dated source that names the subject replaces the earlier: MATCH with a recorded conflict (conflict: P8_P13, ST1, BL-7d and the committed `enabled: true` and 13 `CO_PLUS_TGT` files against the 24-Jul closure and the 01-Aug registry). The writer's ISSUE reading is recorded as the conflict: if the closure is read as a freeze on work rather than a statement of intended behaviour, the ISSUE reading would stand; the check finds that reading weaker, because the closure names order-modification and Cover-Order work expressly and the same-day record defines the state kept. SB-01 (the "ACTIVE" text) is unaffected and stays ISSUE.
@@ SUB - Result and classification: ISSUE. FACT (the wiring) => - Result and classification: MATCH with a recorded conflict (result changed at check: AU3 check A, SB-02; RESOLUTION 2.2) Draft wording: «ISSUE». FACT (the wiring)
@@ SUB (d) contested (EM L184-L190 records dormancy as expected). Not given. => (d) fails (the later sources intend the dormancy: AU3C-IS-005; EM L184-L190) (corrected at check: AU3 check A, SB-02; RESOLUTION 2.2) Draft wording: «(d) contested (EM L184-L190 records dormancy as expected)». Not given.
@@ SUB   SB-01, SB-17, SB-14, SB-31. =>   SB-01, SB-17, SB-14, SB-31; A10 AS-01 (an ISSUE on a related subject that cites neither record; A10's record is unchanged; pointer for the step-8 discussion only) (added at check: AU3 check H.4-1; RESOLUTION 2.2).
@@ SUB - Rama: whether stop trailing was intended on the live system would need Rama's intent (section 8, Q2). => - Rama: the 24-Jul record is a HISTORICAL account of a Rama decision, so no new intent question is needed for the dormancy itself; Q2 stays only as a confirmation question (section 8; not asked) (corrected at check: AU3 check A, SB-02; RESOLUTION 2.2) Draft wording: «whether stop trailing was intended on the live system would need Rama's intent (section 8, Q2)».
@@ END

@@ OP
target: SB-44
ref: AU3 check C, proposed SB-44; RESOLUTION 4
kind: ADD
pos: after
nl_before: 2
scope: SB-33
@@ FIND
- Rama: not needed as a question of intent; the production facts are evidence, not intent (section 7).
@@ NEWFILE AU3_CHECK/A11_AU3_AUDIT_CHECK.md 261-312
@@ SUB ##### proposed SB-44 — => ##### SB-44 —
@@ SUB no guard for a NaN or infinite price (ISSUE; Latent) => no guard for a NaN or infinite price (ISSUE; Latent) (added at check: AU3 check C, proposed SB-44; RESOLUTION 4)
@@ END

@@ OP
target: SB-45
ref: AU3 check C, proposed SB-45; RESOLUTION 4
kind: ADD
pos: before
scope: all
nl_after: 2
@@ FIND
## 4. MATCH records
@@ NEWFILE AU3_CHECK/A11_AU3_AUDIT_CHECK.md 316-369
@@ SUB ##### proposed SB-45 — => ##### SB-45 —
@@ SUB with no handler of its own (ISSUE; Latent) => with no handler of its own (ISSUE; Latent) (added at check: AU3 check C, proposed SB-45; RESOLUTION 4)
@@ END

@@ OP
target: SB-46
ref: AU3 check C, proposed SB-46; RESOLUTION 4, 8.4, 9.2
kind: ADD
pos: before
scope: all
nl_after: 2
@@ FIND
## 5. Handoffs to other topics
@@ NEWFILE AU3_CHECK/A11_AU3_AUDIT_CHECK.md 373-425
@@ SUB ##### proposed SB-46 — => ##### SB-46 —
@@ SUB (MATCH with a recorded conflict; the alternative reading is ISSUE) => (MATCH with a recorded conflict; the alternative reading is ISSUE) (added at check: AU3 check C, proposed SB-46; RESOLUTION 4)
@@ END

@@ OP
target: SB-03
ref: AU3 check A, SB-03; RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
and main.py L3944 (`_persist_candle`);
@@ NEW
and main.py L3944 (`_persist_candle`), and orders/structure_exit_manager.py L150 (`register_on_candle_close(self.on_1m_close)`), which runs only when that manager is built (SYS L634 `structure_exit_enabled: false`);
@@ END

@@ OP
target: SB-03
ref: AU3 check A, SB-03; RESOLUTION 6 (AU3)
kind: ADD
pos: after
@@ FIND
(A10 AX-07 reads the same texts for OP's reference).
@@ NEW
 Added at check, as the decisive later naming sources for the MATCH part: AU3C-IS-005 (the 24-Jul-2026 closure naming the breakeven manager), AU3C-IS-007 (D4 Option B, earlier, OPEN), AU3C-IS-008, AU3C-IS-009 and AU3C-IS-010 (C6 set: BEM "exits thread CLOSED", register IDs "X6, IA-P4-01 family"); they strengthen the writer's PATHS.md L408 (27-Jun) and EM L335-L338. (added at check: AU3 check A, SB-03; RESOLUTION 6 (AU3))
@@ END

@@ OP
target: SB-04
ref: AU3 check A, SB-04; RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
never constructed (MATCH with a recorded conflict), its "wired into the tick dispatcher" docstring is stale, and without a token map it would cache no price even if registered (ISSUE with a MATCH part)
@@ NEW
never constructed, its "wired into the tick dispatcher" docstring is stale, and without a token map it would cache no price even if registered (ISSUE)
@@ END

@@ OP
target: SB-04
ref: AU3 check A, SB-04; RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
Absence: the later registry (frozen 01-Aug-2026) names the module and records its absence as expected, replacing the docstring's wiring claim as to intended state: MATCH with a recorded conflict.
@@ NEW
Absence: the later registry (frozen 01-Aug-2026) names the module but gives only a registered finding ("zero importers repo-wide (IA-P4-01b)", EM L339-L342), which AU3C-IS-010 L204-L206 distinguishes from "dormant-by-decision"; on the same date (01-Aug) the integrity audit records "OQ-P4-2: FIX-134 wire-or-delete, per half (IA-P4-01) — Rama's; the SL-monitor half is tick-feed-gated" (AU3C-IS-011), an open question, not a replacement; the 24-Jul closure (AU3C-IS-005) names the trailing stop, the breakeven manager and the structure-exit manager, not SBM; the 25-Jul feed decision (AU3C-IS-009) does not name SBM. So the docstring's intended wiring (SBM L13) is not replaced, and the absence is a difference from it: ISSUE part, unresolved in the legacy records (OQ-P4-2 open; governed, per that line, by the feed decision's reopen trigger (a), a matter for Claude and Rama). A further stale text: AU3C-IS-014 (EM L22-L23 "NOT YET BUILT").
@@ END

@@ OP
target: SB-04
ref: AU3 check A, SB-04; RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
- Result and classification: ISSUE with a MATCH part. FACT (no importer;
@@ NEW
- Result and classification: ISSUE. FACT (no importer;
@@ END

@@ OP
target: SB-04
ref: AU3 check A, SB-04; RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
(d) fails (the later registry intends SBM absent). Not given.
@@ NEW
(d) holds (no source intends an empty map; the registry reason is a finding, not intent). Not given.
@@ END

@@ OP
target: SB-04
ref: AU3 check A, SB-04; AU3 check H.4-3; RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
- Rama: not needed for the static facts (section 8, Q3 covers whether either dormant class was meant to run).
@@ NEW
- Rama: whether SBM was meant to be wired is a Rama question (OQ-P4-2 shows it was open on 01-Aug-2026; section 8, Q3 as split at check; not asked).
@@ END

@@ OP
target: SB-06
ref: AU3 check A, SB-06; RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
a stop with `best_price - new_sl < step_pct x entry_price`
@@ NEW
a stop with `best_price - new_sl <= step_pct x entry_price` (within one step, inclusive; in exact arithmetic the stop could equal the best price)
@@ END

@@ OP
target: SB-06
ref: AU3 check A, SB-06; RESOLUTION 6 (AU3)
kind: ADD
pos: after
@@ FIND
The formula itself is ST4's (MATCH part, SB-36).
@@ NEW
 Added at check (P3-M02, not cited in the draft): STM L518 truncates a binary floating-point quotient, so when (distance − trigger)/step is a whole number the step count can come out one short (entry 100.0, best 100.8 → (0.0079999…−0.005)/0.003 = 0.999… → steps 0 → stop 100.5, a full step below the best). This is a further ISSUE part of this record (logic and calculation: at an exact step multiple the stop is one step less advanced than ST4's formula gives in exact arithmetic; the error is on the side of a less advanced stop; latent); SB-36 excludes it. (added at check: AU3 check A, SB-06; RESOLUTION 6 (AU3))
@@ END

@@ OP
target: SB-07
ref: AU3 check A, SB-07; RESOLUTION 3.5, 6 (AU3)
kind: ADD
pos: before
@@ FIND
- Actual code path:
@@ NEW
  Added at check (missed intent sources): AU3C-IS-004 (module_32 ST4 L81-L82 "highest_favorable = max across all candles since registration"; ST7 L143 "Fetch candles since registration from candle_store") states the window that the code departs from, and STM's own ST7 docstring (L25-L26) abbreviates the same specification without stating a different window; `_MAX_HISTORY_CANDLES`'s "LF14" (STM L65; locked LF14, docs/locked_decisions.yaml L2551-L2552 "In-memory candle history (deque, max 390)") sizes the store and does not state a recompute window; AU3C-IS-002 (G6: "Backfill the cache via REST historical API for missed minutes ... Recompute trail SL once on reconnect from current candle history. Alert if gap > 10 minutes"). (added at check: AU3 check A, SB-07; RESOLUTION 6 (AU3))
@@ END

@@ OP
target: SB-07
ref: AU3 check A, SB-07; RESOLUTION 6 (AU3)
kind: ADD
pos: before
@@ FIND
- Evidence and reasoning:
@@ NEW
  Added at check (failure part): an exception from the chain also skips the feed's own G6 "gap > 10 minutes" CRITICAL (data/live_feed.py L416-L424) for that reconnect, which G6 requires. (added at check: AU3 check A, SB-07; RESOLUTION 6 (AU3))
@@ END

@@ OP
target: SB-07
ref: AU3 check A, SB-07; RESOLUTION 3.5
kind: CORRECT
@@ FIND
(d) contested (ST7 says "from candle history" without a window; ST4 says "per trade"). Not given.
@@ NEW
(d) holds (no intent source found supports a window wider than the trade's life: AU3C-IS-004, ST4 L81-L82 and ST7 L143, "since registration"). Not given ((c) fails).
@@ END

@@ OP
target: SB-08
ref: AU3 check A, SB-08 (2); RESOLUTION 6 (AU3)
kind: ADD
pos: before
@@ FIND
- Actual code path:
@@ NEW
  Added at check: the build specification states the intent the interleavings break: AU3C-IS-004, test list L317-L318 "Concurrent modify attempts for same trade from candle + reconnect: serialized correctly (RLock)", and ST9 L171-L174 ("_on_candle_close acquires lock", "on_reconnect acquires lock"). (added at check: AU3 check A, SB-08 (2); RESOLUTION 6 (AU3))
@@ END

@@ OP
target: SB-08
ref: AU3 check A, SB-08 (1); RESOLUTION 6 (AU3)
kind: ADD
pos: after
@@ FIND
leaving the broker changed while memory is empty and the row holds the older stop.
@@ NEW
 The `stop` docstring (STM L210-L213: "wait=True with a short timeout so any in-flight broker modify completes and the broker / DB stay consistent") contradicts L219 `wait=False, cancel_futures=True` (AU3C-IS-015): a stale, contradicting intent text. (added at check: AU3 check A, SB-08 (1); RESOLUTION 6 (AU3))
@@ END

@@ OP
target: SB-12
ref: AU3 check A, SB-12 (1); RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
`ltp <= current_sl` (LONG) or `ltp >= current_sl` (other);
@@ NEW
`ltp <= current_sl` (LONG) or `ltp >= current_sl` (SHORT: L872 tests `direction == "SHORT"` explicitly; a direction other than "LONG" or "SHORT" is never "wrong side" and logs "OK", L892-L896);
@@ END

@@ OP
target: SB-12
ref: AU3 check A, SB-12 (2); RESOLUTION 6 (AU3)
kind: ADD
pos: before
@@ FIND
- Actual code path:
@@ NEW
  Added at check: AU3C-IS-004, module_32 ST8 L160-L162 "Log CRITICAL, mark trade for reconciler review. Do NOT modify CO." and its test L304-L305 "CRITICAL logged, trade flagged for reconciler, no CO modify": the code marks nothing, so the CRITICAL text "flagging for reconciler review" (L878) claims a flag the specification required and the code does not write; this supports (d) holds. AU3C-IS-003 (G5b) is context only (the reconciler's decision). (added at check: AU3 check A, SB-12 (2); RESOLUTION 6 (AU3))
@@ END

@@ OP
target: SB-12
ref: AU3 check A, SB-12; RESOLUTION 3.5
kind: CORRECT
@@ FIND
(c) fails (it needs recovered rows, which the committed wiring never writes, SB-02, and a 0.0 quote for a held symbol, not established, SB-33);
@@ NEW
(c) fails for the rows (a wiring the documented set-up does not produce: recovered rows, which the committed wiring never writes, SB-02) and is "not established" for the 0.0 quote (a server answer whose form is not established, SB-33); the same outcome;
@@ END

@@ OP
target: SB-15
ref: AU3 check A, SB-15; AU3 check G point 9; RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
A12 (the EOD rule, U-06); A03 (the statements); A19 (the script, cross- reference only)
@@ NEW
A12 (the EOD rule, U-06, and the script scripts/eod_cleanup.py, cross-reference only: the Master System Investigation Index lists `eod_cleanup.py` under A12, index L311; A19 is testing, index L224-L228); A03 (the statements)
@@ END

@@ OP
target: SB-16
ref: AU3 check A, SB-16; RESOLUTION 6 (AU3)
kind: ADD
pos: before
@@ FIND
- Actual code path:
@@ NEW
  Added at check: AU3C-IS-004, module_32 test list L326-L327 "Trade with no matching CO broker_order_id -> log ERROR, flag trade, do not retry indefinitely" (the no-CO-row case). (added at check: AU3 check A, SB-16; RESOLUTION 6 (AU3))
@@ END

@@ OP
target: SB-16
ref: AU3 check A, SB-16; RESOLUTION 6 (AU3)
kind: ADD
pos: after
@@ FIND
A trade whose CO row is missing fails on every candle with ERROR lines only.
@@ NEW
 Against AU3C-IS-004 the code flags nothing and retries on every later candle whose target beats `current_sl` (which never advances): an intended-against-actual part, not only "never reaches the threshold test". (added at check: AU3 check A, SB-16; RESOLUTION 6 (AU3))
@@ END

@@ OP
target: SB-18
ref: AU3 check A, SB-18; RESOLUTION 6 (AU3)
kind: ADD
pos: after
@@ FIND
+inf passes too.
@@ NEW
 Added at check (consequences): by Decimal semantics (broker/slippage_engine.py L154-L158, L168-L172) a quiet-NaN tick yields a NaN stop, which passes both comparisons at STM L571-L574 (comparisons with NaN are false) and is sent to the adapter, whose snap skips it (`trigger_price > 0` is false for NaN, ZA L1113); a +inf tick gives `Decimal(x)/Infinity = 0` and then `0 * Infinity`, which raises `decimal.InvalidOperation` out of `_round_sl_to_tick` (no `try`), caught only by `_drain_modify`'s catch-all (STM L470-L478) on the asynchronous path and uncaught on the reconnect path (STM L827-L828; SB-07). A direction other than "LONG"/"SHORT" is rounded up (L756-L757) and passes neither comparison at L571-L574. The data shape stays UNKNOWN (SB-33). (added at check: AU3 check A, SB-18; RESOLUTION 6 (AU3))
@@ END

@@ OP
target: SB-18
ref: AU3 check A, SB-18; RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
For a NaN tick the data shape is not established (SB-33).
@@ NEW
For the NaN tick: (a) fails (no mechanism handles a NaN tick: the `<= 0` guard does not reject it), not given; the data shape is not established (SB-33).
@@ END

@@ OP
target: SB-19
ref: AU3 check A, SB-19; RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
the loader's docstring says per-strategy values are not supported (ISSUE)
@@ NEW
the loader's docstring says per-strategy values are not supported (ISSUE with a MATCH part)
@@ END

@@ OP
target: SB-19
ref: AU3 check A, SB-19; RESOLUTION 6 (AU3)
kind: ADD
pos: before
@@ FIND
- Actual code path:
@@ NEW
  Added at check: module_32 ST3 L65-L66 ("# from strategy.smart_tgt_trail_trigger_pct", the origin of SCH L722-L723) and locked S3 (docs/locked_decisions.yaml L2624-L2637, the field list), the earlier per-strategy design; orders/cnc_gtt.py L10-L11 ("the delivery strategies have smart_tgt_enabled=false, so no trailing"), a stale comment that treats the per-strategy switch as effective. (added at check: AU3 check A, SB-19; RESOLUTION 6 (AU3))
@@ END

@@ OP
target: SB-19
ref: AU3 check A, SB-19; RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
neither text names or dates the other. - Result and classification: ISSUE. FACT (no reader;
@@ NEW
CL L1675-L1679 (BL-7b) names the per-strategy values ("today all intraday strategy YAMLs use identical values (trigger_pct=0.005, step_pct=0.003)") and states that per-strategy overrides are "intentionally NOT supported": a source that names the earlier per-strategy design (module_32 ST3; S3) and replaces it, so for the two values the result is MATCH with a recorded conflict (MATCH part; SCH L722-L723 stale). The per-strategy `smart_tgt_enabled` switch is not covered by the loader text; S3 lists it and orders/cnc_gtt.py L10-L11 treats it as effective, while no code reads it: ISSUE part.
- Result and classification: ISSUE with a MATCH part. FACT (no reader;
@@ END

@@ OP
target: SB-20
ref: AU3 check A, SB-20; RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
the comments' statement that volume is always 0 does not describe the store at the baseline (ISSUE part).
@@ NEW
the comments give a stale reason ("(LF11)", candles from LTP only) for volume being 0, since the store now sums tick volume (CS L48, L63; main.py L2966-L2967) (ISSUE part); whether candle volume is in effect 0 depends on the tick mode: the feed sets `KiteTicker.MODE_LTP` at both subscription sites (data/live_feed.py L191, L353; the tick's volume is `raw.get("volume_traded")`, L299), and whether an LTP-mode tick carries `volume_traded` is a broker or library answer not established here (the 25-Jul legacy record, SYSTEM_MAP L83, says it does not: HISTORICAL), so the effective candle volume at the committed MODE_LTP is UNKNOWN / NOT ESTABLISHED.
@@ END

@@ OP
target: SB-24
ref: AU3 check A, SB-24 (1); RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
puts the stop at or beyond the best price
@@ NEW
can put the stop at or beyond the best price (the stop, entry + sl_pct/100 × distance, L248-L252, is at or beyond the best price only when the progress at firing is at or below `partial_lock_sl_pct`; a candle that carries the progress past it leaves the stop below the best price)
@@ END

@@ OP
target: SB-24
ref: AU3 check A, SB-24 (2); RESOLUTION 6 (AU3)
kind: ADD
pos: before
@@ FIND
- Evidence and reasoning:
@@ NEW
  Added at check (P3-S056, the same subject of unvalidated inputs; added to the evidence): OP L2189 passes `float(trade_row.get("tgt_initial", 0) or 0)`, so a 0 target (the only schema-valid case: `tgt_initial` NOT NULL, SCH L133) is not caught by the 0.001 skip (BEM L128, which compares with entry) and makes `target_distance` the entry price (L209 `abs(...)`), so the milestones need moves of 60 and 80 percent of entry and the partial-lock stop would sit 40 percent of entry away; and a target on the wrong side of entry still gives a positive distance and milestones in the favourable direction (L209, L214-L217). Latent: it needs a constructed BEM and such a target. (added at check: AU3 check A, SB-24 (2); RESOLUTION 6 (AU3))
@@ END

@@ OP
target: SB-33
ref: AU3 check A, SB-33; RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
If production holds `smart_tgt_state` rows, SB-05 to SB-17 would be reachable for those trades; that is a conditional statement only.
@@ NEW
If production holds `smart_tgt_state` rows, SB-12 and SB-13 would be reachable; the candle-driven paths (SB-05 to SB-11, SB-16, SB-17 and the trail-persist part of SB-14) would also need candles for the token, which no committed path supplies except a token the exit-retry path has subscribed (the only non-test `subscribe()` caller, OP L3404 in `_add_to_exit_retry`; data/live_feed.py L173-L192; P3-S013; SB-46); that is a conditional statement only. The legacy records' "smart_tgt_state = 0 rows" (AU3C-IS-006 L11; integrity_audit L1268) are HISTORICAL accounts only.
@@ END

@@ OP
target: SB-33
ref: AU3 check A, SB-33; RESOLUTION 4, 6 (AU3)
kind: ADD
pos: after
@@ FIND
whether the instrument cache can hold a NaN or infinite tick (A05 IN-03);
@@ NEW
 whether an entry or candle price can be NaN or infinite (SB-44) (added at check: AU3 check A, SB-33; RESOLUTION 4);
@@ END

@@ OP
target: SB-36
ref: AU3 check A, SB-36; RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
P3-S030 to P3-S032; P3-S033, P3-AP03 and P3-AP04 for the ISSUE parts
@@ NEW
P3-S030 to P3-S032; P3-S033, P3-AP03 and P3-AP04 for the ISSUE parts; P3-M02 (the binary floating-point truncation at L518, one step short at an exact step multiple)
@@ END

@@ OP
target: SB-36
ref: AU3 check A, SB-36; RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
the stop beyond the close SB-06, the rounding SB-18.
@@ NEW
the stop beyond the close SB-06, the rounding SB-18; the exact-multiple precision case (P3-M02) is an ISSUE part of SB-06.
@@ END

@@ OP
target: SB-40
ref: AU3 check A, SB-40; RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
and the buffer `EMERGENCY_EXIT_BUFFER_PCT` (L51; orders/price_math.py L124, 0.01).
@@ NEW
(a constructor parameter with no key). SBM's buffer is not a literal with no key: SBM takes `emergency_exit_buffer_pct` as a constructor parameter (SBM L51, default `EMERGENCY_EXIT_BUFFER_PCT`, orders/price_math.py L124), and a key exists, `capital.emergency_exit_buffer_pct` (SYS L206, committed 0.01, "FIX-181: emergency/kill exits use marketable LIMIT (LTP ± 1%)"; CL L351 with validator L374-L379), passed to the kill switch (main.py L2250) and OP (main.py L3084); price_math L123 says the constant is "Overridable via capital.emergency_exit_buffer_pct" (AU3C-IS-018): keyed, not wired to SBM (never constructed); committed value equal to the default (FACT about the file).
@@ END

@@ OP
target: A-066
ref: AU3 check B, A-066; RESOLUTION 2.2
kind: CORRECT
@@ FIND
CONFIRMED and EXTENDED:
@@ NEW
CONFIRMED and EXTENDED as to the facts; NARROWED as to the result: MATCH with a recorded conflict (SB-02; the point's "against the design that CO trades are trailed" is replaced by later naming sources, AU3C-IS-005, the 24-Jul closure, and AU3C-IS-010, the registry reasons). EXTENDED:
@@ END

@@ OP
target: A-082
ref: AU3 check B, A-082; RESOLUTION 6 (AU3)
kind: ADD
pos: after
@@ FIND
on the losing side of an off-tick entry
@@ NEW
; a third EXTENDED part: P3-S056, a 0 target or a target on the wrong side of entry is not validated and gives milestones in the favourable direction scaled to the entry price (OP L2189; BEM L128, L209, L214-L217) (added at check: AU3 check B, A-082; RESOLUTION 6 (AU3))
@@ END

@@ OP
target: A-092
ref: AU3 check B, A-092; RESOLUTION 6 (AU3)
kind: CORRECT
mark: none
@@ FIND
CONFIRMED | SB-19 |
@@ NEW
CONFIRMED and NARROWED: the two per-strategy values are MATCH with a recorded conflict (CL L1675-L1679 names the per-strategy values and replaces them); the per-strategy `smart_tgt_enabled` switch, read by no code, stays the ISSUE part (corrected at check: AU3 check B, A-092; RESOLUTION 6 (AU3); draft wording: «CONFIRMED») | SB-19 |
@@ END

@@ OP
target: E-011
ref: AU3 check B, E-011; RESOLUTION 4
kind: ADD
pos: after
@@ FIND
SB-17 (token 0)
@@ NEW
, SB-44 (the loop L372-L373 has no `try`, so one trade's exception skips the other matching trades of that candle), SB-46 (candles arrive only for subscribed tokens) (added at check: AU3 check B, E-011; RESOLUTION 4)
@@ END

@@ OP
target: E-012
ref: AU3 check B, E-012; RESOLUTION 4, 6 (AU3)
kind: ADD
pos: after
@@ FIND
SB-07 (synthetic candles)
@@ NEW
, SB-05 and SB-06 (the best price of L404-L413 is their input), SB-44 (a NaN high or low sticks in `best_price`) (added at check: AU3 check B, E-012; RESOLUTION 4, 6 (AU3))
@@ END

@@ OP
target: E-016
ref: AU3 check B, E-016; RESOLUTION 4
kind: ADD
pos: after
@@ FIND
SB-05, SB-06, SB-36 (MATCH)
@@ NEW
, SB-44 (`int(NaN)` raises ValueError and `int(inf)` OverflowError at L518; no NaN or infinity test at L500-L516) (added at check: AU3 check B, E-016; RESOLUTION 4)
@@ END

@@ OP
target: E-037
ref: AU3 check B, E-037; RESOLUTION 4
kind: ADD
pos: after
@@ FIND
SB-43 (MATCH), SB-04
@@ NEW
, SB-45 (the throttled pass runs `_check_breaches` under `_lock` on the live-feed consumer thread with no handler, L96-L100) (added at check: AU3 check B, E-037; RESOLUTION 4)
@@ END

@@ OP
target: E-038
ref: AU3 check B, E-038; RESOLUTION 4
kind: ADD
pos: after
@@ FIND
SB-35 (MATCH), SB-29
@@ NEW
, SB-45 (the lock is held across the query, the alert, the placement and the write) (added at check: AU3 check B, E-038; RESOLUTION 4)
@@ END

@@ OP
target: STUDY 5.1
ref: AU3 check B, STUDY 5.1; RESOLUTION 4
kind: ADD
pos: after
scope: G STUDY 5.1
@@ FIND
SB-38, SB-42
@@ NEW
, SB-46 (the candle and tick source of the managers: P3-S013; the only non-test `subscribe()` caller is OP L3404) (added at check: AU3 check B, STUDY 5.1; RESOLUTION 4)
@@ END

@@ OP
target: STUDY 5.2
ref: AU3 check B, STUDY 5.2; RESOLUTION 4
kind: ADD
pos: after
scope: G STUDY 5.2
@@ FIND
SB-05 to SB-21, SB-36 to SB-40
@@ NEW
, SB-44 (non-finite values in the trail, P3-S035) (added at check: AU3 check B, STUDY 5.2; RESOLUTION 4)
@@ END

@@ OP
target: STUDY 5.4
ref: AU3 check B, STUDY 5.4; RESOLUTION 4
kind: ADD
pos: after
scope: G STUDY 5.4
@@ FIND
SB-41, SB-43
@@ NEW
, SB-45 (SBM's pass on the tick thread, P3-S101, P3-S102, P3-S106) (added at check: AU3 check B, STUDY 5.4; RESOLUTION 4)
@@ END

@@ OP
target: STUDY 5.8
ref: AU3 check B, STUDY 5.8; RESOLUTION 4
kind: ADD
pos: after
scope: G STUDY 5.8
@@ FIND
SB-18, SB-25
@@ NEW
, SB-44 (C11 precision and invalid values), SB-45 (threads, locks, errors) (added at check: AU3 check B, STUDY 5.8; RESOLUTION 4)
@@ END

@@ OP
target: statements line
ref: AU3 check B, statements line (123); RESOLUTION 4, 6 (AU3)
kind: ADD
pos: after
scope: G P3-S001..P3-S118
@@ FIND
the observations listed in section 11
@@ NEW
; 16 statements are cited by no record or range (P3-M02, P3-M03, P3-S013, P3-S015, P3-S016, P3-S027, P3-S035, P3-S048, P3-S056, P3-S060, P3-S093, P3-S099, P3-S101, P3-S102, P3-S104, P3-S106): covered in substance by existing records for P3-M03 (SB-08), P3-S015 (SB-03, SB-04), P3-S027, P3-S048 and P3-S099 (SB-08), P3-S060 (SB-22, SB-24), P3-S093 (SB-29), P3-S104 (pointer only) and P3-S016 (stored `qty` and `initial_sl` read by no STM logic: FACT, no record needed); now covered for P3-M02 (SB-06, SB-36), P3-S056 (SB-24), P3-S035 (SB-44), P3-S101, P3-S102, P3-S106 (SB-45) and P3-S013 (SB-46) (added at check: AU3 check B, statements line; RESOLUTION 4, 6 (AU3))
@@ END

@@ OP
target: section 1.3 (configuration by key)
ref: AU3 check D.1, configuration by key; RESOLUTION 6 (AU3)
kind: ADD
pos: after
scope: sec:1.3
@@ FIND
SYS L642 and CL L1687 against main.py L2979
@@ NEW
; missed and added at check: SCH L304-L311 (trail updates described as new SL orders with `superseded_by`, a cancel-replace design stale against ST1 and P8_P13: AU3C-IS-013); EM L22-L23 ("Consumer: core/effect_telemetry (Phase B — NOT YET BUILT ...)", stale: core/effect_telemetry.py exists and STM L58 imports it: AU3C-IS-014); EM L188 `effect_point` "orders/smart_tgt_manager.py:588" and the EM L190 reason "order_placer.py:949" (stale line numbers: STM L596, OP L961); the key `capital.emergency_exit_buffer_pct` (SYS L206; CL L351, L374-L379: AU3C-IS-018), which SBM's constructor parameter (SBM L51) mirrors but which nothing passes to SBM (added at check: AU3 check D.1; RESOLUTION 6 (AU3))
@@ END

@@ OP
target: section 1.3 (documents)
ref: AU3 check D.1 and D.3, documents and legacy technical records; RESOLUTION 2.2, 6 (AU3)
kind: ADD
pos: after
scope: sec:1.3
@@ FIND
AU3-IS-033 to AU3-IS-036
@@ NEW
; missed and added at check: AU3C-IS-001 to AU3C-IS-011, AU3C-IS-016, AU3C-IS-017 (the locked design decisions P8_P13, G6 and G5b in docs/locked_decisions.yaml; the v2 design specification's warm and crash start, W.7 and R.6; the STM build specification module_32, ST1 to ST15 and its test list; the 24-Jul exits closure recorded as "Agreed by Rama + ChatGPT"; the 24-Jul trailing-stop and modify-path investigations; the D4 exit-policy decision record, OPEN, 19-Jul; the 25-Jul tick-feed decision; the 01-Aug effect-verification contract; the 01-Aug integrity-audit open question OQ-P4-2; the FIX-181 commit dates; all HISTORICAL) (added at check: AU3 check D.1, D.3; RESOLUTION 2.2, 6 (AU3))
@@ END

@@ OP
target: section 1.3 (comments and docstrings)
ref: AU3 check D.1, comments and docstrings; RESOLUTION 6 (AU3)
kind: ADD
pos: after
scope: sec:1.3
@@ FIND
SBM L13, L16, L18 against the code; OP L2221; OP L21
@@ NEW
; missed and added at check: STM L118-L120 and L593-L595 (the effect-telemetry tripwire comments, which state that STM is "Starved today (protocol never assigned)" and that any modify is "the dormancy tripwire": AU3C-IS-012); STM L210-L213 (the `stop` docstring "wait=True with a short timeout so any in-flight broker modify completes") against L219 `shutdown(wait=False, cancel_futures=True)` (AU3C-IS-015) (added at check: AU3 check D.1; RESOLUTION 6 (AU3))
@@ END

@@ OP
target: section 1.3 (tests)
ref: AU3 check D.1, tests; RESOLUTION 6 (AU3)
kind: ADD
pos: after
scope: sec:1.3
@@ FIND
or concurrent modifies of one trade (SB-08)
@@ NEW
; added at check: the module_32 test list (a build specification's list, not a test file) states expectations the code does not meet (concurrent modifies "serialized correctly (RLock)" L317-L318; "flag trade, do not retry indefinitely" L326-L327; "trade flagged for reconciler" L304-L305): AU3C-IS-004, part (added at check: AU3 check D.1; RESOLUTION 6 (AU3))
@@ END

@@ OP
target: section 1.3 (Rama's recorded intent)
ref: AU3 check D.1 and D.3, Rama's recorded intent; RESOLUTION 2.2, 6 (AU3)
kind: CORRECT
scope: sec:1.3
@@ FIND
no recorded Rama intent on the behaviour of STM, BEM or SBM
@@ NEW
no recorded Rama intent on the behaviour of STM, BEM or SBM in the project registers; legacy documents record a dated Rama decision on the exits (24-Jul-2026, AU3C-IS-005), the 25-Jul tick-feed decision (AU3C-IS-009) and open Rama questions (D4, AU3C-IS-007; OQ-P4-2, AU3C-IS-011), HISTORICAL accounts of decisions
@@ END

@@ OP
target: section 5, A01
ref: AU3 check F.1, A01 (if accepted); RESOLUTION 4
kind: ADD
pos: after
scope: sec:5
@@ FIND
the start-up guard's call site L3436-L3443 (SB-30, cross-reference only)
@@ NEW
; the tick dispatcher's wiring, main.py L2964-L2969 (SB-45), and no boot subscription of an open position's token (SB-46) (added at check: AU3 check F.1, A01 (if accepted); RESOLUTION 4)
@@ END

@@ OP
target: section 5, A02
ref: AU3 check F.1, A02; AU3 check G point 9; RESOLUTION 6 (AU3)
kind: ADD
pos: after
scope: sec:5
@@ FIND
config_auditor finding A4 (SB-30, cross-reference only)
@@ NEW
; SB-40's SBM buffer key `capital.emergency_exit_buffer_pct` (SYS L206; CL L351, L374-L379; not passed to SBM); the registry file `config/expected_managers.yaml`, which the index's path rule gives to A02 (index L66, "`config/` (all YAML and CSV, except `config/cron_registry.yaml`)"), cross-reference only (added at check: AU3 check F.1, A02; RESOLUTION 6 (AU3))
@@ END

@@ OP
target: section 5, A05
ref: AU3 check F.1, A05 (if accepted); RESOLUTION 4
kind: ADD
pos: after
scope: sec:5
@@ FIND
BEM's unfiltered candle callback (SB-22)
@@ NEW
; the hollow-tick filter, data/live_feed.py L580, which passes NaN and infinity (SB-44); the consumer thread and its queue (SB-45); the subscription (SB-46) (added at check: AU3 check F.1, A05 (if accepted); RESOLUTION 4)
@@ END

@@ OP
target: section 5, A10
ref: AU3 check F.1, A10 (if accepted); RESOLUTION 4
kind: ADD
pos: after
scope: sec:5
@@ FIND
FH-38 cited only (SB-11)
@@ NEW
; the fill price as STM's entry, interface (SB-44); the registration site subscribes nothing, interface (SB-46) (added at check: AU3 check F.1, A10 (if accepted); RESOLUTION 4)
@@ END

@@ OP
target: section 5, A12
ref: AU3 check F.1, A12; RESOLUTION 6 (AU3)
kind: ADD
pos: after
scope: sec:5
@@ FIND
eod_cleanup step 3 and the `smart_tgt_state` rows (SB-13, SB-15)
@@ NEW
 (scripts/eod_cleanup.py, whose step 3 this is, is A12's by the index, Appendix A L311; see the A19 row) (added at check: AU3 check F.1, A12; RESOLUTION 6 (AU3))
@@ END

@@ OP
target: section 5, A13
ref: AU3 check F.1, A13 (if accepted); RESOLUTION 4
kind: ADD
pos: after
scope: sec:5
@@ FIND
the managers read no kill-switch state (SB-30)
@@ NEW
; the queue-full soft kill as a consequence, interface (SB-45) (added at check: AU3 check F.1, A13 (if accepted); RESOLUTION 4)
@@ END

@@ OP
target: section 5, A14
ref: AU3 check F.1, A14 (if accepted); RESOLUTION 4
kind: ADD
pos: after
scope: sec:5
@@ FIND
SBM's alert severity and timing (SB-27); cross-reference only
@@ NEW
; the send's duration under SBM's lock (SB-45) (added at check: AU3 check F.1, A14 (if accepted); RESOLUTION 4)
@@ END

@@ OP
target: section 5, A15
ref: AU3 check F.1, A15; AU3 check G point 9; RESOLUTION 6 (AU3)
kind: CORRECT
scope: sec:5
@@ FIND
the expected-managers registry entries for the three classes, read by core/effect_telemetry.py (SB-03, SB-04; cross-reference only; the topic of the registry's reader is an open point, section 12)
@@ NEW
the expected-managers registry's consumer core/effect_telemetry.py (A15, index L183) and the registry file config/expected_managers.yaml (A02, by the index's path rule, index L66) (SB-03, SB-04; cross-reference only)
@@ END

@@ OP
target: section 5, A19
ref: AU3 check F.1, A19; AU3 check G point 9; RESOLUTION 6 (AU3)
kind: CORRECT
scope: sec:5
@@ FIND
scripts/eod_cleanup.py step 3 (SB-15, cross-reference only)
@@ NEW
none (scripts/eod_cleanup.py is A12's by the index, L311, not A19's, whose subject is testing, L224-L228; its step 3 is in the A12 row)
@@ END

@@ OP
target: section 5, AU7
ref: AU3 check F.1, AU7 (if accepted); RESOLUTION 4
kind: ADD
pos: after
scope: sec:5
@@ FIND
SBM's unlocked LTP cache (SB-43)
@@ NEW
; precision and invalid values (SB-44); a lock held on a shared thread (SB-45) (added at check: AU3 check F.1, AU7 (if accepted); RESOLUTION 4)
@@ END

@@ OP
target: section 6 totals (6.1 heading)
ref: RESOLUTION 13; recomputed at assembly
kind: CORRECT
mark: none
scope: sec:6
@@ FIND
### 6.1 Records by result (43 records, SB-01 to SB-43)
@@ NEW
### 6.1 Records by result (46 records: SB-01 to SB-46; no ID reused or renumbered; counted by tools/counts.py over the assembled section 7) (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «(43 records, SB-01 to SB-43)»)
@@ END

@@ OP
target: section 6 totals (6.1 table)
ref: AU3 check F.2, 6.1; RESOLUTION 2.2, 4, 13; recomputed at assembly
kind: CORRECT
mark: none
scope: sec:6
@@ FIND
| ISSUE | 18 | SB-01, SB-02, SB-05, SB-08, SB-09, SB-10, SB-11 (static; its broker part UNKNOWN, SB-31), SB-12, SB-13, SB-15, SB-16, SB-17, SB-19, SB-21, SB-22, SB-23, SB-25, SB-26 |
| ISSUE with a MATCH part (or parts) | 12 | SB-03, SB-04, SB-06, SB-07, SB-14, SB-18, SB-20, SB-24, SB-27, SB-28, SB-29, SB-30 |
| of which a MATCH part is "MATCH with a recorded conflict" | 3 | SB-03 (BEM absent: the later registry and PATHS.md replace BEM's usage text), SB-04 (SBM absent: the later registry replaces the docstring's wiring), SB-27 (the marketable LIMIT: FIX-181 replaces "MARKET") |
| UNKNOWN / NOT ESTABLISHED | 3 | SB-31 (A11-U-12), SB-32 (A11-U-13), SB-33 (P3-S115, P3-S118; R-07 kept) |
| MATCH | 10 | SB-34 to SB-43 |
| Total | 43 | ISSUE 30 + UNKNOWN 3 + MATCH 10 |
@@ NEW
| ISSUE | 19 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «18») | SB-01, SB-04 (its MATCH part became an ISSUE part at check: AU3 check A, SB-04), SB-05, SB-08, SB-09, SB-10, SB-11 (static; its broker part UNKNOWN, SB-31), SB-12, SB-13, SB-15, SB-16, SB-17, SB-21, SB-22, SB-23, SB-25, SB-26, SB-44, SB-45 (added at check: AU3 check C, proposed SB-44 and proposed SB-45; RESOLUTION 4) (corrected at resolution: AU3 check F.2, 6.1; RESOLUTION 2.2, 13; recomputed at assembly; draft wording: «SB-01, SB-02, SB-05, SB-08, SB-09, SB-10, SB-11 (static; its broker part UNKNOWN, SB-31), SB-12, SB-13, SB-15, SB-16, SB-17, SB-19, SB-21, SB-22, SB-23, SB-25, SB-26»: SB-02 moved to MATCH, SB-19 gained a MATCH part) |
| ISSUE with a MATCH part (or parts) | 12 | SB-03, SB-06, SB-07, SB-14, SB-18, SB-19 (gained a MATCH part at check: AU3 check A, SB-19), SB-20, SB-24, SB-27, SB-28, SB-29, SB-30 (corrected at resolution: AU3 check F.2, 6.1; RESOLUTION 13; recomputed at assembly; draft wording: «SB-03, SB-04, SB-06, SB-07, SB-14, SB-18, SB-20, SB-24, SB-27, SB-28, SB-29, SB-30») |
| of which a MATCH part is "MATCH with a recorded conflict" | 3 | SB-03 (BEM absent: the 24-Jul closure, the registry reason and PATHS.md L408 replace BEM's usage text), SB-19 (the per-strategy values: CL L1675-L1679 "Per-strategy overrides are intentionally NOT supported here" replaces the schema's "from strategy.…" comments), SB-27 (the marketable LIMIT: FIX-181 replaces "MARKET") (corrected at resolution: AU3 check F.2, 6.1; RESOLUTION 13; recomputed at assembly; draft wording: «SB-03 (BEM absent: the later registry and PATHS.md replace BEM's usage text), SB-04 (SBM absent: the later registry replaces the docstring's wiring), SB-27 (the marketable LIMIT: FIX-181 replaces "MARKET")») |
| UNKNOWN / NOT ESTABLISHED | 3 | SB-31 (A11-U-12), SB-32 (A11-U-13), SB-33 (P3-S115, P3-S118; R-07 kept) |
| MATCH | 12 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «10») | SB-02 (MATCH with a recorded conflict, whole record; result changed at check: AU3 check A, SB-02; RESOLUTION 2.2), SB-34 to SB-43, SB-46 (MATCH with a recorded conflict; the alternative reading ISSUE recorded; added at check: AU3 check C, proposed SB-46; RESOLUTION 4) (draft wording: «SB-34 to SB-43») |
| Total | 46 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «43») | ISSUE 31 + UNKNOWN 3 + MATCH 12 (draft wording: «ISSUE 30 + UNKNOWN 3 + MATCH 10») |
@@ END

@@ OP
target: section 6 totals (6.1 UNKNOWN parts)
ref: AU3 check F.2, 6.1; RESOLUTION 4, 13; recomputed at assembly
kind: ADD
pos: after
scope: sec:6
@@ FIND
SB-23 (row multiplicity, R-07)
@@ NEW
, SB-44 (the input shape), SB-45 (the pass durations) (added at check: AU3 check F.2, 6.1; RESOLUTION 4, 13; recomputed at assembly)
@@ END

@@ OP
target: section 6 totals (6.2 considered)
ref: AU3 check F.2, 6.2; RESOLUTION 2.2, 4, 13; recomputed at assembly
kind: CORRECT
mark: none
scope: sec:6
@@ FIND
- Considered and not given (25 records): SB-02, SB-03, SB-04 (token-map part), SB-05, SB-06 ((a) fails), SB-07, SB-08,
  SB-09, SB-10, SB-11, SB-12, SB-13, SB-14, SB-15, SB-16, SB-17 ((a) fails), SB-22, SB-23, SB-24, SB-25, SB-26, SB-27,
  SB-28, SB-29, SB-30.
- Of these, condition (d) contested: 7 (SB-02, SB-05, SB-07, SB-10, SB-15, SB-24, SB-27); (d) holds but (c) fails: 5
  (SB-12, SB-16, SB-22, SB-26, SB-28); (d) fails: 3 (SB-03, SB-04, SB-25).
@@ NEW
- Considered and not given (26 records) (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «(25 records)»): SB-03, SB-04 (token-map part), SB-05, SB-06 ((a) fails), SB-07, SB-08, SB-09, SB-10, SB-11, SB-12, SB-13, SB-14, SB-15, SB-16, SB-17 ((a) fails), SB-22, SB-23, SB-24, SB-25, SB-26, SB-27, SB-28, SB-29, SB-30, SB-44 ((a) fails; (c) fails), SB-45 ((a) holds in part; (c) fails) (added at check: AU3 check C, proposed SB-44 and proposed SB-45; RESOLUTION 4). SB-02 leaves the list: MATCH with a recorded conflict, not applicable (result changed at check: AU3 check A, SB-02; RESOLUTION 2.2). SB-46: not applicable to its MATCH reading; under its alternative ISSUE reading (c) fails and (d) holds (added at check: AU3 check C, proposed SB-46; RESOLUTION 4). (corrected at resolution: AU3 check F.2, 6.2; RESOLUTION 13; recomputed at assembly; draft wording: «SB-02, SB-03, SB-04 (token-map part), SB-05, SB-06 ((a) fails), SB-07, SB-08, SB-09, SB-10, SB-11, SB-12, SB-13, SB-14, SB-15, SB-16, SB-17 ((a) fails), SB-22, SB-23, SB-24, SB-25, SB-26, SB-27, SB-28, SB-29, SB-30.»)
- Of these, condition (d) contested: 5 (SB-05, SB-10, SB-15, SB-24, SB-27); (d) holds but (c) fails: 7 (SB-04 token-map part, SB-07, SB-12, SB-16, SB-22, SB-26, SB-28); (d) fails: 2 (SB-03, SB-25). SB-12's (c) fails for the recovered-row case and is not established for the 0.0 quote (corrected at resolution: AU3 check F.2, 6.2; RESOLUTION 3.5, 13; recomputed at assembly; draft wording: «Of these, condition (d) contested: 7 (SB-02, SB-05, SB-07, SB-10, SB-15, SB-24, SB-27); (d) holds but (c) fails: 5 (SB-12, SB-16, SB-22, SB-26, SB-28); (d) fails: 3 (SB-03, SB-04, SB-25).»)
@@ END

@@ OP
target: section 6 totals (6.2 latent)
ref: AU3 check F.2, 6.2; RESOLUTION 4, 13; recomputed at assembly
kind: CORRECT
mark: resolution
scope: sec:6
@@ FIND
"Latent" (27 records: SB-01, SB-03 to SB-19, SB-22 to SB-30;
@@ NEW
"Latent" (29 records: SB-01, SB-03 to SB-19, SB-22 to SB-30, SB-44, SB-45 (added at check: AU3 check C, proposed SB-44 and proposed SB-45; RESOLUTION 4: the case needs a registered trade with subscribed candles and a non-finite price, or a constructed and wired SBM);
@@ END

@@ OP
target: section 6 totals (6.2 none at the committed wiring)
ref: AU3 check C, proposed SB-46; RESOLUTION 4, 13; recomputed at assembly
kind: ADD
pos: after
scope: sec:6
@@ FIND
(SB-03, SB-04, SB-18, SB-19, SB-20
@@ NEW
, SB-46 (under either reading; added at check: AU3 check C, proposed SB-46; RESOLUTION 4, 13; recomputed at assembly)
@@ END

@@ OP
target: section 7, item 3
ref: AU3 check F.3, item 3; RESOLUTION 6 (AU3)
kind: ADD
pos: after
scope: sec:7
@@ FIND
the committed values are FACT about the files only.
@@ NEW
 Added at check: whether any open position's token is subscribed in production (the candle-driven paths need it; SB-33 as narrowed, SB-46) (added at check: AU3 check F.3, item 3; RESOLUTION 6 (AU3)).
@@ END

@@ OP
target: section 7, item 4
ref: AU3 check F.3, item 4; RESOLUTION 6 (AU3)
kind: ADD
pos: after
scope: sec:7
@@ FIND
(A05, A04, A10), not on the A11 code.
@@ NEW
 Added at check: NaN or infinite prices in ticks or fill prices (not only tick sizes in the instrument cache), which STM's trail does not guard (SB-33 as corrected; SB-44) (added at check: AU3 check F.3, item 4; RESOLUTION 6 (AU3)).
@@ END

@@ OP
target: section 7, item 5
ref: AU3 check F.3, item 5 (if accepted); RESOLUTION 4
kind: ADD
pos: after
scope: sec:7
@@ FIND
is not decidable statically.
@@ NEW
 SBM's pass durations (SB-45) join this item (added at check: AU3 check F.3, item 5 (if accepted); RESOLUTION 4).
@@ END

@@ OP
target: section 8, Q2
ref: AU3 check F.4, Q2; RESOLUTION 2.2, 9.2
kind: CORRECT
scope: sec:8
@@ FIND
On the committed set-up no trade ever reaches the smart-target trail, because every entry is placed as a
  LIMIT_TRIPLE order and only cover-order trades are trailed. Was stop trailing meant to be working on the live system
  at this baseline, or was it meant to stay unused for now?
@@ NEW
(a confirmation question only, now that SB-02 is MATCH with a recorded conflict) A record of 24 July 2026 says the exits work, including the trailing stop and the breakeven manager, was closed and agreed by Rama, and a record of 25 July says the live price feed was left off on purpose. Is that still the intended state at this baseline?
@@ END

@@ OP
target: section 8, Q3
ref: AU3 check F.4, Q3; AU3 check H.4-3; RESOLUTION 6 (AU3), 9.2
kind: CORRECT
scope: sec:8
@@ FIND
The breakeven manager and the backup stop-loss breach monitor are in the code but nothing starts them, and a
  later internal list marks both as expected to be absent. Were either of them meant to run, now or later?
@@ NEW
(split at check) Q3a (SB-03, the breakeven manager): the same confirmation as Q2: the breakeven manager is named in the 24 July 2026 closure of the exits work, and its entry in the expected-managers list gives the reason "exits thread CLOSED". Is that still the intended state at this baseline? Q3b (SB-04, SB-32, the backup stop-loss breach monitor): the question stays open: the monitor is in the code but nothing starts it; its only record is a finding (IA-P4-01b), and its wire-or-delete question (OQ-P4-2) was recorded on 1 August 2026 as open and Rama's. Was it meant to run, now or later?
@@ END

@@ OP
target: section 8, Q5 and the added SB-46 question
ref: AU3 check F.4, Q5; RESOLUTION 6 (AU3), 9.2
kind: CORRECT
mark: none
scope: sec:8
@@ FIND
Each strategy file sets its own smart-target values and on or off switch, but the system uses one
  system-wide setting for all strategies. Were the per-strategy values meant to apply?
@@ NEW
Each strategy file sets its own smart-target on or off switch (`smart_tgt_enabled`), but the system uses one system-wide setting for all strategies. Was the per-strategy switch meant to apply? (The per-strategy values are named and set aside by core/config_loader.py L1675-L1679: SB-19's MATCH part.) (corrected at check: AU3 check F.4, Q5; RESOLUTION 6 (AU3)) Draft wording: «Each strategy file sets its own smart-target values and on or off switch, but the system uses one system-wide setting for all strategies. Were the per-strategy values meant to apply?»
- Q6 (SB-46): A record of 25 July 2026 (docs/SYSTEM_MAP.md L82) says that the live tick-to-candle feed was left dormant on purpose ("THIS IS A DECISION"), but the lines read do not say who made that decision. Was that decision Rama's, and is it still the intended state at this baseline? (a confirmation question only; corrected at resolution: RESOLUTION 9.2, question added)
@@ END

@@ OP
target: section 9 (Rama's recorded intent)
ref: AU3 check D.1 and D.3; RESOLUTION 6 (AU3)
kind: ADD
pos: after
scope: sec:9
@@ FIND
No recorded Rama intent bears on the three classes (1.3).
@@ NEW
 (Added at check: this holds for the project registers only; legacy documents record dated Rama decisions and open Rama questions, HISTORICAL accounts: AU3C-IS-005, AU3C-IS-007, AU3C-IS-009, AU3C-IS-011; see 1.3.) (added at check: AU3 check D.1, D.3; RESOLUTION 6 (AU3))
@@ END

@@ OP
target: section 9, AU3-IS-032
ref: AU3 check D.3 and F.5, AU3-IS-032; RESOLUTION 2.2, 6 (AU3)
kind: ADD
pos: after
scope: AU3-IS-032
@@ FIND
sl_breach_monitor "state: expected-absent", "zero importers repo-wide (IA-P4-01b)"
@@ NEW
 (noted at check: quoted correctly, but the line references inside the quoted reason, "order_placer.py:949", and EM L188 ":588" are stale at 970aabf (OP L961; STM L596), and EM L22-L23 is stale (AU3C-IS-014); the registry is not "a telemetry expectation" only: the frozen contract (AU3C-IS-010, L204-L206) shows that its `reason:` encodes either a decision or a registered finding, so the STM and BEM reasons ("exits thread CLOSED") point to the 24-Jul decision (AU3C-IS-005) and the SBM reason only to a finding) (added at check: AU3 check D.3; RESOLUTION 2.2, 6 (AU3))
@@ END

@@ OP
target: section 9 (sources added at the check)
ref: AU3 check D.2, D.3, D.4 and F.5; RESOLUTION 6 (AU3)
kind: ADD
pos: after
scope: AU3-IS-048
@@ FIND
do NOT send-and-let-broker-reject." | SB-05, SB-06 |
@@ NEW


Sources added at the check (AU3 check, sections D.2 and D.4; HISTORICAL legacy texts; their words are in the intent-sources file; each is listed with the records it bears on, and where a record's verdict was CONFIRMED its text is unchanged): AU3C-IS-001 (SB-02, SB-11, SB-31), AU3C-IS-002 (SB-07, SB-38), AU3C-IS-003 (SB-12), AU3C-IS-004 (SB-05, SB-07, SB-08, SB-12, SB-16, SB-38), AU3C-IS-005 (SB-02, SB-03, SB-04), AU3C-IS-006 (SB-02, SB-03), AU3C-IS-007 (SB-02, SB-03), AU3C-IS-008 (SB-03), AU3C-IS-009 (SB-02, SB-03, SB-04, SB-46), AU3C-IS-010 (SB-02, SB-03, SB-04), AU3C-IS-011 (SB-04), AU3C-IS-012 (SB-02, SB-11), AU3C-IS-013 (SB-11, SB-37), AU3C-IS-014 (SB-04), AU3C-IS-015 (SB-08), AU3C-IS-016 (SB-27), AU3C-IS-017 (SB-02, SB-13, SB-46), AU3C-IS-018 (SB-27, SB-40), AU3C-IS-019 (SB-44, SB-45, SB-46). Notes on cited sources (AU3 check D.3; no misquote found): AU3-IS-005 and AU3-IS-037 cite the locked decision P8_P13 by name only (the decision itself is AU3C-IS-001); AU3-IS-011 and AU3-IS-043 do not cite the governing decision G6 (AU3C-IS-002), which A05 CA-11 cites; AU3-IS-010's "G5b-style check" borrows the reconciler's decision G5b (AU3C-IS-003), not mischaracterised. (added at check: AU3 check D.2, D.3, D.4, F.5; RESOLUTION 6 (AU3))
@@ END
