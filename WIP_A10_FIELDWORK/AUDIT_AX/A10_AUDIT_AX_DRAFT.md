# A10 AUDIT, PART AX: CROSS-CUTTING (BOUNDARY MAP, CONFIGURATION, CONCURRENCY, RESTART), WRITER DRAFT

Topic A10 (Order creation, placement and entry protocols). Legacy baseline 970aabf3c78d777d9d34549e021f7c8e756c7bdb
(DEAD / REFERENCE ONLY; read only). Project records: algocore_system main at 2a4391357ff594a36077670da774dae2d0ade8be.
Draft for Claude's assembly; no project decision is made here.

## AX.1 Scope, method and the intent-source search record
STATUS: DONE

### AX.1.1 Scope and inputs
- **Scope (audit part plan Revision 3, section 2; BRIEF_AUDIT_AX):** STUDY sections 6 to 8 (evidence file 4, part P5; evidence file 5 for the inherited items): the A11 and A12 boundary map, as pointers only; configuration consumed, consolidated (every place a value is read, set, overridden or defaulted; environment variables by key, NAME only); locks and contexts; restart recovery (entry side). Also the "what stays as recorded" list of the 26 + 6 Open Issues Register entries naming or mentioning A10 (AX.2.4).
- **Allocated items:** the 32 manifest rows with part = AX (`AUDIT_PLAN/A10_AUDIT_ALLOCATION_MANIFEST.tsv`): 4 AUDIT points (A10-AP-04, AP-24, AP-26, AP-40), 6 UNKNOWNs (A10-U-01, U-17, U-20, U-22, U-23, U-24) and 22 inherited items, 13 of them A11 pointer items. FACT (manifest): of the eleven D-49 "A11 pointers, explained" items, ten are allocated to AX (A05 IN-07; A04 CS-10, PR-10, PR-11, CG-05, CG-06, CG-07; A09 PD-05, FL-09, FL-27); the eleventh, A04 CG-02, is allocated to part AL (manifest row "A04 CG-02 INH AL"). The other three AX pointer items are A03 Q-06, A05 LF-13 and A05 LF-17. Open point for Claude (AX.7).
- **Read (read only):** BRIEF_COMMON, BRIEF_AUDIT_COMMON, BRIEF_AUDIT_AX; the audit part plan Revision 3; Decision Register D-48 and D-49 (`doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/DECISION_REGISTER_2026-11-04.md` L667-L691 at `2a43913`); the STUDY (`ASSEMBLY/A10_STUDY_2026-12-09.md`, sections 1, 2 and 6 to 12); evidence file 4 in full and evidence file 5 (map rows of the 22 items, section 2 and section 3); the statements of evidence files 1 to 3 cited below; the owners' AUDIT item blocks of the 22 items (A01, A03, A04, A05, A09 AUDITs at `2a43913`) and A04 CS-08, MO-12, MO-13 and A02 K-28, L-13 (cited only); the A01 AUDIT section 1.6 (KNOWN DEFECT rule) and the A09 AUDIT section 4.2 (form of the register list). Round 1 drafts AE and AS and their checks were read only to avoid double counting; nothing in them is re-audited here.
- **Baselines:** legacy clone at `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (`git rev-parse HEAD` confirmed; `git status --porcelain` empty before and after); algocore_system at `2a4391357ff594a36077670da774dae2d0ade8be` (confirmed; clean). Static reading only (Read, grep, `git grep`, sed); no legacy file run, imported or tested; no endpoint contacted; the four security exclusions carried on every repository-wide `git grep`; no excluded file opened.

### AX.1.2 Method
Document 04, sections 5.1 to 5.4 and Document 08, section 6, as BRIEF_AUDIT_COMMON sets out: for each allocated item and for each component and flow of STUDY sections 6 to 8, the STUDY statements first; intended behaviour from every section 5.1 family (AX.1.3); every read, set, override and default of each value (`git grep` with the four exclusions); every route (normal, reject, exception, timeout, restart, shutdown, flag branches); the six section 5.3 categories (intended against actual; logic and calculation; flow and state; failure handling; consistency across components; weakness), each record stating which were examined. Results MATCH / ISSUE / UNKNOWN / NOT ESTABLISHED under the A01 AUDIT section 1.6 rules: an item with a MATCH part and an ISSUE part counts as ISSUE; MATCH with a recorded conflict only where a later-dated source, or a source that names the earlier one, replaces the conflicting source; a finding inside another topic's code is a handoff (AX.5), not an A10 ISSUE; a finding recorded by two items is counted once. KNOWN DEFECT only when conditions (a) to (d) all hold, each tested. Pointer items: owner confirmed and A10's side stated with a reason; no A11 or A12 code audited. Wording-only differences that change no meaning are not findings (Rama's instruction, carried by the lead); where such a text was met it is noted inside the record that covers its subject, not counted.

### AX.1.3 Intent-source search record (families searched, how, what was found)
| Family (Document 04, 5.1) | How searched | What was found for AX's scope (cited in AX.9) |
|---|---|---|
| Configuration: YAML, JSON, CSV | `config/system_config.yaml` L5-L10, L46-L74, L155-L206, L320-L326, L638-L720; `config/broker_limits.yaml` L25-L40; `config/expected_managers.yaml` L61, L83-L95, L190, L199-L204; `config/strategies/*.yaml` (`git grep -c order_protocol`; `git grep trailing_sl`); `core/config_loader.py` L1680-L1702 (SmartTgtConfig), L1765-L1808, L2027-L2029; `strategies/schema.py` L60, L99, L105-L108, L161-L166. No JSON or CSV file holds an A10 key (the CSV `config/accounts.csv` excluded and never opened). | `smart_tgt` L641-L646 with "master switch; if false, OrderPlacer skips SmartTgt wiring" (L642); `trigger_pct`/`step_pct` required, validator `0 < v < 1` (CL L1688-L1700); the committed values of every key in STUDY section 7 confirmed at the lines P5-S023 gives; header L7 lists P11b among the locked decisions the file carries |
| Environment variables (by key, NAME only) | `grep -n "environ\|getenv\|load_dotenv"` over the six A10 files; `grep -n "environ\|getenv" main.py` to see which keys reach the OrderPlacer construction | FACT: the six A10 files read no environment variable (no hit). The keys read in `main.py` (TELEGRAM_BOT_TOKEN, TELEGRAM_CHANNEL_PRIMARY, ZERODHA_API_KEY, ZERODHA_ACCESS_TOKEN, WEBHOOK_SECRET, the per-account key NAMEs named by `api_key_env`/`api_secret_env`, TS_IGNORE_MARKET_WINDOW) reach no OrderPlacer argument; TS_IGNORE_MARKET_WINDOW gates only A01's start-up service-window guard and end-of-day self-exit (`main.py` L2154-L2160, L4125-L4133), not the entry cut-off that A10 reads through MarketWindows (`main.py` L2320-L2329). `mode` reaches OrderPlacer from the CLI argument (`main.py` L2241, L2645), not from an environment variable |
| Strategy files | `config/strategies/*.yaml`: `order_protocol` (13 CO_PLUS_TGT, 3 LIMIT_TRIPLE), `smart_tgt_enabled`, `trailing_sl_*` (none set) | no strategy key is read by A10 code (STUDY section 7); the per-strategy `smart_tgt_enabled` is A02's part T (A02 K-28's note) |
| Documents and legacy technical records | `git grep -n` (four exclusions) for `P11b`, `FIX-028`, `FIX-068`, `UNKNOWN_IN_FLIGHT`, `timeout_recovery`, `cancel_all_open`, `on_hard_kill_cancel_fn`, `(lock`, `Idempotency`; read `docs/locked_decisions.yaml` L320-L334, L612-L668; `docs/design/a2_timeout_retry_design_02jul2026.md` (137 lines) in full for the timeout route; `docs/web_claude/01_module_instructions/module_21_order_placer.txt` L1-L100; headings "(lock" in the other module instructions; `docs/v2_design_spec.md` L192 | A2 timeout design 02-Jul-2026 (the reconciler "owns" a timed-out entry; "do NOT retry"; reservation retention; "Mid-session dependency on the daemon"); P11b (force-exit a partial at timeout); OP-LM2 (release on every placement-failure path, locked 2026-04-16); module 21 OP5/OP8; "(lock)" used as the locked-decision marker in module 16 PS2, module 13 ZA6, module 20 SP6, module 22 EOD5, module 15 |
| Comments and docstrings | the OrderPlacer module docstring L1-L214 (OP1-OP11, OP-LM, OP-EF2), L396-L430, L612-L704, L755-L840, L1296-L1320, L1425-L1470, L1740-L1762, L1767-L1816, L1914-L1948, L2089-L2102, L2200-L2242; `core/exceptions.py` L210-L222; `orders/order_reconciler.py` comments L206-L214, L835-L845, L4158-L4168 (reader-side texts, cited as intent context only); `broker/order_monitor.py` L1026-L1032; `capital/kill_switch.py` L240-L248; `orders/breakeven_manager.py` L393-L398 | FIX-068 comments (OP L655-L657, L1434-L1437); the getter docstring "CHECK_UNKNOWN_IN_FLIGHT" (OP L758-L760); OP8 (OP L30); "cannot double-process" (OP L1806-L1807); OP-EF2c/d (OP L195-L206); the G7 docstring (exceptions L218); FIX-028 handler docstring (OP L1789-L1807); EOD leg comment (OP L403-L404); "lockstep" comment (OP L421-L424) |
| Function and variable names | `_timeout_recovery_queue`, `get_timeout_recovery_trades`, `remove_from_timeout_recovery`, `rehydrate_fill_map`, `_fill_map_lock`, `_LEG_EOD`, `_PROTOCOL_TO_PRODUCT` | names agree with what each holds; no name is relied on as proof of behaviour |
| Log and alert texts | `order_placer.place_timeout_UNKNOWN_IN_FLIGHT` (OP L1439), `order_placer.timeout_status_update_failed` (OP L1453), `order_placer.rehydrate_fill_map` (OP L836), `order_placer.smart_tgt_register_failed` (OP L2236) | the timeout route logs CRITICAL and sends no alert (no notifier call in OP L1433-L1465) |
| Earlier approved records | A04 CS-08 (asks "A10 and A12 [to] re-examine the four conditions"), MO-12, MO-13; A02 K-28, L-13; A01 M-31, M-44; A03 Q-06; A04 CG-12 and the D-49 items' Owner fields; A05 LF-13, LF-17, IN-06, IR-01, DC-08, DC-09, XC-06; A09 PS-01; the A04 CS-08 dating of the FIX-068 comment (2026-05-16) and A04 MO-12's dating of FIX-028 (2026-05-14) | as cited in each record |
| Rama's recorded intent | Decision Register D-48, D-49 (boundaries, the eleven items); the Open Issues Register entries naming A10 (AX.2.4) | no recorded Rama decision on the timeout route, the idempotency claims, P11b or the configuration wiring; HISTORICAL: `config/system_config.yaml` L58-L74 quotes an objective attributed to Rama on the MIS square-off (AE check's AE-M01; not used here) |

Intent and actual behaviour are kept apart: every source above is an intent statement (HISTORICAL where dated), never proof of behaviour; actual behaviour is from the code at `970aabf`.

## AX.2 Disposition of every allocated item
STATUS: DONE (each of the 32 items once; checked by script, AX.6)

### AX.2.1 STUDY points for the AUDIT allocated to AX (4)
| Item | STUDY disposition | Covered by |
|---|---|---|
| A10-AP-04 | SPLIT. (1) The liquidity and drift wiring (committed `liquidity_check_enabled: true` not honoured; drift threshold, spread and depth equal only by coincidence of defaults): counted by AE-12 (Round 1), not counted here. (2) `smart_tgt.enabled` read only to word an alert: examined (OP L1746-L1750 the only non-test reader; registration OP L2204-L2208 without it; `main.py` L2973-L2979 builds the manager with `enabled=True`); its two A10 consequences are counted elsewhere: the registration that ignores the switch by part AL under A10-AP-34 (BRIEF_AUDIT_AL: "count only the registration under A10-AP-34 here"; A02 K-28 is allocated to AL) and the alert text by AS-11 (iii); no residual remains for AX, not counted here. (3) `trigger_pct` and `step_pct` read without fallback: | AX-04 (MATCH, part (3) only) |
| A10-AP-24 | CONFIRMED; EXTENDED (the A2 timeout design of 02-Jul-2026 as intent source; the restart side reaches the recovery's feed). Also holds A08 VO-04's recovery side (AS-31's pointer) and A10's re-examination of the four conditions that A04 CS-08 asks of A10 (CS-08 itself is allocated to AL) | AX-01 (ISSUE) |
| A10-AP-26 | CONFIRMED; NARROWED (the OP-EF2c/d races are design-accepted texts: MATCH parts) | AX-02 (ISSUE (latent), with MATCH parts) |
| A10-AP-40 | SPLIT. P11b: MATCH with a recorded conflict (FIX-028, later-dated, replaces it for the partial case); OP4: counted by AE-09 (not here); the kill-switch usage example: a text in A13's file (handoff), no A10 caller or method relies on it; the EOD-leg comment: MATCH (it states the fact); the monitor's orphan docstrings: A04's texts, already recorded by A04 (IC-14, CS-08), A10 side consistent; module 21 OP5 "(lock; ordered)": REJECTED as a lock statement ("(lock)" marks a locked decision in the module instructions); the pipeline's content is superseded and recorded by AE-05 (the pre-check) and AS-06, AS-07 (the orders row before the adapter call) | AX-06 (MATCH, with a recorded conflict) |

### AX.2.2 STUDY UNKNOWN items allocated to AX (6)
| Item | Covered by |
|---|---|
| A10-U-01 | AX-03 (UNKNOWN / NOT ESTABLISHED), point 1 |
| A10-U-17 | AX-03, point 2 (static facts in AX-02 and AX-09) |
| A10-U-20 | AX-03, point 3 (static facts in AX-01 and AX-10) |
| A10-U-22 | AX-03, point 4 |
| A10-U-23 | AX-03, point 5 |
| A10-U-24 | AX-03, point 6 (A04's subject) |

### AX.2.3 Inherited items allocated to AX (22; owner, ID, classification, status and treatment unchanged; A10's side only)
Handoff points: P5-S001 = the six protective calls from the three entry-side handlers (OP L1882/L1890, L2072/L2080, L2157/L2165); P5-S006 = the dispatcher `_on_order_filled` sending every non-ENTRY leg to `_handle_exit_fill` (OP L1785-L1786). For each pointer item the owner of the exit code is A11 under D-48 B2 and Q1 (b) (D-49); the owner row and record stay as approved; A10 records the handoff point only.

| Item (owner) | Disposition | A10's side, and reason |
|---|---|---|
| A01 M-31 (A01; ISSUE minor) | inline: A10 side confirmed; no separate A10 result (wording only; counted by A01) | FACT: the comment "Keep in lockstep with order_reconciler._PRODUCT_TO_INTENT" (OP L421-L424) sits above `_PROTOCOL_TO_PRODUCT` (OP L425-L428), whose only non-test reader is `_handle_exit_fill` (OP L2328, A11); both files now import the one constant (OP L430; OR L103; FIX-166), so the instruction is moot. Changes no meaning for A10 code; A01 M-31 unchanged |
| A01 M-44 (A01; MATCH) | AX-08 (MATCH, A10 side) | the unused `new_trade_id` import |
| A03 Q-06 (A03; ISSUE) | pointer to A11 | FACT: the GTT exit sequence is `orders/cnc_gtt_monitor.py` (A11; Owner field: A11, A09, A03); A10 files touch CNC GTT only below the handoff (FEE L150-L175 DELIVERY branch; OP `_finalize_cnc_gtt` L2530-L2552), reached from P5-S001. No A10 entry-side fact |
| A04 CS-10 (A04; D-49 item) | pointer to A11 | `_emergency_market_exit` (OP L3860-L4024) and its tick and buffer sources are reached only inside the A11 methods (OP L2940, L3622, L3643) below P5-S001; Owner text (A04 AUDIT L3143) unchanged; D-49 explanation applies |
| A04 PR-10 (A04; D-49 item) | pointer to A11 | the emergency exit as above (P5-S001). Entry-side note: `place()` has no position or product check for the symbol (P1-S049), counted with the absent validation by AE-05; whether one symbol held MIS and CNC rows is AX-03 point 4 (U-22) |
| A04 PR-11 (A04; D-49 item) | pointer to A11 | the only position-helper caller in an A10 file is `_emergency_market_exit` (A11, P5-S001); no call on the entry route (OP L871-L1763) |
| A04 CG-05 (A04; D-49 item) | pointer to A11 | the cost call without a direction is in `_handle_exit_fill` (OP L2347-L2352), reached from P5-S006; no cost call on the entry route |
| A04 CG-06 (A04; D-49 item) | pointer to A11 | the product derivation and its "MIS" default are in `_handle_exit_fill` (OP L2328-L2338), reached from P5-S006. A10's handed values: the `_FillEntry` carries both `order_protocol` (place()'s local value, LIMIT_TRIPLE on the committed wiring, P2-S061, P2-S110) and `intent` (OP L498-L503); which one the exit path uses is A11's; the protocol selection itself is AS-01 (A10-AP-03) |
| A04 CG-07 (A04; D-49 item) | pointer to A11 | the costing branch is in the exit path (P5-S006); none on the entry route |
| A04 CG-12 (A04; ISSUE minor) | pointer to A11 | FACT: the A10-file tick function `_tick_for` (OP L4026-L4034) has one caller, OP L3902 (`_emergency_market_exit`), and the 0.05 literal is in `_exit_price_mismatch` (OP L4192): both below P5-S001. Entry side: no tick function on the entry route; `place()` hands unsnapped prices to the adapter's chokepoint, MATCH at AE-32 |
| A05 LF-13 (A05; ISSUE latent) | pointer to A11 | the only non-test bound-method registration is the exit-retry path's, guarded by `_ltp_callback_registered` (OP L3407-L3409), below P5-S001 |
| A05 LF-17 (A05; ISSUE) | pointer to A11 | the subscribing caller is `_add_to_exit_retry` (OP L3361-L3429, subscribe L3404), called inside `_place_limit_triple_exits` (OP L2911-L2912), below P5-S001 |
| A05 IN-06 (A05; ISSUE minor) | AX-03 point 4 | A10 side: `place()` makes no instrument-type or segment check (P1-S049; AE-05 counts the absent validation); whether any F&O contract was traded: UNKNOWN |
| A05 IN-07 (A05; D-49 item) | pointer to A11 | `_add_to_exit_retry` / `_on_ltp_tick_for_retry` (OP L3361-L3489), exit-retry machinery below P5-S001; Owner text (A05 AUDIT L1910) unchanged |
| A05 IR-01 (A05; ISSUE) | AX-03 point 4 | as IN-06 (whether any F&O instrument was traded, CG-04) |
| A05 DC-08 (A05; ISSUE minor, latent) | pointer to A06 | FACT: no A10 file writes or reads `signals.triggered_at` (grep of the six files: no hit); `OrderManager.link_signal_trade` writes only `signals.trade_id` (OM L718-L724). The writer the record cites, `signals/webhook_receiver.py` L958, is an A06 file (signal intake); the Owner field's "A10 (the stored form of `triggered_at`, interface only)" has no A10-file counterpart. Owner row unchanged |
| A05 DC-09 (A05; UNKNOWN) | AX-03 point 7 | which symbols were actually traded: UNKNOWN |
| A05 XC-06 (A05; ISSUE minor) | AX-07 (MATCH, A10 side) | the placer's `breakeven_manager=None` |
| A09 PD-05 (A09; D-49 item) | pointer to A11 | the only A10-file caller of `marketable_limit_price` is `_emergency_market_exit` (OP L3905), below P5-S001; no entry-route caller |
| A09 PS-01 (A09; ISSUE minor) | inline: A10 side confirmed; no separate A10 result (A09's text; counted by A09) | FACT: FIX-066's premise "order_placer places at entry_price * (1 + entry_offset_pct)" (`capital/position_sizer.py` L296, L490) does not describe A10 code: no `entry_offset_pct` in any `orders/` file (grep); `place()` passes the entry unchanged except FIX-025 and the drift replacement (P1-S050, P1-S072), both counted by AE-03 and AE-04 |
| A09 FL-09 (A09; D-49 item) | pointer to A11 | the 0.0 default and the exit quantity are in `_handle_exit_fill` (OP L2323), reached from P5-S006 |
| A09 FL-27 (A09; D-49 item) | pointer to A11 | `release_used` is called from the exit path (`_handle_exit_fill`), reached from P5-S006; no entry-route call |

### AX.2.4 Open Issues Register entries naming or mentioning A10: what stays as recorded (26 + 6)
Source: `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` at `2a43913` (unchanged since `3d46edb`, before `ac94171`; summary-row lines re-checked). Each entry stays under its originating topic with its owner, status and treatment unchanged; naming A10 transfers nothing; no entry is re-decided here. The status of every entry below is, as its summary row records, a History or treatment OPEN QUESTION with the treatment AGREED in part (the Phase 2 input as recorded) and OPEN QUESTION in part (its design details), except where noted. The last column names only the A10 AUDIT subject the entry bears on (pointer; nothing decided).

| Entry (summary row) | Field naming A10 (evidence file 5, section 3) | A10 AUDIT subject it bears on |
|---|---|---|
| A01-13 (L40) | Owner L243 "A10 and A12 for entry-order handling and the square-off"; status: History OPEN QUESTION (Rama does not remember), treatment AGREED | entry-order handling across parts AE, AS, AL |
| A03-17 (L700) | Owner L985: H-10 item 9 "A10 and A12 ... the values" | not an AX subject |
| A03-30 (L713) | Owner L1180: R-02 "A10, A11, A12 (the writers)" | A10's trade-status writes (parts AE, AL) |
| A03-33 (L716) | Owner L1225: P-36 "A03; A10, A11" | not an AX subject |
| A03-34 (L717) | Owner L1240: P-06 "A04 and A10 ... the stored vocabulary"; R-09; P-36 | the orders-row vocabulary (part AS) |
| A04-16 (L1524) | Owner L1781 "A10 (the trade status)"; Impact L1780 | the timeout route's trade status: AS-31 (status) and AX-01 (queue and recovery) |
| A04-17 (L1525) | Owner L1796 "each caller's order type and fallback" | part AS |
| A04-18 (L1526) | Owner L1811 "the callers' handling" | parts AS, AL |
| A04-25 (L1533) | Owner L1916 "A10 (the placer's partial-fill handling)" | part AL; P11b side in AX-06 |
| A04-26 (L1534) | Owner L1931 "A10 (cover-order activation; question 28)"; Evidence L1929, Next action L1933, Resolution L1935 | protocol selection (AS-01) |
| A04-27 (L1535) | Owner L1946 "A10 (the exit-leg failure handler)" | exit code: A11 under D-48 B2 / Q1 (b); A10 entry side AS-22 |
| A04-32 (L1540) | Owner L2021 "A13 and A10 (the callers' logs)" | PR-11 pointer (AX.2.3) |
| A04-33 (L1541) | Owner L2036 "A10 (the emergency exit); A06 and A10 also for Rama's additional input (4)"; Resolution L2040 | PR-10 pointer (AX.2.3); traded symbols AX-03 |
| A04-34 (L1542) | Owner L2051 "A10 and A12 (callers that pass SHORT trades)" | CG-05 pointer (AX.2.3) |
| A05-02 (L2111) | Owner L2188 "the consumers' owners (... A10, A11)" | not an AX subject |
| A05-07 (L2116) | Owner L2263 "A10 and A12 (which symbols were actually traded)" | AX-03 point 7 (DC-09) |
| A05-11 (L2120) | Owner L2323 "A10 (the subscribing caller)" | LF-17 pointer (AX.2.3) |
| A05-33 (L2141) | Owner L2638 IN-06 "A10"; IR-01 "A10 (whether any F&O instrument was traded, CG-04)" | AX-03 point 4 |
| A05-34 (L2142) | Owner L2653 IN-06 "A10" | AX-03 point 4 |
| A05-35 (L2143) | Owner L2668 "A08, A10 (their consumers' handling)" | part AL (A05 IN-02) |
| A05-37 (L2145) | Owner L2698, as A05-35 | part AL (A05 IN-02) |
| A05-38 (L2146) | Owner L2713, as A05-35 | part AL (A05 IN-02) |
| A05-43 (L2150) | Owner L2773 IR-01 "A10 (whether any F&O instrument was traded, CG-04)" | AX-03 point 4 |
| A05-44 (L2151) | Owner L2788, as A05-43 | AX-03 point 4 |
| A05-45 (L2152) | Owner L2803, as A05-43 | AX-03 point 4 |
| A08-19 (L4283) | Owner L4581 "A06's and A10's before-hand-off cases at the interface only"; status: History OPEN QUESTION; VO-04's treatment T1 | AS-31 and AX-01 (VO-04's recovery side) |
| A04-37 (L1545) | Resolution L2100 mentions A10 | not an AX subject |
| A09-09 (L4858) | heading L5037 "A10" as a batch item label; Resolution L5050; status: KNOWN DEFECT reading OPEN QUESTION | restart: AX-10 (entry side), AX-03 point 3 |
| A09-23 (L4872) | Evidence L5254 | not an AX subject |
| A09-39 (L4888) | Evidence L5494 | not an AX subject |
| A09-44 (L4893) | Resolution L5575 | part AE (PS-09) |
| A09-65 (L4914) | Evidence L5884 | AE-12 (XC-01) |

A03-51 and A08-36 contain no "A10" text and are not in the list (STUDY section 1.5; evidence file 5, section 3.2).

## AX.3 ISSUE and UNKNOWN records
STATUS: IN PROGRESS

## AX.4 MATCH records
STATUS: IN PROGRESS

## AX.5 Handoffs to other topics
STATUS: IN PROGRESS

## AX.6 Totals
STATUS: IN PROGRESS

## AX.7 Could not establish
STATUS: IN PROGRESS

## AX.8 Draft questions about intent for Rama
STATUS: IN PROGRESS

## AX.9 Intent sources cited
STATUS: IN PROGRESS
