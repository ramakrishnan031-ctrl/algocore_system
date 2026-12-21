| # | Topic | Item | Original classification; status | Finding (short) | A12 side | Disp. |
|---|---|---|---|---|---|---|
| 1 | A01 | C11 | ISSUE; AGREED in part | Market-open, holiday, time, token and path rules are repeated with different rules. | EM-S001, SN-S058 | A |
| 2 | A01 | C13 | ISSUE; AGREED | Workers start before the last checks and the reconciliation. | RC-S003, EM-S065 | A |
| 3 | A01 | C14 | ISSUE; AGREED | The stop-signal handlers are set only after 7 to 12 threads have started; no failed start runs … | EM-S012, EM-S036, RC-S003 | A |
| 4 | A01 | C15 | ISSUE; AGREED | The late start-up steps are unguarded; a failure there leaves the workers and the webhook … | RC-S003, EM-S065 | A |
| 5 | A01 | C16 | ISSUE (with a MATCH part); AGREED | The "boot order" flag is set even when the reconciliation failed. | RC-S003, RC-S005 | A |
| 6 | A01 | C19 | ISSUE; AGREED | Several workers have no stop method; servers and pools are never stopped; no thread is waited … | EM-S012, EM-S036, RC-S003 | A |
| 7 | A01 | C23 | ISSUE; AGREED | Fixed 14:45 and 09:15 times; the warning lists delivery positions and omits part-filled trades. | EM-S045, EM-S048 | A |
| 8 | A01 | C23 (e) and (g) | ISSUE; AGREED | Fixed 14:45 and 09:15 times; the warning lists delivery positions and omits part-filled trades. | EM-S045, EM-S048 | A |
| 9 | A01 | C35 | ISSUE; AGREED in part | Special sessions: not traded on weekends or evenings; also, a malformed special-session entry … | EM-S038 | A |
| 10 | A01 | C41 | ISSUE; AGREED | No kill check after the second reconciliation. | RC-S003 | A |
| 11 | A01 | B-36 | ISSUE; AGREED | The market-calendar search is capped at 30 days, against its specification's 10. | EM-S038 | A |
| 12 | A01 | W-15 | AUDIT row (no AFR finding) | 10 EOD / The EOD scheduler thread against MAIN14 | EM-S036, EM-S038 | R |
| 13 | A01 | M-11 | ISSUE; AGREED | One event type carries four different meanings (its handler's part is A09's). | RC-S043 | R |
| 14 | A01 | M-12 | ISSUE; AGREED | Several event descriptions do not match the code that sends them. | RC-S043, EM-S041 | A |
| 15 | A01 | M-16 | ISSUE; AGREED | Conflicting statements on the broker's order-tag length; recovery relies on a 16-character tag. | RC-S050, RC-S064 | A |
| 16 | A01 | M-19 | ISSUE; AGREED | Thirteen error types are defined outside the central error module. | EM-S008 | A |
| 17 | A01 | M-20 | ISSUE; AGREED | Several error types are never raised. | — | A |
| 18 | A01 | M-24 | ISSUE; AGREED | Two specific errors (a database migration error and an MIS square-off configuration error) … | EM-S008, EM-S010 | R |
| 19 | A01 | M-28 | ISSUE; AGREED | Unknown product types fall back to "INTRADAY", "" or nothing, depending on the place. | RC-S015, RC-S019, RC-S050 | R |
| 20 | A01 | M-39 | ISSUE; AGREED | Different programs read and choose accounts differently (latent). | SN-S010, SN-S052 | R |
| 21 | A02 | L-02 | ISSUE; AGREED | The MIS timing check at load uses the literal poll interval 5 | EM-S008, EM-S010 | R |
| 22 | A02 | L-06 | ISSUE; AGREED | The MIS timing defaults are the values the 03-Sep change replaced | EM-S001, EM-S008 | A |
| 23 | A02 | V-09 | ISSUE; AGREED | G1 measures the entry window against the end-of-day backstop, not the primary MIS square-off | EM-S004 | R |
| 24 | A02 | T-05 | ISSUE; AGREED | S9 "Strategies loaded ONCE at startup" against repeated loads | — | C |
| 25 | A02 | F-11 | ISSUE; AGREED | `main.py --config` overrides the configuration directory only for some readers | SN-S011, SN-S051 | A |
| 26 | A02 | F-14 | ISSUE; AGREED | `.env.example`, the template for `.env`, omits 20 names that the code reads, among them names … | SN-S002, SN-S010, SN-S040 | A |
| 27 | A02 | K-06 | ISSUE; AGREED | Broker product codes compared as literals beside `product_map` | EM-S018, EM-S048, RC-S015 | R |
| 28 | A02 | K-07 | ISSUE; AGREED in part | `emergency_exit_buffer_pct` and `sl_limit_offset_pct` bypassed by constants | EM-S061, RC-S055 | R |
| 29 | A02 | K-12 | ISSUE; AGREED | Consumer-side floors and fallbacks replace values that the loader accepts | — | A |
| 30 | A02 | K-14 | ISSUE; AGREED | `eod_squareoff.auto_resume_kill_switch` has no consumer | EM-S047 | R |
| 31 | A02 | K-21 | ISSUE; AGREED | The `_pct` suffix means a fraction in some keys and a percentage in others | EM-S002, SN-S090 | R |
| 32 | A03 | D-09 | ISSUE; AGREED | A script run with `--db` records its heartbeat to the default relative path, not to that … | SN-S004 | A |
| 33 | A03 | D-14 | ISSUE; AGREED | The EOD TRUNCATE checkpoint: the FIX-088 guard cannot activate, a block can hold its thread … | EM-S041 | A |
| 34 | A03 | H-06 | ISSUE; AGREED | `eod_verification.status`: PENDING is written, the schema comment and a later store docstring … | SN-S032 | R |
| 35 | A03 | H-07 | ISSUE; AGREED | `pnl_reconciliation.status`: VARIANCE is written outside the comment-listed set | SN-S056 | R |
| 36 | A03 | H-10 | ISSUE; AGREED | Comments, banners and defaults that differ from the DDL or from what the writers do | SN-S015, SN-S032, SN-S056 | A |
| 37 | A03 | H-13 | ISSUE; AGREED | `position_reconciliation` has no uniqueness per date and symbol; re-runs append, and two … | SN-S016 | R |
| 38 | A03 | H-17 | ISSUE; AGREED | Tables written but never read in non-test code | SN-S100 | A |
| 39 | A03 | P-01 | ISSUE; AGREED | `update_eod_squareoff_log_complete` does not signal a missing row, so the documented fallback … | EM-S041 | A |
| 40 | A03 | P-05 | ISSUE; AGREED | The TGT-retry flag writes have no status predicate and move `updated_at`, which the … | RC-S026 to RC-S028 | R |
| 41 | A03 | P-06 | ISSUE; AGREED | Order terminal and open sets differ from the order state machine's | RC-S067, SN-S021, SN-S030 | A |
| 42 | A03 | P-08 | UNKNOWN / NOT ESTABLISHED; UNKNOWN / NOT ESTABLISHED (no treatment) | UNKNOWN: `fail_recovery_trade` excludes PENDING_FILL while the recovery states and the other … | RC-S064 | A |
| 43 | A03 | P-11 | ISSUE; AGREED | Callers combine separately committed range calls; a stop between them leaves partial state, in … | RC-S011 to RC-S020 | A |
| 44 | A03 | P-28 | AUDIT row (no AFR finding) | Reservation lookup / EOD11 (`docs/locked_decisions.yaml` L1530 to L1543, 2026-04-17): "the … | RC-S019 | A |
| 45 | A03 | P-39 | AUDIT row (no AFR finding) | Orphan read for CHECK6 (FIX-B) / `reservation_id` added for the orphan auto-close release … | RC-S044 to RC-S046 | R |
| 46 | A03 | Q-05 | ISSUE; AGREED | `pnl_reconciliation` has two writers with different vocabularies; the later write replaces the … | SN-S042, SN-S056 | R |
| 47 | A03 | Q-14 | ISSUE; AGREED | Date filters and time stamps: eight `DATE()` filters against the store's own M-K1 rule, … | SN-S013, SN-S030 | A |
| 48 | A03 | Q-48 | AUDIT row (no AFR finding) | SL reconciliation stamp / FIX-129 Item 26: stamp OK when the SL is live, SL_MISSING before … | RC-S048 | R |
| 49 | A03 | Q-49 | AUDIT row (no AFR finding) | Closed P&L for a date / M-K1: CLOSED and CLOSED_MANUAL; date of `COALESCE(exit_time, … | SN-S041 | R |
| 50 | A03 | Q-50 | AUDIT row (no AFR finding) | EOD verdict upsert and status read / "INSERT OR REPLACE so a same-day re-run overwrites ... … | SN-S056, SN-S059 | R |
| 51 | A03 | R-02 | ISSUE; AGREED | Raw `trades` status writes without a from-state predicate: the trigger stops only terminal … | RC-S045 | A |
| 52 | A03 | R-03 | ISSUE; AGREED | `orders` CANCELLED writes without a terminal guard, beside guarded writes for the same … | SN-S021, RC-S067 | R |
| 53 | A03 | R-05 | ISSUE; AGREED | EOD broker-first sequences record a database failure after a successful broker action in three … | EM-S056, EM-S062 | R |
| 54 | A03 | R-06 | ISSUE; AGREED | The EOD CO-cancel marker row: a synthetic `order_id`, and status OPEN that nothing but the … | EM-S053, EM-S054 | R |
| 55 | A03 | R-07 | ISSUE; AGREED | Reconciler check 6 marks a trade FAILED without a from-state predicate and releases its … | RC-S045, RC-S046 | R |
| 56 | A03 | R-09 | ISSUE; AGREED | Order and trade status sets are copied as literals in the runtime raw SQL and differ between … | RC-S067, SN-S021, SN-S030, SN-S053 | A |
| 57 | A03 | U-01 | ISSUE; AGREED | `check_vm_state.py`: "read-only diagnostics only", but two modes mass-update `trades` and … | — | C |
| 58 | A03 | U-05 | ISSUE; AGREED | Order and trade status sets in this part's scripts differ from each other and from the … | SN-S013, SN-S021, SN-S030 | R |
| 59 | A03 | U-06 | ISSUE; AGREED | `eod_cleanup.py` step 3 deletes `smart_tgt_state` rows of trades that are not terminal | SN-S022 | R |
| 60 | A03 | U-20 | ISSUE; AGREED | W8 backfill: the undo receipt is written only after all per-row commits | SN-S071 | R |
| 61 | A03 | U-21 | ISSUE; AGREED | W8 backfill: `--revert-file` writes without `--commit` | SN-S071 | R |
| 62 | A03 | U-22 | ISSUE; AGREED | `eod_broker_reconcile.py`: two upserts in separate transactions; `persist` and `close` … | SN-S056, SN-S062 | A |
| 63 | A03 | U-23 | ISSUE; AGREED | `reconcile_positions.py`: a broker-fetch failure is not persisted although the schema provides … | SN-S015, SN-S016 | R |
| 64 | A03 | E-09 | ISSUE; AGREED | The MIS blocklist counts a learned block as persisted even when the persist failed | EM-S072 | R |
| 65 | A03 | J-30 | AUDIT row (no AFR finding) | Backup retention categories and counts / keep 20 `pre_*`, 14 daily main, 14 daily analytics, … | SN-S071 | R |
| 66 | A04 | CL-12 | ISSUE; AGREED | The eleven script clients choose the account and its credentials by at least eight different … | SN-S010, SN-S040, SN-S052 | R |
| 67 | A04 | CL-17 | ISSUE; AGREED | No broker-adapter interface: the design's abstract `BrokerBase` was never built, and the … | SN-S012, SN-S053 | R |
| 68 | A04 | CL-29 | AUDIT row (no AFR finding) | The paper or live path, and so whether a client is built, in the three reconcile scripts … | — | C |
| 69 | A04 | AU-01 | ISSUE; AGREED | `load_token` and `is_token_valid` against their contract: a non-UTF-8 file raises, non-object … | SN-S010 | A |
| 70 | A04 | OA-08 | ISSUE; AGREED | `place_order` marks the internal order FAILED on every SDK exception, timeouts included, while … | EM-S056, RC-S050 | A |
| 71 | A04 | OA-14 | ISSUE; AGREED | Tags at the chokepoint: the adapter's comment gives a 20-character limit and says matching is … | EM-S027, RC-S050 | A |
| 72 | A04 | OA-16 | ISSUE; AGREED | The protection band is opt-in at the chokepoint: only the MIS auto-square-off sends one, and … | SN-S090 | R |
| 73 | A04 | OA-20 | ISSUE; AGREED | `cancel_order` and `modify_order` report a refusal, a timeout, a lost connection, a rejected … | EM-S059, RC-S014 | R |
| 74 | A04 | RD-04 | ISSUE; AGREED | Response parsing outside any `try`: raw Python exceptions, neither translated nor logged by … | RC-S008 | A |
| 75 | A04 | RD-05 | ISSUE; AGREED | `get_positions` turns a `None` or unexpected response, and five other list reads a `None` one, … | EM-S049, EM-S060 | A |
| 76 | A04 | RD-06 | ISSUE; AGREED | `get_margins` turns an unexpected response, or an absent field, into 0.0 with no marker | RC-S059 | A |
| 77 | A04 | RD-07 | ISSUE; AGREED | `get_open_orders` keeps `OPEN` and `TRIGGER PENDING` only, while its own docstring and its … | RC-S044 | R |
| 78 | A04 | RD-08 | UNKNOWN / NOT ESTABLISHED; UNKNOWN / NOT ESTABLISHED (no treatment) | UNKNOWN: the order of the broker's order-history and trades lists, on which "the last element … | RC-S016 | R |
| 79 | A04 | RD-09 | ISSUE; AGREED | A field present with the value `None`: three conventions across the reads (the string "None", … | — | A |
| 80 | A04 | RD-12 | ISSUE; AGREED | `get_quote`: an absent price becomes 0.0 while absent optional fields become `None`, and some … | EM-S051, RC-S055 | A |
| 81 | A04 | RD-22 | AUDIT row (no AFR finding) | `get_holdings`: translation and the carried-holdings design / docstring L968 to L971 … | SN-S095 | R |
| 82 | A04 | RD-31 | AUDIT row (no AFR finding) | `get_all_orders`: translation of the whole book with the tag / docstring L1926 to L1939 … | RC-S064 | R |
| 83 | A04 | CS-02 | ISSUE; AGREED | A reconcile cycle ends at the positions, check-6 or G3 margins read on any failure other than … | RC-S008 | R |
| 84 | A04 | CS-04 | ISSUE; AGREED | Two callers decide an order's state from substrings of the cancel or modify `reason` text, … | RC-S014, RC-S050 | R |
| 85 | A04 | CS-08 | ISSUE; AGREED | `main.py` builds the reconciler without the order placer, so the in-flight recovery (the only … | RC-S064 | R |
| 86 | A04 | CS-10 | ISSUE; AGREED | The marketable-exit price is built in two ways for one gesture: the kill switch leaves the … | EM-S061, RC-S036 | R |
| 87 | A04 | CS-26 | AUDIT row (no AFR finding) | Broker reads re-implemented outside the adapter (RD's handoff: the scripts and the pre-flight … | SN-S012, SN-S041, SN-S053 | R |
| 88 | A04 | RL-05 | ISSUE; AGREED | The historical closure: the `historical` bucket is the only one with no 429 freeze path, and … | — | C |
| 89 | A04 | RL-06 | ISSUE; AGREED | No request limit is shared across processes: nine script clients use no limiter, three scripts … | SN-S053 | A |
| 90 | A04 | MO-09 | ISSUE; AGREED | Rehydration's one-step bring-forward cannot reach OPEN, PARTIAL or TRIGGER_PENDING from … | RC-S071 | A |
| 91 | A04 | MO-11 | UNKNOWN / NOT ESTABLISHED; UNKNOWN / NOT ESTABLISHED (no treatment) | UNKNOWN: rehydration reloads rows of earlier days and synthetic rows (the EOD CO-cancel … | EM-S054, SN-S117 | R |
| 92 | A04 | MO-13 | ISSUE; AGREED | A failed or timed-out cancel is handled six different ways; on the two PARTIAL paths the order … | EM-S059, RC-S014 | A |
| 93 | A04 | MO-23 | ISSUE; AGREED | The state machine's texts: "Single source of truth" for a machine no component reads, "8" … | — | A |
| 94 | A04 | MO-25 | ISSUE; AGREED | Status vocabularies and sets across files: three vocabularies, four "broker open" sets with … | SN-S053, RC-S067 | R |
| 95 | A04 | PR-07 | ISSUE; AGREED | While `force_intraday_only` is on, `place_order` coerces every intent other than the exact … | EM-S056, RC-S050 | A |
| 96 | A04 | PR-09 | ISSUE; AGREED | Variety and product are never checked against each other: a Cover Order entry is resolved to … | EM-S052, EM-S056 | R |
| 97 | A04 | PR-12 | ISSUE; AGREED | `cancel_co_bracket`'s docstring says a raising `cancel_order` reaches end of day's generic … | EM-S053 | R |
| 98 | A04 | PR-13 | ISSUE; AGREED | A symbol's broker position is derived by at least four rules: the helper sums every row, end … | RC-S007, EM-S049, SN-S012 | R |
| 99 | A04 | CG-05 | ISSUE; AGREED | Every round trip is costed as a BUY at the entry and a SELL at the exit, so for a SHORT trade … | RC-S016 | A |
| 100 | A04 | CG-06 | ISSUE; AGREED | One calculator, three sources for its `product`: the normal exit path derives it from the … | — | A |
| 101 | A04 | CG-07 | ISSUE; AGREED | The fail-open zero: a costing failure books `charges = 0.0` and a gross `pnl_delta`, as E4's … | — | A |
| 102 | A04 | CG-08 | ISSUE; AGREED | CHECK4 costs each partly closed slice as a full round trip, so the entry order's leg and its … | RC-S038, RC-S039 | A |
| 103 | A04 | CG-12 | ISSUE; AGREED | Tick rounding exists twice (the slippage module's helpers and … | EM-S061 | A |
| 104 | A04 | CG-15 | UNKNOWN / NOT ESTABLISHED; UNKNOWN / NOT ESTABLISHED (no treatment) | UNKNOWN: in Live every stored charge is an estimate from configured rates (on CHECK1, CHECK4 … | RC-S016 | A |
| 105 | A05 | DC-09 | UNKNOWN / NOT ESTABLISHED; UNKNOWN / NOT ESTABLISHED (no treatment) | UNKNOWN: whether the daily fetch was meant to cover symbols whose signals ended in another … | — | C |
| 106 | A05 | XC-04 | ISSUE; AGREED | Symbol text, `NSE:<symbol>` quote keys and the 0.05 tick fallback are each handled separately … | EM-S051, EM-S061 | A |
| 107 | A06 | EV-04 | ISSUE; AGREED | Placement timeout: a failing kill-switch call or `TIMEOUT` write sends the reservation to the … | RC-S064 | A |
| 108 | A06 | EV-08 | ISSUE; AGREED | A stop leaves rows `PROCESSING`, `PASSED`, `RESERVED` or parked; only earlier-day `PROCESSING` … | SN-S020 | R |
| 109 | A06 | EV-21 | AUDIT row (no AFR finding) | Placement timeout, normal path (A04 CS-08's A06 side) / A-2 comment L1465 to L1477 (A-2 of … | RC-S064 | R |
| 110 | A06 | XA-01 | ISSUE (minor); AGREED | Which refusals leave a `signals` row, and the status names readers expect: the receiver's … | SN-S023 | A |
| 111 | A07 | SL-25 | ISSUE (latent, minor); Covered by A02 F-11's agreed treatment (no … | The officer mixes a state path anchored to the repository with strategy files and a seed read … | — | C |
| 112 | A07 | SR-06 | ISSUE, with a MATCH part; Covered by A06 EV-02's agreed treatment (no … | A failed store write is logged and swallowed, as SS5 and SS10 state; after a reject or skip … | SN-S020 | R |
| 113 | A07 | SR-20 | AUDIT row (no AFR finding) | R1, the MIS learned-blocklist pre-drop (INH A04 PR-23) / the comments L74 to L77, L111 to … | EM-S073 | R |
| 114 | A07 | EG-02 | ISSUE; AGREED | The end-of-day clear (FIX-046) is not wired: `main.py` builds the end-of-day object without … | EM-S036, EM-S041 | R |
| 115 | A07 | RP-17 | AUDIT row (no AFR finding) | Three deciders of the intraday product; the blocklist shared by the placer and the screener … | EM-S073 | R |
| 116 | A07 | XS-20 | AUDIT row (no AFR finding) | How configuration reaches A07 code (Q9): the routes, the read times and the absence of other … | — | C |
| 117 | A08 | FC-03 | ISSUE (minor); AGREED | Nothing is ever removed from either cache: the fetcher's `_mem` and the zone cache's `_store` … | — | A |
| 118 | A08 | VO-34 | AUDIT row (no AFR finding) | The table's readers: the prune (A03 U-10's A08 side), no A07 reader (A07 XS-12), and what the … | SN-S023 | R |
| 119 | A08 | RT-07 | ISSUE (latent); AGREED | Rehydration restores every row whatever its date or its signal's status: when no end-of-day … | EM-S041 | R |
| 120 | A08 | RT-08 | ISSUE (latent); AGREED | The end-of-day clear writes no status: the cleared signals keep `RETEST_WAITING` with no final … | EM-S041 | A |
| 121 | A08 | RT-09 | ISSUE (minor, latent), with a MATCH part; AGREED | The divert's and the monitor's bookkeeping: three separate writes after the memory insert, … | — | A |
| 122 | A08 | RT-14 | ISSUE (minor, latent); AGREED | The monitor writes its final rejections and its confirmation in the `RETEST_*` family, which … | SN-S023 | A |
| 123 | A08 | RT-33 | AUDIT row (no AFR finding) | The end-of-day clear's wiring and reach, and the restart-recovery fire (A07 EG-02's A08 side) … | EM-S041, EM-S064 | R |
| 124 | A09 | PD-02 | ISSUE (minor), with MATCH parts; OPEN QUESTION | `DEFAULT_TICK`'s comment confines the constant to the case where "a caller has no cache wired … | EM-S061 | R |
| 125 | A09 | PD-05 | ISSUE (minor, latent); OPEN QUESTION | `marketable_limit_price`'s "Raises" omits the negative-buffer error, and its result is not … | EM-S061, RC-S036 | A |
| 126 | A09 | PD-14 | ISSUE (latent), with MATCH parts; OPEN QUESTION | Non-finite inputs: no A09-side function refuses a NaN or infinite price; `_derive_prices` … | — | A |
| 127 | A09 | PD-20 | AUDIT row (no AFR finding) | The two default constants: `EMERGENCY_EXIT_BUFFER_PCT` and `DEFAULT_SL_LIMIT_OFFSET_PCT` … | EM-S061, RC-S055 | R |
| 128 | A09 | RE-22 | AUDIT row (no AFR finding) | Check 7 (DAILY_LOSS): the net realized figure, the per-book percentage, a non-positive total, … | EM-S039, EM-S041 | R |
| 129 | A09 | FL-06 | ISSUE, with MATCH parts; OPEN QUESTION | `commit_to_used` is single-shot per reservation and treats a commit for an absent record as … | RC-S064 | A |
| 130 | A09 | FL-08 | ISSUE (minor at the baseline), with MATCH …; OPEN QUESTION | The three adopted-entry methods are unreached under the `main.py` wiring (the reconciler's … | RC-S064 | R |
| 131 | A09 | FL-09 | ISSUE, with MATCH parts and latent parts; OPEN QUESTION | `release_used` frees the committed margin of the caller's bucket and quantity, with no check … | RC-S019, RC-S046 | A |
| 132 | A09 | FL-10 | ISSUE, with MATCH parts; OPEN QUESTION | The post-trade daily-loss check runs its callback inside the capital lock: FIX-128's sequence … | EM-S039, EM-S040 | R |
| 133 | A09 | FL-12 | ISSUE, with a MATCH part; OPEN QUESTION | Reservations can stay held with no holder: after a violation in `reserve`, a failing status … | EM-S044 | A |
| 134 | A09 | FL-13 | ISSUE (latent); OPEN QUESTION | The unrealized MTM carries one freshness stamp for the whole map: a refresh that updates one … | RC-S063 | A |
| 135 | A09 | FL-16 | ISSUE; OPEN QUESTION | A03 P-11's A09 side: (1) after a stop or failure between CHECK1's claim and `release_used`, … | RC-S011 to RC-S020 | A |
| 136 | A09 | FL-19 | ISSUE (latent), with MATCH parts; OPEN QUESTION | Numeric inputs that the lifecycle does not validate: a NaN top-up would pass the `<= 0` test … | — | A |
| 137 | A09 | FL-29 | AUDIT row (no AFR finding) | The ledger's balance columns on the lifecycle rows; the A09 side of A09-AP-58 / the schema … | SN-S057 | R |
| 138 | A09 | LR-01 | ISSUE, with MATCH parts; OPEN QUESTION | The live seed rests on M-C1's reading that broker `net` already contains today's realized P&L, … | RC-S059 | R |
| 139 | A09 | LR-04 | ISSUE, with a MATCH part; OPEN QUESTION | The intraday bucket at a mid-day restart: the carry is forced to 0.0, so under the premise … | RC-S060 | R |
| 140 | A09 | LR-05 | ISSUE; OPEN QUESTION | A replayed RESERVE-only record (an OPEN or PARTIAL trade whose chain has a RESERVE row and no … | — | A |
| 141 | A09 | LR-06 | ISSUE; OPEN QUESTION | Partial closes are invisible to the replay: an OPEN or PARTIAL trade's chain never shows its … | RC-S038 | A |
| 142 | A09 | LR-07 | ISSUE; OPEN QUESTION | The replay trusts the open-trade read: a trade returned twice (two ENTRY order rows, with no … | — | A |
| 143 | A09 | LR-08 | ISSUE; OPEN QUESTION | A trade that the replay skips (no signal ID, no RESERVE row, no chain rows, or no product and … | RC-S026 | A |
| 144 | A09 | LR-09 | ISSUE (minor), with MATCH parts; OPEN QUESTION | What the ledger records against what the boot rebuilds: the replay's scope follows the later … | — | A |
| 145 | A09 | LR-14 | ISSUE, with a latent part; OPEN QUESTION | The DH4 counter counts LOG_ONLY events, not cycles, across three sources: three drifting … | RC-S043, RC-S061 | R |
| 146 | A09 | LR-17 | ISSUE; OPEN QUESTION | The carry fields are set only by the rehydrate and never reduced when a carried position … | RC-S066 | A |
| 147 | A09 | LR-20 | AUDIT row (no AFR finding) | a pointer to FL-10 (A09 AUDIT 9.3) | EM-S039 | R |
| 148 | A09 | GA-02 | UNKNOWN / NOT ESTABLISHED; no treatment | UNKNOWN: the governor's measure of a strategy's day (today's gross P&L of the trades whose … | — | A |
| 149 | A10 | AE-36 | ISSUE; OPEN QUESTION | The FIX-073 cut-off (15:15) now lies after the primary MIS square-off (15:09): its stated … | EM-S001, EM-S004 | R |
| 150 | A10 | AS-02 | ISSUE; OPEN QUESTION | Exceptions that are not `BrokerError` subclasses (an unknown protocol's `ValueError`, the … | — | A |
| 151 | A10 | AS-07 | ISSUE, with MATCH parts; OPEN QUESTION | The only durable record before submission is the trades row: the entry `orders` row is written … | RC-S064 | A |
| 152 | A10 | AS-08 | ISSUE, with MATCH and UNKNOWN parts; OPEN QUESTION | `_handle_placement_failure`: the "ORDER REJECTED" alert runs before the broker cancel, against … | — | A |
| 153 | A10 | AL-01 | ISSUE, with a MATCH part; OPEN QUESTION | Events that find no fill-map entry are dropped by all three handlers with no log, alert or … | RC-S071 | A |
| 154 | A10 | AL-02 | ISSUE; OPEN QUESTION | A failed fill-timeout cancel (route R5) reaches A10 as a zero-fill FAILED: A10 releases the … | RC-S045 | A |
| 155 | A10 | AL-03 | ISSUE; OPEN QUESTION | A failed first-PARTIAL or stuck-partial cancel (routes R3 and R4) publishes nothing: A10 keeps … | EM-S045 | A |
| 156 | A10 | AX-01 | ISSUE, with MATCH parts; OPEN QUESTION | The placement-timeout route: no retry and the kept reservation follow the later A2 design … | RC-S064 | R |
