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
