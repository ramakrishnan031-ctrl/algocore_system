## 6. Part AU2 — Protection failure, retries and the emergency exit

Made by script from the AU2 writer's draft (SHA-256 09d9f2de712acd586f61549093cec01850d28da83dd7c7245c9379cc483c0ff8) and its check (SHA-256 4075a5d5bde7ac7f35dcc8e663d73f0db091c8643fee09e223c60fa006d70086), with the consolidated resolution applied: 94 operations (AU2-OP-001 onward, ASSEMBLY_OPERATIONS.jsonl), the local intent-source IDs mapped to IS numbers (intent-sources file, section 6), the draft's sections 1 to 9 kept and their headings renumbered (draft section k is section 6.k). The draft's sections 10 to 12 feed sections 12, 13.2 and 15.1.

### 6.1 Scope, method and intent-source search record
STATUS: DONE (start and end checks in 1.1)

Abbreviations (the writer's brief): TRM orders/tgt_retry_manager.py; OP orders/order_placer.py; FEE orders/full_entry_engine.py;
LIM orders/order_protocol_limit.py; OM orders/order_manager.py; SS core/state_store.py; KS capital/kill_switch.py;
ZA broker/zerodha_adapter.py; PH broker/position_helpers.py; PM orders/price_math.py; MW core/market_windows.py;
CL core/config_loader.py; SYS config/system_config.yaml; ORC orders/order_reconciler.py; SEM
orders/structure_exit_manager.py; LF data/live_feed.py; IC core/instrument_cache.py. EV-P2 is the STUDY's P2 evidence
file; EV-HO the prior-topic handoffs evidence file; EV-INV the source-file inventory. All line numbers are at 970aabf
unless marked otherwise.

#### 6.1.1 Clone checks, inputs read, code read, searches run
Clone checks at start (13-Dec-2026 19:30 IST, the part's start log):
| Check | Expected | Found | Result |
|---|---|---|---|
| (i) algocore_system HEAD | 5537631d1fcfc732617cc02c9da02064518fbf51 | same | MATCH |
| (ii) algocore_system `git --no-optional-locks status --short` | empty | empty | MATCH |
| (iii) legacy clone HEAD | 970aabf3c78d777d9d34549e021f7c8e756c7bdb | same | MATCH |
| (iv) legacy clone status | empty | empty | MATCH |
| (v) legacy clone writable files (`find ! -type l -perm /222 -print -quit`) | none | none | MATCH |
| 19 pinned files (briefs, inputs, tools, STUDY, nine evidence files, Decision Register), SHA-256 | as pinned | as pinned | MATCH (all 19) |
| Tool pins re-checked on resume (19:37 IST) | as pinned | as pinned | MATCH |

End checks (13-Dec-2026 20:26 IST, the part's start log):
| Check | Expected | Found | Result |
|---|---|---|---|
| (i) algocore_system HEAD | 5537631d1fcfc732617cc02c9da02064518fbf51 | same | MATCH |
| (ii) algocore_system `git --no-optional-locks status --short` | empty | empty | MATCH |
| (iii) legacy clone HEAD | 970aabf3c78d777d9d34549e021f7c8e756c7bdb | same | MATCH |
| (iv) legacy clone status | empty | empty | MATCH |
| (v) legacy clone writable files | none | none | MATCH |
| 19 pinned files, SHA-256 (tool pins included; also re-checked on the resumes at 19:37 and 20:03 IST) | as pinned | as pinned | MATCH (all 19) |

Inputs read: the common brief and the writer's brief (in full); the investigation direction (FOCUSED AUDIT QUESTIONS 1 to 8;
EVIDENCE AND OUTPUT REQUIREMENTS); the AUDIT plan checkpoint Revision 1; the allocation manifest Revision 2 (structure
and the AU2 slice) and inputs/allocation/AU2_ALLOCATION.txt (every line); Decision Register D-49, D-52, D-53, D-54; the
STUDY sections 1, 2, 4, 17, 18.3, 19 and 20; EV-P2 in full (214 statements, P2-S001 to P2-S210, P2-M01, P2-M02, P2-M04,
P2-M05, with every check line and resolution); EV-HO entries for the 16 primary and 7 added-side items; EV-INV rows
FH-11, FH-12, FH-14, FH-17 to FH-29, FH-35, FH-36; P7-S092, P7-M01, P7-M02 (for P7-S132 SQ2); the A10 AUDIT section 1.6,
1.7 and records AE-01, AE-02 (record form); Open Issues Register rows A01-09, A04-17, A09-37, A10-40 (status only).

Code read at 970aabf (statically): TRM L1-394 (in full); OP L141-160, L400-505, L562-704, L1320-1328, L1802-1804,
L2554-2823, L2896-2990, L3330-4064, L4153-4231, L4576-4635; LIM L73-137, L252-268, L304-622; FEE L146-236; KS L80-100,
L505-526, L690-754, L1518-1630; SEM L362-395 (comparison only); SS L500-575, L1460-1512, L1630-1770; OM L268-395; PH
L1-70; PM L30-57, L79-81, L95-160, L284-340; MW L1-30, L70-145, L255-268; CL L1925-1965, L2005-2015; SYS L140-210,
L486-490; core/schema.sql L280-300; main.py L1599-1640, L1745-1780, L2349, L3014-3092, L3138-3160, L3972-3980,
L4076-4084, L4250-4280; ORC L4440-4470 (pointer only); ZA, LF, IC, broker/rate_limiter.py, core/exceptions.py at the
lines each record cites. Added while writing sections 3 to 12: OP L2290-2470 (the exit-fill handler's product and
intent, for RQ-25's consequence only), L2604-2630, L2950-2996; broker/product_resolver.py L95-137; core/constants.py
L1-14; core/time_authority.py L94-104; broker/order_monitor.py L779-784; main.py L2345-2352, L2504-2525, L2995-3044;
core/config_loader.py L370-380, L1930-1962, L2010; ZA L555-680, L1383-1465, L2091-2110; broker/rate_limiter.py
L200-246; config/expected_managers.yaml L191-197; tests/unit/test_tgt_retry.py (test names and L225-232);
docs/SYSTEM_MAP.md L1370-1416, L1860-1880; docs/audit/exit_rejection_hard_kill_forensics_22jul2026.md L34-72,
L125-142, L250-266; alerts/delivery.py (definition line of send_alert_recorded only).

Searches run (every `git grep` in the legacy clone with the four D-07 exclusions ':(exclude)config/accounts.csv'
':(exclude,glob)**/.env*' ':(exclude,glob)**/*.local.yaml' ':(exclude,glob)**/*token*.json'; no recursive grep was used):
- callers and read sites: `retry_tgt_for_trade`, `place_deferred_tgt_only`, `place_tgt_only`, `_emergency_market_exit`,
  `_add_to_exit_retry`, `_fire_hard_kill_for_unprotected_position`, `_mark_trade_exiting`, `_cancel_trade_resting_exits`
  (all *.py, tests excluded and then searched separately);
- keys and columns: `tgt_retry` (all *.py; then config/*, *.yaml, *.yml, *.toml, *.ini), `emergency_exit_buffer_pct`,
  `market_protection`, `needs_tgt_retry`, `tgt_retry_count`, `tgt_last_retry_at`, `product_map`, `set_instrument_cache`;
- environment variables: `os.environ` and `getenv` in TRM, OP, LIM, FEE, PH, PM, MW (none found);
- strategy files: config/strategies/* for `protocol`, `intent:`, `emergency`, `retry`, `kill`, `risk_reward`;
- documents: docs/* and *.md for `tgt_retry`, `TGTRetryManager`, `FIX-061`, `FIX-148`, `FIX-181`, `H-3`,
  `emergency_market_exit`, `exit_retry`, `Bug C`, `FIX-190` (40 files listed; the passages cited in section 9 read);
- tests: tests/* for `tgt_retry`, `TGTRetryManager`, `exit_retry`, `emergency_market_exit`, `_add_to_exit_retry`,
  `place_tgt_only` (14 files; stated expectations read in tests/unit/test_tgt_retry.py and test_h3_exit_retry_guard.py);
- algocore_system registers (read only): Decision Register for `hard_kill`, `soft_kill`, `emergency exit`, `tgt retry`,
  `exit retry`; Open Issues Register rows A01-09, A04-17, A09-37, A10-40.

#### 6.1.2 Method as applied
The eight steps of the common brief section 4 were applied to every allocated item and to every component and flow of
STUDY section 4: (1) EV-P2 read in full and used as leads only ("lead: P2-Snnn"); (2) every Document 04 section 5.1
family searched (table 1.3); (3) read sites found by name with the D-07 exclusions; (4) each flow traced on the normal,
rejection, exception, retry, timeout (the 180 s TTL), restart, shutdown (rate-limit abort) and flag routes; (5) defaults,
fallbacks, constants, units, LONG and SHORT, ticks and IST time checked; (6) the Document 04 section 5.3 categories named
in every record; (7) every record field filled; (8) every code fact re-proved at 970aabf with this draft's own file:line.
Live branch only (P2's code has no paper or live branch; the paper adapter is not audited). Labels: legacy intent
sources HISTORICAL; committed values FACT about the file only; production values and runtime outcomes UNKNOWN / NOT
ESTABLISHED. Python language semantics (for example `None > 0` raising TypeError) are labelled INTERPRETATION, as the A01
AUDIT 1.6 convention and EV-P2 do. KNOWN DEFECT considered in every record where a mechanism exists, with conditions
(a) to (d); none is given unless all four hold. FH-36's calls are cited only (D-49, D-52 D1); A04's helpers and adapter
(contract only), A09's formulas (call, inputs, value, use), A13's kill switch (call and consequence), A12's reconciler
and stuck-EXITING reader (pointer), A03's schema (A11's own reads, writes and predicates), A01's main.py (call sites) and
A05's feed and cache (contract) are not re-audited.

#### 6.1.3 Intent-source search table (one row per Document 04 section 5.1 family)
| Family | How searched | What was found (section 9 IDs) |
|---|---|---|
| Configuration by key (YAML, schema comments, loaders) | git grep of `tgt_retry`, `emergency_exit_buffer_pct`, `market_protection`, `product_map` in config files and *.py; CL model read | SYS L486-490 (`tgt_retry`, four keys with comments, IS-107); SYS L206 (`capital.emergency_exit_buffer_pct: 0.01`, comment, IS-107); CL L1931-1960 TgtRetryConfig docstring and validators (IS-108); SYS L157-162 product_map; config/expected_managers.yaml L191-197 (census row, HISTORICAL runtime text, IS-115). No key for the exit retry, its TTL, MAX_RETRIES, the emergency order type or the market-hours window of the TGT retry (`trading_hours` not read, lead: P2-S184 (f)). |
| Environment variables (by name only) | `os.environ` / `getenv` in TRM, OP, LIM, FEE, PH, PM, MW | None in P2's code. |
| Strategy files | config/strategies/* for protocol, intent, emergency, retry, kill, risk_reward | Per-strategy `intent`, `order_protocol` and `tgt_risk_reward` only (for example first_pullback_long.yaml L9, L11, L28); no key for P2's mechanisms. |
| Documents and legacy technical records | docs/* and *.md (terms listed in 1.1) | docs/CONFIG_GUIDE.md L418-423 (IS-109); docs/SYSTEM_MAP.md L1860-1880 (TGT retry design, 19-Jun, IS-110), L1375 (H-3 fix, 05-Jul, IS-111), L1408-1409 (crash-loop post-mortem, 24-Jun, IS-112), L1388 (GTT map made durable, 25-Jun, IS-007), L1415 (tick fail-safe snap, 23-Jun, IS-129); docs/audit/exit_rejection_hard_kill_forensics_22jul2026.md L34-56, L68, L125-142, L250-266 (Decision 7 and the failure ladder, IS-113) and L69 (the adapter snap as the sole chokepoint, IS-122). |
| Comments and docstrings | read in every function of the allocation | TRM (IS-072 to IS-078, IS-127, IS-128); OP (IS-001 to IS-099, IS-119, IS-120, IS-121, IS-124, IS-126, IS-130 to IS-134, IS-136); LIM (IS-100 to IS-002); FEE (IS-006, IS-103); KS (IS-079 to IS-082); PH (IS-104); PM (IS-105); MW (IS-106); SS (IS-116, IS-117); main.py L1628 (IS-008) and L3080 (IS-136); LF register docstring (IS-123); ZA snap comments (IS-118); ProductResolver.resolve docstring (IS-125); core/time_authority.py (IS-135). |
| Function and variable names | read with the code | `_fire_hard_kill_for_unprotected_position`, `_emergency_market_exit` ("MARKET" in the name; the order is a marketable LIMIT unless no LTP), `_EXIT_RETRY_TTL_SEC`, `MAX_RETRIES`, `_LEG_TO_EXIT_REASON`, `skipped_unplaceable`; used in records only as corroboration, never alone. |
| Log and alert texts | read with the code | for example "LIMIT_TRIPLE_EXITS_FAILED_POSITION_UNPROTECTED" (OP L3612-3613, L3633-3634), "SL placement failed permanently" (OP L4016), "TGT retry gave up" (TRM L360-370); cited in the records where they state intent. |
| Tests (stated expectations only; never run) | tests/* (terms in 1.1) | tests/unit/test_tgt_retry.py (IS-114: never raises on a BrokerError reject, backoff schedule, skip guards, crash loop, health); tests/unit/test_h3_exit_retry_guard.py named in IS-111 (T1 to T4); no test states an expectation for SOFT_KILL, holidays, a failed candidate read, an SL-only result on the exit retry or a failed emergency order. |
| Earlier approved records | EV-HO entries; A01, A03, A04, A05, A09, A10 records as EV-HO quotes them | A01 C11, B-36; A03 P-05, P-36, P-37; A04 PR-10, PR-11, OA-16, OA-07, CS-10, RD-34; A05 IN-07, LF-13, LF-17; A09 GA-02, PD-05, PD-19; A10 AL-09, AX-09, AL-15, AL-20; A02 K-59, K-07 (section 2.3). |
| Rama's recorded intent | Decision Register (terms in 1.1); Open Issues Register rows; legacy texts recording Rama | Decision Register: only D-49 and D-52 (boundaries); no decision on these legacy behaviours. OIR A01-09 (history OPEN), A04-17 (history OPEN), A09-37 (treatment OPEN), A10-40 (history not asked; treatment OPEN): cited only. Rama's legacy "Decision 7" (22-Jul-2026: the hard kill is retained as an anomaly circuit-breaker) is recorded in OP L147-155 and the forensics document L49-56 (IS-001, IS-113), HISTORICAL. |

Stale or contradictory intent sources named (each in its record): FIX-028 docstring OP L1802-1804 and FIX-061 docstring
OP L3496 ("soft_kill") against OP-NS5 L141-160 (RQ-12); TRM L29-30 and L272 against KS L514-515 (RQ-01); OP L2726-2732
("single chokepoint") and LIM L552-556 ("NEVER") against LIM L253-254 and L317-318 ("fails open") (RQ-05); LIM
L114-120 and L543-546 ("NEVER raises") against LIM L589 (RQ-06); OP L431-437 (five terminal statuses) against KS L94-98
(four) (RQ-15); KS L1527-1533 (M-C8 conditional EXITING write) against OP L3817-3829 (RQ-14); OP L400-405 (EOD leg
reserved for EOD square-off) against OP L3982 (RQ-21); TRM L347 "(DEBUG only)" against L349 (RQ-30); OP L2746-2748 ("actually placed at the broker") against LIM L616-622 (RQ-26); CL L1931-1932, FEE L146-150 and L226-230 against FEE L213-236 (RQ-25); config/expected_managers.yaml
L193 ("ctor: main.py:2722") against main.py L3144 (section 11). Added at check: the comment over `delivery_enabled` (config/system_config.yaml L151-155, IS-436: "master CNC/delivery capability lock (default false)") against the committed value `true` (RQ-25, RQ-16). (added at check: AU2 check D.3; RESOLUTION 6 (AU2))

#### 6.1.4 Focused questions of AU2 and the records that answer them
| Question (direction, FOCUSED AUDIT QUESTIONS) | Records |
|---|---|
| Q2 (a) For every failure branch: protection live at the broker, local persistence, what the emergency exit or kill switch can observe | RQ-09, RQ-11, RQ-13, RQ-14, RQ-17, RQ-18, RQ-19, RQ-20, RQ-22, RQ-23, RQ-29; MATCH RQ-38, RQ-39, RQ-48, RQ-49 |
| Q2 (b) Retry eligibility, queueing, persistence, delivery, cancellation and stale items across SL and target paths | RQ-01 to RQ-08, RQ-10, RQ-24, RQ-25, RQ-27, RQ-28, RQ-30; MATCH RQ-32 to RQ-37, RQ-40, RQ-44, RQ-45, RQ-46, RQ-47 |
| Q2 (c) Exceptions losing a batch, suppressing later entries, preventing redelivery, leaving an untracked order | RQ-06, RQ-07, RQ-09, RQ-11, RQ-18, RQ-23, RQ-28, RQ-29 |
| Q2 (d) Soft-kill and hard-kill routes, intent arguments, rate limits, shutdown, emergency exit against documented intent | RQ-01, RQ-12, RQ-13, RQ-14, RQ-22, RQ-29, RQ-31; MATCH RQ-37, RQ-38, RQ-39 |
| Q2 (e) Prices and quantities before or after the adapter's snapping; recorded value against the broker order value | RQ-16, RQ-26; MATCH RQ-41 |
| Q7 (AU2 share) Failure-path states and transitions; sources of truth; divergence points | RQ-04, RQ-11, RQ-14, RQ-16, RQ-17, RQ-23, RQ-24, RQ-27, RQ-29 (summary in section 12, point 1) |
| Q8 (AU2 keys) Definition, schema, loader, default, validation, read sites, overrides, fallbacks, effectiveness | MATCH RQ-32 (`tgt_retry`, four keys, R-21), RQ-41 (`capital.emergency_exit_buffer_pct`, L1-011 added side); RQ-02 (no key for the market window); section 1.3 row 1 |

### 6.2 Disposition of every allocated item
STATUS: DONE (record IDs re-verified against sections 3 and 4 at the close, 20:26 IST)

Slice counts (inputs/allocation/AU2_ALLOCATION.txt): A 29, B 16, C 0, D 0, E 15, F 18, G 14, H 1 (93 lines); every line
below once. Added-side items (7) and the part-level H34 list (12) are listed as the writer's brief section 1 asks; they are not
slice lines.

#### 6.2.1 Points for the AUDIT (slice A, 29 lines)
| Item | Subject in brief | Disposition | Record(s) |
|---|---|---|---|
| A-036 (P2-S208 point 1) | Kill-switch call passes no intent; skips under SOFT_KILL too | CONFIRMED (TRM L273-278; KS L510-526); EXTENDED: TRM's own guard comment (L272) and design note (L29-30) give the reason "a kill/flatten is in progress", which SOFT_KILL does not start (INTERPRETATION, not FACT: TRM L29 "Skips while the kill switch is active" matches `is_active()` literally and L272 "kill/flatten" can be read to include a SOFT_KILL; the contract for SOFT_KILL is KS L565, IS-426; see RQ-01) (corrected at check: AU2 check B, A-036; RESOLUTION 6 (AU2)) Draft wording: «which SOFT_KILL does not start» | RQ-01 |
| A-037 (point 2) | Market window from module constants; no weekend, holiday or special session | CONFIRMED (TRM L282-290; MW L263-266); EXTENDED: the window is closed at 15:30 inclusive where MW.is_market_open is half-open | RQ-02 |
| A-038 (point 3) | Failed candidate read is a clean cycle; no crash-loop alert | CONFIRMED (TRM L292-299, L309-324, L129-162) | RQ-03 |
| A-039 (point 4) | Flag writes: no status predicate; move updated_at | CONFIRMED (SS L1658-1685; TRM L329-383) | RQ-04 |
| A-040 (point 5) | Wrong-side test only when the quote returns a band | NARROWED: without a band the formula target is on the profit side of the stored entry by construction (PM L100-116 with positive inputs and a non-zero risk; an entry equal to the SL gives a target equal to the entry, PM L113-115), so the missing test matters for that case and for the tgt_initial fallback (OP L2723-2724), which also runs for a SHORT whose computed target is 0 or less with positive inputs (PM L116) (corrected at check: AU2 check B, A-040; RESOLUTION 6 (AU2)) Draft wording: «without a band the formula target is on the profit side of the stored entry by construction (PM L100-116 with positive inputs), so the missing test matters for the tgt_initial fallback (OP L2723-2724)» | RQ-05 |
| A-041 (point 6) | place_tgt_only "NEVER raises"; catches only BrokerError | CONFIRMED (LIM L114-120, L543-546, L589); EXTENDED: TRM counts an escape as "failed" (TRM L309-322); on the exit retry's SL-exists route an escape leaves the tick callback (RQ-09) | RQ-06 |
| A-042 (point 7) | Missing symbol blocks every queued exit retry | CONFIRMED (OP L3444-3453; IC L223-236) | RQ-07 |
| A-043 (point 8) | Unlocked check-then-set registration; bound method cannot be de-duplicated or removed | CONFIRMED (OP L3398-3423; LF L211-244) | RQ-08 |
| A-044 (point 9) | No timer: 180 s drop only when a tick fires, no escalation | CONFIRMED as fact; the drop is what the H-3 intent states (OP L444-450, L3499-3504; SYSTEM_MAP L1375), relying on A12's G5b (pointer) | RQ-40 |
| A-045 (point 10) | Exception in a fired retry loses the other collected entries | CONFIRMED (OP L3485-3489); EXTENDED with P2-M01 (two store reads outside any try, OP L3523, L3536; the method has three tries, OP L3574, L3690, L3706, and the reads come before the first) (corrected at check: AU2 check B, A-045; RESOLUTION 6 (AU2)) Draft wording: «(two store reads before the only try, OP L3523, L3536)» | RQ-09 |
| A-046 (point 11) | SL-exists branch discards retry_tgt_for_trade's result | CONFIRMED (OP L3536-3542) | RQ-10 |
| A-047 (point 12) | SL-only result reaches insert_orders_atomic with price None; TypeError; live SL cancelled; hard kill | CONFIRMED (OP L3664-3703; OM L387; the TypeError step is INTERPRETATION, language semantics) | RQ-11 |
| A-048 (point 13) | soft_kill texts against the hard kill in the code | CONFIRMED (OP L1802-1804, L3497, "After MAX_RETRIES: triggers soft_kill and logs CRITICAL."; L3496 is "On failure: increments retry_count."; OP L141-160) (corrected at check: AU2 check B, A-048; RESOLUTION 6 (AU2)) Draft wording: «(OP L1802-1804, L3496; OP L141-160)» | RQ-12 |
| A-049 (point 14) | No kill-switch check in the exit retry and the emergency exit | CONFIRMED (OP L3431-3778, L3860-4024) | RQ-13 |
| A-050 (point 15) | EXITING after the emergency order; "already flat" leaves EXITING with no order | CONFIRMED (OP L3889-3895, L3958-3960); EXTENDED: OP's write has no status predicate, against KS's M-C8 twin (KS L1521-1545); an accepted order that does not fill leaves the trade outside the kill switch's trade-pass set (KS L93); its broker-position sweep (KS L1911-2010, MIS; CNC spared L1927-1933) acts on a non-zero position whatever the local status (see RQ-14) (corrected at check: AU2 check B, A-050; RESOLUTION 6 (AU2)) Draft wording: «leaves the trade outside the kill-switch flatten set (KS L93)» | RQ-14 |
| A-051 (point 16) | Resting-exit cancel omits REJECTED | CONFIRMED (OP L3835-3840); NARROWED in effect: no writer of a REJECTED SL or TGT orders row was found at 970aabf (the order monitor maps a broker REJECTED to FAILED, broker/order_monitor.py L782-783), so no effect is shown; EXTENDED: KS (L98, L1604-1611) and SEM (L370-371) use the same four values; OP's own terminal set has five (OP L431-437) | RQ-15 |
| A-052 (point 17) | Emergency quantity is the symbol's net across products, under the trade's intent | CONFIRMED (OP L3886-3896, L3935; PH L36-42) | RQ-16 |
| A-053 (point 18) | Failed positions read gives an unlogged fallback; which payloads read as flat | CONFIRMED as corrected at P2 CHECK A (PH L43-45, L62-68; ZA L1266-1288) | RQ-17 |
| A-054 (point 19) | Price helper outside any try; an exception skips the caller's hard kill | CONFIRMED (OP L3901-3910; callers L3622-3626, L3643-3647) | RQ-18 |
| A-055 (point 20) | SELL near one tick gives 0.0; adapter refuses; no MARKET fallback | CONFIRMED (PM L149-150, L30-57; OP L3903-3947; ZA L2106-2109) | RQ-19 |
| A-056 (point 21) | MARKET fallback without the protection band | CONFIRMED (OP L3908-3910, L3929-3937; ZA L505, L531-534) | RQ-20 |
| A-057 (point 22) | Emergency order recorded with leg "EOD" (exit reason EOD_SQUAREOFF) | CONFIRMED (OP L3963-3985, L415-419, L2299) | RQ-21 |
| A-058 (point 23) | Failed emergency order sends no alert | CONFIRMED (OP L3938-3947; contrast L4001-4022) | RQ-22 |
| A-059 (point 24) | _cancel_broker_orders passes a None id; no caller gets an outcome | CONFIRMED (OP L4576-4635; L3698-3701) | RQ-23 |
| A-060 (point 25) | Two callers of retry_tgt_for_trade on different threads; only the orders-table read guards | CONFIRMED (TRM L313; OP L3541, L2697-2700) | RQ-24 |
| A-061 (point 26) | Every retried TGT's fill-map entry says "LIMIT_TRIPLE" | CONFIRMED (OP L2784-2793); EXTENDED with P2-M02 (no DELIVERY gate, FEE L213-236), the exit-fill handler's product from the protocol (OP L2326-2337) and ORC L4458-4463 (pointer) | RQ-25 |
| A-062 (point 27) | Stored TGT and emergency prices are the pre-snap values | CONFIRMED (OP L2746-2769, L3963-3975; ZA L1383-1463, called at ZA L567-569, contract only) | RQ-26 |
| A-063 (point 28) | Restart loses the exit-retry queue with no database trace | CONFIRMED (OP L650-653, L3361-3429) | RQ-27 |
| A-064 (point 29) | resolve() outside a try on both retry paths; unreachable at the committed product_map | CONFIRMED (OP L2757, L3664; SYS L157-162); EXTENDED: the exit retry's no-resolver branch fires no hard kill (OP L3657-3662), where P1's twin does (OP L2979-2990) | RQ-28 |

#### 6.2.2 UNKNOWN items allocated (none) and the part-level H34 list (STUDY section 17 map)
No consolidated UNKNOWN item and no Open Issues Register entry is allocated to AU2 (slice C and D: 0 lines).
| H34 item (P2-S206 / P2-S207) | A11-U map | Static side checked | Result kept | Separate static record |
|---|---|---|---|---|
| (a) production values of every key | U-01 | committed values SYS L486-490, L206; loader CL L1931-1960; wiring main.py L3143-3154, L3084 | UNKNOWN / NOT ESTABLISHED | none (MATCH RQ-32, RQ-41 on the committed values) |
| (b) process across days or on non-trading days | U-02 | TRM window has no calendar test (TRM L282-290) | UNKNOWN / NOT ESTABLISHED | RQ-02 |
| (c) a flag write on an EXITING or CLOSED row | U-03 | no status predicate (SS L1658-1685) | UNKNOWN / NOT ESTABLISHED | RQ-04 |
| (d) exit retries queued, fired, dropped, lost, unticked or registered twice | U-02 | OP L3361-3489, L3510-3520 | UNKNOWN / NOT ESTABLISHED | RQ-07, RQ-08, RQ-09 (MATCH RQ-40) |
| (e) the SL-only result at the exit retry's persist step | U-02 | OP L3650-3703; OM L387 | UNKNOWN / NOT ESTABLISHED | RQ-11 |
| (f) emergency exit run and result (netted qty, fallback, failed order, tick mismatch, zero or non-finite price) | U-02 and U-10 | OP L3860-4024; PH L27-68; PM L127-153 | UNKNOWN / NOT ESTABLISHED | RQ-16, RQ-17, RQ-18, RQ-19, RQ-22, RQ-26 |
| (g) SDK and broker on a None cancel id; a failed cancel leaving a live leg | U-14 | OP L4607-4635 | UNKNOWN / NOT ESTABLISHED | RQ-23 |
| (h) two paths acting on one trade at once | U-03 | no kill-switch test, no in-flight marker (OP L3431-4024) | UNKNOWN / NOT ESTABLISHED | RQ-13, RQ-24 |
| (i) the terminal-status trigger in the production database | U-11 | core/schema.sql L287-300 (A03) | UNKNOWN / NOT ESTABLISHED | none (cited in RQ-04, RQ-14) |
| (j) broker protection on a MARKET order sent without the band | U-14 | OP L3929-3937; ZA L505, L531-534 | UNKNOWN / NOT ESTABLISHED | RQ-20 |
| (k) consumer thread held by a retry; log lines watched | U-07 and U-09 | OP L3488-3489 (retries run on the feed's consumer thread); alert paths | UNKNOWN / NOT ESTABLISHED | RQ-22 (no alert on failure), RQ-09 |
| P2-S207 HISTORICAL legacy runtime texts (OP L3870-3872; OP L151-155; OP L3758-3762) | U-18 | quoted words re-read at 970aabf | HISTORICAL; runtime UNKNOWN / NOT ESTABLISHED | none (cited in RQ-38, RQ-42, RQ-48) |

#### 6.2.3 Inherited items and records (slice B, 16 lines; fields quoted unchanged from EV-HO, ledger Revision 3; "…" is the ledger's own truncation)
| Item | Original topic and ID; owner; classification; status; treatment (unchanged) | A11's side | Record(s) |
|---|---|---|---|
| B-001 L1-001 | A01 C11. Owner: "A01 for `main.py`, `core/market_windows.py` and `utils/holiday_guard.py`; the consumers' constants belong to A04 (token monitor), A11 (TGT retry), A12 (reconciler), A15 (dashboard, watchman), A20 (pre-flight)." Classification: ISSUE; FACT, INTERPRETATION, OPEN QUESTION. Status: AGREED in part; OPEN QUESTION in part (A01-09: the exact calendar failure behaviour). Treatment: Group D (AGREED, 06-Nov-2026, with its exceptions); A01-09 (OPEN). | TRM uses its own module constants and the inclusive helper, with no weekend, holiday or special-session test; outside the window a cycle is a clean no-op | RQ-02; the kill-switch guard beside it RQ-01 |
| B-006 L1-006 | A01 B-36. Owner: "A01; the callers' owners (A05 live feed, A06 signal processor and webhook receiver, A10 order placer, A11 shadow tracker, A12 EOD, A18 regime and V3 capture) for their call sites." Classification: ISSUE; FACT. Status: AGREED. Treatment: Group D (AGREED, 06-Nov-2026, with its exceptions). | No P2 caller of the MarketWindows class; TRM passes an IST-aware time to the module function | RQ-43 |
| B-020 L1-020 | A03 P-05. Owner: "A03 (the setters); A11 (the retry manager); A12 (stuck-EXITING reader); A09 (governor windows)." Classification: ISSUE; FACT; INTERPRETATION. Status: AGREED. Treatment: A03 treatment group TG5 (AGREED, 11-Nov-2026). | TRM's three flag writes and their callers; no status predicate; updated_at moved | RQ-04 |
| B-090 L1-090 | A09 GA-02. Owner: "A09 (the two queries); A03 (the column's use as a clock, R-13; the writers' SQL); A10, A11, A12 and A13 (the callers that stamp `updated_at`, interface); A07 (SL-13, the script's day key)." Classification: "UNKNOWN / NOT ESTABLISHED, with MATCH parts. FACT; HISTORICAL; INTERPRETATION. UNKNOWN parts (a) to (f): no source states which P&L, which day key, w…". Status: "UNKNOWN / NOT ESTABLISHED (no treatment)". Treatment: "None (UNKNOWN / NOT ESTABLISHED items receive no treatment)". | The TGT flag writes can move a closed row's updated_at on a later day only if a flag stays set on a non-live row (the candidate read selects OPEN or PARTIAL rows, SS L1694-1696; a flag set before the close stays set); the EXITING writes of OP L3817-3829 also move updated_at. The governor's measure stays A09's UNKNOWN | RQ-04, RQ-14 |
| B-096 L1-096 | A10 AL-09. Owner: "A10 (the texts); A11 (what the protective methods do on failure)." Classification: "ISSUE (minor). FACT; HISTORICAL. The FIX-028 text describes behaviour differently in a way that changes meaning: its "on final failure, trigger soft_…". Status: OPEN QUESTION. Treatment: "A10 batch 8, item 5, T3: treatment OPEN (Open Issues Register A10-40); its finalised Phase 2 consideration carried forw…". | What P2's protective methods do on failure: three LTP retries, then the emergency exit and the hard kill; no soft_kill call anywhere in P2's code; TGT-retry give-up fires no kill | RQ-12 (texts), RQ-38 (behaviour); OIR A10-40 cited only |
| B-100 L1-100 | A10 AX-09. Owner: "MATCH: the lock use, the synchronous subscription and the transaction rule are as stated. Counted elsewhere: the unlocked sector counters (AE-10); the get-then-pop window (AX-02); the synchronous protective work inside `publish()…". Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only). Status: n/a (MATCH). Treatment: n/a (MATCH). | The exit-retry map is read and written under its lock; the registration flag is an unlocked check-then-set | RQ-45 (MATCH), RQ-08 (ISSUE) |
| B-101 L2-01 | A05 IN-07 (D-49). Owner: "A10 (the consumer's code and its classification); A05 (the cache's contract, which the record finds kept)." Classification: ISSUE; FACT; INTERPRETATION. Status: AGREED. Treatment: A05 treatment group TG12 (AGREED, 17-Nov-2026). | The "is None" test cannot run; the raise escapes the tick callback | RQ-07 |
| B-102 L2-02 | A04 PR-10 (D-49). Owner: "A04 (the helper's symbol-net contract); A13 (the kill switch's flatten and retry decisions; boundary); A10 (the emergency exit; boundary)." Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL. Status: AGREED. Treatment: A04 treatment group TG25 (AGREED, 13-Nov-2026). | The emergency exit flattens the symbol's net across products under the trade's intent | RQ-16 |
| B-103 L2-03 | A04 PR-11 (D-49). Owner: "A04 (the helpers; the adapter's unlogged failure classes are parts RD and RL); A13 and A10 (the callers' logs; boundary)." Classification: ISSUE; FACT; INTERPRETATION. Status: AGREED. Treatment: A04 treatment group TG25 (AGREED, 13-Nov-2026). | The emergency exit logs neither a failed read nor the fallback; a malformed-but-empty payload reads as flat | RQ-17 |
| B-108 L2-08 | A05 LF-13 (A10 AUDIT pointer). Owner: "A05." Classification: ISSUE; INTERPRETATION; FACT; HISTORICAL. Status: AGREED. Treatment: A05 treatment group TG3 (AGREED, 17-Nov-2026). | OP registers a bound method once per OrderPlacer behind an unlocked flag; never removed | RQ-08 |
| B-109 L2-09 | A05 LF-17 (A10 AUDIT pointer). Owner: "A05 (the feed); A10 (the subscribing caller); A15 (the census)." Classification: ISSUE; FACT; HISTORICAL; INTERPRETATION. Status: AGREED. Treatment: A05 treatment group TG8 (AGREED, 17-Nov-2026). | The exit retry subscribes a token when the feed and the cache are wired, which the committed wiring does (main.py L3080, L3088) | RQ-44 |
| B-118 R-09 | A04 OA-16 [record L2283; AFR L780]. Classification and status: ISSUE; FACT; INTERPRETATION; OPEN QUESTION / AGREED. Owner text: "A04 (the chokepoint's default); A10, A11, A12, A13 (each caller's order type and fallback)." AU3 and AU4 add their sides later. | The emergency exit's MARKET fallback passes no market_protection | RQ-20; OIR A04-17 cited only |
| B-130 R-21 | A02 K-59 [table L2326; not in AFR]. MATCH (AUDIT table; not in AFR). "`tgt_retry` (L486; 4)". Owner text: "A11". | The four keys: definition, loader, defaults, validation, read site, effect | RQ-32 |
| B-137 R-28 | A03 P-36 [table L1792; not in AFR]. MATCH (AUDIT table; not in AFR). "TGT retry reads and SL lookup". Owner text: "A03; A10, A11". | The candidate, context and SL reads used by TRM and OP; their exception path on the exit retry | RQ-34 (MATCH); RQ-09 (exception path); RQ-15 (SL lookup's five statuses against the cancel's four); OIR A03-33, A03-34 cited only |
| B-138 R-29 | A03 P-37 [table L1793; not in AFR]. MATCH (AUDIT table; not in AFR). "TGT flag setters (contract part)". Owner text: "A03; A11". | The setters' contract as TRM and OP use it | RQ-35 (MATCH, contract part); RQ-04 (predicate) |
| B-165 M2 A04 OA-07 | "a broker 429 on "an exit placed by A11 to A13" is raised once to its caller" (pointer, D-42 (2) form; no extra fieldwork) | P2's code meets the subject: TGT-only placement catches a BrokerError as "failed"; the exit retry's TGT leg gives the SL-only result; its SL leg reaches the non-LTP branch; a failed emergency order returns False | pointer to RQ-06, RQ-11, RQ-22, RQ-29 |

Items for which AU2 is an added side (manifest "also: AU2"; not slice lines):
| Item | Original topic and ID (fields unchanged in EV-HO) | AU2's A11-side facts | Record(s) | Disposition |
|---|---|---|---|---|
| L1-011 | A02 K-07, ISSUE; FACT; AGREED in part; OPEN QUESTION in part | The emergency exit reads the configured `capital.emergency_exit_buffer_pct` (main.py L3084 -> OP L593, L624, L3905); no constant bypass in P2's code | RQ-41 | disposition in AU4 |
| L1-045 | A04 CS-10, ISSUE; FACT; INTERPRETATION; AGREED | Tick from IC.tick_size with DEFAULT_TICK fallback (OP L4026-4034); rounding away from the LTP (PM L149-152); the adapter snaps again (contract) | RQ-41, RQ-26 | disposition in AU4 |
| L1-084 | A09 PD-05, ISSUE (minor, latent); OPEN QUESTION | The emergency exit neither checks a 0.0 result nor wraps the helper | RQ-19, RQ-18 | disposition in AU5 |
| L1-097 | A10 AL-15, MATCH | Protection after a kill fires: the TGT retry skips under any kill state; the exit retry and the emergency exit do not check the kill switch | RQ-01, RQ-13 | disposition in AU1 |
| L1-099 | A10 AL-20, MATCH | P2's uses of the clamped price and `placeable` (LIM L559-577; OP L2741-2748); FH-36 cited only | RQ-05, RQ-26 | disposition in AU1 |
| R-38 | A04 RD-34, MATCH | _fetch_ltp reads `get_quote_raw` with the "NSE:" key and keeps a positive last_price (OP L4036-4064) | RQ-41 | disposition in AU6 |
| R-49 | A09 PD-19, MATCH | calc_tgt_price at OP L2715 (positivity test and tgt_initial fallback) and OP L3565 (no test; P2-M04): call site and use only | RQ-05, RQ-29 | disposition in AU5 |

#### 6.2.4 Function coverage (slice E, 15 lines)
| E-ID | Function (TRM) | Outcome |
|---|---|---|
| E-063 | `__init__` L53-98 | RQ-32 (key clamps), RQ-36 |
| E-064 | `start` L102-120 | RQ-36 |
| E-065 | `stop` L122-127 | RQ-36 |
| E-066 | `_loop` L129-138 | RQ-36, RQ-03 |
| E-067 | `_record_cycle_success` L142-162 | RQ-36, RQ-03 |
| E-068 | `_record_cycle_failure` L164-181 | RQ-36 |
| E-069 | `_crash_alert_due` L183-192 | RQ-36 |
| E-070 | `_fire_crash_alert` L194-214 | RQ-36 |
| E-071 | `health_snapshot` L216-240 | RQ-36 |
| E-072 | `_backoff_for` L244-246 | RQ-33 |
| E-073 | `_is_due` L248-258 | RQ-33 |
| E-074 | `run_once` L260-267 | RQ-36 |
| E-075 | `_run_once_locked` L269-324 | RQ-01, RQ-02, RQ-03, RQ-37, RQ-34, RQ-24, RQ-06 |
| E-076 | `_apply_outcome` L326-383 | RQ-35, RQ-33, RQ-04, RQ-30 |
| E-077 | `_notify` L385-394 | RQ-33, RQ-35 |

#### 6.2.5 FH coverage (slice F, 18 lines; P2's branches)
| FH row | Branch (P2 side) | Outcome |
|---|---|---|
| FH-11 | TgtOnlyResult LIM L112-128: fields read by OP (placed, unplaceable, ids, tgt_price) | RQ-35, RQ-46; docstring "NEVER raises" RQ-06 |
| FH-11 | ExitLegsResult LIM L73-109 on the exit retry: tgt_placed not read | RQ-11 |
| FH-12 | _circuit_limits at its P2 caller LIM L557 (fail-open; band gate only when a band exists) | RQ-05 |
| FH-14 | _verify_exits_placed at its P2 caller OP L3763 (keywords) | RQ-42 |
| FH-17 | call OP L2753 (no-resolver cancel of the retried TGT) | RQ-28 |
| FH-17 | call OP L2776 (persist-failure cancel of the retried TGT) | RQ-46 |
| FH-17 | call OP L3698 (exit-retry persist-failure cancel of [SL, TGT]) | RQ-11, RQ-23 |
| FH-17 | call OP L3856 (resting-exit cancel) | RQ-15, RQ-23 |
| FH-17 | body OP L4576-4635 (P2 side) | RQ-23 |
| FH-18 | guards (closed, qty, SL standing, live TGT) | RQ-35, RQ-24 |
| FH-18 | side and intent from the ENTRY product | RQ-25 |
| FH-18 | TGT computation and tgt_initial fallback (FH-36 cited only) | RQ-05 |
| FH-18 | placement result handling | RQ-06, RQ-35 |
| FH-18 | no-resolver branch; resolve() outside a try | RQ-28 |
| FH-18 | persist, persist failure, fill map, track | RQ-46, RQ-26, RQ-25 |
| FH-19 | FEE.place_deferred_tgt_only: no intent or DELIVERY test | RQ-25 |
| FH-20 | band gate | RQ-05 |
| FH-20 | place_order and its except | RQ-06 |
| FH-20 | empty id; success | RQ-35, RQ-26 |
| FH-21 | map and lock | RQ-45 |
| FH-21 | _live_feed, _ltp_callback_registered | RQ-08 |
| FH-21 | _EXIT_RETRY_TTL_SEC; _ExitRetryParams (MAX_RETRIES 3, enqueued_at) | RQ-40, RQ-12, RQ-27 |
| FH-22 | queue under the lock | RQ-45 |
| FH-22 | subscription conditions | RQ-44 |
| FH-22 | registration; dead "not in cache" branch; except | RQ-08, RQ-07 |
| FH-22 | memory-only state | RQ-27 |
| FH-23 | mapping loop under the lock | RQ-07 |
| FH-23 | tick filter (ltp <= 0) | RQ-40 |
| FH-23 | delete, then retries outside the lock with no try | RQ-09 |
| FH-24 | stale drop; trade re-read; SL-exists branch | RQ-40, RQ-10, RQ-09 |
| FH-24 | LTP re-queue; exhaustion; non-LTP branch | RQ-38, RQ-12, RQ-29 |
| FH-24 | is_gtt branch (to P5's _finalize_cnc_gtt; pointer) | RQ-27 (P7-S130 dependency noted); body P5's |
| FH-24 | no-resolver; resolve() | RQ-28 |
| FH-24 | persist and persist failure | RQ-11, RQ-47 |
| FH-24 | registration, verification, track failure | RQ-47, RQ-42 |
| FH-25 | _is_ltp_validation_error | RQ-38 (the classifier's order, SLUnplaceableError first, OP L3341-3342); RQ-51 (the numeric branch, `exc.context.get("kite_status_code") == 16418`, OP L3343-3346, which A04 OA-04 records as comparing a field the adapter fills with the HTTP status) (corrected at check: AU2 check B, FH-25; RESOLUTION 4) Draft wording: «RQ-38» |
| FH-26 | hard-kill helper: call and consequence | RQ-39, RQ-13; the persisted trigger label RQ-31 |
| FH-27 | _mark_trade_exiting | RQ-14 |
| FH-28 | _cancel_trade_resting_exits | RQ-15, RQ-29 |
| FH-29 | resting cancel; positions read; "already flat" | RQ-15, RQ-16, RQ-17, RQ-49, RQ-14 |
| FH-29 | LTP, tick and price (with _fetch_ltp, _tick_for) | RQ-41, RQ-18, RQ-19 |
| FH-29 | order, failure, MARKET branch | RQ-20, RQ-22 |
| FH-29 | EXITING, persist (leg EOD), fill map, track | RQ-14, RQ-21, RQ-26; RQ-50 (the failure path: OP L3996-3999 logs ERROR "order_placer.emergency_market_exit_track_failed" and the method returns True with the closing order partly or wholly unrecorded, P2-S154) (added at check: AU2 check B, FH-29; RESOLUTION 4) |
| FH-29 | alert after acceptance | RQ-48 |
| FH-35 | _LEG_TO_EXIT_REASON (EOD leg) | RQ-21 |
| FH-35 | _PROTOCOL_TO_PRODUCT (at the exit fill of a retried TGT, OP L2328) | RQ-25 |
| FH-35 | _TERMINAL_ORDER_STATUSES (Guard 2) | RQ-35, RQ-15 |
| FH-35 | emergency_exit_buffer_pct | RQ-41 |
| FH-35 | smart_tgt_manager and config, breakeven_manager | not used by P2's code (OP L2660-2823, L3330-4064 read in full) |
| FH-36 | LIM L560; OP L2715 (with L2720); OP L3565 (with L3570) | cited only (D-49, D-52 D1); citing records RQ-05 (LIM L560, OP L2715), RQ-26 (LIM L557-577, "FH-36 cited only") and RQ-29 (OP L3565); RQ-11 does not cite FH-36 or OP L3565 (corrected at check: AU2 check B, FH-36; RESOLUTION 6 (AU2)) Draft wording: «citing records RQ-05 (LIM L560, OP L2715), RQ-29 and RQ-11 (OP L3565)» |

#### 6.2.6 STUDY coverage (slice G, 14 lines) and the section 19 line (slice H, 1 line)
| Slice line | Records |
|---|---|
| G STUDY 4.1 The TGT-retry manager | RQ-01, RQ-02, RQ-03, RQ-04, RQ-30; MATCH RQ-32 to RQ-37 |
| G STUDY 4.2 The TGT-only re-placement chain (FH-18 to FH-20) | RQ-05, RQ-06, RQ-25, RQ-26, RQ-28; MATCH RQ-35, RQ-46 |
| G STUDY 4.3 The exit-retry mechanism (FH-21 to FH-25) | RQ-07 to RQ-12, RQ-27, RQ-29; MATCH RQ-38, RQ-40, RQ-42, RQ-44, RQ-45, RQ-47; RQ-51 (FH-25's numeric branch) (added at check: AU2 check B, STUDY 4.3; RESOLUTION 4) |
| G STUDY 4.4 The hard kill, the EXITING mark and the resting-exit cancel (FH-26 to FH-28) | RQ-13, RQ-14, RQ-15, RQ-31; MATCH RQ-39 |
| G STUDY 4.5 The emergency market exit | RQ-16 to RQ-22, RQ-26; MATCH RQ-41, RQ-48, RQ-49; RQ-50 (the failure path of the persist, registration and track step, OP L3962-3999) (added at check: AU2 check B, STUDY 4.5; RESOLUTION 4) |
| G STUDY 4.6 Cancels in the failure and retry paths (FH-17, P2 side) | RQ-23, RQ-15, RQ-11, RQ-28; MATCH RQ-46 |
| G STUDY 4.7 Duplicate-action and ordering guards (E20) | RQ-24, RQ-13, RQ-08, RQ-10, RQ-14 |
| G STUDY 4.8 FH-35 as used, and the configuration keys read (H29) | RQ-21, RQ-25, RQ-15; MATCH RQ-32, RQ-41 |
| G STUDY 4.9 Threads, locks, restart, errors and precision (H30 to H32; C11) | RQ-09, RQ-22, RQ-26, RQ-27; MATCH RQ-36, RQ-43, RQ-45 |
| G STUDY 4.10 The cited-only row FH-36 | cited only (D-49, D-52 D1): RQ-05, RQ-26, RQ-29 cite it (not RQ-11) (corrected at check: AU2 check B, STUDY 4.10; RESOLUTION 6 (AU2)) Draft wording: «RQ-05, RQ-11, RQ-29 cite it» |
| G STUDY 4.11 Inherited items, M1 records and the M2 pointer (P2 side) | section 2.3 |
| G STUDY 4.12 UNKNOWNs and points for the AUDIT | sections 2.1 and 2.2 |
| G STUDY 4.13 Boundary pointers and scope questions | section 5 (pointers); SQ-1 and SQ-2 stay P7-S119 and P7-S120, allocation notes, unchanged (section 12) |
| G statements line (214 statements) | read in full: P2-S001 to P2-S210, P2-M01, P2-M02, P2-M04, P2-M05 (P2-M03 not adopted); statements found wrong or stale at the baseline: section 11; all 210 P2-S statements and the four adopted P2-M statements are cited somewhere in the draft; 45 are not cited in a record (sections 3 and 4) and their subjects are covered by records except P2-S154 (RQ-50) and P2-S082 with P2-S081 (RQ-51) (added at check: AU2 check B, statements line; RESOLUTION 4) |
| H P7-S129, P7-S130, P7-S132 | OPEN FOR RAMA, preserved; P7-S129: no AU2 record (AU5); P7-S130: RQ-27; P7-S132 SQ2: RQ-29 (not RQ-06: its TGT-only abort reaches neither the emergency exit nor the hard kill; P7-S132 SQ2 kept as its cross-reference) (corrected at check: AU2 check B, H line; RESOLUTION 9.1) Draft wording: «P7-S132 SQ2: RQ-29 and RQ-06 (shutdown part)»; section 10 |

### 6.3 ISSUE and UNKNOWN records
STATUS: DONE (31 records, RQ-01 to RQ-31: 31 ISSUE, 0 UNKNOWN / NOT ESTABLISHED)

##### RQ-01 — The TGT retry skips under SOFT_KILL as well as HARD_KILL (ISSUE)
- Area and flow: A11, TGT retry (STUDY 4.1), the kill-switch guard of TGTRetryManager._run_once_locked (E-075); A13's
  KillSwitch.is_active (contract only).
- Issue category: intended against actual; consistency across components (examined: intended against actual; logic;
  flow and state; failure handling; consistency across components; weakness).
- Intended behaviour and source: "Skips while the kill switch is active (a flatten is in progress, not a target)" (TRM
  L29-30, IS-073); "Guard: never place TGTs while a kill/flatten is in progress." (TRM L272, IS-127);
  is_active: "intent="exit"   -> True only for HARD_KILL (soft_kill allows exits)" (KS L514-515, IS-079); the
  19-Jun design entry says "skip while the kill switch is active" without a qualifier (docs/SYSTEM_MAP.md L1860-1880,
  IS-110). All HISTORICAL. Added at check: the soft_kill docstring, KS L565, "Activate SOFT_KILL: block new entry orders; allow exits and monitoring." (IS-426, HISTORICAL; A13's file, contract), which states the contract directly. (added at check: AU2 check A, RQ-01 (2); RESOLUTION 6 (AU2))
- Actual code path: TRM L273-278 calls `self._kill_switch.is_active()` with no argument; the default intent is "entry"
  (KS L510), which returns True for SOFT_KILL or HARD_KILL (KS L519-520); the cycle returns an empty list before the
  candidate read (TRM L276) and counts as clean (TRM L136-137, `else: self._record_cycle_success()`; L134-135 is the failure branch; L142-162). The kill switch is wired (main.py L3148; L3147 is the notifier line). (corrected at check: AU2 check A, RQ-01 (lines); RESOLUTION 6 (AU2)) Draft wording: «(TRM L134-136, L142-162). The kill switch is wired (main.py L3147).»
- Actual behaviour and effective value: FACT: under SOFT_KILL no TGT retry is attempted; flags, counts and timestamps
  do not move (no bump), so retries resume when the state leaves SOFT_KILL; a TGT owed while SOFT_KILL lasts to the close
  is never placed and the position exits by its SL or the EOD square-off. Whether SOFT_KILL was ever active while a TGT
  was owed is UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead P2-S011 to P2-S013, P2-S208 point 1. The reason TRM gives for the guard is a flatten in
  progress; only HARD_KILL dispatches a flatten (KS L700-705); a TGT is an exit order, which KS documents SOFT_KILL as
  allowing. The code passes the entry intent and so applies the guard more widely than TRM's own reason and KS's
  contract state. SYSTEM_MAP's unqualified "active" can be read either way (INTERPRETATION). Added at check: the reading that the guard's reason excludes SOFT_KILL (that SOFT_KILL "does not start" what TRM L272 names) is INTERPRETATION, not FACT: TRM L272 "never place TGTs while a kill/flatten is in progress" can be read as covering SOFT_KILL (a kill), and TRM L29 "Skips while the kill switch is active" matches `is_active()` literally; SYSTEM_MAP L1872-1873 reads "skip while the kill switch is active or outside market hours". Consistency evidence (FACT): the reconciler's exit-side decisions call `is_active("exit")` (ORC L2030, L4220) where TRM's exit-order guard uses the entry default. (added at check: AU2 check A, RQ-01 (2), (3); RESOLUTION 6 (AU2))
- Result and classification: ISSUE, as a conflict between sources that the code resolves one way (KS L514-515 and L565 against the literal TRM L29, L272 and SYSTEM_MAP L1872-1873). FACT; HISTORICAL; INTERPRETATION (the reading of "active"; the reading of TRM L272). (corrected at check: AU2 check A, RQ-01 (3); RESOLUTION 6 (AU2)) Draft wording: «ISSUE. FACT; HISTORICAL; INTERPRETATION (the reading of "active").» KNOWN DEFECT considered:
  (a) holds (the guard); (b) holds (the default argument selects SOFT_KILL for certain); (c) holds (SOFT_KILL is a
  documented kill state, KS L510-517); (d) fails (SYSTEM_MAP L1860-1880's unqualified wording does not contradict the outcome; (d) fails also because the sources conflict, TRM L29 and L272 read literally matching the outcome). Not given. (corrected at check: AU2 check A, RQ-01 (3); RESOLUTION 6 (AU2)) Draft wording: «(SYSTEM_MAP L1860-1880's unqualified wording does not contradict the outcome). Not given.»
- Severity or impact: not minor: a protective exit order (the TGT) is not placed while SOFT_KILL lasts. Not latent: the
  committed wiring passes the kill switch and SOFT_KILL is a normal state of A13's switch.
- Owner: A11 (TRM's call); A13 (is_active's contract, unchanged).
- Cross-reference: A-036; L1-097 (added side, disposition in AU1); RQ-13 (the other exit paths make no kill-switch call);
  RQ-37 (the read's fail-open).
- Depends on: none.
- Rama: Rama's intent would be needed on whether the TGT retry should run during a soft kill (section 8, D-01).

##### RQ-02 — The TGT retry's market window: module constants, no calendar test (ISSUE (latent))
- Area and flow: A11, TGT retry (STUDY 4.1), the market-hours guard of _run_once_locked (E-075); A01's MW and holiday
  guard (call sites only).
- Issue category: consistency across components; intended against actual (examined: intended against actual; logic;
  flow and state; failure handling; consistency across components; weakness).
- Intended behaviour and source: "only place during market hours (a resting TGT pre-open/overnight is pointless and may
  be rejected)" (TRM L280-281, IS-127) and "outside market hours (a resting TGT pre-open is pointless)" (TRM L29-30,
  IS-073); MW presents itself as the "Stateless authority for NSE market time windows (entry, market hours, EOD
  square-off, holiday/next trading day)" (MW L3-4, IS-106); A01 C11 records the repeated rules as an ISSUE (AGREED in
  part; A01-09 OPEN). HISTORICAL.
- Actual code path: TRM L282-290: `is_within_market_hours(now.time(), DEFAULT_MARKET_OPEN, DEFAULT_MARKET_CLOSE)`, the
  module constants 09:15 and 15:30 (MW L25-26) and the inclusive test `open_t <= now_t <= close_t` (MW L263-266); no
  date, weekend, holiday or special-session test; the `trading_hours` keys are not read (lead: P2-S184 (f)). The shared
  MarketWindows.is_market_open tests holidays and weekends (is_trading_holiday, MW L93-106), uses special-session times
  (MW L75-89) and a half-open interval (MW L132-141). main.py does not start on a non-trading day (main.py L2098-2102).
- Actual behaviour and effective value: FACT: on a regular trading day the retry runs 09:15:00 to 15:30:00. On a
  non-trading day the process normally is not running (main.py L2102); a process that runs into one, or a calendar day
  with special-session or shortened times, gets TRM's fixed window: attempts while the market is closed are refused by
  the broker (INTERPRETATION) and each counts toward the five-attempt give-up (TRM L355-371), so a TGT can be given up
  before the next session, and a session outside 09:15 to 15:30 gets no retry. Production calendars and run spans are
  UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead P2-S014 to P2-S019, P2-S208 point 2. The code demonstrates a second, narrower rule beside
  the shared authority, the consistency weakness A01 C11 names, with a consequence on TRM's give-up counter.
- Result and classification: ISSUE (latent), the A11 side of A01 C11. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT
  considered: (a) fails for the calendar case (TRM has no mechanism for holidays, weekends or special sessions); not
  given.
- Severity or impact: latent: the case needs the process to run on a non-trading day or a special-session calendar entry,
  neither of which the committed start-up (main.py L2098-2102) produces by itself. Not minor: TGT placement and the
  give-up count change in that case.
- Owner: A11 (TRM's constants, as A01 C11's owner text assigns "A11 (TGT retry)"); A01 (MW, holiday guard).
- Cross-reference: A-037; L1-001; L1-006 (RQ-43); P2-S206 (b) (U-02).
- Depends on: none.
- Rama: Rama's intent would be needed only on which calendar the TGT retry should follow (A01-09's history is OPEN;
  section 8, D-02).

##### RQ-03 — A failed candidate read is a clean cycle and never reaches the crash-loop alert (ISSUE)
- Area and flow: A11, TGT retry (STUDY 4.1): _run_once_locked (E-075), _loop (E-066), _record_cycle_success (E-067),
  health_snapshot (E-071).
- Issue category: failure handling; intended against actual (examined: intended against actual; flow and state; failure
  handling; consistency across components; weakness).
- Intended behaviour and source: "a *persistent* cycle exception ... used to spin silently — 840 ERRORs/day, ZERO alerts
  ... Now N consecutive failures fire ONE throttled CRITICAL so a dead safety daemon surfaces in minutes, not days" (TRM
  L84-89, IS-074); "A clean cycle (incl. a no-op skip — kill-switch / off-hours / not-due)" (TRM L143, IS-075),
  which lists the no-op skips counted clean and not a failed read; "``ok`` is False iff the worker thread should be
  running but is dead or in a sustained crash-loop — so a silently-dead safety daemon turns /health 503" (TRM L217-220,
  IS-076); the 24-Jun post-mortem (docs/SYSTEM_MAP.md L1408-1414, IS-112). HISTORICAL.
- Actual code path: TRM L292-299: get_tgt_retry_candidates() inside a try; any exception gives ERROR
  "tgt_retry_manager.candidate_query_failed" and `return outcomes` (an empty list). run_once returns normally, so _loop
  calls _record_cycle_success (TRM L136-137, the `else:` of the try at L132-135) (corrected at check: AU2 check A, RQ-03; RESOLUTION 6 (AU2)) Draft wording: «(TRM L134-136)», which resets `_consecutive_failures` to 0 and stamps
  `_last_clean_cycle_at` (TRM L159-161); health_snapshot reports "running", ok True (TRM L227-233). The read itself
  catches nothing (SS L1687-1699 through fetch_all).
- Actual behaviour and effective value: FACT: a persistent read failure gives one ERROR line per cycle (every 30 s at the
  committed `poll_interval_sec`, SYS L488) and never the CRITICAL crash-loop alert (TRM L194-214) or a /health 503; no
  TGT is retried while every liveness signal reports healthy. Whether a read ever failed is UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead P2-S022, P2-S046, P2-S208 point 3. The 24-Jun fix added the detector for exactly this
  class (a persistent cycle error spinning silently); the read's own handler keeps such an error from reaching it.
- Result and classification: ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (a) holds (the crash-loop detector is the
  mechanism for a persistent cycle failure); (b) holds (the handler at TRM L294-299 returns normally, so the detector
  cannot count the failure); (c) not established (the case needs a persistent database read failure, whose occurrence
  under the documented set-up is not established); (d) holds (no source says a failed read is a clean cycle). Not given.
- Severity or impact: not minor: it hides a dead safety daemon from the operator alert and the /health check, the
  detection the post-mortem added.
- Owner: A11 (TRM); A03 (the read, contract only).
- Cross-reference: A-038; RQ-36 (the crash-loop path, MATCH); P2-S206 (k).
- Depends on: none.
- Rama: not needed for the classification (the sources agree).

##### RQ-04 — The TGT-retry flag writes have no status predicate and move updated_at (ISSUE)
- Area and flow: A11, TGT retry (STUDY 4.1): _apply_outcome (E-076) through A03's setters; A12's stuck-EXITING reader
  and A09's governor (pointers).
- Issue category: flow and state; consistency across components (examined: intended against actual; flow and state;
  failure handling; consistency across components; weakness).
- Intended behaviour and source: the stuck-EXITING reader treats updated_at as "the moment they entered EXITING"
  (SS L1470-1471, IS-117); the setters' docstrings say what each write does ("Clear the TGT-retry flag (on success
  or give-up)", SS L1659; "Record a TGT retry attempt", SS L1669, IS-116) and name no status condition; A03 P-05
  (ISSUE, AGREED, TG5) records the same writes as an ISSUE. A status predicate for these writes is not stated by any
  source. HISTORICAL.
- Actual code path: TRM L329-330 (placed), L346-348 (skipped_closed, skipped_no_sl, skipped_has_tgt), L356 (bump) and L357-358 (give-up; L355 is a comment) (corrected at check: AU2 check A, RQ-04; RESOLUTION 6 (AU2)) Draft wording: «L345-348 (skipped_closed, skipped_no_sl, skipped_has_tgt), L355 (bump) and L356-357 (give-up)» call SS clear_needs_tgt_retry (SS L1658-1666: UPDATE trades SET needs_tgt_retry = 0, updated_at = ?
  WHERE trade_id = ?) and bump_tgt_retry (SS L1668-1685: count + 1, tgt_last_retry_at and updated_at = now, WHERE
  trade_id = ? only). The only status filter is the cycle's candidate read (SS L1694-1696: OPEN or PARTIAL). The
  terminal-status trigger guards only a change of status (core/schema.sql L291-300, BEFORE UPDATE OF status), so these
  writes pass on any row.
- Actual behaviour and effective value: FACT: a trade that leaves OPEN or PARTIAL between the candidate read and the
  write (P2's emergency exit or the exit-fill path) is still written: its updated_at moves to the write time. On an
  EXITING row this restarts the age that the stuck-EXITING reader measures (INTERPRETATION; by the length of the cycle's
  remaining work). The manager does not write a row that was already closed when the cycle's read ran; a write on a later
  IST date than the close would need a cycle to run past midnight, which the 09:15 to 15:30 window does not show (lead:
  P2-S039). Whether any write landed on an EXITING or CLOSED row is UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead P2-S030 to P2-S039, P2-S208 point 4. The A11 side of A03 P-05 is confirmed as stated; for
  A09 GA-02 (UNKNOWN) the A11-side answer is that the manager's writes reach a closed row only inside one cycle.
- Result and classification: ISSUE (the A11 side of A03 P-05; A09 GA-02 stays UNKNOWN / NOT ESTABLISHED). FACT;
  INTERPRETATION. KNOWN DEFECT: not considered: (a) fails (no mechanism guards the write's status; the absence is the
  finding).
- Severity or impact: not minor: updated_at is the field A12's stuck-EXITING handling reads as the EXITING entry time
  (audit-trail and recovery timing), although no status, order or capital figure changes.
- Owner: A03 (the setters); A11 (TRM's calls); A12 (stuck-EXITING reader); A09 (governor windows), as A03 P-05's owner
  text gives them.
- Cross-reference: A-039; L1-020; L1-090; R-29 (RQ-35); RQ-14 (the EXITING write); P2-S206 (c) (U-03).
- Depends on: none.
- Rama: not needed (A03 P-05 is AGREED; no intent question at A11's side).

##### RQ-05 — The TGT retry's wrong-side test runs only when the quote returns a band (ISSUE (latent), with MATCH parts)
- Area and flow: A11, TGT-only re-placement (STUDY 4.2): OP.retry_tgt_for_trade (FH-18) and LIM.place_tgt_only (FH-20)
  with LIM._circuit_limits at L557 (FH-12, P2 side); clamp_exit_into_band at LIM L560 and calc_tgt_price at OP L2715
  with _resolve_fill_rr at L2720 are FH-36, cited only (D-49, D-52 D1).
- Issue category: intended against actual; consistency between sources (examined: intended against actual; logic and
  calculation; flow and state; failure handling; consistency across components; weakness).
- Intended behaviour and source: "NEVER place a wrong-side, instantly-marketable target" (LIM L552-556, IS-102);
  "the WRONG-SIDE invariant is now enforced inside the placeability gate (clamp_exit_into_band) at the single chokepoint"
  (OP L2726-2732, IS-088); "never place an unprofitable TGT" (docs/SYSTEM_MAP.md L1860-1880, IS-110); against
  these, the band read is "best-effort ... Returns (None, None) if unavailable so the caller places prices as-is" (LIM
  L253-254) and "no circuit data -> place as-is (gate fails open)" (LIM L317-318) (IS-002). HISTORICAL.
- Actual code path: OP L2713-2724 computes the TGT from entry_actual_price, sl_initial and the ratio (stored ratio if
  above 0, else 2.0, OP L4153-4178, L571), and falls back to tgt_initial when the result is 0 or less (OP L2723-2724: for a missing entry or SL, and also, with positive inputs, for a SHORT whose risk × ratio reaches the entry, PM L113-116 `entry - abs(entry - sl) * rr`); (corrected at check: AU2 check A, RQ-05 (1); RESOLUTION 6 (AU2)) Draft wording: «and falls back to tgt_initial when the result is 0 or less (OP L2723-2724, for a missing entry or SL);» OP L2733-2734 refuses a price of 0 or less; LIM L557 reads the band and LIM L559 calls the
  gate only `if upper_c or lower_c`; with no band the price is sent unchanged (LIM L579-588).
- Actual behaviour and effective value: FACT: with a band, the gate tests the clamped TGT against the fill and refuses a
  wrong-side one (MATCH part, as OP L2726-2732 and LIM L552-556 state). Without a band, no wrong-side test runs. For positive inputs and a non-zero risk the formula target lies on the profit side of the stored entry by construction (entry ± |entry − SL| × ratio, ratio above 0; PM L100-116, call and value only); an entry equal to the stored SL gives risk 0 and a formula target equal to the entry (PM L113-115), which is not on the profit side and is then tested against nothing without a band; so the missing test matters for that case and for the tgt_initial fallback, which runs when the stored entry or SL is missing or a SHORT's computed target is 0 or less, and is then tested against nothing (corrected at check: AU2 check A, RQ-05 (1); RESOLUTION 6 (AU2)) Draft wording: «For positive inputs the formula target lies on the profit side of the stored entry by construction (entry ± |entry − SL| × ratio, ratio above 0; PM L100-116, call and value only), so the missing test matters for the tgt_initial fallback, which runs only when the stored entry or SL is missing and is then tested against nothing» (entry_fill is that
  missing entry, OP L2739). Whether a band read failed, or a fallback ran, is UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead P2-S053 to P2-S062, P2-S208 point 5. The sources conflict ("NEVER" and "single
  chokepoint" against "fails open"); the code resolves the conflict in favour of placing as-is.
- Result and classification: ISSUE (latent), with MATCH parts (the gate with a band; the formula's side). FACT;
  HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) holds (the gate); (b) fails (with a band it works as its
  sources state; without one it is deliberately skipped); not given.
- Severity or impact: latent: the case needs a failed or absent band read together with a stored entry or SL of 0 or less, a SHORT whose computed target is 0 or less, or a stored SL equal to the entry (all inputs other than the committed ones). Note: LIM L317-318 ("gate fails open") is a comment in place_exits (the first placement); for place_tgt_only the governing text is `_circuit_limits`' docstring LIM L253-254. (corrected at check: AU2 check A, RQ-05 (2); RESOLUTION 6 (AU2)) Draft wording: «latent: the case needs a failed band read together with a stored entry or SL of 0 or less, which the committed values do not produce by themselves.» Not minor: the protective TGT order would differ.
- Owner: A11 (the TGT-only chain); A09 (the formulas, FH-36, cited only); A04 (the quote, contract).
- Cross-reference: A-040; L1-099 (added side, disposition in AU1); R-49 (added side, disposition in AU5); FH-12; FH-36.
- Depends on: none.
- Rama: not needed for the classification.

##### RQ-06 — place_tgt_only "NEVER raises" but catches only BrokerError (ISSUE)
- Area and flow: A11, TGT-only re-placement (STUDY 4.2): LIM.place_tgt_only (FH-20) and its result class TgtOnlyResult
  (FH-11, P2 side); its callers TRM L313 (E-075) and OP L3541 (exit retry, SL-exists branch).
- Issue category: failure handling; intended against actual (examined: intended against actual; flow and state; failure
  handling; consistency across components; weakness).
- Intended behaviour and source: "NEVER raises and NEVER touches the SL: a broker reject / empty broker_order_id returns
  ``placed=False`` so TGTRetryManager can schedule another attempt" (LIM L543-546, IS-102); "the method NEVER raises,
  so the caller can schedule another retry" (LIM L114-120, IS-101); FEE repeats "which never raises" (FEE L228-229,
  IS-103); the test states the expectation only for a BrokerError reject (tests/unit/test_tgt_retry.py L225-232,
  IS-114). HISTORICAL.
- Actual code path: LIM L579-599: `except BrokerError` only around place_order; OrderRejectedError, ProductNotSupportedError
  and BrokerRateLimitError are BrokerError subclasses (core/exceptions.py L158, L166, L228, L243; and L261, BrokerRateLimit429Error, the 429 the MATCH part relies on) (corrected at check: AU2 check A, RQ-06 (1); RESOLUTION 6 (AU2)) Draft wording: «(core/exceptions.py L158, L166, L228, L243)» and are caught;
  RateLimitAbortedError derives from TradingSystemError (core/exceptions.py L284), raised by the limiter's wait when the
  shutdown event is set (broker/rate_limiter.py L236-244), and ValueError from the adapter's validation, are not. No try
  surrounds OP L2736-2740 or FEE L232-236.
- Actual behaviour and effective value: FACT: such an exception leaves place_tgt_only and retry_tgt_for_trade. At TRM it
  is caught at L314-320 and counted as "failed" (bump; another attempt scheduled). On the exit retry's SL-exists branch
  (OP L3541) it leaves _retry_limit_triple_exits and the tick callback, which have no handler (RQ-09). The shutdown event
  is set before the manager is stopped (main.py L1629, L1756-1760), so a cycle in flight can meet the abort when it waits
  for a token. Occurrence UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead P2-S064 to P2-S066, P2-M05, P2-S208 point 6. The docstrings promise more than the except
  clause gives.
- Result and classification: ISSUE (intended against actual), with a MATCH part (every BrokerError, a 429 included, gives
  placed=False and "failed", as the test states). FACT; HISTORICAL. KNOWN DEFECT considered: (a) holds (the except clause
  is the never-raise mechanism); (b) holds for an exception outside BrokerError; (c) holds for the shutdown abort under
  FIX-060's documented shutdown (main.py L1628-1629); (d) contested: one tenable reading takes "NEVER raises" as
  absolute (LIM L114-120), another as scoped to the broker reject and empty id that LIM L543-546 names in the same
  sentence; contested, not given. Added at check (both readings checked): TRM itself provides for a raise from `retry_tgt_for_trade` ("counted at dispatch, success or raise", TRM L310-311, with the handler L314-320), and TgtOnlyResult's docstring ties "NEVER raises" to "the broker rejected the TGT or returned no id" in the same sentence (LIM L116-118); neither settles (d): the first shows the caller does not rely on the promise, the second scopes it as the second reading does; "contested" stands. (added at check: AU2 check A, RQ-06 (2); RESOLUTION 3.5)
- Severity or impact: on the TRM route an escape costs one counted attempt; on the exit-retry route it loses the batch
  (RQ-09). Not minor (retry delivery). The shutdown part needs a shutdown during a token wait.
- Owner: A11 (LIM's TGT-only method, A10's file); A04 (limiter and adapter, contract).
- Cross-reference: A-041; M2 A04 OA-07 (pointer); RQ-09; RQ-29.
- Depends on: none (the shutdown-abort part is a TGT-only placement, by TRM or the exit retry's SL-exists branch, and reaches neither the emergency exit nor the hard kill, TRM L314-320, which P7-S132 SQ2 names; P7-S132 SQ2 is kept as a cross-reference to a related route, RQ-29). (corrected at check: AU2 check A, RQ-06 (3), section G point 7; RESOLUTION 6 (AU2), 9.1) Draft wording: «- Depends on: P7-S132 (OPEN FOR RAMA), for the shutdown-abort part only.»
- Rama: not needed for the classification. (corrected at check: AU2 check A, RQ-06 (3); RESOLUTION 6 (AU2)) Draft wording: «- Rama: not needed for the classification; the shutdown route's examining topic is P7-S132's open question.»

##### RQ-07 — A queued exit retry whose symbol is missing from the instrument cache blocks every queued exit retry (ISSUE (latent)) (corrected at check: AU2 check A, RQ-07; RESOLUTION 3.1) Draft wording: «blocks every queued exit retry (ISSUE; KNOWN DEFECT (provisional))»
- Area and flow: A11, exit retry (STUDY 4.3): OP._add_to_exit_retry (FH-22) and OP._on_ltp_tick_for_retry (FH-23); A05's
  InstrumentCache.get_by_symbol (contract only).
- Issue category: failure handling; logic; consistency across components (examined: intended against actual; logic;
  flow and state; failure handling; consistency across components; weakness).
- Intended behaviour and source: "On first valid tick (LTP > 0), we retry placement up to MAX_RETRIES times" (OP
  L456-461, IS-086); stale entries are dropped after 180 s (OP L444-450, L3499-3504, IS-085); the code's own
  branch for a symbol with no cache row logs "exit_retry_symbol_not_in_cache" and moves on (OP L3402, L3419-3423);
  get_by_symbol's contract: "Raises: InstrumentNotFoundError: symbol not in cache." (IC L223-229). A05 IN-07 (ISSUE,
  AGREED, TG12) finds the cache's contract kept. HISTORICAL.
- Actual code path: OP L3386-3395 queues the entry first; OP L3401 calls get_by_symbol, which raises
  InstrumentNotFoundError for a missing symbol (IC L230-235; it never returns None), so the `is not None` test (L3402)
  and its else branch (L3419-3423) cannot run and the handler (L3424-3429) logs "exit_retry_subscribe_failed"; the entry
  stays queued. At every later tick batch, OP L3449-3453 calls get_by_symbol for every queued entry under the lock before
  any tick is matched; the raise leaves the callback (no handler in L3431-3489) and the feed logs it CRITICAL and goes on
  (LF L602-618). The only remover of an entry (L3485) and the only TTL test (L3511-3520) are never reached.
- Actual behaviour and effective value: FACT: while such an entry is queued, no queued exit retry for any trade fires,
  none is dropped as stale, and the feed logs one CRITICAL per tick batch until the process stops. The code places
  orders for symbols missing from the cache: the adapter's tick lookup falls back to 0.05 for an unknown symbol "so the
  fallback keeps the silver/ETF names PLACEABLE" (ZA L1383-1390), and LIMIT_TRIPLE, the only protocol with this queue, is the placer's default (the constructor argument OP L572, `default_order_protocol: str = "LIMIT_TRIPLE"`, stored at L617 and used at L961; main.py passes no `default_order_protocol`, so L572 governs; L555 is the class docstring's usage example). (corrected at check: AU2 check A, RQ-07; RESOLUTION 6 (AU2)) Draft wording: «is the placer's default (OP L555, L961).» Whether a missing-symbol entry was ever queued is UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead P2-S085 to P2-S087, P2-S208 point 7; docs/SYSTEM_MAP.md L1415 (IS-129) records
  signals for symbols absent from config/instruments.csv (the cache's source, IC L10; main.py L2441) reaching
  placement before the adapter's fallback.
- Result and classification: ISSUE, the A11 side of A05 IN-07 (whose record and classification stay A05's). FACT;
  HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) holds (the `is not None` test is the code's mechanism for a symbol with no row, L3402, L3452); (b) holds (get_by_symbol raises InstrumentNotFoundError for a missing symbol and never returns None, IC L223-236, so the test can never skip the entry, and nothing on the path catches); (c) not established: the case is reached only through the exit-retry queue, written only by `_add_to_exit_retry` (called only at OP L2912, the first placement's LTP-validation branch) and by the re-queue of a repeated LTP-validation reject (OP L3590-3595), so it needs a broker LTP-validation reject, a server answer whose form is not established: the approved A04 OA-04 (A04 AUDIT L2115-2127; AFR L768; IS-427) records that `kite_status_code` holds what the adapter calls the HTTP status, so the 16418 half of OP L3344-3348 is not shown to be reachable and the route rests on the broker's message text (OP L3350-3357), which no admitted evidence fixes; docs/design/2026-09-03_exit_path_design.md L164 (IS-429, HISTORICAL) records the broker documentation as "NOT STATED" on the SELL-SL trigger-vs-LTP validation rule; the legacy texts that call LTP validation "the most common failure" (docs/broker_integration_audit_2026-06-02.md L35, IS-428) are HISTORICAL runtime accounts and cannot establish the answer; and, for any effect on other entries, ticks must arrive: in the documented set-up no boot path subscribes any token (docs/audit/tick_candle_dormancy_25jul2026.md L11-14, L49-52, L65-68, IS-430), so ticks arrive only for tokens an earlier exit retry on a cached symbol subscribed in the same process (a missing-symbol entry subscribes nothing, OP L3401 raising before L3404), i.e. a second LTP-validation reject; the missing-symbol half is supported (SYSTEM_MAP L1415; ZA L1383-1390; capital/position_sizer.py L309-313 keeps the default lot size on InstrumentNotFoundError, IS-431); (d) holds (the outcome contradicts FIX-061, H-3 and the else branch; no source supports it). Not given ("(c) not established" for a server answer whose form is not established, the A09 reading). (corrected at check: AU2 check A, RQ-07; RESOLUTION 3.1) Draft wording: «KNOWN DEFECT (provisional): (a) holds (the `is not None` test is the code's mechanism for a symbol with no row, L3402, L3452); (b) holds (get_by_symbol raises for a missing symbol, so the test can never skip the entry, and nothing on the path catches); (c) holds (the code says it handles the case, L3419-3423, and the case can arise under the documented set-up: the adapter keeps unknown symbols placeable, ZA L1383-1390, with SYSTEM_MAP L1415; the trigger is an LTP-validation reject, a broker answer whose form FIX-061 handles, OP L3330-3359); (d) holds (the outcome contradicts FIX-061, H-3 and the else branch; no source supports it). Given, provisional. EV-P2's check found (c) not established; this record differs on the evidence named (section 12, point 3).»
- Severity or impact: latent: the case needs a broker LTP-validation reject, a server answer not established (A04 OA-04) (added at check: AU2 check A, RQ-07; RESOLUTION 3.1, 8.2); not minor: every queued exit retry is stopped, and those queues hold positions whose SL placement
  failed; recovery is left to A12's G5b (pointer).
- Owner: A11 (OP's exit retry, A10's file); A05 (the cache's contract, kept).
- Cross-reference: A-042; L2-01; RQ-09; RQ-40; P2-S206 (d).
- Depends on: none.
- Rama: not needed for the classification.

##### RQ-08 — The tick-callback registration is an unlocked check-then-set of a bound method the feed cannot de-duplicate (ISSUE (latent)) (corrected at check: AU2 check A, RQ-08; RESOLUTION 6 (AU2), 8.2) Draft wording: «the feed cannot de-duplicate (ISSUE)»
- Area and flow: A11, exit retry (STUDY 4.3, 4.7): OP._add_to_exit_retry (FH-22) and the state flag
  _ltp_callback_registered (FH-21); A05's LiveFeedManager.register_callback (contract only).
- Issue category: flow and state (concurrency); consistency across components (examined: intended against actual;
  logic; flow and state; failure handling; consistency across components; weakness).
- Intended behaviour and source: "Register callback if not already done" (OP L3406, IS-126); LF5 "Register a tick
  consumer callback. No duplicates." (LF L213, IS-123); A10 AX-09 (MATCH) finds the lock use as stated; A05 LF-13
  (ISSUE, AGREED, TG3) finds that the registry's identity test cannot match a bound method. HISTORICAL.
- Actual code path: OP L3407-3409: `if not self._ltp_callback_registered:` register, then set the flag, after the map
  lock was released (L3386-3395) and under no other lock; the flag (OP L653) is never reset and OP never calls
  unregister_callback. LF L218-222 skips a callable only when `weak_cb() is fn`; for a bound method each attribute access
  and each WeakMethod dereference yields a new object, so the test does not match (INTERPRETATION, language semantics);
  LF calls the callbacks one after another on its consumer thread (LF L603-618).
- Actual behaviour and effective value: FACT and INTERPRETATION: two first-placement failures handled at the same moment
  on different threads can both pass the flag test and register the callback twice; each tick batch then runs it twice.
  The second run finds the entries the first run deleted gone, but an entry the first run re-queued after an LTP error
  (OP L3592-3595) is fired again in the same batch, so its three attempts can be spent in fewer ticks. The callback can
  never be removed. Whether two registrations ever happened is UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead P2-S090 to P2-S093 (P2-S093 as corrected at check), P2-S189, P2-S208 point 8.
- Result and classification: ISSUE, the A11 side of A05 LF-13 and of A10 AX-09's subject (AX-09 stays a MATCH in A10).
  FACT; INTERPRETATION. KNOWN DEFECT considered: (a) holds (the flag); (b) fails (the duplicate needs two registrations
  inside one race window, not certain); not given.
- Severity or impact: not minor: a doubled callback can exhaust an entry's retries faster and so reach the emergency exit
  and the hard kill sooner. The case needs two concurrent first-placement failures. Latent: the case needs a broker LTP-validation reject, a server answer whose form is not established (A04 OA-04, IS-427; see RQ-07); the exit-retry queue is written only by `_add_to_exit_retry` (called only at OP L2912, in the first placement's LTP-validation branch) and by the re-queue of a repeated LTP-validation reject (OP L3590-3595); the writer's own RQ-27 basis states the same condition ("an entry exists only after a broker LTP-validation answer", RQ-27's severity field, draft L1198), here two at once on different threads; "not minor" stays (an entry's retries exhausted sooner, reaching the emergency exit and the hard kill). (added at check: AU2 check A, RQ-08; RESOLUTION 6 (AU2), 8.2)
- Owner: A11 (OP's registration, A10's file); A05 (the registry).
- Cross-reference: A-043; L1-100; L2-08; RQ-45 (the map lock, MATCH); P2-S206 (d).
- Depends on: none.
- Rama: not needed.

##### RQ-09 — An exception in one fired exit retry loses the other collected entries (ISSUE (latent)) (corrected at check: AU2 check A, RQ-09 (3); RESOLUTION 6 (AU2), 8.2) Draft wording: «loses the other collected entries (ISSUE)»
- Area and flow: A11, exit retry (STUDY 4.3, 4.9): OP._on_ltp_tick_for_retry (FH-23) and OP._retry_limit_triple_exits
  (FH-24).
- Issue category: failure handling; weakness (examined: intended against actual; flow and state; failure handling;
  consistency across components; weakness).
- Intended behaviour and source: "FIX-169 F26: collect work under lock, execute retries outside lock" (OP L3441-3442,
  IS-126); every queued entry is retried on its first valid tick (OP L456-461, IS-086); the feed's consumer
  thread "must be immortal" (LF L603-604). No source says that one entry's failure may drop the others. HISTORICAL.
- Actual code path: OP L3485-3486 deletes each matched entry from the map and collects it under the lock; OP L3488-3489
  then calls _retry_limit_triple_exits for each collected entry with no try. Inside it, the store reads at OP L3523 and
  L3536 run outside any try (the method has three tries, L3574, L3690, L3706; the reads come before the first, L3574) and catch nothing (corrected at check: AU2 check A, RQ-09 (1); RESOLUTION 6 (AU2)) Draft wording: «run before the only try (L3574) and catch nothing» (SS fetch_one; lead P2-M01); the call at L3541
  (retry_tgt_for_trade) can raise what place_tgt_only does not catch (RQ-06), resolve() at L3664 sits outside any try
  (RQ-28), and _emergency_market_exit can raise from its price helper (RQ-18). Further raise sources outside a try: OP L3565-3572 (`calc_tgt_price` and `_resolve_fill_rr`, lead P2-M04) and the GTT finalization call OP L3652-3653 (`_finalize_cnc_gtt`, P5's body, pointer). (added at check: AU2 check A, RQ-09 (2); RESOLUTION 6 (AU2)) The feed catches what leaves the callback
  and logs CRITICAL (LF L605-618).
- Actual behaviour and effective value: FACT: when one collected entry raises, the entries after it in the same batch are
  neither attempted nor re-queued (already deleted), and no store write records them; the feed's CRITICAL names the
  callback, not the trades. Occurrence UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead P2-S097, P2-M01, P2-S187, P2-S208 point 10.
- Result and classification: ISSUE (failure handling; a weakness the code demonstrates). FACT. KNOWN DEFECT: not
  considered: (a) fails (no handler for the case on the path; the omission is the finding).
- Severity or impact: not minor: the lost entries are positions whose SL placement failed; their recovery is left to
  A12's G5b (pointer). The case needs an exception from one entry's retry. Latent: the case needs a broker LTP-validation reject, a server answer whose form is not established (A04 OA-04, IS-427; see RQ-07); the exit-retry queue is written only by `_add_to_exit_retry` (called only at OP L2912, in the first placement's LTP-validation branch) and by the re-queue of a repeated LTP-validation reject (OP L3590-3595); the writer's own RQ-27 basis states the same condition ("an entry exists only after a broker LTP-validation answer", RQ-27's severity field, draft L1198); "not minor" stays (recovery of positions whose SL placement failed). (added at check: AU2 check A, RQ-09 (3); RESOLUTION 6 (AU2), 8.2)
- Owner: A11 (OP's exit retry, A10's file).
- Cross-reference: A-045; R-28 (the reads' exception path); RQ-06; RQ-07; RQ-18; RQ-28; P2-S206 (d), (k).
- Depends on: none.
- Rama: not needed.

##### RQ-10 — The exit retry's SL-exists branch discards retry_tgt_for_trade's result (ISSUE (latent)) (corrected at check: AU2 check A, RQ-10; RESOLUTION 6 (AU2), 8.2) Draft wording: «discards retry_tgt_for_trade's result (ISSUE)»
- Area and flow: A11, exit retry (STUDY 4.3, 4.7): OP._retry_limit_triple_exits (FH-24), H-3 branch, calling
  OP.retry_tgt_for_trade (FH-18).
- Issue category: failure handling; consistency across components (examined: intended against actual; flow and state;
  failure handling; consistency across components; weakness).
- Intended behaviour and source: "place only the genuinely-missing TGT via retry_tgt_for_trade, which re-guards
  status/SL/idempotency and no-ops if a TGT already exists" (OP L3532-3535, IS-085); the TGT retry exists because a
  TGT left unplaced "was then never re-attempted" (TRM L6-11, IS-072; docs/SYSTEM_MAP.md L1860-1880 "closes the 'TGT
  fails forever' gap", IS-110); retry_tgt_for_trade documents "failed" and "skipped_unplaceable" as "keep retrying"
  (OP L2669-2676, IS-087). HISTORICAL.
- Actual code path: OP L3536-3542: when get_sl_order_for_trade returns a row, INFO
  "order_placer.exit_retry_sl_exists_place_tgt_only", `self.retry_tgt_for_trade(trade_id)` with the result unused, and
  return. This branch sets no needs_tgt_retry flag (its only writers are OP L2620 in P1's SL-only path and ORC L4461,
  pointer) and does not re-queue the entry, which was deleted at L3485.
- Actual behaviour and effective value: FACT: on "placed" the TGT is placed and registered (as intended); on "failed" or
  "skipped_unplaceable" the TGT is not retried by any path unless another writer had already flagged the trade, and the
  position stays SL-only to its SL or the EOD square-off; the only trace is LIM's warning and this INFO line. Occurrence
  UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead P2-S101, P2-S102, P2-S208 point 11. P1's SL-only path flags the trade for the manager (OP
  L2614-2628); this branch, which reaches the same state, does not.
- Result and classification: ISSUE (failure handling; consistency with P1's SL-only path and TRM's purpose). FACT;
  HISTORICAL. KNOWN DEFECT: not considered: (a) fails (no mechanism handles a non-"placed" result on this branch).
- Severity or impact: not minor: a protective TGT order is not placed for the rest of the session. The case needs a
  TGT-only failure on this branch. Latent: this branch runs only inside the exit retry, so the case needs a broker LTP-validation reject, a server answer whose form is not established (A04 OA-04, IS-427; see RQ-07); the exit-retry queue is written only by `_add_to_exit_retry` (called only at OP L2912, in the first placement's LTP-validation branch) and by the re-queue of a repeated LTP-validation reject (OP L3590-3595); the writer's own RQ-27 basis states the same condition ("an entry exists only after a broker LTP-validation answer", RQ-27's severity field, draft L1198), then a TGT-only failure on this branch; "not minor" stays (a protective TGT not placed for the session). Precision: the only `mark_needs_tgt_retry` callers are OP L2620 and ORC L4461 (ORC L4458-4463 is the recovery adopt of an in-flight entry, not G5b's recovery SL), so a G5b-protected trade on this branch is not flagged. (added at check: AU2 check A, RQ-10; RESOLUTION 6 (AU2), 8.2)
- Owner: A11 (OP's exit retry, A10's file).
- Cross-reference: A-046; RQ-24 (two callers); RQ-06 (an escape from the same call); RQ-40.
- Depends on: none.
- Rama: not needed.

##### RQ-11 — An SL-only result on the exit retry fails the persist, cancels the live SL and fires the hard kill (ISSUE)
- Area and flow: A11, exit retry (STUDY 4.3, 4.6): OP._retry_limit_triple_exits success path and persist branch
  (FH-24), with LIM.ExitLegsResult (FH-11, P2 side), OM.insert_orders_atomic (A10's, contract), the cancel at OP L3698
  (FH-17) and the hard-kill helper (FH-26).
- Issue category: intended against actual; consistency across components; failure handling (examined: intended against
  actual; logic; flow and state; failure handling; consistency across components; weakness).
- Intended behaviour and source: "if the SL is placed but the TGT is rejected ... It returns a partial result with
  ``tgt_placed=False`` ... The caller keeps the SL and must NOT treat this as POSITION_UNPROTECTED (raising used to make
  the caller HARD_KILL the whole book — the 19-Jun incident)" (LIM L80-86, IS-100); P1's caller: "persist the SL
  only and DO NOT escalate ... A missing TGT is an opportunity cost, not a protection breach" (OP L2955-2961,
  IS-130); the failure ladder: SL-only "and do NOT kill" (exit_rejection_hard_kill_forensics_22jul2026.md L129-132, IS-113; L134-137 is step 5) (corrected at check: AU2 check A, RQ-11 (1); RESOLUTION 6 (AU2)) Draft wording: «(exit_rejection_hard_kill_forensics_22jul2026.md L134-137, IS-113)». HISTORICAL.
- Actual code path: the exit retry has no tgt_placed test (OP L3650-3777; the only test in OP is P1's at L2961; L2962 is the call to `_persist_sl_only_protected` (corrected at check: AU2 check A, RQ-11 (1); RESOLUTION 6 (AU2)) Draft wording: «the only test in OP is P1's at L2962»). LIM
  returns the SL-only result on a TGT BrokerError, an empty TGT id or an unplaceable TGT (LIM L433-446, L452-502). OP
  L3677-3687 builds the TGT spec with broker id None and price None; insert_orders_atomic evaluates `spec.price if
  spec.price > 0 else None` (OM L387), which raises TypeError for None (INTERPRETATION, language semantics), so the
  transaction rolls back; OP L3692-3703 logs CRITICAL "order_placer.exit_retry_persist_failed", cancels [the live SL's
  id, None] (L3698-3701) and calls the hard-kill helper (L3702). No emergency exit runs on this branch.
- Actual behaviour and effective value: FACT (with the TypeError step INTERPRETATION): a position that had a live SL and
  only lacked a TGT ends with no order rows, its SL cancelled at the broker (if the cancel succeeds) and HARD_KILL
  persisted and published, which halts the trading day and leaves the position to A13's flatten (pointer). Occurrence
  UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead P2-S112 to P2-S115, P2-S208 point 12. FIX-190 Bug C's mechanism lives in LIM and in P1's
  caller; the exit retry, which calls the same place_exits, omits it.
- Result and classification: ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) fails (the exit retry
  has no mechanism for an SL-only result; the persist-failure handler is a mechanism for a different case, an omission
  as EV-P2's check records); not given.
- Severity or impact: not minor: a live protective SL is cancelled and the day is halted. Latent: this path is entered only after an LTP-validation reject of the SL (the exit retry's sole entry, OP L2911-2912), so the case needs a broker LTP-validation reject (form not established, A04 OA-04; see RQ-07) and then an SL-only result (a TGT reject or unplaceable TGT, which the adapter's translation of any broker exception produces). "Not minor" stays. (corrected at check: AU2 check A, RQ-11 (2); RESOLUTION 6 (AU2), 8.2) Draft wording: «Not latent: an SL-only result follows from ordinary broker answers (a TGT reject or a band-unplaceable TGT), which the forensics document calls "the single most common single-position failure" (L134-137) for the first placement; on this path it also needs the SL retry to succeed after an LTP reject.»
- Owner: A11 (OP's exit retry, A10's file); A10 (OM's insert, contract); A13 (the kill switch, consequence).
- Cross-reference: A-047; RQ-23 (the None id in the cancel); RQ-29 (the non-BrokerError TGT-leg case); RQ-39; FH-11;
  P2-S206 (e).
- Depends on: none.
- Rama: not needed for the classification (the sources agree).

##### RQ-12 — The soft_kill texts against the hard kill in the code (ISSUE (minor), with a MATCH part)
- Area and flow: A11, exit retry (STUDY 4.3): the docstring of OP._retry_limit_triple_exits (FH-24) and the A10 text at
  OP L1802-1804; the escalation the code performs (FH-24, FH-26).
- Issue category: intended against actual; stale intent source (examined: intended against actual; flow and state;
  failure handling; consistency across components).
- Intended behaviour and source: "Exit placement uses the retry mechanism from FIX-012: retry up to 4 times with backoff;
  on final failure, trigger soft_kill (not hard_kill) to allow manual intervention while preventing new trades." (OP
  L1802-1804, IS-083); "After MAX_RETRIES: triggers soft_kill and logs CRITICAL." (OP L3496-3497, IS-084); the
  later-dated OP-NS5 rationale (updated 22-Jul-2026, "Rama, Decision 7"): the hard kill "is RETAINED ... as an ANOMALY
  CIRCUIT-BREAKER that halts the trading day" after the emergency flatten (OP L141-160, IS-001; forensics document
  L49-56, IS-113). HISTORICAL.
- Actual code path: MAX_RETRIES = 3 (OP L469); an LTP reject re-queues for the next tick until retry_count reaches 3 (OP
  L3590-3606); exhaustion and any non-LTP error run _emergency_market_exit and then the hard-kill helper (OP L3607-3648);
  no soft_kill call exists in P2's code (git grep of OP, TRM, LIM, FEE: "soft_kill" only in comments at OP L1324, L1803,
  L3497).
- Actual behaviour and effective value: FACT: three tick-driven attempts with no backoff, then the emergency exit and
  HARD_KILL; the TGT-retry give-up fires no kill (TRM L355-371).
- Evidence and reasoning: lead P2-S104 to P2-S108, P2-S208 point 13. The behaviour is what the later-dated OP-NS5 and
  Decision 7 state (MATCH with a recorded conflict); the two soft_kill texts are stale. The FIX-061 text at L3497 is in
  A11's audited function; the FIX-028 text at L1802-1804 is A10's (A10 AL-09).
- Result and classification: ISSUE (minor) for the stale texts, with a MATCH part (the escalation, MATCH with a recorded
  conflict). FACT; HISTORICAL. KNOWN DEFECT: not considered: (a) fails (no mechanism; wording).
- Severity or impact: minor, basis: the code's escalation is as the later source states; the texts change no protective
  order, exit, close, stored status or capital figure, and no alert or detection reads them.
- Owner: A11 (the FIX-061 docstring in FH-24 and the behaviour); A10 (the FIX-028 text, AL-09).
- Cross-reference: A-048; L1-096 (A10 AL-09; OIR A10-40 cited only); RQ-38 (the escalation, MATCH); RQ-39.
- Depends on: none.
- Rama: not needed (OP-NS5 records Rama's Decision 7 of 22-Jul-2026); A10-40's treatment stays OPEN in A10.

##### RQ-13 — The exit retry and the emergency exit make no kill-switch check (ISSUE)
- Area and flow: A11, exit retry and emergency exit (STUDY 4.3, 4.4, 4.7): OP._on_ltp_tick_for_retry (FH-23),
  OP._retry_limit_triple_exits (FH-24), OP._emergency_market_exit (FH-29), OP.retry_tgt_for_trade (FH-18) on the exit
  retry's route; A13's kill switch (call and consequence only).
- Issue category: intended against actual; consistency across components; duplicate action (examined: intended against
  actual; flow and state; failure handling; consistency across components; weakness).
- Intended behaviour and source: hard_kill: "Activate HARD_KILL: block ALL orders, attempt to cancel open broker orders.
  The kill STATE is tripped synchronously before this returns, so is_active() blocks new orders the instant the caller
  regains control" (KS L694-698, IS-080); is_active: "intent="exit" -> True only for HARD_KILL" (KS L514-515,
  IS-079); OP-NS5: the kill "halts the trading day" (OP L141-160, IS-001). HISTORICAL.
- Actual code path: OP calls is_active only at L1050 and L1335 (entry paths; git grep of OP); none of OP L2660-2823,
  L3361-3778 or L3860-4024 calls it; the adapter's place_order has no kill-switch test (lead: P2-S125); only TRM checks
  (TRM L273-278).
- Actual behaviour and effective value: FACT: after one trade's failure fires HARD_KILL (OP L3626, L3647, L3702), another
  trade's queued exit retry still fires on its next tick and places SL and TGT orders (or the emergency exit, or a TGT
  through retry_tgt_for_trade), and a running emergency exit still places its closing order, while A13's flatten worker
  places its own exits (KS L700-705). Both actors read broker positions (PH L48-68; A13's loop), and the emergency exit
  marks EXITING only after its order (RQ-14), so two closing orders for one position are possible (INTERPRETATION).
  Occurrence UNKNOWN / NOT ESTABLISHED.
  Added at check (completeness): the exit retry and `retry_tgt_for_trade` re-read the trade and skip any status other than OPEN or PARTIAL (OP L3523-3530; OP L2679-2681), and A13's flatten writes EXITING right after its own exit order (KS L1882-1898 calling the conditional write KS L1521-1545), so for a queued exit retry the window lasts until A13's write for that trade; the emergency exit has no re-read (OP L3860-3901). A13's broker-position sweep (KS L1911-2010) acts on broker positions whatever the local status (CNC spared, KS L1927-1933). The double-exit possibility (INTERPRETATION) and the result stand. (added at check: AU2 check A, RQ-13; RESOLUTION 6 (AU2))- Evidence and reasoning: lead P2-S125, P2-S126, P2-S208 point 14.
- Result and classification: ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT: not considered: (a) fails (no
  kill-switch mechanism on these paths).
- Severity or impact: not minor: orders are placed after the kill that the kill switch's contract says blocks all orders,
  with a double-exit possibility. The case needs a HARD_KILL while another trade's exit retry is queued or an emergency
  exit is running.
- Owner: A11 (P2's paths, in A10's file); A13 (the kill switch's contract and flatten, consequence only).
- Cross-reference: A-049; L1-097 (added side, disposition in AU1); RQ-01 (the TGT retry's guard); RQ-14; RQ-24;
  P2-S206 (h).
- Depends on: none.
- Rama: Rama's intent would be needed on whether protective exit orders (SL and TGT re-placement, emergency exits) should
  continue under HARD_KILL alongside the flatten (section 8, D-03).

##### RQ-14 — The emergency exit's EXITING write: after the order, with no status predicate, and on the "already flat" branch with no order (ISSUE)
- Area and flow: A11, emergency exit (STUDY 4.4, 4.5): OP._mark_trade_exiting (FH-27) at its two calls in
  OP._emergency_market_exit (FH-29); A13's flatten set and A12's stuck-EXITING reader (pointers).
- Issue category: flow and state (ordering); consistency across components (examined: intended against actual; flow and
  state; failure handling; consistency across components; weakness).
- Intended behaviour and source: "mark a trade EXITING (best-effort) so a concurrent flatten path does not re-select and
  double-sell it" (OP L3818-3819, IS-091; also OP L3958-3959); KS's twin: "Marking BEFORE/right-after placing the
  flatten keeps a concurrent flatten path ... from re-selecting" and "M-C8: the write is CONDITIONAL on the trade still
  being live ... An unconditional write would clobber whatever the fill thread had already advanced the trade to (e.g.
  CLOSED) and resurrect a finished trade as EXITING" (KS L1522-1531, IS-081); EXITING "is meant to be transient
  (EXITING -> CLOSED/CLOSED_MANUAL)" (SS L1475-1477, IS-117). HISTORICAL.
- Actual code path: OP L3821-3825: UPDATE trades SET status = 'EXITING', updated_at = now WHERE trade_id = ?, no status
  predicate; exceptions give WARNING (L3826-3829). Calls: L3894 on the "already flat" branch (side None or quantity 0
  from determine_close_direction, L3886-3895: CRITICAL "emergency_exit_skipped_already_flat", EXITING, return True) and
  L3960 after place_order was accepted (L3929-3960). The kill switch's flatten selects OPEN, PARTIAL and PENDING_FILL (KS
  L93). The terminal-status trigger refuses a status change on CLOSED, CLOSED_MANUAL, FAILED, CANCELLED and REJECTED*
  rows (core/schema.sql L291-300; its presence in production is UNKNOWN, U-11).
- Actual behaviour and effective value: FACT and INTERPRETATION: (1) between the positions read (L3886) and the write
  (L3960) the trade stays selectable by A13's flatten; (2) on the "already flat" branch the trade becomes EXITING with no
  exit order from this path, and the callers then fire the hard kill (OP L3626, L3647); if the flat reading came from a
  payload the helper reads as flat while a position exists (RQ-17), that position has no exit order, its resting exits
  were cancelled (L3879), and A13's trade pass skips it (KS L93), although the hard kill that the callers fire after the emergency exit (OP L2944, L3626, L3647) dispatches the flatten whose broker-position sweep (KS L1911-1921, L1975-2002: "Flatten any non-zero broker position not already handled above") places an exit for any non-zero broker position of a symbol not handled in the trade pass, CNC rows spared (KS L1927-1933), so such a position is met by the sweep if the kill's own positions read shows it (A13's, pointer); (corrected at check: AU2 check A, RQ-14; RESOLUTION 6 (AU2)) Draft wording: «and the flatten skips it;» (3) after an accepted order that does not fill, the trade stays
  EXITING, outside A13's trade-pass set (KS L93), until A12's stuck-EXITING handling, and can be joined by a second closing order from the kill's broker-position sweep (KS L1911-2010; INTERPRETATION: double exit; A13's, pointer) (corrected at check: AU2 check A, RQ-14; RESOLUTION 6 (AU2)) Draft wording: «outside the flatten set, until A12's stuck-EXITING handling» (pointer); (4) where the trigger is present, a
  write on a closed row fails and logs WARNING; where it is absent, the unconditional write could turn a closed row back
  to EXITING, which KS's M-C8 write avoids. Occurrence UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead P2-S124, P2-S127 to P2-S130, P2-S142, P2-S153, P2-S208 point 15.
- Result and classification: ISSUE (flow and state; consistency with KS's M-C8 twin). FACT; HISTORICAL; INTERPRETATION.
  KNOWN DEFECT considered: (a) holds (the EXITING mark is the double-sell guard); (b) fails (each outcome above needs a
  concurrent actor, an unfilled order or a misleading payload, not certain); not given.
- Severity or impact: not minor: the trade's stored status and which actor closes the position change; a position can be
  left without any exit order while marked EXITING. (By A11's code; "outside the flatten set" holds for A13's trade pass only: the hard kill's broker-position sweep, KS L1911-2010, may act on such a position, A13's, pointer.) (added at check: AU2 check A, RQ-14; RESOLUTION 6 (AU2))
- Owner: A11 (OP's method and calls, A10's file); A13 (flatten set, pointer); A12 (stuck-EXITING reader, pointer); A03
  (trigger, contract).
- Cross-reference: A-050; L1-090; RQ-04; RQ-13; RQ-17; RQ-22.
- Depends on: none.
- Rama: not needed for the classification.

##### RQ-15 — The resting-exit cancel query omits REJECTED (ISSUE)
- Area and flow: A11, emergency exit (STUDY 4.4, 4.6, 4.8): OP._cancel_trade_resting_exits (FH-28), its call at OP L3856
  (FH-17) and FH-35's _TERMINAL_ORDER_STATUSES.
- Issue category: consistency across components; conflicting sources (examined: intended against actual; logic; flow
  and state; failure handling; consistency across components).
- Intended behaviour and source: OP: "Terminal order statuses — an order in one of these is no longer live ... Mirrors
  order_reconciler._TERMINAL_ORDER_STATUSES." with {COMPLETE, CANCELLED, FAILED, EXPIRED, REJECTED} (OP L431-437,
  IS-096); the SL lookup excludes the same five (SS L1763-1765); the cancel's purpose: "cancel a trade's resting
  SL/TGT at the broker before an emergency flatten so they don't survive as orphans. Best-effort." (OP L3832-3833,
  IS-092); against these, KS's "M-C8: terminal order statuses" list has four values, without REJECTED (KS L94-98,
  IS-082), and KS's and SEM's twins select with it (KS L1602-1611; SEM L366-371). HISTORICAL.
- Actual code path: OP L3835-3840: SELECT order_id ... AND leg IN ('SL','TGT') AND status NOT IN
  ('CANCELLED','FAILED','EXPIRED','COMPLETE'); truthy ids (L3846-3849) go to _cancel_broker_orders (L3855-3858), which
  logs CRITICAL "CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED" for each failed cancel (OP L4607-4630).
- Actual behaviour and effective value: FACT: an SL or TGT row in REJECTED status (never live at the broker) would be
  sent for cancellation before the closing order; the cancel would fail or be refused (INTERPRETATION) and log a
  manual-intervention CRITICAL, after one limiter token and one broker round trip. No live leg is missed by the
  omission. No writer of a REJECTED SL or TGT row exists (the search is exhaustive: order rows are inserted 'PENDING', OM L324, L377; their status is then written only by OM `update_order_status`, OM L726-752, from the monitor's OrderStatusChanged, OM L144, L148-163, states CANCELLED, OPEN, PARTIAL, COMPLETE, FAILED: broker/order_monitor.py L780-783, L930, L968, L1113, L1123, L1334-1342; by ORC L4593, COMPLETE; and by direct CANCELLED writes, KS L1651, orders/eod_squareoff.py L902, L997, ORC L507, L1775, SEM L399, SS L1125 paper only): (corrected at check: AU2 check A, RQ-15; RESOLUTION 6 (AU2)) Draft wording: «No writer of a REJECTED SL or TGT row was found in the lines read:» the order monitor records a broker
  REJECTED as "FAILED" (broker/order_monitor.py L781-783), which all the lists exclude, and OP's "REJECTED" final status
  (OP L4398, L4414-4416) is a trade status. Occurrence UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead P2-S131, P2-S132, P2-S208 point 16. The sources conflict on the terminal set (OP and SS
  five; KS four); the cancel follows the four-value set.
- Result and classification: ISSUE (a conflict between sources resolved one way; consistency within OP). FACT;
  HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) holds (the exclusion list); (b) holds (a REJECTED row would
  be selected for certain); (c) fails (no Live writer of a REJECTED SL or TGT row exists, so the case cannot arise under the documented set-up); (corrected at check: AU2 check A, RQ-15; RESOLUTION 6 (AU2)) Draft wording: «(c) not established (no writer of a REJECTED SL or TGT row found);» (d) fails (KS L94-98's
  four-value set supports the selection); not given.
- Severity or impact: no severity word: no effect at the committed code is shown (no REJECTED SL or TGT row found); if
  such a row exists, the effect is a false "MANUAL_INTERVENTION_REQUIRED" CRITICAL and one extra cancel before the
  closing order, with no protective order changed.
- Owner: A11 (OP's method, A10's file); A13 and A11 P4 (the KS and SEM twins, not re-audited here).
- Cross-reference: A-051; FH-35; R-28 (the SL lookup's five values); RQ-23; RQ-29.
- Depends on: none.
- Rama: not needed (an alignment of terminal sets; no intent question).

##### RQ-16 — The emergency quantity is the symbol's net across products, sent under the trade's intent (ISSUE)
- Area and flow: A11, emergency exit (STUDY 4.5): OP._emergency_market_exit (FH-29) at its positions read and order;
  A04's broker_net_qty and determine_close_direction (contract only) and get_positions (contract only).
- Issue category: logic and calculation (quantity); consistency across components (examined: intended against actual;
  logic and calculation; flow and state; failure handling; consistency across components; weakness).
- Intended behaviour and source: "The close decision is driven by the ACTUAL broker position, not the local intended
  direction: net long (qty > 0) -> SELL qty; net short (qty < 0) -> BUY |qty|; flat (qty == 0) -> do nothing" (PH
  L9-13, IS-104); "Signed net broker qty for `symbol`" (PH L28); the emergency exit closes the failed trade: "FIX-148
  (GAP 1): Best-effort emergency MARKET exit when SL placement fails permanently" (OP L3864-3865, IS-093); A04 PR-10
  (ISSUE, AGREED, TG25) records that the helper "nets every row of a symbol across products (and, having no exchange,
  across exchanges), while each caller exits under one product's intent". HISTORICAL.
- Actual code path: OP L3886-3896 takes (side, qty) from determine_close_direction (PH L48-68), whose net sums int(qty)
  over every positions row whose symbol equals the symbol, with no product or exchange test (PH L36-42); get_positions
  keeps every non-zero row of kite's "net" list with symbol = tradingsymbol and its product (ZA L1276-1288). The order
  goes out with intent=fill_entry.intent (OP L3935), so the adapter resolves one product for the whole quantity.
- Actual behaviour and effective value: FACT: when the symbol has rows in more than one product (or exchange), the
  emergency order's quantity is their signed sum, placed in the failed trade's product: it can exceed, fall short of or
  reverse the failed trade's own position (INTERPRETATION for the broker-side outcome). Occurrence UNKNOWN / NOT
  ESTABLISHED.
- Evidence and reasoning: lead P2-S137 to P2-S139, P2-S208 point 17.
- Result and classification: ISSUE, the A11 side of A04 PR-10 (A04's record unchanged). FACT; HISTORICAL;
  INTERPRETATION. KNOWN DEFECT considered: (a) holds (the net read as the close quantity); (b) holds (a second product
  row is summed for certain); (c) not established (the documented set-up trades MIS and CNC, SYS L155-162, but a symbol
  held in two products at once is not shown); (d) fails (PH L28 states a symbol net as the contract); not given.
- Severity or impact: not minor: the closing order's quantity and product change. The case needs positions in more than
  one product or exchange for the symbol at the read.
- Owner: A04 (the helper's contract); A11 (the emergency exit's use, in A10's file); A13 (the kill switch's use, not
  audited here).
- Cross-reference: A-052; L2-02; RQ-17; RQ-49 (the reverse-aware part, MATCH); P2-S206 (f).
- Depends on: none.
- Rama: Rama's intent would be needed on whether an emergency exit should close the trade's own product quantity or the
  symbol's whole net position (section 8, D-04).

##### RQ-17 — A failed positions read gives an unlogged fallback, and some malformed payloads read as flat (ISSUE)
- Area and flow: A11, emergency exit (STUDY 4.5): OP._emergency_market_exit (FH-29); A04's helpers and get_positions
  (contract only).
- Issue category: failure handling; consistency across components (examined: intended against actual; flow and state;
  failure handling; consistency across components; weakness).
- Intended behaviour and source: "On a broker error the qty cannot be determined; callers fall back to their intended
  exit so the kill switch still errs toward flattening, never toward leaving a position open." (PH L15-17, IS-104);
  "Returns None if it cannot be determined (no adapter / broker error). A symbol absent from the positions list is
  treated as flat (0)" (PH L30-32); "On a broker error we fall back to the intended exit." (OP L3885, IS-093); A04
  PR-11 (ISSUE, AGREED, TG25): the helpers discard a failed read without any record and their fallback "cannot be told
  from a broker-confirmed one". HISTORICAL.
- Actual code path: PH L36-45: any exception (a translated broker error, a limiter error from the acquire outside the
  adapter's try at ZA L1266, a parse error from ZA L1277-1288) gives None with no log; PH L62-63 then returns
  (fallback_side, qty). get_positions returns [] for a non-dict payload (ZA L1277, `net = raw.get("net", []) if isinstance(raw, dict) else []`; L1276 is its comment) (corrected at check: AU2 check A, RQ-17 (1); RESOLUTION 6 (AU2)) Draft wording: «(ZA L1276)», and a missing or empty "net" list,
  or rows without a quantity or with another tradingsymbol, give a net of 0, which PH L68 reports as flat. OP logs
  neither the failure nor which source gave side and quantity; its CRITICAL attempt line shows side and quantity only
  (OP L3912-3924).
- Actual behaviour and effective value: FACT: on a failed read the emergency exit places the trade's intended exit with
  no trace of the fallback; on a payload that reads as flat while a position exists, it places nothing, marks the trade
  EXITING and returns True (OP L3889-3895), after cancelling the trade's resting exits (L3879), and the callers fire the
  hard kill, whose trade pass skips EXITING trades (KS L93; RQ-14), while the kill's broker-position sweep (KS L1911-2010) flattens a non-zero MIS position of a symbol not handled in the trade pass, if its own positions read shows the position (A13's, pointer) (corrected at check: AU2 check A, RQ-17 (2); RESOLUTION 6 (AU2)) Draft wording: «whose flatten skips EXITING trades (KS L93; RQ-14)». Occurrence UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead P2-S140 to P2-S142 (P2-S140 and P2-S141 as corrected at check), P2-S208 point 18 (as
  corrected).
- Result and classification: ISSUE, the A11 side of A04 PR-11 (A04's record unchanged). FACT; HISTORICAL;
  INTERPRETATION. KNOWN DEFECT considered: (a) holds (the fallback and the flat test); (b) fails for the flat reading
  (it needs a malformed payload, not certain) and holds for the missing log (certain); (c) not established (the
  payload forms are a broker answer not established); not given.
- Severity or impact: not minor: on the flat reading a live position is left with no exit order and no resting
  protection, outside A13's trade-pass set (KS L93; the kill's broker-position sweep, KS L1911-2010, acts on it if its own positions read shows the position, A13's, pointer); (corrected at check: AU2 check A, RQ-17 (2); RESOLUTION 6 (AU2)) Draft wording: «outside the flatten set;» on the fallback the operator cannot tell a broker-confirmed close from a guess.
- Owner: A04 (the helpers and adapter); A11 (the emergency exit's handling and logs, in A10's file); A13 and A10 (the
  callers' logs; boundary, as A04 PR-11's owner text gives).
- Cross-reference: A-053; L2-03; RQ-14; RQ-16; A04 R-10 (RD-05, P4's record: get_positions gives [] for an unexpected
  response); P2-S206 (f).
- Depends on: none.
- Rama: not needed for the classification.

##### RQ-18 — The emergency exit's price helper is called outside any try, so an exception skips the caller's hard kill (ISSUE (latent))
- Area and flow: A11, emergency exit (STUDY 4.5): OP._emergency_market_exit (FH-29) at the price step, and its callers in
  OP._retry_limit_triple_exits (FH-24); A09's marketable_limit_price (call, inputs, value and use only).
- Issue category: failure handling (examined: intended against actual; logic; flow and state; failure handling;
  weakness).
- Intended behaviour and source: OP-NS5: the emergency flatten runs "BEFORE _fire_hard_kill_for_unprotected_position"
  and the kill is retained as the circuit-breaker (OP L141-160, IS-001); the failure ladder: "Emergency flatten,
  then kill." (forensics document L133-139, IS-113); the helper's "Raises: ValueError: exit_side not "BUY"/"SELL",
  or ltp <= 0." (PM L141-142, IS-105). HISTORICAL.
- Actual code path: OP L3901-3907: _fetch_ltp and _tick_for catch their own errors (OP L4026-4064), but
  marketable_limit_price is called outside any try; it raises ValueError for a negative buffer or a bad side (PM
  L145-153) and, through round_to_tick's Decimal arithmetic, for a non-finite LTP (PM L46-57; INTERPRETATION). The calls
  at OP L3622 and L3643 run inside the except handler of the try at L3574, with no try of their own; the hard-kill call
  follows on the next line (L3626, L3647).
- Actual behaviour and effective value: FACT and INTERPRETATION: an exception from the helper leaves the emergency exit
  after the resting exits were cancelled (L3879) and before any order, skips the hard kill and escapes the tick callback
  (RQ-09). At the committed values it is not reachable: the buffer is validated to [0, 0.10) (CL L374-379; SYS L206
  0.01), the side is always "BUY" or "SELL" (PH L62-68; OP L3875) and _fetch_ltp keeps only a positive LTP; a non-finite
  LTP would need a quote value not established.
- Evidence and reasoning: lead P2-S146, P2-S200, P2-S208 point 19.
- Result and classification: ISSUE (latent) (failure handling). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT: not
  considered: (a) fails (no handler for the case on the path).
- Severity or impact: latent: the case needs a non-finite LTP from the quote (a server answer not established) or a
  buffer outside the validated range. Not minor: the position would be left with no closing order and no kill.
- Owner: A11 (the emergency exit, in A10's file); A09 (the helper, call and use only).
- Cross-reference: A-054; L1-084 (added side, disposition in AU5); RQ-09; RQ-19; P2-S206 (f).
- Depends on: none.
- Rama: not needed.

##### RQ-19 — A SELL emergency exit at an LTP of about one tick prices at 0.0, which the adapter refuses, with no MARKET fallback (ISSUE (latent))
- Area and flow: A11, emergency exit (STUDY 4.5): OP._emergency_market_exit (FH-29) at the price and order steps; A09's
  marketable_limit_price (call, inputs, value and use only); A04's place_order validation (contract only).
- Issue category: failure handling; logic and calculation (examined: intended against actual; logic and calculation;
  flow and state; failure handling; weakness).
- Intended behaviour and source: "FIX-181: marketable LIMIT (LTP ± buffer) rather than MARKET so the forced exit still
  fills but caps worst-case slippage. Falls back to MARKET only if we cannot get a positive LTP (a LIMIT needs a price)."
  (OP L3898-3900, IS-093); "Result is snapped to a valid tick" (PM L139, IS-105); A09 PD-05 (ISSUE (minor,
  latent), OPEN QUESTION, OIR A09-37) records that the helper's result is not checked and a SELL at an LTP of about one
  tick gives 0. HISTORICAL.
- Actual code path: OP L3903-3907: a positive LTP gives marketable_limit_price(side, ltp, buffer, tick); for SELL, PM
  L149-150 rounds ltp × (1 − 0.01) down to the tick (PM L30-57), which is 0.0 when the LTP is below about 1.0101 ticks;
  OP L3929-3937 sends LIMIT at 0.0; the adapter raises ValueError for a LIMIT price of 0 or less (ZA L2106-2109), caught
  at OP L3938-3947 (CRITICAL "emergency_market_exit_failed", return False). The MARKET branch is taken only when the LTP
  is missing (L3908-3910).
- Actual behaviour and effective value: FACT: in that price range no closing order is placed; the callers then fire the
  hard kill (OP L3626, L3647) and the position is left to A13's flatten (pointer). Occurrence UNKNOWN / NOT
  ESTABLISHED.
- Evidence and reasoning: lead P2-S145 to P2-S147, P2-S208 point 20.
- Result and classification: ISSUE (latent), the A11 side of A09 PD-05 (A09's record unchanged). FACT; HISTORICAL.
  KNOWN DEFECT considered: (a) fails (OP has no check for a computed price of zero; the adapter's refusal is a working
  check), as EV-P2's check records; not given.
- Severity or impact: latent: the case needs an instrument trading at about one tick (below about ₹0.0505 at a 0.05
  tick), outside any committed or established universe. Not minor: no closing order would be placed.
- Owner: A11 (the emergency exit's handling, in A10's file); A09 (the helper); A04 (the refusal, interface).
- Cross-reference: A-055; L1-084 (added side, disposition in AU5); RQ-18; RQ-22; P2-S206 (f).
- Depends on: none.
- Rama: not needed.

##### RQ-20 — The emergency exit's MARKET fallback is sent without the protection band (ISSUE)
- Area and flow: A11, emergency exit (STUDY 4.5): OP._emergency_market_exit (FH-29) at its MARKET branch; A04's
  place_order (contract only).
- Issue category: consistency across components; failure handling (examined: intended against actual; flow and state;
  failure handling; consistency across components; weakness).
- Intended behaviour and source: the forensics record's table: Kite's "Market orders without market protection are not
  allowed via API", answered by "Emergency/kill exits → **marketable LIMIT** not MARKET (FIX-181)" (L68), and its tail
  item 2: "MARKET fallback carries no market protection ... such an order could be rejected on a protection-requiring
  instrument, momentarily failing the last-resort flatten ... **LATENT**, narrow." (L257-261) (IS-113); the adapter:
  market_protection "None (the default) OMITS the field entirely" (ZA L531-534); A04 OA-16 (ISSUE, AGREED): the band is
  opt-in and every other MARKET request leaves the adapter without it; OIR A04-17 (history OPEN) records the external
  sources (cited only). HISTORICAL.
  Added at check (two later-dated sources on the same question; the forensics tail item, 22-Jul-2026, "LATENT, narrow", is the earlier text): (1) docs/design/2026-09-03_exit_path_design.md L80-90 (IS-429; DRAFT FOR RED-TEAM, 03-Sep-2026): "The no-LTP fallback must NOT be raw MARKET. That fallback is guaranteed to be rejected, so it is not a fallback — it is a silent failure", with "(a) abort + escalate loudly" preferred and "If a MARKET variant is ever used it must first be proven against the live account"; its scope is the reconciler's CHECK9 and the MIS auto-square-off and it leaves order_placer out (L10-19), so it bears on this fallback as a statement of the rule, not as a design for OP; (2) the change record that the approved A04 OA-16 quotes (A04 AUDIT L2286, IS-439): commit 8f9afe0 (2026-09-10) "Zerodha refuses a MARKET order without a protection band ... so every MARKET exit was unplaceable". Both are HISTORICAL; the broker rule they state is a claim (UNKNOWN / NOT ESTABLISHED as a fact, OIR A04-17 history OPEN), so KNOWN DEFECT (c) stays "not established" and nothing else changes. (added at check: AU2 check A, RQ-20; RESOLUTION 6 (AU2))- Actual code path: OP L3908-3910 (no positive LTP: price 0.0, MARKET); OP L3929-3937 passes no market_protection, so
  the adapter's default None omits the field (ZA L505, L531-534).
- Actual behaviour and effective value: FACT: the last-resort MARKET order goes out without a protection band. Whether
  the broker refused or protected such an order is UNKNOWN / NOT ESTABLISHED (U-14 (j)); a refusal would reach the
  except at OP L3938-3947 (RQ-22) and then the hard kill.
- Evidence and reasoning: lead P2-S152, P2-S208 point 21. The legacy record itself names this tail as a latent gap. ("LATENT, narrow", forensics L261, is the legacy record's word, not this project's severity term; "not minor" without "latent" is right, because the MARKET branch needs only a failed quote read.) (added at check: AU2 check A, RQ-20; RESOLUTION 6 (AU2))
- Result and classification: ISSUE, the A11 side of A04 OA-16 (R-09; A04's record unchanged). FACT; HISTORICAL.
  KNOWN DEFECT considered: (a) holds (the MARKET fallback); (b) fails (the outcome depends on the broker's answer, not on
  language or library semantics); (c) not established (the broker's handling is a server answer, OIR A04-17 OPEN); not
  given.
- Severity or impact: not minor: the last-resort closing order may be refused. The case needs a quote read with no
  positive LTP.
- Owner: A04 (the chokepoint's default); A11 (this caller's order type and fallback, in A10's file), as A04 OA-16's
  owner text gives.
- Cross-reference: A-056; R-09 (AU3 and AU4 add their sides later); RQ-22; P2-S206 (j).
- Depends on: none.
- Rama: not needed for the classification (A04-17's history is OPEN in A04).

##### RQ-21 — The emergency order is recorded with leg "EOD", whose exit reason is "EOD_SQUAREOFF" (ISSUE)
- Area and flow: A11, emergency exit (STUDY 4.5, 4.8): OP._emergency_market_exit (FH-29) at its persist, fill-map and
  track steps; FH-35's _LEG_TO_EXIT_REASON used by P4's exit-fill handler (OP L2299; pointer for the close).
- Issue category: consistency across components; records (audit trail) (examined: intended against actual; flow and
  state; consistency across components; weakness).
- Intended behaviour and source: "EOD is reserved for eod_squareoff-originated tracks; it is a valid value today even
  though eod_squareoff does not currently populate _fill_map." (OP L403-404, IS-095); against it, the FIX-165h
  comment at the fill-map entry: "was _LEG_SL; must match DB + monitor" (OP L3982); the exit-reason taxonomy has four
  values, TGT_HIT, SL_HIT, MANUAL_CLOSE and EOD_SQUAREOFF (OM L95-97), none for an emergency exit. HISTORICAL.
- Actual code path: OP L3963-3975 inserts the order row with leg="EOD"; L3976-3985 registers the fill-map entry with
  leg=_LEG_EOD; L3986-3995 tracks it with leg="EOD"; when it fills, the exit-fill handler takes
  exit_reason = _LEG_TO_EXIT_REASON["EOD"] = "EOD_SQUAREOFF" (OP L415-419, L2299).
- Actual behaviour and effective value: FACT: a filled emergency exit closes the trade with exit_reason "EOD_SQUAREOFF";
  the emergency reason ("sl_retries_exhausted_after_3", "sl_retry_non_ltp_error: ...") is kept only in logs and the
  alert (OP L3912-3924, L4010-4022). The resting-exit cancel reads SL and TGT legs only, so a later emergency exit for
  the same trade would not see this EOD leg (OP L3835-3840).
- Evidence and reasoning: lead P2-S155, P2-S180, P2-S208 point 22. The sources conflict (OP L403-404 against the FIX-165h
  choice); the taxonomy offers no emergency value. Added at check: IS-432, docs/audit/system_audit_14jun2026.md L36 ("FIX-165h | F09 | P1 | order_placer.py | Emergency exit uses _LEG_SL instead of _LEG_EOD in fill_map") and L111-113 ("F09 — FIX-165h: Emergency exit wrong leg label (P1 BUG — FIXED) ... Used `_LEG_SL` in fill_map but `"EOD"` in DB/monitor → exit_reason would be `SL_HIT` instead of `EOD_SQUAREOFF`."), HISTORICAL, dated 14-Jun-2026: this dated record names the stored exit reason EOD_SQUAREOFF as the intended outcome of the fix, not only the leg label. The conflict with OP L403-404 ("reserved for eod_squareoff-originated tracks") stays unresolved: neither source is shown to be later-dated than the other (the BL-7d comment is undated in the file) and neither names the other, so "MATCH with a recorded conflict" is not available and ISSUE (consistency; the conflict) stands. The "no emergency value in the taxonomy" point is a FACT about OM L95-97 but, against IS-432, it is not itself intent evidence for a different value. (added at check: AU2 check A, RQ-21; RESOLUTION 6 (AU2))
- Result and classification: ISSUE (consistency; the stored closure classification). FACT; HISTORICAL. KNOWN DEFECT
  considered: (a) holds (the leg label drives the exit reason); (b) holds (the mapping is certain); (c) holds (an
  accepted emergency order that fills is the documented FIX-148 case); (d) fails (a dated record that states the outcome, IS-432, names EOD_SQUAREOFF as the intended exit reason, and the FIX-165h comment supports the label); (corrected at check: AU2 check A, RQ-21; RESOLUTION 6 (AU2)) Draft wording: «(d) fails (the FIX-165h comment supports the label);» not given.
- Severity or impact: not minor: the stored exit reason of a closed trade, read by A12's closure classification and
  A15's reports (pointers), records an emergency exit as an EOD square-off (audit trail).
- Owner: A11 (the emergency exit's leg); A12 (closure classification, pointer); A15 (reports, pointer); A10 (the
  taxonomy in OM, contract).
- Cross-reference: A-057; FH-35; RQ-26; RQ-48.
- Depends on: none.
- Rama: not needed for the classification.

##### RQ-22 — A failed emergency order, and an "already flat" skip, send no alert from P2's code (ISSUE)
- Area and flow: A11, emergency exit (STUDY 4.5, 4.9): OP._emergency_market_exit (FH-29) at its failure branch and its
  "already flat" branch; A14's send_alert_recorded (contract) and A13's kill notifications (pointer).
- Issue category: failure handling (alerts and operator awareness) (examined: intended against actual; flow and state;
  failure handling; consistency across components; weakness).
- Intended behaviour and source: "ALERT DELIVERY CONTRACT ... a notification failure cannot cost the exit -- but it CAN
  cost Rama's only notice that an SL died and a market order replaced it." (OP L4001-4009, IS-094); the TGT retry
  notifies its give-up and its crash loop (TRM L360-370, L201-214). No source states that a failed emergency order should
  be silent. HISTORICAL.
- Actual code path: OP L3938-3947: on any exception from place_order, CRITICAL "order_placer.emergency_market_exit_failed"
  and return False, before the alert at L4010-4022; OP L3889-3895: on the "already flat" branch, CRITICAL
  "emergency_exit_skipped_already_flat", EXITING, return True, also before the alert. No logging handler that forwards log records to an alert channel was found: one logging.Handler subclass exists in non-test code, core/logger.py L431-433 `_PassthroughQueueHandler(logging.handlers.QueueHandler)`, which feeds only the file handlers through the QueueListener (core/logger.py L439-452); the module docstring states "Does not send alerts (handled by alerts/telegram_notifier.py)" (core/logger.py L33, IS-009); the only other non-test addHandler is scripts/alert_watcher.py L479 (its own log file), and that watcher delivers sentinel files written by alerts/critical.py (scripts/alert_watcher.py L5-9), not log records. (corrected at check: AU2 check A, RQ-22; RESOLUTION 6 (AU2)) Draft wording: «No logging handler that forwards log records to an alert channel was found (git grep for logging.Handler subclasses in non-test code: none).»
- Actual behaviour and effective value: FACT: the alert that the contract calls Rama's only notice that an SL died is sent
  only when the emergency order was accepted; when it failed (no SL, resting exits cancelled, no closing order) or was
  skipped as flat, P2's code leaves log lines only, and the operator's notice depends on what A13's hard kill notifies
  (pointer). Whether the log lines were watched is UNKNOWN / NOT ESTABLISHED (U-07, U-09).
- Evidence and reasoning: lead P2-S150, P2-S151, P2-S194, P2-S208 point 23.
- Result and classification: ISSUE (failure handling; alerts). FACT; HISTORICAL. KNOWN DEFECT: not considered: (a) fails
  (no alert mechanism on these branches).
- Severity or impact: not minor: it affects operator awareness of an unprotected position at the moment the last-resort
  exit failed.
- Owner: A11 (the emergency exit, in A10's file); A14 (alert delivery, contract); A13 (the kill switch's notice,
  pointer).
- Cross-reference: A-058; RQ-14; RQ-19; RQ-20; RQ-48 (the alert after acceptance, MATCH); P2-S206 (k).
- Depends on: none.
- Rama: not needed for the classification.

##### RQ-23 — _cancel_broker_orders passes a None id through, and no caller learns whether a cancel failed (ISSUE)
- Area and flow: A11, cancels in the failure and retry paths (STUDY 4.6): OP._cancel_broker_orders (FH-17 body, P2 side)
  at its P2 calls OP L2753, L2776, L3698 and L3856; A04's cancel_order (contract only).
- Issue category: failure handling; weakness (untracked orders) (examined: intended against actual; flow and state;
  failure handling; consistency across components; weakness).
- Intended behaviour and source: "best-effort cancel each broker order. On adapter rejection (CancelResult.success=False)
  or unexpected exception, log CRITICAL with the grep-friendly tag ``CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED`` and
  continue to the next ID. Never raises" (OP L4582-4588, IS-098); the resting-exit cancel's purpose, that legs "don't
  survive as orphans that later re-fire into a naked position" (OP L3877-3878, IS-092); "Guard 2: idempotency — never
  place a second TGT if one is already live." (OP L2697, IS-005). HISTORICAL.
- Actual code path: OP L4607-4635 loops over every id with no None filter and calls adapter.cancel_order(bid) with the
  default variety; the adapter acquires a limiter token and calls the SDK with order_id=bid, turning any SDK error into
  success=False (ZA L1058-1074: limiter acquire L1058 outside the try; SDK call L1060-1067; any exception turned into success=False L1068-1074; L1056 is the paper branch's return) (corrected at check: AU2 check A, RQ-23; RESOLUTION 6 (AU2)) Draft wording: «(ZA L1056-1071)»; OP logs CRITICAL on failure and returns None to every caller. A None id reaches it only
  from OP L3698 (an SL-only result, RQ-11). At L2753 and L2776 the retried TGT has no orders row yet when the cancel is
  sent; at L3698 the rows were rolled back.
- Actual behaviour and effective value: FACT and INTERPRETATION: what the SDK and broker do with a None id is UNKNOWN /
  NOT ESTABLISHED (U-14 (g)); the adapter reports it as a failed cancel, so a manual-intervention CRITICAL is logged for
  an order that never existed. When a real cancel fails, the order stays live with no orders row and no fill-map entry:
  after L2753 or L2776, retry_tgt_for_trade returns "failed" and the next attempt's Guard 2, which reads only orders rows
  (OP L2698-2700), cannot see it, so a second TGT can be placed; after L3698, an SL can stay live without a row while the
  hard kill's flatten closes the position. Occurrence UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead P2-S159 to P2-S167, P2-S208 point 24.
- Result and classification: ISSUE (failure handling; untracked orders). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT
  considered: (a) holds (the cancel helper); (b) fails (a failed cancel is a broker answer, not certain; the None id's
  outcome depends on the SDK and broker); not given.
- Severity or impact: not minor: a live order can be left untracked (an orphan SL, or a second TGT), and a false
  manual-intervention CRITICAL can be logged. The case needs a failed cancel or an SL-only result on the exit retry.
- Owner: A11 (OP's helper and its P2 calls, A10's file); A04 (cancel_order, contract); A12 (finding broker orders with no
  local row, pointer).
- Cross-reference: A-059; FH-17; RQ-11; RQ-15; RQ-24; RQ-28; RQ-46; P2-S206 (g).
- Depends on: none.
- Rama: not needed.

##### RQ-24 — Two callers of retry_tgt_for_trade on different threads share no guard beyond the orders-table read (ISSUE (latent)) (corrected at check: AU2 check A, RQ-24; RESOLUTION 6 (AU2), 8.2) Draft wording: «share no guard beyond the orders-table read (ISSUE)»
- Area and flow: A11, TGT retry and exit retry (STUDY 4.7): OP.retry_tgt_for_trade (FH-18) called from TRM L313 (the
  manager's thread, E-075) and from OP L3541 (the feed's consumer thread, FH-24).
- Issue category: flow and state (concurrency, duplicate action) (examined: intended against actual; flow and state;
  failure handling; consistency across components; weakness).
- Intended behaviour and source: "NEVER touches the SL and NEVER places a second TGT (OrderPlacer guards)" (TRM L28,
  IS-073); "Guard 2: idempotency — never place a second TGT if one is already live." (OP L2697, IS-005); the H-3
  record names the local-table check's "~40ms TOCTOU vs broker truth" for the SL as an accepted residual (docs/SYSTEM_MAP.md
  L1375, IS-111). HISTORICAL.
- Actual code path: OP L2697-2700 reads the trade's orders rows; the TGT is placed at L2736-2740 and its row inserted at
  L2758-2769; no lock, in-flight marker or database predicate spans the read and the insert. TRM's cycle lock (TRM L98,
  L262) serialises only the manager's own cycles.
- Actual behaviour and effective value: FACT and INTERPRETATION: if both callers act on one trade at the same time, both
  can pass Guard 2 before either row exists and both can place a TGT; both rows are then persisted and registered. The
  case needs a trade that is both flagged for the manager and queued in the exit retry with an SL row, for example a
  recovery-adopted trade (ORC L4458-4463, pointer); whether that combination arises is UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead P2-S170 to P2-S173, P2-S208 point 25.
- Result and classification: ISSUE (a race the code leaves open against "NEVER places a second TGT"). FACT; HISTORICAL;
  INTERPRETATION. KNOWN DEFECT considered: (a) holds (Guard 2); (b) fails (the duplicate needs overlapping calls, not
  certain); not given.
- Severity or impact: not minor: a second TGT order could be live for one position. The case needs overlapping calls for
  one trade from the two threads. Latent: the OP L3541 caller runs only inside `_retry_limit_triple_exits` (OP L3491), which runs only for an entry queued by `_add_to_exit_retry` (OP L2912) or re-queued after a repeated LTP-validation reject (OP L3590-3595), i.e. only after a broker LTP-validation reject; that answer's form is not established (A04 OA-04, A04 AUDIT L2115-2127; IS-429 exit_path_design L164), so the race needs a server answer other than the established ones; "not minor" stays (a second live TGT). (added at check: AU2 check A, RQ-24; RESOLUTION 6 (AU2), 8.2)
- Owner: A11 (both callers and the guard, TRM and A10's file).
- Cross-reference: A-060; RQ-10; RQ-13; RQ-23; P2-S206 (h).
- Depends on: none.
- Rama: not needed.

##### RQ-25 — The TGT-only chain makes no protocol or DELIVERY test, and every retried TGT is registered as "LIMIT_TRIPLE" (ISSUE, latent)
- Area and flow: A11, TGT-only re-placement (STUDY 4.2; FH-18, FH-19) and FH-35 where P2's code feeds it:
  OP.retry_tgt_for_trade L2702-2804 and FEE.place_deferred_tgt_only L213-236; the exit-fill handler's product
  derivation (OP L2326-2338) is read for the consequence only (its body is the exit-fill part's subject).
- Issue category: consistency across components; intended against actual (examined: intended against actual; logic and
  calculation; flow and state; failure handling; consistency across components; weakness).
- Intended behaviour and source: the feature is for "A LIMIT_TRIPLE trade whose SL is live but whose TGT could not be
  placed" (CL L1931-1932, IS-108); "place ONLY the TGT LIMIT leg (LIMIT_TRIPLE) ... CO_PLUS_TGT is out of scope —
  its TGT is placed alongside the CO bracket, not as a standalone retry." (FEE L226-230, IS-103); the DELIVERY gate
  "is the SINGLE centralized gate — all order_placer call sites (full / partial / retry) flow through here" (FEE
  L146-150, IS-006); at the exit fill "The trades table does not persist product/intent, so we recover them from
  the protocol cached on _FillEntry" and "protocol is authoritative at fill time" (OP L421-424, L2326-2327, IS-090).
  HISTORICAL.
- Actual code path: OP L2708-2709 takes the intent from the ENTRY order's product (get_trade_for_tgt_retry, SS
  L1701-1729, LEFT JOIN on the ENTRY row; map core/constants.py L5-10: MIS to INTRADAY, CO to COVER_ORDER, CNC and NRML
  to DELIVERY). Neither OP L2660-2740 nor FEE L213-236 tests the trade's protocol or intent; FEE goes straight to
  LIM.place_tgt_only (FEE L232-236), not through its DELIVERY gate (FEE L151-177). OP L2786-2794 registers the fill-map
  entry with order_protocol "LIMIT_TRIPLE". When that TGT fills, the exit-fill handler maps "LIMIT_TRIPLE" to product
  "MIS" (OP L425-428, L2328) and intent "INTRADAY" (L2338), and passes them to the cost calculator (L2347-2351) and to
  release_used (L2449-2453).
- Actual behaviour and effective value: FACT: the retried TGT is placed with the ENTRY product's intent. At the
  committed configuration a DELIVERY intent resolves to "CNC" and passes the delivery lock (force_intraday_only false,
  delivery_enabled true: SYS L142, L155; ZA L578-602, contract only), so it goes out as a day LIMIT order, not as a leg
  of a GTT; a COVER_ORDER intent goes to the adapter as a regular LIMIT with that intent (what the adapter and broker do
  with it is A04's, contract only). INTERPRETATION: the fill of such a TGT is costed and released as MIS / INTRADAY
  whatever the ENTRY product. Reachability: P1's flag (OP L2614-2628) follows only an SL-only result (OP L2961-2965),
  and only LIM produces tgt_placed=False (LIM L433-446, L463, L490); at the committed wiring DELIVERY exits go to the
  GTT placer (main.py L3027-3044; FEE L151) and CO exits to the CO protocol (FEE L181-204). A CO or CNC trade is
  therefore flagged only by another writer, for example the reconciler's recovery adoption (ORC L4458-4463, no protocol
  test in the lines read; A12, pointer), and guard 1 then needs a non-terminal SL row (OP L2687-2695). Whether such a
  trade is ever flagged: UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead P2-S074, P2-S181, P2-M02, P2-S208 point 26. The route omits the restriction its own
  sources state (LIMIT_TRIPLE only; DELIVERY through the single gate), and the fill-map label then overrides the ENTRY
  product at the exit fill.
- Result and classification: ISSUE (latent; reachability UNKNOWN / NOT ESTABLISHED). FACT; HISTORICAL; INTERPRETATION.
  KNOWN DEFECT not considered: (a) fails (no mechanism: the route has no protocol test or gate that misbehaves; the
  restriction is omitted).
- Severity or impact: latent: the case needs a CO or CNC trade flagged by a writer other than P1, which needs a broker
  answer (for example an order adopted at recovery). If reached, not minor: a CNC position would get a day TGT where the
  delivery design uses one GTT, and the fill's cost and capital release would use MIS / INTRADAY (capital figure; the
  formulas are A09's, pointer).
- Owner: A11 (the TGT-only chain in A10's files, and the fill-map label); A11 exit-fill part (the stored product,
  pointer); A12 (the recovery adoption flag, pointer); A09 (cost and release, pointer); A04 (product resolution,
  contract).
- Cross-reference: A-061; FH-18; FH-19; FH-35; P2-M02; P7-S119 (SQ-1, allocation note, unchanged); RQ-26; RQ-46.
- Depends on: none.
- Rama: not needed (the legacy sources agree that the TGT retry is for LIMIT_TRIPLE).

##### RQ-26 — The stored TGT price is the value before the adapter's tick snap, against "the price actually placed at the broker" (ISSUE)
- Area and flow: A11, TGT-only re-placement (STUDY 4.2; FH-18, FH-20) and the emergency exit (STUDY 4.5; FH-29):
  the price written to the orders row, passed to track and put in the alert; precision (STUDY 4.9, C11).
- Issue category: records (audit trail); consistency across components (examined: intended against actual; logic and
  calculation (rounding and ticks); flow and state; consistency across components; weakness).
- Intended behaviour and source: "The gate-approved (clamped) price actually placed at the broker — used for the DB
  row, the OCO fill-map registration, and the log below." (OP L2746-2748, IS-089); "Ground truth = the persisted
  exit order rows (which mirror what was sent to the broker)." (OP L4231, IS-097); the adapter's snap is "the
  authoritative net for ALL placements (entry/SL/TGT/emergency/kill)" and the redundant OP rounding was removed "so the
  adapter is the sole chokepoint" (docs/audit/exit_rejection_hard_kill_forensics_22jul2026.md L69, IS-122; ZA
  L564-566, IS-118). HISTORICAL.
- Actual code path: TGT: calc_tgt_price returns entry ± risk × rr with no rounding (PM L113-116; call, inputs and value
  only); with a band LIM places the value clamp_exit_into_band returns (LIM L557-577; FH-36 cited only), without one the
  computed value; the adapter snaps a LIMIT price to the nearest tick (ZA L567-569, L1449-1450; contract only) and
  returns the snapped price as PlacedOrder.price (ZA L675); LIM returns its own tgt_price, not placed.price (LIM
  L616-622); OP stores result.tgt_price in the orders row (L2748, L2766) and passes it to track as expected_price
  (L2801). Emergency exit: OP rounds the marketable price away from the LTP on _tick_for (OP L3903-3906, L4026-4034),
  stores exit_price (L3974) and puts it in the alert (L4018); OM stores a price of 0 or less as NULL (OM L333).
- Actual behaviour and effective value: FACT and INTERPRETATION: for the TGT, whenever entry, SL and R:R give an
  off-tick value (for example entry 101.35, SL 100.00, R:R 1.5 gives 103.375 at tick 0.05) and the band does not move
  it, the orders row and the monitor's expected price hold the unsnapped value, while the broker order carries the
  value snapped to the nearest tick, up to half a tick away. For the emergency exit, OP's tick and the adapter's tick
  read the same InstrumentCache with the same DEFAULT_TICK fallback (OP L4026-4034; ZA L1383-1407; main.py L2522,
  L3088), so the stored value is already a tick multiple and the adapter's nearest-tick snap leaves it in place up to
  float representation (INTERPRETATION; PM rounds with Decimal, the adapter with its own helper: equality of the two
  floats is not proven here). The emergency part is therefore a MATCH part; the TGT part is the ISSUE.
- Evidence and reasoning: lead P2-S195, P2-S197, P2-S208 point 27. The verification that reads these rows as "ground
  truth" (OP L4225-4234, P1's body) compares intended prices with values the broker never received.
- Result and classification: ISSUE with MATCH parts (the emergency price). FACT; HISTORICAL; INTERPRETATION. KNOWN
  DEFECT considered: (a) holds (the DB row is meant to carry the placed price, OP L2746-2748); (b) holds (LIM returns
  its own value whenever the adapter snaps); (c) holds (an off-tick computed TGT arises from committed inputs); (d)
  contested: the comment says "the gate-approved (clamped) price", which can be read as the pre-snap gate output, and
  "actually placed at the broker", which is the post-snap value; both readings are tenable, so no classification is
  given.
- Severity or impact: not minor (audit trail): the stored TGT price and the monitor's expected price can differ by up
  to half a tick from the broker order; no protective order or close changes.
- Owner: A11 (the stored value, A10's file); A04 (the snap, contract); A11 slippage part (expected price, pointer).
- Cross-reference: A-062; L1-045 (disposition in AU4); L1-099 (disposition in AU1); FH-36 (cited only); RQ-16;
  RQ-19; RQ-21; RQ-41.
- Depends on: none.
- Rama: not needed.

##### RQ-27 — A restart loses the exit-retry queue with no database trace (ISSUE)
- Area and flow: A11, exit retry (STUDY 4.3; FH-21, FH-22) and restart (STUDY 4.9, H30): OP's _pending_exit_retry map
  and _ltp_callback_registered flag.
- Issue category: weakness; consistency across components (examined: intended against actual; flow and state; failure
  handling; consistency across components; weakness).
- Intended behaviour and source: no legacy text states whether the exit-retry queue should survive a restart (FIX-061
  comment, OP L649; _add_to_exit_retry docstring L3370-3374). The sibling retry is designed to: "State lives in the
  trades table (flag + count + last-attempt timestamp), so retries survive a restart" (TRM L24-25, IS-073); and the
  legacy record treats a memory-only per-trade map as a gap closed by durable state: "P1 kept the one-GTT-per-trade map
  IN MEMORY (lost on restart) ... P2 makes it durable + self-healing." (docs/SYSTEM_MAP.md L1388, IS-007).
  HISTORICAL.
  Added at check (a cited source not weighed here): the H-3 TTL rationale (OP L444-449, IS-085): "a fire delayed past it means the feed was silent for minutes, by when G5b (~15-30s recovery SL) + the reconciler duplicate-exit/CHECK defense have already protected the position — so a stale entry is dropped, not placed." By that design an unserviced queue entry is backed by G5b's recovery SL (A12, pointer): the designed backstop for a dropped entry is outside A11, and the remaining basis of the weakness is the absence of any database trace of the pending step (for recovery code or an operator). The source does not say the queue should survive a restart, so the weakness basis still stands; "Rama's intent would be needed" stays apt. (added at check: AU2 check A, RQ-27; RESOLUTION 6 (AU2))- Actual code path: OP L650-653 create the map, its lock and the flag as instance attributes; the map is written only at
  L3387 and L3595 and deleted from only at L3485 (git grep of OP); it is never persisted or rebuilt; _add_to_exit_retry (L3361-3429) writes no
  row and no trade field.
- Actual behaviour and effective value: FACT: a restart while a trade is queued drops the entry; no A11 code finds the
  trade again. INTERPRETATION: such a trade is OPEN with no SL and no TGT (the queue is entered after the SL placement
  failed with an LTP-validation error, OP L3330-3359), and whatever protects it after the restart (for example G5b's
  recovery SL, A12) is outside A11 (pointer). For a DELIVERY trade queued at a stop, P7-S130 records that no A11 code
  finds it (P7-S087 row 4). The TTL (_EXIT_RETRY_TTL_SEC 180.0, OP L450; checked at L3510-3518) bounds how long an entry waits, so the window is short.
- Evidence and reasoning: lead P2-S177, P2-S178, P2-S208 point 28. The code itself shows the weakness: a pending
  protection step held only in memory, with no trace for recovery code or an operator.
- Result and classification: ISSUE (weakness, the basis named: protection retry state held only in memory). FACT;
  HISTORICAL; INTERPRETATION. KNOWN DEFECT not considered: (a) fails (no mechanism: nothing is meant to persist the
  queue).
- Severity or impact: latent: an entry exists only after a broker LTP-validation answer, and the loss needs a restart
  within the TTL. Not minor if reached: a pending protective placement is lost (recovery).
- Owner: A11 (the exit retry, A10's file); A12 (recovery after restart, pointer); A01 (restart and boot order,
  pointer).
- Cross-reference: A-063; FH-21; FH-22; FH-24 (is_gtt branch, pointer); FH-37 (P7, pointer); RQ-40.
- Depends on: P7-S130 (OPEN FOR RAMA), for which topic examines the DELIVERY trade queued at a stop.
- Rama: Rama's intent would be needed on whether the exit-retry queue should survive a restart (section 8, D-05).

##### RQ-28 — resolve() runs outside a try after the broker placement on both retry paths, and the exit retry's no-resolver branch neither cancels nor kills (ISSUE, latent)
- Area and flow: A11, TGT-only re-placement (STUDY 4.2; FH-18; FH-17 call L2753) and exit retry (STUDY 4.3; FH-24):
  OP L2752-2757 and L3657-3664, after the legs are live at the broker and before any orders row exists.
- Issue category: failure handling; consistency across components (examined: intended against actual; logic and
  calculation; flow and state; failure handling; consistency across components; weakness).
- Intended behaviour and source: P1's twin of the same step: "Should never happen ... Log CRITICAL so the
  exits-placed-but-not-persisted state is surfaced." followed by the hard kill (OP L2980-2982, L2988-2991,
  IS-131); the TGT-only chain: "Persist the TGT order row, then register for software OCO. Same machinery as
  place_exits so a TGT fill cancels the SL and closes the trade." (OP L2750-2751, IS-132) and "The caller
  (OrderPlacer) owns DB persistence + fill_map registration so a filled retry-TGT triggers the software OCO." (LIM
  L546-547, IS-102); resolve() "Raises: ValueError: intent is not one of the four valid intents ...
  ProductNotSupportedError: broker not in map, OR mapped code is empty/None" (broker/product_resolver.py L106-109,
  IS-125). HISTORICAL.
- Actual code path: TGT-only: with no resolver, OP L2752-2756 cancels the placed TGT (FH-17; no outcome is returned,
  RQ-23) and returns "failed"; otherwise L2757 calls resolve() outside any try (the try starts at L2768). Exit retry:
  with no resolver, L3657-3662 logs CRITICAL "order_placer.exit_retry_no_product_resolver" and returns, with no cancel
  and no hard kill; otherwise L3664 calls resolve() outside any try (the try starts at L3690). In both paths a raise
  leaves the function with the legs live, no orders row, no fill-map entry and no track.
- Actual behaviour and effective value: FACT: after a raise at L2757, TRM turns it into "failed" (TRM L314-320) and
  bumps the count (L356); Guard 2 then finds no TGT row (OP L2697-2700), so each later due attempt can place another
  TGT; from the exit retry's SL-exists branch (OP L3541) the raise leaves into the feed's callback (RQ-09). After a raise
  at L3664 or the no-resolver return, the exit retry's queue entry is already gone (OP L3485) and the new SL and TGT stay
  live with no local trace, where P1 fires the hard kill (OP L2988-2991). Effective value: at the committed
  product_map (SYS L157-162: INTRADAY "MIS", DELIVERY "CNC", COVER_ORDER "CO", BRACKET_ORDER "") and the intents these
  paths pass (the TGT path maps the ENTRY product with an "INTRADAY" default, OP L2709; the exit retry passes
  fill_entry.intent), resolve() returns a code: ProductNotSupportedError needs an empty or missing code
  (broker/product_resolver.py L117-130) and ValueError an intent outside the four (L111-115); main.py always passes a
  resolver (main.py L2349, L3070). FACT about the committed files; the production values are UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead P2-S069, P2-S070, P2-S111, P2-S208 point 29. The two retry paths handle the same
  "placed but not persistable" state differently from each other and from P1.
- Result and classification: ISSUE (latent). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) holds (the
  persistence step is the mechanism that records placed legs); (b) holds (a raise or a missing resolver always leaves
  the legs unrecorded); (c) fails (not reachable at the committed wiring and product_map); not given.
- Severity or impact: latent: the case needs a product_map value or wiring that is not committed. If reached, not
  minor: live SL and TGT orders with no local row; on the TGT path a further TGT per attempt (up to max_attempts 5,
  SYS L486-490); on the exit retry no hard kill where P1 fires one.
- Owner: A11 (both retry paths, A10's file); A04 (ProductResolver, contract); A12 (finding unrecorded broker orders,
  pointer); A13 (hard kill, call and consequence).
- Cross-reference: A-064; FH-17; FH-18; FH-24; RQ-09; RQ-11; RQ-23; RQ-24; RQ-46; RQ-47.
- Depends on: none.
- Rama: not needed.

##### RQ-29 — On the exit retry, a non-BrokerError from the TGT leg escalates a position whose SL is live, and leaves that SL unrecorded and outside the resting-exit cancel (ISSUE, latent)
- Area and flow: A11, exit retry (STUDY 4.3; FH-24) into the non-LTP branch, the emergency exit (STUDY 4.5; FH-28,
  FH-29) and the hard-kill helper (FH-26); LIM's leg handling is the first-protection part's (FH-10, pointer); the
  limiter and the adapter are A04's (contract only); the shutdown route is P7-S132 SQ2's.
- Issue category: failure handling; weakness (untracked order); intended against actual (examined: intended against
  actual; logic and calculation; flow and state; failure handling; consistency across components; weakness).
- Intended behaviour and source: an SL-only outcome is not a breach: "the position is STILL protected by the live stop
  ... The caller keeps the SL and must NOT treat this as POSITION_UNPROTECTED" (LIM L80-86, IS-100); "A missing TGT
  is an opportunity cost, not a protection breach." (OP L2959-2960, IS-130); the resting cancel runs "FIRST so they
  don't survive as orphans that later re-fire into a naked position" and is "Best-effort" (OP L3877-3878, L3832-3833,
  IS-092); "FIX-060: Set shutdown event FIRST so rate limiter aborts immediately" (main.py L1628, IS-008).
  HISTORICAL.
- Actual code path: LIM places the SL (LIM L381-414) and then the TGT inside a try that catches only BrokerError (LIM
  L465-490). Two other exceptions can leave the TGT leg: the adapter's ValueError for a LIMIT price of 0 or less (ZA
  L2106-2109, raised in validation before the paper branch and the limiter), reachable because the exit retry computes
  the TGT with no positivity test (OP L3563-3586; compare OP L2723, L2733-2734) and LIM's band clamp, which would refuse
  such a price, runs only when a band exists (LIM L319-356, L452-463); and RateLimitAbortedError (core/exceptions.py L284, not a
  BrokerError) from the limiter's wait when the shutdown event is set (broker/rate_limiter.py L236-244; acquire at ZA
  L622, outside the adapter's try). The classifier tests the class first and returns False (OP L3341-3359), so OP takes
  the non-LTP branch: CRITICAL "LIMIT_TRIPLE_EXITS_FAILED_POSITION_UNPROTECTED", _emergency_market_exit, then the hard
  kill (OP L3587, L3629-3648). The emergency exit's resting cancel selects SL and TGT rows from the orders table (OP
  L3835-3840); rows for these legs are written only at L3690-3691, after a normal return, so the live SL is not selected,
  and the closing order is placed (OP L3927-3947).
- Actual behaviour and effective value: FACT and INTERPRETATION: a position protected by a live SL is flattened and
  the hard kill fires, and the SL stays live at the broker with no orders row and no fill-map entry; after the flatten
  fills, that SL can trigger into a flat position. Whether the hard kill's own cancellation reaches it is A13's (call and
  consequence only). In the shutdown case the emergency order's own acquire can abort the same way, and the emergency
  exit then returns False (OP L3938-3947; RQ-22) before the hard kill. The client-side BrokerRateLimitError (P2-M05) is
  a BrokerError: on the TGT leg it gives the SL-only result (RQ-11), on the SL leg the designed non-LTP route (RQ-38).
  Occurrence: UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead P2-M04, P2-M05, P2-S105, P2-S196, P7-S092 (P7-M01). The escalation depends on the
  exception class, not on whether the SL is live, which contradicts the SL-only rule; the cancel cannot see legs that
  the failure left unrecorded.
- Result and classification: ISSUE (latent). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered for the
  resting cancel: (a) holds (it is the mechanism for resting legs before an emergency flatten, OP L3877-3878); (b)
  holds (an SL with no orders row is never selected); (c) not established (the case needs a TGT of 0 or less with no
  band, or a shutdown abort between the legs); (d) at most contested: "Best-effort" (OP L3833) can be read as covering failed cancel calls (the method's own comment, "must never crash"), not the selection of legs, while OP L3877-3878 states the purpose that resting legs must not "survive as orphans that later re-fire into a naked position"; since (c) is not established, not given. (corrected at check: AU2 check A, RQ-29 (1); RESOLUTION 3.5) Draft wording: «(d) fails (its docstring calls the cancel "Best-effort", OP L3833); not given.»
- Severity or impact: latent: the case needs a non-committed input (a SHORT trade whose computed TGT is 0 or less, with
  no band) or a shutdown while the TGT leg waits for a token. In addition, the exit retry itself is entered only after a broker LTP-validation reject, a server answer whose form is not established (A04 OA-04, IS-427; see RQ-07); the exit-retry queue is written only by `_add_to_exit_retry` (called only at OP L2912, in the first placement's LTP-validation branch) and by the re-queue of a repeated LTP-validation reject (OP L3590-3595). (added at check: AU2 check A, RQ-29 (2); RESOLUTION 6 (AU2), 8.2) If reached, not minor: an emergency flatten and a hard
  kill of a position that had a live SL, and that SL left resting after the flatten.
- Owner: A11 (exit retry, non-LTP branch and resting cancel, A10's files); first-protection part (LIM's TGT-leg except,
  pointer); A04 (limiter and adapter validation, contract); A13 (hard kill, call and consequence); A01 (shutdown order,
  pointer).
- Cross-reference: FH-24; FH-26; FH-28; FH-29; FH-36 (OP L3565, cited only); R-49 (disposition in AU5); M2 A04 OA-07
  (pointer); RQ-06; RQ-11; RQ-15; RQ-22; RQ-23; RQ-38.
- Depends on: P7-S132 (OPEN FOR RAMA), for the shutdown-abort part only (SQ2: which topic examines the route).
- Rama: not needed for the classification.

##### RQ-30 — The comment "(DEBUG only)" above the flag clear stands over an INFO log (ISSUE, minor, with a MATCH part)
- Area and flow: A11, TGT retry (STUDY 4.1): _apply_outcome (E-076) for "skipped_closed", "skipped_no_sl" and
  "skipped_has_tgt".
- Issue category: intended against actual; stale intent source (examined: intended against actual; flow and state;
  failure handling (alerts and logs); consistency across components; weakness).
- Intended behaviour and source: "No longer applicable — clear the flag silently (DEBUG only)." (TRM L347,
  IS-078). HISTORICAL.
- Actual code path: TRM L346-353: clear_needs_tgt_retry (L348), then self._log.info("tgt_retry_manager.cleared", ...)
  (L349-352) and return; no _notify call.
- Actual behaviour and effective value: FACT: the clear is logged at INFO, not DEBUG; no notification is sent, which
  matches "silently" (the MATCH part).
- Evidence and reasoning: lead P2-S031. The comment and the call differ; the code is the more visible of the two.
- Result and classification: ISSUE (minor) with a MATCH part. FACT; HISTORICAL. KNOWN DEFECT not considered: (a) fails
  (no mechanism: the text describes a log level).
- Severity or impact: minor: no protective order, exit, close, stored status or capital figure changes, and the log is
  more visible than the comment says, not less.
- Owner: A11 (TRM).
- Cross-reference: E-076; RQ-12; RQ-35.
- Depends on: none.
- Rama: not needed.

##### RQ-31 — A hard kill fired by the exit retry is persisted as triggered by "order_placer._place_limit_triple_exits" (ISSUE (latent)) (corrected at check: AU2 check A, RQ-31; RESOLUTION 6 (AU2), 8.2) Draft wording: «"order_placer._place_limit_triple_exits" (ISSUE)»
- Area and flow: A11, the hard-kill helper at P2's three calls (STUDY 4.4; FH-26): OP L3626 (exhaustion), L3647
  (non-LTP error), L3702 (persist failure), all in _retry_limit_triple_exits (OP L3491); A13's hard_kill, call and
  consequence only.
- Issue category: records (audit trail); weakness (examined: intended against actual; flow and state; failure
  handling; consistency across components; weakness).
- Intended behaviour and source: no legacy text states what the label must hold. The kill switch takes it as
  triggered_by (default "system", KS L690-691), persists it with the HARD_KILL state (KS L727) and publishes it with
  the event and the CRITICAL log (KS L745-751); the helper's purpose: "Escalate: a position is live with broken exit
  protection." (OP L3784, IS-099). FACT (signature); HISTORICAL (docstring).
- Actual code path: OP L3802-3809 call hard_kill with reason "LIMIT_TRIPLE exits failed after ENTRY filled:
  {type(exc).__name__}: {exc}" and the literal triggered_by="order_placer._place_limit_triple_exits" for every caller
  (13 callers, all in OP, lead P2-S120); P2's three callers run on the feed's callback thread through
  _on_ltp_tick_for_retry (OP L3488-3489), not inside _place_limit_triple_exits.
- Actual behaviour and effective value: FACT: the persisted and published trigger of a kill fired by the exit retry
  names the first-placement method; the reason text does not say that the exit retry fired it (the exception type and
  message are the only distinguishing part). INTERPRETATION: an operator or a later reader of the kill record would
  attribute the kill to the first placement.
- Evidence and reasoning: lead P2-S119, P2-S120. The code itself shows the weakness: a stored audit field names a code
  path that did not run.
- Result and classification: ISSUE (weakness, the basis named: a persisted trigger label that names the wrong path).
  FACT; INTERPRETATION. KNOWN DEFECT considered: (a) not established (no source states what triggered_by must hold);
  not given.
- Severity or impact: not minor (audit trail): the stored kill record misattributes the trigger; no protective order,
  exit or close changes. Latent: P2's three calls (OP L3626, L3647, L3702) are reached only through the exit retry (`_on_ltp_tick_for_retry`, OP L3488-3489), so the case needs a broker LTP-validation reject, a server answer whose form is not established (A04 OA-04, IS-427; see RQ-07); the exit-retry queue is written only by `_add_to_exit_retry` (called only at OP L2912, in the first placement's LTP-validation branch) and by the re-queue of a repeated LTP-validation reject (OP L3590-3595); the writer's own RQ-27 basis states the same condition ("an entry exists only after a broker LTP-validation answer", RQ-27's severity field, draft L1198); "not minor (audit trail)" stays. (added at check: AU2 check A, RQ-31; RESOLUTION 6 (AU2), 8.2)
- Owner: A11 (the literal in OP's helper, A10's file; the first-protection part has the other callers); A13 (state
  persistence and event, call and consequence).
- Cross-reference: FH-26; RQ-13; RQ-38; RQ-39.
- Depends on: none.
- Rama: not needed.

##### RQ-50 — After an accepted emergency order, a failure in the persist, registration or track step logs ERROR only and leaves the closing order partly or wholly unrecorded while the trade is EXITING (ISSUE) (added at check: AU2 check C, proposed RQ-50; RESOLUTION 4)
- Area and flow: A11, emergency exit (STUDY 4.5, 4.9): OP._emergency_market_exit (FH-29) at its persist, fill-map and
  track step (OP L3962-3999), after place_order returned (OP L3926-3947) and after the EXITING write (OP L3960); the
  exit-fill handler (the exit-fill part's, pointer); A12's stuck-EXITING check (pointer).
- Issue category: failure handling; weakness (untracked order); consistency across components (examined: intended
  against actual; flow and state; failure handling; consistency across components; weakness).
- Intended behaviour and source: the method's docstring: "Does NOT handle capital release — that happens when the exit
  fills via the normal _handle_exit_fill path." (OP L3867-3868, IS-434); the alert contract of the same method,
  that a missed notice "CAN cost Rama's only notice that an SL died and a market order replaced it" (OP L4001-4009,
  IS-094); P2's two sibling "placed but not persisted" branches log CRITICAL and act: the TGT-only chain cancels
  (OP L2770-2779) and the exit retry cancels and fires the hard kill (OP L3692-3703, IS-134); the TGT retry's
  track-failure comment: "a track failure means a fill may not auto-update the DB, but the reconciler is the backstop"
  (OP L2811-2812, within IS-133); the stuck-EXITING reader: EXITING "is meant to be transient (EXITING ->
  CLOSED/CLOSED_MANUAL); a process death mid-exit leaves it stuck with locked capital + orphan SL/TGT (the 19-Jun
  incident)" (core/state_store.py L1475-1477, IS-117); and A12's check that resolves such trades: "If the process dies mid-exit (the 19-Jun incident) the trade lingers in EXITING with locked capital ... Resolved here against broker truth: flat at broker -> CHECK1 finalize (CLOSED_MANUAL + release capital + cancel orphan SL/TGT)" (ORC L1506-1512, IS-435; A12's file, pointer); and the dated legacy audit that treated that very outcome as a defect when an emergency fill could not close an EXITING trade: "The trade is finalized only by `_check_stuck_exiting` ~30 min later (costs=0.0). For up to half an hour: capital stays locked, the realized loss is invisible to both daily-loss mechanisms" (docs/audit/full_system_audit_04july2026.md L36-40, H-2, 04-Jul-2026), fixed so that "the exit fill is meant to close it" (tests/unit/test_h2_exiting_close_release.py L1-18, stated expectation, never run) (IS-441). HISTORICAL.
- Actual code path: OP L3962-3999, one try: product from `self._product_resolver.resolve(fill_entry.intent)` or "MIS"
  (L3964); `self._om.insert_order(... leg="EOD" ...)` in its own store transaction (L3965-3975; OM L289-337); the
  `_FillEntry` under `_fill_map_lock` (L3976-3985); `self._order_monitor.track(...)` (L3986-3995); any exception gives
  `self._log.error("order_placer.emergency_market_exit_track_failed: %s", exc)` (L3996-3999); the alert follows
  (L4010-4022) and the method returns True (L4024); every caller then fires the hard kill (OP L2944, L3626, L3647).
- Actual behaviour and effective value: FACT: the three steps are not atomic with each other (P2-S154); a raise in the
  resolver or the insert leaves no orders row, no fill-map entry and no track; a raise in track leaves the row and the
  fill-map entry with no monitor watch; the log is ERROR, where the sibling branches log CRITICAL. INTERPRETATION: with
  no fill-map entry or no track, a fill of the closing order does not reach `_handle_exit_fill` through OP, so the trade
  is not closed and its capital not released by A11 code as the docstring states; the trade is already EXITING (L3960),
  which the hard kill's trade pass (KS L93) and the TGT retry's candidate read (SS L1694-1696) do not select; A12's
  stuck-EXITING check (ORC L1500-1523; `stuck_exiting_timeout_minutes` 30, SYS L474, CL L1035) then finalises a flat
  trade as CLOSED_MANUAL with capital release (pointer, A12). Committed values: FACT about the files. Occurrence
  UNKNOWN / NOT ESTABLISHED; HISTORICAL runtime text: "the FIX-148/181 emergency path has 0 executions ever (audit
  P5.2)" (OP L3870-3871, IS-120).
- Evidence and reasoning: lead P2-S154, P2-S158, P2-S176, P2-S193 (d); IS-434, IS-435, IS-441, IS-117, IS-133; the lines above. The docstring routes capital
  release through the normal exit-fill path, which this branch can leave unreachable, and the branch's handling is
  weaker (ERROR, no other action) than every other "placed but not persisted" branch in P2's code.
- Result and classification: ISSUE (failure handling; weakness, the basis named: an accepted closing order that can be
  left unrecorded with only an ERROR log while the trade is EXITING). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT
  considered: (a) holds (the persist-and-track step is the mechanism through which the docstring's normal exit-fill
  path sees the fill); (b) fails (a failure needs a raise from the store, the resolver or the monitor, which is not
  certain by language semantics; at the committed product_map `resolve()` returns a code for the intents that reach
  here, RQ-28); not given.
- Severity or impact: not minor: the trade's close, stored status and capital release wait for A12's stuck-EXITING
  check (30 minutes at the committed value) and are then classified CLOSED_MANUAL, the outcome H-2 recorded as a defect
  (costs 0.0; the loss outside the daily-loss measures for that time, A09's, pointer), and the operator's only local signal
  is an ERROR log (recovery; audit trail; awareness). The case needs a raise from the store, the resolver or the order
  monitor after an accepted emergency order.
- Owner: A11 (the emergency exit, in A10's file); A12 (stuck-EXITING recovery and CHECK1, pointer); the A11 exit-fill
  part (`_handle_exit_fill`, pointer); A14 (alert delivery, contract).
- Cross-reference: FH-29; P2-S154; RQ-14; RQ-21; RQ-22; RQ-46; RQ-47; RQ-48.
- Depends on: none.
- Rama: not needed for the classification.

##### RQ-51 — The FIX-061 classifier's "error code 16418" test reads kite_status_code, which A04 records as the HTTP status; only the message-text test is shown to work (UNKNOWN / NOT ESTABLISHED, with a MATCH part) (added at check: AU2 check C, proposed RQ-51; RESOLUTION 4)
- Area and flow: A11, exit retry entry (STUDY 4.3; FH-25): OP._is_ltp_validation_error at its two callers, the first
  placement (OP L2911, P1's call site, pointer) and the exit retry (OP L3590); A04's translation of the broker
  exception (contract only).
- Issue category: failure handling; consistency across components (examined: intended against actual; logic and
  calculation; failure handling; consistency across components).
- Intended behaviour and source: "Returns True if exception is error code 16418 or message contains "Trigger price" or
  "LTP cannot be validated"." (OP L3334-3335, within IS-124); FIX-061's purpose for the queue: "Called when SL/SL-M
  placement fails with LTP validation error." (OP L3373, IS-136). HISTORICAL.
- Actual code path: OP L3345-3348 compare `exc.context.get("kite_status_code")` with 16418 for a BrokerError or
  OrderRejectedError; OP L3350-3357 test the lower-cased message and `rejection_reason` for "trigger price" and "ltp
  cannot be validated"; the adapter fills `kite_status_code=getattr(exc, "code", None)` and `rejection_reason=str(exc)`
  (ZA L313-318; contract only).
- Actual behaviour and effective value: FACT as recorded by A04 (unchanged): `kite_status_code` is the exception's
  `code`, which the adapter's comments call the HTTP status, so "the 16418 test rests on its message keywords alone"
  if `code` holds the HTTP status; what the pinned SDK stores is UNKNOWN / NOT ESTABLISHED (A04 OA-04, A04 AUDIT
  L2115-2127, IS-427; A04 OA-27). FACT: the message tests run on every BrokerError and OrderRejectedError and match the two
  phrases of the docstring (the MATCH part). INTERPRETATION: a broker LTP-validation reject whose text carries neither
  phrase is routed to the emergency exit and the hard kill (OP L2921-2944, L3629-3648) rather than to the exit retry,
  if the numeric half cannot match (P2-S082). What the broker sends is UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead P2-S080 to P2-S082; A04 OA-04 (pointer); the lines above. The same field and the same
  question decided A10 AS-13 (the 16388 retry) as UNKNOWN with a MATCH part (AFR L1876, unchanged); this record takes
  the A11 side of the 16418 half, which no AU2 record covers.
- Result and classification: UNKNOWN / NOT ESTABLISHED, with a MATCH part (the message-text tests). FACT;
  INTERPRETATION; HISTORICAL. KNOWN DEFECT not considered: what the field holds is not established, so conditions (b)
  and (c) fail, as in A04 OA-04.
- Severity or impact: not established; at most the numeric half of the classifier (A04 OA-04's own severity text).
- Owner: A11 (the classifier, FH-25, in A10's file under D-52 D1); A04 (the value, OA-04 and OA-27, contract).
- Cross-reference: FH-25; A04 OA-04, OA-27 (pointers, unchanged); A10 AS-13 (analog, unchanged); RQ-07; RQ-38.
- Depends on: none.
- Rama: not needed.

### 6.4 MATCH records
STATUS: DONE (18 MATCH records, RQ-32 to RQ-49)

Each row: ID | Area and flow | Intended behaviour and source (HISTORICAL) | Actual code path and behaviour (FACT unless
marked) | Evidence | Result; categories examined; owner; cross-reference. Every code fact re-proved at 970aabf; the
intent-source IDs are listed in section 9. "Examined: all six" means intended against actual; logic and calculation;
flow and state; failure handling; consistency across components; weakness.

| ID | Area and flow | Intended behaviour and source (HISTORICAL) | Actual code path and behaviour | Evidence | Result; categories examined; owner; cross-reference |
|---|---|---|---|---|---|
| RQ-32 | A11, TGT retry (STUDY 4.1, 4.8, H29): the four `tgt_retry` keys from definition to effect | `tgt_retry`: enabled true, poll 30 "retry loop cadence", max_attempts 5 "give up after 5 (position stays SL-protected)", backoff_base_sec 30 "nth retry waits base*2**(n-1): 30/60/120/240/480s" (SYS L486-490, IS-107); "Optional section — the defaults reproduce the designed 30/60/120/240/480s schedule and give up after 5 attempts" (CL L1933-1935, IS-108); the guide's "Current" values and "give up after 5" (docs/CONFIG_GUIDE.md L418-423, IS-109) | Model TgtRetryConfig (CL L1930-1961): extra keys forbidden, defaults True/30/5/30, each integer validated >= 1; SystemConfig field with default_factory (CL L2010); main.py L3143-3153 passes all four to TGTRetryManager; TRM L78-81 clamps each to >= 1 again; enabled false: start() logs "disabled" and starts no thread (TRM L103-105); poll used at TRM L138, max at L357, base at L246. Committed values: FACT about the file; production values UNKNOWN / NOT ESTABLISHED | lead P2-S001 to P2-S003, P2-S006, P2-S183 to P2-S185; R-21 (A02 K-59) | MATCH. Examined: intended against actual; logic and calculation; flow and state; consistency across components. Owner: A11 (TRM); A02 (key definitions). Cross-reference: R-21; RQ-33; RQ-36 |
| RQ-33 | A11, TGT retry (STUDY 4.1): backoff schedule, give-up and its alert (E-072, E-073, E-076, E-077) | "the Nth attempt waits ``backoff_base * 2**(N-1)`` sec (default 30/60/120/240/480 — give up after 5)" (TRM L26-27, IS-073); "after ``max_attempts`` failures it gives up + Telegram WARNING (the position remains SL-protected)" (TRM L20-21, IS-072); mark "stamps tgt_last_retry_at = now (the failed placement time) so the first retry waits one backoff interval" (SS L1641-1642, IS-116) | SS mark sets count 0 and tgt_last_retry_at now (SS L1644-1655); _is_due waits _backoff_for(count) = base * 2**count seconds from the last stamp (TRM L244-258; a missing or unparseable stamp counts as due, as its docstring says, L249-250); each "failed" or "skipped_unplaceable" bumps the count and the stamp (TRM L356; SS L1668-1685); at new_count >= max_attempts the flag is cleared, a WARNING is logged and a WARNING notification sent (TRM L357-374), otherwise an INFO log with next_backoff_sec (L375-383). Effective at the committed values: attempts at 30, 60, 120, 240 and 480 s after the previous stamp, give-up after the fifth failed attempt; the notify helper catches its own errors (TRM L385-394) | lead P2-S023 to P2-S027, P2-S030 to P2-S033, P2-S044 | MATCH. Examined: intended against actual; logic and calculation (units, seconds); flow and state; failure handling (alerts). Owner: A11 (TRM); A03 (setters, contract). Cross-reference: E-072, E-073, E-076, E-077; RQ-04; RQ-35 |
| RQ-34 | A11, TGT retry (STUDY 4.1, 4.9): state in the trades table, candidate read and the placement path's re-read (R-28, A11 side) | "State lives in the trades table (flag + count + last-attempt timestamp), so retries survive a restart — the loop reads candidates from the DB each cycle." (TRM L24-25, IS-073); "Trades currently owing a TGT placement (needs_tgt_retry=1) and still live (OPEN/PARTIAL) ... the placement path re-reads full context via get_trade_for_tgt_retry" (SS L1688-1690, IS-116) | get_tgt_retry_candidates selects needs_tgt_retry = 1 AND status IN ('OPEN', 'PARTIAL') ordered by tgt_last_retry_at (SS L1687-1699), read each cycle (TRM L292-293); retry_tgt_for_trade re-reads the trade with the ENTRY row's product (SS L1701-1729; OP L2679) and re-tests the status (OP L2680-2681); the SL lookup excludes five terminal statuses (SS L1750-1770). Nothing about the TGT retry is held only in memory | lead P2-S021, P2-S048, P2-S050, P2-S177; R-28 (A03 P-36) | MATCH (the reads as TRM and OP use them). Examined: intended against actual; flow and state (restart); consistency across components. Owner: A11 (TRM, OP); A03 (the reads, contract). Cross-reference: R-28; RQ-03 (a failed candidate read counts as clean); RQ-09 (the reads' exception path on the exit retry); RQ-15 (five statuses against four); RQ-27 (the exit retry's memory-only queue) |
| RQ-35 | A11, TGT retry (STUDY 4.1, 4.2): the outcome strings and what the manager does with each; the flag setters' contract as TRM and OP use it (R-29, contract part) | The docstring's table: "placed" clear flag, INFO; "skipped_closed", "skipped_no_sl", "skipped_has_tgt" clear flag; "skipped_unplaceable" and "failed" keep retrying (OP L2670-2676, IS-087); "If the SL is gone the reconciler (CHECK9 / G5b) owns recovery, not this path." (OP L2687-2689, IS-005); clear keeps tgt_retry_count "intentionally preserved for forensics" (SS L1659-1660, IS-116) | OP returns exactly the six strings (L2681, L2685, L2695, L2700, L2734, L2744, L2756, L2779, L2823); TRM L329-344: "placed" clears and sends an INFO notification; L346-353: the three "skipped_" values clear; L355-383: anything else bumps and gives up at max_attempts. Setters as used: mark (SS L1639-1656) at OP L2620 and ORC L4461; clear (SS L1658-1666) and bump (SS L1668-1685, returns the new count, 0 for a missing row) only from TRM; each runs in its own store transaction | lead P2-S024, P2-S030 to P2-S034, P2-S047 to P2-S049, P2-S067; R-29 (A03 P-37) | MATCH (the mapping and the setters' contract). Examined: intended against actual; flow and state; failure handling; consistency across components. Owner: A11 (TRM, OP); A03 (setters, contract). Cross-reference: R-29; E-076; RQ-04 (no status predicate on the writes); RQ-30 (the "(DEBUG only)" text) |
| RQ-36 | A11, TGT retry (STUDY 4.1, 4.9): thread lifecycle, single-flight cycle, crash-loop alert, recovery notice and health (E-063 to E-071, E-074) | The post-mortem's fix: "add signature-lock, crash-loop alert, /health liveness" (docs/SYSTEM_MAP.md L1408, IS-112); "Now N consecutive failures fire ONE throttled CRITICAL so a dead safety daemon surfaces in minutes, not days." (TRM L84-89, IS-074); a clean cycle "incl. a no-op skip" resets the counter (TRM L143, IS-075); health "``ok`` is False iff the worker thread should be running but is dead or in a sustained crash-loop" (TRM L217-220, IS-076) | start (TRM L102-120): disabled returns, a live thread is not doubled, a daemon thread "tgt-retry-manager" runs _loop; main.py L3977 starts it; stop (L122-127) sets the event and joins for 5.0 s, called from shutdown inside a try (main.py L1756-1760); _loop (L129-138) catches every Exception from run_once and records failure or success; run_once takes the cycle lock without blocking (L260-267); at 3 consecutive failures one CRITICAL log and notification, repeated at most every 3600 s (L164-214; defaults L67-68, not passed by main.py); recovery logs WARNING and sends INFO (L142-162); health_snapshot gives disabled, dead, crash_loop or running (L216-240), wired at main.py L4080. An exception from _apply_outcome, which is outside the per-trade try (TRM L309-322), reaches _loop and counts as a failed cycle | lead P2-S005 to P2-S010, P2-S040, P2-S042 to P2-S045, P2-S187, P2-S192 | MATCH (lifecycle and liveness). Examined: all six. Owner: A11 (TRM); A01 (main.py call sites, pointer); A15 (health endpoint consumer, pointer). Cross-reference: E-063 to E-071, E-074; RQ-03 (a failed candidate read counts as clean); RQ-06 |
| RQ-37 | A11, TGT retry (STUDY 4.1): the kill-switch read's failure handling in _run_once_locked (E-075) | "Guard: never place TGTs while a kill/flatten is in progress." (TRM L272, IS-127); "fail-open: a kill-switch read error must not block retries" (TRM L278, IS-077) | TRM L273-278: when a kill switch was given, is_active() is called inside a try; True returns an empty cycle; an exception is swallowed (pass) and the cycle goes on to the market-hours guard; main.py passes the kill switch (main.py L3148) | lead P2-S011 | MATCH (the read-failure part; which kill states skip the cycle is RQ-01). Examined: intended against actual; flow and state; failure handling. Owner: A11 (TRM); A13 (is_active, call only). Cross-reference: RQ-01; RQ-13 |
| RQ-38 | A11, exit retry (STUDY 4.3; FH-24, FH-25): the escalation order on LTP-retry exhaustion and on a non-LTP error, and the SLUnplaceableError route | OP-NS5 as updated: the emergency flatten runs "BEFORE _fire_hard_kill_for_unprotected_position, so at kill time the position is normally already flat"; the hard kill is "RETAINED (Rama, Decision 7, 22-Jul)" as an "ANOMALY CIRCUIT-BREAKER that halts the trading day" (OP L146-160, IS-001; helper docstring OP L3788-3793, IS-099); "SL-unplaceable is NOT an LTP-validation reject: it must route to the emergency-close + hard_kill path" (OP L3337-3340, IS-124); "SLUnplaceableError → emergency flatten + HARD_KILL is by design" (forensics document L262-265, IS-113) | Exhaustion (retry_count >= MAX_RETRIES 3, OP L469): CRITICAL, _emergency_market_exit, then the hard kill (OP L3607-3627); below 3 the entry goes back on the queue under the lock (L3592-3606); any other exception: CRITICAL, _emergency_market_exit, then the hard kill (L3629-3648); the classifier returns False for SLUnplaceableError before any keyword test (L3341-3342), so that error takes the second route; the hard kill is called whatever the emergency exit returned (its bool is not read) | lead P2-S080, P2-S104 to P2-S106, P2-S108, P2-S123 | MATCH (the order and the routes). Examined: intended against actual; flow and state; failure handling; consistency across components. Owner: A11 (exit retry, A10's file); A13 (hard kill, call and consequence). Cross-reference: L1-096 (texts: RQ-12); RQ-18 (a raise from the price helper skips the hard kill); RQ-29 (a live SL escalated); RQ-39 |
| RQ-39 | A11, the hard-kill helper at P2's three calls (STUDY 4.4; FH-26): call and consequence | "Escalate: a position is live with broken exit protection. ... Best-effort — any failure fires a CRITICAL log and returns." (OP L3784-3786, IS-099); the kill state "is tripped synchronously before this returns, so is_active() blocks new orders the instant the caller regains control" (KS L696-698, IS-080) | OP L3795-3801: no kill switch gives CRITICAL and return (main.py passes one, main.py L3069); L3802-3809 call hard_kill(reason, triggered_by); L3810-3815 catch any exception as CRITICAL "order_placer.hard_kill_failed"; the returned report is not read. Consequence (A13, call only): HARD_KILL state persisted and set under the switch's lock, event published, cancellation started (KS L721-754); its flatten selects OPEN, PARTIAL and PENDING_FILL trades (KS L93) | lead P2-S119 to P2-S124 | MATCH (call and consequence; the persisted trigger label is RQ-31). Examined: intended against actual; flow and state; failure handling. Owner: A11 (helper, A10's file); A13 (hard_kill body, pointer). Cross-reference: FH-26; RQ-13; RQ-14 (EXITING is outside the flatten's set); RQ-31; RQ-38 |
| RQ-40 | A11, exit retry (STUDY 4.3; FH-21, FH-23, FH-24): the stale-entry TTL, the fresh trade re-read and the SL-exists guard (H-3) | "re-read fresh trade state and mirror retry_tgt_for_trade's guards BEFORE placing. A stale snapshot must never (a) place exits on a trade that has since closed ... nor (b) place a SECOND SL on a trade a G5b recovery SL already protects ... Entries the LTP feed never serviced within the TTL are dropped rather than fired very-late." (OP L3499-3504, IS-085); "180s ≈ 6× the ~30s G5b recovery bound, ≪ the 15-min reconciler cycle" (docs/SYSTEM_MAP.md L1375, IS-111) | _EXIT_RETRY_TTL_SEC = 180.0 (OP L450); enqueued_at stamped at queueing (L3394); the fired retry drops an entry older than the TTL with a WARNING (L3510-3520); re-reads the trade and returns with a WARNING when it is gone or not OPEN or PARTIAL (L3522-3530); when a non-terminal SL row exists it places only the TGT through retry_tgt_for_trade (L3532-3542); the tick filter skips a tick with last_price <= 0 (L3459) | lead P2-S076, P2-S077, P2-S099 to P2-S101 | MATCH (the guards as designed). Examined: intended against actual; logic and calculation (seconds); flow and state; consistency across components. Owner: A11 (exit retry, A10's file); A12 (G5b, pointer). Cross-reference: FH-21, FH-23, FH-24; RQ-09 (the re-reads have no try); RQ-10 (the SL-exists branch discards the result); RQ-27 |
| RQ-41 | A11, emergency exit (STUDY 4.5, 4.8; FH-29, FH-35): the buffer from configuration, the tick source, the LTP read and the rounding direction (A11 sides of L1-011, L1-045, R-38) | "a LIMIT priced 1% through the touch crosses the spread and fills like a market while capping the worst-case price. Overridable via capital.emergency_exit_buffer_pct." (PM L119-124, IS-105); "SELL exit -> price BELOW ltp (willing to sell lower) -> round DOWN; BUY exit -> price ABOVE ltp (willing to buy higher) -> round UP. Result is snapped to a valid tick" (PM L136-139, IS-105); `capital.emergency_exit_buffer_pct: 0.01` "emergency/kill exits use marketable LIMIT (LTP ± 1%)" (SYS L206, IS-107) | main.py L3084 passes the configured value; OP keeps it (L593, L624) and uses it at L3904-3906; CL validates 0 <= v < 0.10 (CL L374-379); committed 0.01 (FACT about the file). _tick_for reads the instrument cache's tick with DEFAULT_TICK 0.05 as fallback on no cache, a raise or a non-positive tick (OP L4026-4034; PM L27). _fetch_ltp calls get_quote_raw(["NSE:" + symbol]) and keeps last_price only when > 0, else None, with a DEBUG log on any raise (OP L4036-4064). marketable_limit_price rounds a SELL down and a BUY up on that tick (PM L149-152). No constant bypasses the configured buffer in P2's code | lead P2-S143 to P2-S145, P2-S148, P2-S186 | MATCH (the A11 sides). Examined: intended against actual; logic and calculation (signs, ticks, units); flow and state; consistency across components. Owner: A11 (emergency exit, A10's file); A02 (key, AU4 disposition); A04 (quote and snap, contract). Cross-reference: L1-011 (disposition in AU4); L1-045 (disposition in AU4); R-38 (disposition in AU6); RQ-18; RQ-19; RQ-20; RQ-26 |
| RQ-42 | A11, exit retry (STUDY 4.3; FH-14 at its P2 caller): the keywords of the verification call after a full success | "the prior `legs=legs` kwarg was a latent bug — _verify_exits_placed has no `legs` param — masked because this retry path was itself dead until 23-Jun; fixed here." (OP L3758-3762, IS-119) | The call at OP L3763-3769 passes trade_id, symbol, protocol "LIMIT_TRIPLE", intended_sl, intended_tgt, qty_filled, sl_clamp_price and tgt_clamp_price; the signature (OP L4213-4224) is keyword-only with exactly those names, the two clamp prices optional; no `legs` keyword remains. The body is the first-protection part's (FH-14) | lead P2-S117, P2-S118 | MATCH. Examined: intended against actual; flow and state; consistency across components. Owner: A11 (call site; the body is the first-protection part's). Cross-reference: FH-14; RQ-26 (the rows it reads hold pre-snap prices); RQ-47 |
| RQ-43 | A11, TGT retry (STUDY 4.1, 4.9): time values: IST-aware clock, the market-hours call and the stored stamps (A11 side of L1-006) | now_ist is "the ONLY function any module should call to get the current time" (core/time_authority.py L96-97, IS-135); the 3-argument call "Mirror the working callers ... pass now.time() + the session bounds" (TRM L283-286, IS-127) | TRM L282 takes now_ist() (core/time_authority.py L94-99, tz-aware IST) and calls is_within_market_hours(now.time(), DEFAULT_MARKET_OPEN, DEFAULT_MARKET_CLOSE) (TRM L287-289; MW L25-26, L263-266, inclusive bounds); both stamp writers store datetime.now(_IST).isoformat() (SS L70-74, used at L1654 and L1680), so _is_due subtracts two aware datetimes (TRM L254-257). TRM makes no call of the MarketWindows class or its calendar search | lead P2-S014, P2-S015, P2-S020, P2-S026, P2-S201 | MATCH (the A11 side of L1-006; no P2 caller of the class). Examined: intended against actual; logic and calculation (time); consistency across components. Owner: A11 (TRM); A01 (MW and the calendar, pointer). Cross-reference: L1-006; RQ-02 (no weekend or holiday test) |
| RQ-44 | A11, exit retry (STUDY 4.3; FH-22): the subscription's conditions on the committed wiring (A11 side of L2-09) | "FIX-061: Add exit order to retry queue and subscribe to LiveFeed. Called when SL/SL-M placement fails with LTP validation error." (OP L3370-3374, IS-136); main.py passes the feed "FIX-061: LTP retry for exit validation errors" (main.py L3080, IS-136) | _add_to_exit_retry subscribes the symbol's token only when self._live_feed and self._instrument_cache are both set (OP L3397-3404); main.py passes live_feed to the constructor (main.py L3080; stored at OP L652) and calls set_instrument_cache right after (main.py L3088), so both conditions hold on the committed wiring once an LTP-validation error queues an entry. Whether the feed is running at that moment is A05's | lead P2-S084, P2-S088, P2-S089 | MATCH (the A11 side: the subscription is reachable as wired). Examined: intended against actual; flow and state; consistency across components. Owner: A11 (caller, A10's file); A05 (feed and dormancy counter). Cross-reference: L2-09; RQ-07 (a missing symbol raises); RQ-08 (unlocked registration) |
| RQ-45 | A11, exit retry (STUDY 4.3, 4.9; FH-21 to FH-23): the queue map under its lock (A11 side of L1-100) | "FIX-169 F26: collect work under lock, execute retries outside lock (replaces unsafe release/acquire pattern inside with-block)" (OP L3441-3442, IS-126) | The map and its threading.Lock are created together (OP L650-651); every write takes the lock: the queueing (L3386-3395), the tick handler's mapping, selection and delete (L3444-3486) and the re-queue after an LTP error (L3594-3595); the collected retries run after the lock is released (L3488-3489), so no broker call is made under it | lead P2-S079, P2-S094, P2-S095, P2-S190 | MATCH (the lock use; the unlocked registration flag is RQ-08). Examined: intended against actual; flow and state (concurrency); failure handling; weakness. Owner: A11 (exit retry, A10's file). Cross-reference: L1-100; RQ-07 (the cache read under the lock can raise); RQ-08; RQ-09 |
| RQ-46 | A11, TGT-only re-placement (STUDY 4.2; FH-18, FH-17 call L2776): persistence, the persist-failure cancel, fill-map registration and track after a placed TGT | "Persist the TGT order row, then register for software OCO. Same machinery as place_exits so a TGT fill cancels the SL and closes the trade." (OP L2750-2751, IS-132); "OCO registration: fill_map FIRST, track() SECOND (matches place_exits)" and, on a track failure, "Treat as placed so the flag clears (avoids a duplicate TGT on the next cycle)." (OP L2781-2783, L2811-2813, IS-133); "The caller (OrderPlacer) owns DB persistence + fill_map registration so a filled retry-TGT triggers the software OCO." (LIM L546-547, IS-102) | OP L2758-2769 builds one TGT spec and inserts it in a try; a raise gives log_exception, CRITICAL "order_placer.tgt_retry_persist_failed", a cancel of the placed TGT and "failed" (L2770-2779); then under _fill_map_lock the entry is registered and the order tracked with leg "TGT" (L2784-2804); a raise there gives CRITICAL "order_placer.tgt_retry_track_failed" and the path still returns "placed" (L2805-2823), so the flag clears and Guard 2 sees the persisted row | lead P2-S071 to P2-S073 | MATCH (the order of steps and the persist-failure branch). Examined: all six. Owner: A11 (A10's file); A04 (order monitor track, contract). Cross-reference: FH-17, FH-18; RQ-23 (the cancel's outcome is not returned); RQ-25 (the "LIMIT_TRIPLE" label); RQ-26 (the stored price); RQ-28 (resolve() before the try) |
| RQ-47 | A11, exit retry (STUDY 4.3; FH-24, FH-17 call L3698): the full-success path (both legs placed): persistence, its failure branch, registration, track | The retry places "directly (bypass _place_limit_triple_exits to avoid recursion)" and recomputes the TGT with the "same logic as _place_limit_triple_exits"; "FIX-165d: Success path — dedented to be reachable after try/except" (OP L3558, L3563, L3656, IS-134); P1's twin: "Persist SL + TGT rows atomically. Use product derived from intent (same as _persist_entry_orders)." (OP L2977-2978, IS-134) | With both legs placed: SL and TGT specs with the resolved product (OP L3664-3688) inserted atomically in a try (L3690-3691); a raise gives log_exception, CRITICAL "order_placer.exit_retry_persist_failed", a cancel of both legs and the hard kill (L3692-3703), as in P1's twin; then under _fill_map_lock the SL entry and its track, the TGT entry and its track, both "LIMIT_TRIPLE" (L3705-3747), an INFO "order_placer.exit_retry_success" and the verification (L3749-3769); a raise in that block gives CRITICAL "order_placer.exit_retry_track_failed" (L3771-3776) | lead P2-S112, P2-S116, P2-S117 | MATCH (the full-success path; the SL-only result is RQ-11, the resolver step RQ-28). Examined: all six. Owner: A11 (A10's file); A04 (track, contract). Cross-reference: FH-17, FH-24; RQ-11; RQ-23; RQ-28; RQ-42 |
| RQ-48 | A11, emergency exit (STUDY 4.5; FH-29): the CRITICAL alert after the order is accepted | "The emergency market exit is ALREADY PLACED by the time this runs, so a notification failure cannot cost the exit -- but it CAN cost Rama's only notice that an SL died and a market order replaced it. The helper never raises (INVARIANT 1: this method still returns True) and always records (INVARIANT 2)." (OP L4002-4007, IS-094) | After place_order returns and the persist, fill-map and track block has run (its exceptions are caught and logged, OP L3963-3999), OP calls send_alert_recorded with severity CRITICAL, title "[mode] EMERGENCY EXIT -- symbol" and a body naming the trade, order type, side, qty, price when set and reason (OP L4010-4022), ignores its result and returns True (L4024). The helper (alerts/delivery.py L74) is A14's (contract only) | lead P2-S153, P2-S157; HISTORICAL runtime text, not verified: "the FIX-148/181 emergency path has 0 executions ever (audit P5.2)" (OP L3870-3871, IS-120, which cites the comment's lines L3870-3872) (corrected at check: AU2 check A, RQ-48; RESOLUTION 6 (AU2)) Draft wording: «(OP L3871-3872, IS-120)» | MATCH (the alert after acceptance; no alert on a failed order or a flat skip is RQ-22). Examined: intended against actual; flow and state; failure handling (alerts). Owner: A11 (A10's file); A14 (alerts/delivery.py L74, contract). Cross-reference: FH-29; RQ-22; RQ-26 (the price in the body is pre-snap, a MATCH part there) |
| RQ-49 | A11, emergency exit (STUDY 4.5; FH-29): the reverse-aware close for a confirmed long, short or flat broker position | "The close decision is driven by the ACTUAL broker position, not the local intended direction: net long (qty > 0) -> SELL qty; net short (qty < 0) -> BUY \|qty\|; flat (qty == 0) -> do nothing (already closed)" (PH L9-13, IS-104); "If the broker confirms we are already flat ... do NOT fire another order ... A genuine short closes with BUY." (OP L3881-3885, IS-093) | OP L3886-3888 calls determine_close_direction(adapter, symbol, fallback_side, qty); PH L61-68: a net above 0 gives ("SELL", net), below 0 ("BUY", -net), 0 gives (None, 0); OP L3889-3896: None or a qty of 0 or less logs CRITICAL "order_placer.emergency_exit_skipped_already_flat", marks EXITING and returns True; otherwise the broker's net qty replaces the caller's qty | lead P2-S137, P2-S138, P2-S142 | MATCH (the confirmed long, short and flat cases). Examined: intended against actual; logic and calculation (signs); flow and state; consistency across components. Owner: A11 (caller, A10's file); A04 (the helpers, contract). Cross-reference: L2-02, L2-03; RQ-14 (EXITING with no order); RQ-16 (net across products); RQ-17 (unlogged fallback); RQ-22 (no alert on the flat skip) |

### 6.5 Handoffs to other topics
STATUS: DONE

Pointers only: AU2 audited the A11 side; each subject below is the named topic's. Boundary forms as in the common brief
section 1 (A04 contract only; A09 call, inputs, value and use; A13 call and consequence; A12 pointer; A03 schema; A01
main.py call sites; A05 feed and cache).

| Topic | Subject handed over (A11 facts in the record) | Records | Form |
|---|---|---|---|
| A01 | main.py call sites: TRM construction, start, stop and health wiring (main.py L3143-3155, L3977, L1756-1760, L4080); the market-hours rule beside the shared calendar and the holiday guard at boot (main.py L2098-2102); the shutdown order (FIX-060 event first, main.py L1628-1629) on the rate-limit abort route; restart and boot order for the exit-retry queue | RQ-02, RQ-27, RQ-29, RQ-36, RQ-43; RQ-06 (shutdown part) | call sites; P7-S132 SQ2 open for RQ-29's shutdown part only (RQ-06's shutdown part, a TGT-only abort that reaches neither the emergency exit nor the hard kill, stays a pointer without the open-question form) (corrected at check: AU2 check F.1, A01; RESOLUTION 6 (AU2), 9.1) Draft wording: «call sites; P7-S132 SQ2 open» |
| A02 | `tgt_retry` keys (R-21); `capital.emergency_exit_buffer_pct` (L1-011); no key exists for the exit retry's TTL or MAX_RETRIES, the emergency order type or the TGT retry's market window | RQ-32, RQ-41 | key definitions; L1-011 disposition in AU4 |
| A03 | the flag setters' missing status predicate and `updated_at` moves (L1-020); the reads (R-28) and the setters' contract (R-29); the stuck-EXITING reader that meets P2's EXITING writes; the SL lookup's five statuses against the cancel's four | RQ-04, RQ-14, RQ-15, RQ-34, RQ-35 | schema and SQL; L1-090 remains UNKNOWN (no AU2 finding changes it) |
| A04 | adapter contract: tick snap (ZA L567-569, L1383-1463), product resolution and the delivery lock, validation ValueErrors, the limiter's BrokerRateLimitError and RateLimitAbortedError outside the adapter's try, cancel_order's result, get_positions' netting and silent failure classes, MARKET without market_protection (R-09), get_quote_raw keys (R-38); M2 A04 OA-07; A04 OA-04 (IS-427): what `kite_status_code` holds decides whether the LTP-validation classifier's numeric half can match (OP L3345-3348) and so the reachability basis of the exit-retry records (RQ-07 to RQ-11, RQ-24, RQ-29, RQ-31) and RQ-51; contract only (added at check: AU2 check F.1, A04; RESOLUTION 6 (AU2)) | RQ-06, RQ-11, RQ-16, RQ-17, RQ-19, RQ-20, RQ-22, RQ-23, RQ-25, RQ-26, RQ-28, RQ-29, RQ-41, RQ-49 | contract only; L1-045 disposition in AU4, R-38 in AU6, R-09 later sides in AU3 and AU4 |
| A05 | feed subscription and callback registration (L2-08, L2-09); the instrument cache's raising get_by_symbol inside the tick callback (L2-01) | RQ-07, RQ-08, RQ-44, RQ-45 | feed and cache contract |
| A09 | calc_tgt_price and clamp_exit_into_band as called (FH-36 cited only: LIM L560, OP L2715, OP L3565); the cost calculation and capital release that a retried TGT's fill makes under MIS / INTRADAY; marketable_limit_price's result at about one tick (L1-084); R-49 | RQ-05, RQ-19, RQ-25, RQ-26, RQ-29 | call, inputs, value and use only; L1-084 and R-49 dispositions in AU5 |
| A10 | the texts of FIX-028 (L1-096, OIR A10-40 cited only); the exit-reason taxonomy in OM (four values); OM.insert_orders_atomic's `price > 0` on a None TGT price; the files OP, FEE and LIM, whose A11 paths AU2 audited | RQ-11, RQ-12, RQ-21, RQ-45 | the files stay A10's |
| A12 | recovery adoption's needs_tgt_retry flag with no protocol test (ORC L4458-4463); G5b's recovery SL against a queued exit retry; finding broker orders with no local row; closure classification of an emergency fill stored as EOD_SQUAREOFF; recovery after a restart; the stuck-EXITING reader | RQ-14, RQ-21, RQ-23, RQ-24, RQ-25, RQ-27, RQ-28, RQ-29, RQ-35, RQ-40 | pointer; P7-S130 open for the DELIVERY case |
| A13 | is_active() semantics under SOFT_KILL; the hard kill's state, event and cancellation as P2 calls it; whether its cancellation reaches an SL with no orders row; the flatten's status set against EXITING; the persisted triggered_by label; the hard kill's broker-position sweep (KS L1911-2010; IS-437), which acts on a non-zero broker position of a symbol not handled in the trade pass, whatever the local status, i.e. on an EXITING trade's position (RQ-14, RQ-17) (added at check: AU2 check F.1, A13; RESOLUTION 6 (AU2)) | RQ-01, RQ-13, RQ-14, RQ-17 (added at check: AU2 check F.1, A13; RESOLUTION 6 (AU2)), RQ-29, RQ-31, RQ-37, RQ-38, RQ-39 | call and consequence |
| A14 | send_alert_recorded (alerts/delivery.py L74) as the emergency exit's alert path; the failure and flat-skip cases send nothing from P2's code | RQ-22, RQ-48 | contract only |
| A15 | the TGT retry's health snapshot as an endpoint input; reports that read the stored exit reason and the orders rows' prices; effect telemetry counters (TRM L312, OP L3873) | RQ-21, RQ-26, RQ-36 | pointer |

### 6.6 Totals
STATUS: DONE

#### 6.6.1 Records by result (51 records: RQ-01 to RQ-51; no ID reused or renumbered; counted by tools/counts.py over the assembled section 6) (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «(49 records, RQ-01 to RQ-49)»)
| Result | Count | Records |
|---|---|---|
| ISSUE (including "ISSUE with MATCH parts") | 32 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «31») | RQ-01 to RQ-31, RQ-50 (added at check: AU2 check C, proposed RQ-50; RESOLUTION 4); with MATCH parts: RQ-05, RQ-06, RQ-12, RQ-26, RQ-30 |
| UNKNOWN / NOT ESTABLISHED | 1 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «0») | RQ-51, with a MATCH part (added at check: AU2 check C, proposed RQ-51; RESOLUTION 4); runtime gaps are recorded inside the records and in section 7 (draft wording: «none (runtime gaps are recorded inside the records and in section 7)») |
| MATCH (including "MATCH with a recorded conflict") | 18 | RQ-32 to RQ-49; a recorded conflict as a MATCH part inside an ISSUE record: RQ-12 (OP-NS5 and Decision 7 replace the soft_kill texts) |

#### 6.6.2 KNOWN DEFECT (provisional) and the conditions
- Given: none (RQ-07's KNOWN DEFECT (provisional) not supported at check: (c) not established). (corrected at resolution: AU2 check F.2, 6.2; RESOLUTION 3.1, 13; recomputed at assembly) Draft wording: «RQ-07 (all four conditions hold; this differs from EV-P2's check, which left (c) not established: section 12, point 3).»
- Contested, no classification given: RQ-06 (on (d)); RQ-26 (on (d)).
- Considered and not given: (20 records) RQ-01 ((d) fails, also because the sources conflict); RQ-02 ((a) fails for the calendar case); RQ-03 ((c) not established); RQ-05 ((b) fails); RQ-07 ((c) not established: a broker LTP-validation reject of unestablished form is needed, A04 OA-04); RQ-08 ((b) fails); RQ-11 ((a) fails); RQ-14 ((b) fails); RQ-15 ((c) fails, (d) fails); RQ-16 ((c) not established, (d) fails); RQ-17 ((b) fails in part, (c) not established); RQ-19 ((a) fails); RQ-20 ((b) fails, (c) not established); RQ-21 ((d) fails, on a dated record that names the exit reason, IS-432); RQ-23 ((b) fails); RQ-24 ((b) fails); RQ-28 ((c) fails); RQ-29 ((c) not established; (d) at most contested); RQ-31 ((a) not established); RQ-50 ((a) holds, (b) fails). (corrected at resolution: AU2 check F.2, 6.2; RESOLUTION 3.1, 13; recomputed at assembly) Draft wording: «RQ-01 ((d) fails); RQ-02 ((a) fails for the calendar case); RQ-03 ((c) not established); RQ-05 ((b) fails); RQ-08 ((b) fails); RQ-11 ((a) fails); RQ-14 ((b) fails); RQ-15 ((c) not established, (d) fails); RQ-16 ((c) not established, (d) fails); RQ-17 ((b) fails in part, (c) not established); RQ-19 ((a) fails); RQ-20 ((b) fails, (c) not established); RQ-21 ((d) fails); RQ-23 ((b) fails); RQ-24 ((b) fails); RQ-28 ((c) fails); RQ-29 ((c) not established, (d) fails); RQ-31 ((a) not established).»
- Not considered, (a) fails (no mechanism): RQ-04, RQ-09, RQ-10, RQ-12, RQ-13, RQ-18, RQ-22, RQ-25, RQ-27, RQ-30.
- Not considered, the field's content not established ((b) and (c) fail, as in A04 OA-04): RQ-51 (added at check: AU2 check C, proposed RQ-51; RESOLUTION 4, 13; recomputed at assembly).

#### 6.6.3 Severity words used
- latent (15 records): RQ-02, RQ-05, RQ-07, RQ-08, RQ-09, RQ-10, RQ-11, RQ-18, RQ-19, RQ-24, RQ-25, RQ-27, RQ-28, RQ-29, RQ-31 (RQ-07 to RQ-11, RQ-24 and RQ-31 added at check: each needs a broker LTP-validation reject, a server answer whose form is not established, A04 OA-04) (corrected at resolution: AU2 check F.2, 6.3; RESOLUTION 6 (AU2), 8.2, 13; recomputed at assembly) Draft wording: «- latent: RQ-02, RQ-05, RQ-18, RQ-19, RQ-25, RQ-27, RQ-28, RQ-29» (each names the non-committed input, value, wiring or
  server answer it needs).
- minor: RQ-12, RQ-30 (no protective order, exit, close, stored status or capital figure changes, and no alert,
  detection, recovery or audit-trail effect).
- no severity word: RQ-15 (no effect shown at the committed code); RQ-51 ("not established") (added at check: AU2 check C, proposed RQ-51; RESOLUTION 4, 13; recomputed at assembly).
- not minor, with no other word (14 records): RQ-01, RQ-03, RQ-04, RQ-06, RQ-13, RQ-14, RQ-16, RQ-17, RQ-20, RQ-21, RQ-22, RQ-23, RQ-26, RQ-50; the latent records RQ-07 to RQ-11, RQ-24 and RQ-31 keep "not minor" beside "latent"; RQ-01 is stated "not latent" (RQ-11's "not latent" withdrawn at check). (corrected at resolution: AU2 check F.2, 6.3; RESOLUTION 6 (AU2), 13; recomputed at assembly) Draft wording: «- not minor: every other ISSUE record (RQ-01, RQ-03, RQ-04, RQ-06 to RQ-11, RQ-13, RQ-14, RQ-16, RQ-17, RQ-20 to RQ-24, RQ-26, RQ-31); RQ-01 and RQ-11 are stated "not latent".»

#### 6.6.4 Slice lines dispositioned (equal to the slice counts)
| Kind | Slice count | Dispositioned | Where |
|---|---|---|---|
| A (points for the AUDIT) | 29 | 29 | section 2.1 (A-036 to A-064) |
| B (inherited items, primary) | 16 | 16 | section 2.3 (plus 7 added-side items, not slice lines) |
| C | 0 | 0 | none allocated |
| D | 0 | 0 | none allocated (the part-level H34 list is in section 2.2) |
| E (functions) | 15 | 15 | section 2.4 (E-063 to E-077) |
| F (FH rows) | 18 | 18 | section 2.5 (FH-11, FH-12, FH-14, FH-17 to FH-29, FH-35, FH-36 cited only) |
| G (STUDY coverage) | 14 | 14 | section 2.6 (4.1 to 4.13 and the statements line) |
| H (section 19 line) | 1 | 1 | section 2.6 and section 10 |
| Total | 93 | 93 | |

### 6.7 Could not establish
STATUS: DONE

Both legacy machines are terminated; no runtime evidence was available or sought. Each item stays UNKNOWN / NOT
ESTABLISHED and is recorded where it arises.
| # | What could not be established | Why (static reading only) | Where recorded |
|---|---|---|---|
| 1 | Production values of `tgt_retry.*` and `capital.emergency_exit_buffer_pct` | only the committed file was read (P2-S185) | RQ-32, RQ-41; section 2.2 (a) |
| 2 | Whether the process ran on non-trading days or across a special session | runtime | RQ-02; section 2.2 (b) |
| 3 | Whether a flag write ever landed on an EXITING or CLOSED row, and the production trigger's presence | runtime; production database | RQ-04; section 2.2 (c), (i); L1-090 stays UNKNOWN in A09 |
| 4 | Whether exit retries were queued, fired, dropped, lost at a restart, left unticked or registered twice; whether a symbol missing from the cache was ever queued | runtime | RQ-07, RQ-08, RQ-09, RQ-27; section 2.2 (d) |
| 5 | Whether an SL-only result reached the exit retry's persist step | runtime | RQ-11; section 2.2 (e) |
| 6 | Whether the emergency exit ever ran ("0 executions ever" is a HISTORICAL comment, OP L3870-3871 (the comment runs L3870-3872) (corrected at check: AU2 check F.3, item 6; RESOLUTION 6 (AU2)) Draft wording: «OP L3871-3872»), and with what netted quantity, fallback, order result, price or tick | runtime; broker answers | RQ-16 to RQ-22, RQ-26; section 2.2 (f) |
| 7 | The SDK's and broker's answer to a cancel with a None id; whether a failed cancel left a live leg | library outside the repository; broker | RQ-23; section 2.2 (g) |
| 8 | Whether two paths acted on one trade at once (TGT retry from two threads; exit paths after a HARD_KILL) | runtime | RQ-13, RQ-24; section 2.2 (h) |
| 9 | The broker's handling of a MARKET order sent without market_protection | broker (OIR A04-17 OPEN) | RQ-20; section 2.2 (j) |
| 10 | Whether a retry held the feed's consumer thread, and which log lines were watched | runtime; operations | RQ-09, RQ-22; section 2.2 (k) |
| 11 | Whether a CO or CNC trade was ever flagged for a TGT retry (for example by recovery adoption) | A12's runtime; broker answers | RQ-25 |
| 12 | Whether the two tick roundings (PM's Decimal rounding and the adapter's helper) give the same float for an on-tick emergency price | float representation not proven by reading | RQ-26 (MATCH part) |
| 13 | Whether a SHORT trade's computed exit-retry TGT was ever 0 or less with no band, or a shutdown abort hit the TGT leg's token wait; whether the limiter waited past max_wait_sec | runtime; order bucket state | RQ-29; P2-M05; P7-S092 |
| 14 | Whether a REJECTED SL or TGT orders row exists anywhere (no writer found at 970aabf) | production database | RQ-15 |
| 15 | Whether the hard kill's own cancellation reaches an SL with no orders row | A13's code and runtime | RQ-29 (pointer to A13) |
| 16 | Whether a broker LTP-validation reject reaches the classifier, and in which form (`kite_status_code` holding the HTTP status or Kite's code; the message text) (added at check: AU2 check F.3, missing 16; RESOLUTION 6 (AU2)) | A04 OA-04 (IS-427), A04 OA-27; static reading cannot settle it | RQ-07 to RQ-11, RQ-24, RQ-29, RQ-31, RQ-51 |

### 6.8 Draft questions about intent for Rama (NOT asked)
STATUS: DONE

Drafts only, for Claude: nothing is raised at this stage. None of them changes a classification above; each would
settle intent where the legacy sources are silent or conflict.
| ID | Draft question | Records | Sources found and why they do not settle it |
|---|---|---|---|
| D-01 | Should the TGT retry place targets while a SOFT_KILL is active (new entries blocked, exits allowed), or skip under any kill state as the code does? | RQ-01 | TRM L29-30 says "Skips while the kill switch is active (a flatten is in progress, not a target)"; KS L514-515 says SOFT_KILL "allows exits"; KS L565 says "Activate SOFT_KILL: block new entry orders; allow exits and monitoring." (IS-426); TRM L272 says "never place TGTs while a kill/flatten is in progress" (IS-127) (added at check: AU2 check F.4, D-01; RESOLUTION 6 (AU2)); SYSTEM_MAP L1860-1880 is unqualified (IS-073, IS-079, IS-110) |
| D-02 | Which calendar should the TGT retry follow on weekends, holidays and special sessions: the shared market-window and holiday rules, or its own constants? | RQ-02 | TRM states only "outside market hours"; A01 C11 is AGREED in part and A01-09 (the calendar failure behaviour) is OPEN |
| D-03 | Should protective exit orders (the exit retry's SL and TGT re-placement, the emergency exit) still be placed while HARD_KILL is active and its flatten runs, or should they stop? | RQ-13 | KS L694-698: HARD_KILL blocks all orders; OP-NS5 and Decision 7 keep the hard kill as a circuit-breaker after the emergency flatten; no source addresses another trade's pending exit during a kill (IS-080, IS-001) |
| D-04 | Should an emergency exit close the trade's own product quantity, or the symbol's whole net position across products? | RQ-16 | PH L28 states a symbol net as the helper's contract; A04 PR-10 (AGREED) records the netting; no source states the emergency exit's intended scope (IS-104) |
| D-05 | Was the exit-retry queue meant to survive a restart (as the TGT retry's state does), or is G5b's recovery after a restart the intended backstop? | RQ-27 | TRM L24-25 designs restart survival for the TGT retry only; SYSTEM_MAP L1388 treats a memory-only per-trade map as a gap for the GTT path; nothing states it for the exit retry (IS-073, IS-007); P7-S130 asks only which topic examines the DELIVERY case; the H-3 TTL comment (OP L444-449, IS-085, already cited in RQ-40) names G5b's recovery SL and the reconciler as the protection for an unserviced exit-retry entry ("so a stale entry is dropped, not placed"), which bears on the question's second half; it says nothing of a restart, so the question stays open (added at check: AU2 check F.4, D-05; RESOLUTION 6 (AU2)) |
| D-06 | Should the fill of an emergency exit be stored with the exit reason EOD_SQUAREOFF, as FIX-165h records, or with a value of its own, given that the EOD leg is described as reserved for EOD square-off? (added at check: AU2 check F.4, missing D-06; RESOLUTION 9.2) | RQ-21 | OP L403-404 ("reserved for eod_squareoff-originated tracks") against FIX-165h (IS-432); neither source is shown to be later-dated than the other and neither names the other, so RQ-21 rests on a conflict the code resolves one way |

### 6.9 Intent sources cited
STATUS: DONE (IS-072 to IS-136, every number used; all HISTORICAL except where marked; quoted at 970aabf)

| ID | Source (file:lines; kind; date where the source gives one) | Quoted words | Cited in |
|---|---|---|---|
| IS-072 | TRM L13-21 (module docstring) | "after ``max_attempts`` failures it gives up + Telegram WARNING (the position remains SL-protected)" (L20-21) | RQ-10, RQ-33; 1.3 |
| IS-073 | TRM L23-32 (design notes) | "State lives in the trades table (flag + count + last-attempt timestamp), so retries survive a restart" (L24-25); "the Nth attempt waits ``backoff_base * 2**(N-1)`` sec (default 30/60/120/240/480 — give up after 5)" (L26-27); "NEVER touches the SL and NEVER places a second TGT (OrderPlacer guards)." (L28); "Skips while the kill switch is active (a flatten is in progress, not a target) and outside market hours (a resting TGT pre-open is pointless)." (L29-30) | RQ-01, RQ-02, RQ-24, RQ-27, RQ-33, RQ-34; section 8 |
| IS-074 | TRM L84-89 (comment, post-mortem 24-Jun) | "Now N consecutive failures fire ONE throttled CRITICAL so a dead safety daemon surfaces in minutes, not days." | RQ-03, RQ-36 |
| IS-075 | TRM L143 (docstring) | "A clean cycle (incl. a no-op skip — kill-switch / off-hours / not-due)." | RQ-03, RQ-36 |
| IS-076 | TRM L217-220 (docstring) | "``ok`` is False iff the worker thread should be running but is dead or in a sustained crash-loop — so a silently-dead safety daemon turns /health 503" | RQ-03, RQ-36 |
| IS-077 | TRM L278 (comment) | "fail-open: a kill-switch read error must not block retries" | RQ-37 |
| IS-078 | TRM L347 (comment) | "No longer applicable — clear the flag silently (DEBUG only)." | RQ-30; 1.3 |
| IS-079 | KS L510-517 (is_active docstring; A13's file) | "intent="entry" -> True for SOFT_KILL or HARD_KILL"; "intent="exit" -> True only for HARD_KILL (soft_kill allows exits)" | RQ-01, RQ-13; 1.3; section 8 |
| IS-080 | KS L694-698 (hard_kill docstring; A13's file) | "Activate HARD_KILL: block ALL orders, attempt to cancel open broker orders."; "is tripped synchronously before this returns, so is_active() blocks new orders the instant the caller regains control" | RQ-13, RQ-39; section 8 |
| IS-081 | KS L1522-1533 (M-C8 docstring, 16-Jul-2026; A13's file) | "Marking BEFORE/right-after placing the flatten keeps a concurrent flatten path ... from re-selecting and double-selling."; "the write is CONDITIONAL on the trade still being live ... An unconditional write would clobber whatever the fill thread had already advanced the trade to (e.g. CLOSED) and resurrect a finished trade as EXITING." | RQ-14; 1.3 |
| IS-082 | KS L94-98 (comment and constant; A13's file) | "M-C8: terminal order statuses. An order that reached one of these must NEVER be overwritten with CANCELLED"; ("CANCELLED", "FAILED", "EXPIRED", "COMPLETE") | RQ-15; 1.3 |
| IS-001 | OP L141-160 (OP-NS5 and its 22-Jul-2026 update recording Rama's Decision 7) | "_place_limit_triple_exits now runs _emergency_market_exit ... BEFORE _fire_hard_kill_for_unprotected_position, so at kill time the position is normally already flat"; "The hard_kill is RETAINED (Rama, Decision 7, 22-Jul)"; "ANOMALY CIRCUIT-BREAKER that halts the trading day"; L156-158: "NOT as protection for a naked position (which FIX-148 + the reverse-aware kill-flatten sweep already handle)", which names "the reverse-aware kill-flatten sweep" as part of the designed protection and bears on RQ-14 and RQ-17 (added at check: AU2 check F.5, IS-001; RESOLUTION 6 (AU2)) | RQ-12, RQ-13, RQ-18, RQ-38; 1.3; section 8 |
| IS-083 | OP L1802-1804 (FIX-028 docstring) | "on final failure, trigger soft_kill (not hard_kill) to allow manual intervention while preventing new trades." | RQ-12; 1.3 |
| IS-084 | OP L3496-3497 (FIX-061 docstring) | "On failure: increments retry_count. After MAX_RETRIES: triggers soft_kill and logs CRITICAL." | RQ-12; 1.3 |
| IS-085 | OP L444-450 (H-3 comment), L3499-3504 (H-3 docstring), L3532-3535 (comment) | "180s ~= 6x the ~30s G5b recovery bound and well under the 15-min reconciler cycle." (L449); "re-read fresh trade state and mirror retry_tgt_for_trade's guards BEFORE placing ... Entries the LTP feed never serviced within the TTL are dropped rather than fired very-late." (L3499-3504); "do NOT place a second SL ... place only the genuinely-missing TGT via retry_tgt_for_trade" (L3533-3535) | RQ-07, RQ-10, RQ-40 |
| IS-086 | OP L456-461 (_ExitRetryParams docstring) | "we add to _pending_exit_retry and subscribe to LiveFeed. On first valid tick (LTP > 0), we retry placement up to MAX_RETRIES times." | RQ-07, RQ-09 |
| IS-087 | OP L2661-2676 (retry_tgt_for_trade docstring) | "Re-reads fresh state and re-checks every guard immediately before placing"; the outcome table: "placed" -> clear flag, INFO; three "skipped_" values -> clear flag; "skipped_unplaceable" and "failed" -> keep retrying (L2670-2676) | RQ-10, RQ-35 |
| IS-005 | OP L2687-2689, L2697 (guard comments) | "A retry must NEVER leave a naked TGT ... If the SL is gone the reconciler (CHECK9 / G5b) owns recovery, not this path."; "Guard 2: idempotency — never place a second TGT if one is already live." | RQ-23, RQ-24, RQ-35 |
| IS-088 | OP L2726-2732 (comment) | "the WRONG-SIDE invariant is now enforced inside the placeability gate (clamp_exit_into_band) at the single chokepoint" | RQ-05; 1.3 |
| IS-089 | OP L2746-2748 (comment) | "The gate-approved (clamped) price actually placed at the broker — used for the DB row, the OCO fill-map registration, and the log below." | RQ-26; 1.3 |
| IS-090 | OP L421-424 (BL-10a comment), L2326-2327 (comment) | "The trades table does not persist product/intent, so we recover them from the protocol cached on _FillEntry."; "protocol is authoritative at fill time." | RQ-25 |
| IS-091 | OP L3818-3819, L3958-3959 (FIX-190 Bug A) | "mark a trade EXITING (best-effort) so a concurrent flatten path does not re-select and double-sell it."; "mark EXITING so a concurrent HARD_KILL flatten (which selects OPEN/PARTIAL/PENDING_FILL) does not re-select and double-sell." | RQ-14 |
| IS-092 | OP L3832-3833 (docstring), L3877-3878 (comment) (FIX-190 Bug E) | "cancel a trade's resting SL/TGT at the broker before an emergency flatten so they don't survive as orphans. Best-effort."; "cancel this trade's resting SL/TGT FIRST so they don't survive as orphans that later re-fire into a naked position." | RQ-15, RQ-23, RQ-29 |
| IS-093 | OP L3864-3868 (FIX-148 docstring), L3881-3885 (Bug A comment), L3898-3900 (FIX-181 comment) | "Best-effort emergency MARKET exit when SL placement fails permanently. Returns True if order was successfully placed."; "If the broker confirms we are already flat ... do NOT fire another order ... A genuine short closes with BUY. On a broker error we fall back to the intended exit."; "marketable LIMIT (LTP ± buffer) rather than MARKET so the forced exit still fills but caps worst-case slippage. Falls back to MARKET only if we cannot get a positive LTP" | RQ-16, RQ-17, RQ-19, RQ-49 |
| IS-094 | OP L4001-4009 (alert delivery contract, 09-Aug-2026) | "The emergency market exit is ALREADY PLACED by the time this runs, so a notification failure cannot cost the exit -- but it CAN cost Rama's only notice that an SL died and a market order replaced it. The helper never raises (INVARIANT 1: this method still returns True) and always records (INVARIANT 2)." | RQ-22, RQ-48 |
| IS-095 | OP L400-405 (leg comment) | "EOD is reserved for eod_squareoff-originated tracks; it is a valid value today even though eod_squareoff does not currently populate _fill_map." | RQ-21; 1.3 |
| IS-096 | OP L431-437 (comment and constant) | "Terminal order statuses — an order in one of these is no longer live"; {"COMPLETE", "CANCELLED", "FAILED", "EXPIRED", "REJECTED"} | RQ-15; 1.3 |
| IS-097 | OP L4231 (verification docstring) | "Ground truth = the persisted exit order rows (which mirror what was sent to the broker)." | RQ-26 |
| IS-098 | OP L4582-4588 (cancel helper docstring) | "log CRITICAL with the grep-friendly tag ``CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED`` and continue to the next ID. Never raises" | RQ-23 |
| IS-099 | OP L3784-3793 (hard-kill helper docstring, rationale updated 22-Jul-2026) | "Escalate: a position is live with broken exit protection. ... Best-effort — any failure fires a CRITICAL log and returns."; "callers now run _emergency_market_exit BEFORE this ... the kill is retained (Decision 7) as an anomaly circuit-breaker" | RQ-31, RQ-38, RQ-39 |
| IS-100 | LIM L80-86 (ExitLegsResult docstring, FIX-190 Bug C) | "the position is STILL protected by the live stop. It returns a partial result with ``tgt_placed=False`` ... The caller keeps the SL and must NOT treat this as POSITION_UNPROTECTED" | RQ-11, RQ-29 |
| IS-101 | LIM L114-120 (TgtOnlyResult docstring) | "the method NEVER raises, so the caller can schedule another retry. The SL is never touched." | RQ-06; 1.3 |
| IS-102 | LIM L539-548, L552-556 (place_tgt_only docstring and comment) | "NEVER raises and NEVER touches the SL: a broker reject / empty broker_order_id returns ``placed=False``"; "The caller (OrderPlacer) owns DB persistence + fill_map registration so a filled retry-TGT triggers the software OCO."; "NEVER place a wrong-side, instantly-marketable target." | RQ-05, RQ-06, RQ-28, RQ-46; 1.3 |
| IS-002 | LIM L253-254 (docstring), L317-318 (comment) | "Returns (None, None) if unavailable so the caller places prices as-is."; "no circuit data -> place as-is (gate fails open)" | RQ-05; 1.3 |
| IS-006 | FEE L146-150 (comment, SLICE2.5-P1) | "This is the SINGLE centralized gate — all order_placer call sites (full / partial / retry) flow through here" | RQ-25; 1.3 |
| IS-103 | FEE L225-231 (place_deferred_tgt_only docstring) | "place ONLY the TGT LIMIT leg (LIMIT_TRIPLE) ... which never raises and never touches the SL ... CO_PLUS_TGT is out of scope — its TGT is placed alongside the CO bracket, not as a standalone retry." | RQ-06, RQ-25; 1.3 |
| IS-104 | PH L1-21 (module docstring), L28-33, L55-59 (function docstrings) (FIX-190 Bug A) | "net long (qty > 0) -> SELL qty; net short (qty < 0) -> BUY \|qty\|; flat (qty == 0) -> do nothing (already closed)" (L11-13); "On a broker error the qty cannot be determined; callers fall back to their intended exit" (L15-16); "Signed net broker qty for `symbol`" (L28) | RQ-16, RQ-17, RQ-49; section 8 |
| IS-105 | PM L119-124 (comment), L136-142 (docstring) | "a LIMIT priced 1% through the touch crosses the spread and fills like a market while capping the worst-case price. Overridable via capital.emergency_exit_buffer_pct."; "SELL exit -> price BELOW ltp ... round DOWN"; "Result is snapped to a valid tick"; "Raises: ValueError: exit_side not "BUY"/"SELL", or ltp <= 0." | RQ-18, RQ-19, RQ-41 |
| IS-106 | MW L1-12 (header), L263-265 (docstring) | "Stateless authority for NSE market time windows (entry, market hours, EOD square-off, holiday/next trading day)."; "shared helper replacing duplicate _is_market_hours()" | RQ-02 |
| IS-107 | SYS L206, L486-490 (committed configuration and comments; FACT about the file) | `emergency_exit_buffer_pct: 0.01` "emergency/kill exits use marketable LIMIT (LTP ± 1%)"; `tgt_retry:` enabled true, poll_interval_sec 30, max_attempts 5 "give up after 5 (position stays SL-protected)", backoff_base_sec 30 "nth retry waits base*2**(n-1): 30/60/120/240/480s" | RQ-32, RQ-41 |
| IS-108 | CL L1930-1961 (TgtRetryConfig docstring and validators) | "A LIMIT_TRIPLE trade whose SL is live but whose TGT could not be placed (FIX-190 Bug C) is re-attempted on an exponential backoff WITHOUT disturbing the standing SL. Optional section — the defaults reproduce the designed 30/60/120/240/480s schedule and give up after 5 attempts" | RQ-25, RQ-32 |
| IS-109 | docs/CONFIG_GUIDE.md L418-423 | "Re-places a target that failed to place while the SL is live (backoff 30/60/120/240/480 s, give up after 5 → position stays SL-protected)." | RQ-32 |
| IS-110 | docs/SYSTEM_MAP.md L1860-1880 (entry of 19-Jun-2026) | "Guards: SL must still be standing (never place a naked TGT), no double-TGT (idempotent), never place an unprofitable TGT, skip while the kill switch is active or outside market hours."; "State lives in the trades table → survives restart." | RQ-01, RQ-05, RQ-10; section 8 |
| IS-111 | docs/SYSTEM_MAP.md L1375 (H-3 entry, 05-Jul-2026) | "180s ≈ 6× the ~30s G5b recovery bound, ≪ the 15-min reconciler cycle"; names tests/unit/test_h3_exit_retry_guard.py (T1 to T4) | RQ-24, RQ-40 |
| IS-112 | docs/SYSTEM_MAP.md L1408-1409 (post-mortem entry, 24-Jun-2026) | "tgt_retry_manager crash-loop post-mortem: confirm fix + add signature-lock, crash-loop alert, /health liveness" | RQ-03, RQ-36 |
| IS-113 | docs/audit/exit_rejection_hard_kill_forensics_22jul2026.md L34-56, L68, L125-142, L250-266 | "Resolution (22-Jul, later — Rama, Decision 7): the day-halt STAYS." (L49); "Emergency/kill exits → marketable LIMIT not MARKET (FIX-181)" (L68); "the SL protects, so persist SL only, queue the TGT to TGTRetryManager, and do NOT kill" (L130-131); "MARKET fallback carries no market protection" (L257); "SLUnplaceableError → emergency flatten + HARD_KILL is by design" (L262); characterisation: on the MARKET-without-protection point (L257-261, "LATENT, narrow") it is the earlier text, superseded in date by IS-429 (03-Sep-2026) and IS-439 (10-Sep-2026); "LATENT" is the legacy record's word, not this project's severity term (RQ-20) (added at check: AU2 check F.5, IS-113; RESOLUTION 6 (AU2)) | RQ-11, RQ-12, RQ-18, RQ-20, RQ-38 |
| IS-114 | tests/unit/test_tgt_retry.py (stated expectations; never run) | test_place_tgt_only_never_raises_on_reject: "rejection -> not placed, no raise" (L225-232); also test_manager_backoff_schedule (L328), test_manager_gives_up_after_max_attempts (L378), test_manager_skips_when_kill_switch_active (L411), test_crash_loop_fires_one_throttled_critical_then_recovers (L564), test_health_snapshot_states (L615) | RQ-06; 1.3 |
| IS-007 | docs/SYSTEM_MAP.md L1388 (SLICE2.5-P2 entry, 25-Jun-2026) | "P1 kept the one-GTT-per-trade map IN MEMORY (lost on restart) and had no reconcile / leak monitor. P2 makes it durable + self-healing." | RQ-27; section 8 |
| IS-115 | config/expected_managers.yaml L191-197 (census row; HISTORICAL runtime text) | ctor "main.py:2722"; state "expected-dormant"; reason "constructed-idle — 26 boot lines, 0 acts; sl_unplaceable 0 ever" | 1.3; section 11 |
| IS-116 | SS L1634-1705 (TGT-retry comment and setter docstrings) | "stamps tgt_last_retry_at = now (the failed placement time) so the first retry waits one backoff interval" (L1641-1642); "tgt_retry_count is intentionally preserved for forensics" (L1659-1660); "Trades currently owing a TGT placement (needs_tgt_retry=1) and still live (OPEN/PARTIAL)" (L1688-1689) | RQ-04, RQ-33, RQ-34, RQ-35 |
| IS-117 | SS L1469-1481 (get_stuck_exiting_trades docstring; A03 and A12) | "trades stuck in EXITING whose last update (the moment they entered EXITING)"; "EXITING is set by a HARD_KILL / emergency flatten ... and is meant to be transient (EXITING -> CLOSED/CLOSED_MANUAL)" | RQ-04, RQ-14 |
| IS-118 | ZA L564-566 (comment), L1383-1390 (_resolve_tick docstring) (A04's file; contract) | "FIX-181 (GICRE incident): authoritative tick-snap. Runs in BOTH paper and live (parity)"; "the fallback keeps the silver/ETF names PLACEABLE instead of an off-tick Zerodha rejection" | RQ-07, RQ-26 |
| IS-119 | OP L3758-3762 (comment) | "the prior `legs=legs` kwarg was a latent bug — _verify_exits_placed has no `legs` param — masked because this retry path was itself dead until 23-Jun; fixed here." | RQ-42 |
| IS-120 | OP L3870-3872 (telemetry comment; HISTORICAL runtime text, not verified) | "the FIX-148/181 emergency path has 0 executions ever (audit P5.2)" | RQ-48; section 7 |
| IS-008 | main.py L1628 (comment) | "FIX-060: Set shutdown event FIRST so rate limiter aborts immediately" | RQ-29 |
| IS-121 | OP L4225-4229 (verification docstring) | "verify the just-placed SL/TGT exits landed at the intended price + qty. ALERT-ONLY — never cancels or re-places" | 1.3 (context for RQ-26, RQ-42) |
| IS-122 | docs/audit/exit_rejection_hard_kill_forensics_22jul2026.md L69 | "zerodha_adapter._snap_to_tick is the authoritative net for ALL placements (entry/SL/TGT/emergency/kill)"; "Redundant order_placer._round_to_tick later removed (1313a08) so the adapter is the sole chokepoint." | RQ-26 |
| IS-123 | data/live_feed.py L213 (LF5 docstring; A05's file) | "LF5: Register a tick consumer callback. No duplicates." | RQ-08 |
| IS-124 | OP L3330-3340 (classifier docstring and comment) | "SL-unplaceable is NOT an LTP-validation reject: it must route to the emergency-close + hard_kill path (position cannot be stopped), never the LTP exit-retry queue." | RQ-38 |
| IS-125 | broker/product_resolver.py L106-109 (docstring; A04's file; contract) | "Raises: ValueError: intent is not one of the four valid intents (PR2). ProductNotSupportedError: broker not in map, OR mapped code is empty/None (PR4, PR10)." | RQ-28 |
| IS-126 | OP L3406, L3441-3442 (comments) | "Register callback if not already done"; "FIX-169 F26: collect work under lock, execute retries outside lock (replaces unsafe release/acquire pattern inside with-block)" | RQ-08, RQ-09, RQ-45 |
| IS-127 | TRM L272, L280-286 (guard comments) | "Guard: never place TGTs while a kill/flatten is in progress."; "only place during market hours (a resting TGT pre-open/overnight is pointless and may be rejected)"; "Mirror the working callers (token_monitor / gemini_watchman): pass now.time() + the session bounds." | RQ-01, RQ-02, RQ-37, RQ-43 |
| IS-128 | TRM L165-167, L184-185 (docstrings) | "once it crosses the threshold fire ONE throttled CRITICAL — a crash-looping safety daemon must surface in minutes, not sit dead for days"; "First crossing alerts immediately; thereafter at most once per crash_realert_interval_sec while the failure persists (no 840-alert spam)." | 1.3 (context for RQ-36) |
| IS-129 | docs/SYSTEM_MAP.md L1415 (tick entry, 23-Jun-2026) | "Fix at the single adapter chokepoint (no new chokepoint)" after a missing tick_size "returned the price un-rounded" | RQ-07 |
| IS-130 | OP L2955-2961 (FIX-190 Bug C comment) | "The position IS protected by the live stop, so persist the SL only and DO NOT escalate."; "A missing TGT is an opportunity cost, not a protection breach." | RQ-11, RQ-29 |
| IS-131 | OP L2980-2982, L2988-2991 (P1's no-resolver branch) | "Should never happen ... Log CRITICAL so the exits-placed-but-not-persisted state is surfaced." followed by the hard kill with "product_resolver missing; cannot persist exit legs" | RQ-28 |
| IS-132 | OP L2750-2751 (comment) | "Persist the TGT order row, then register for software OCO. Same machinery as place_exits so a TGT fill cancels the SL and closes the trade." | RQ-28, RQ-46 |
| IS-133 | OP L2781-2783, L2811-2813 (comments) | "OCO registration: fill_map FIRST, track() SECOND (matches place_exits)."; "Treat as placed so the flag clears (avoids a duplicate TGT on the next cycle)."; "a track failure means a fill may not auto-update the DB, but the reconciler is the backstop" (L2811-2812) (added at check: AU2 check F.5, IS-133; RESOLUTION 6 (AU2)) | RQ-46, RQ-50 (added at check: AU2 check F.5; RESOLUTION 4) |
| IS-134 | OP L3558, L3563, L3656, L2977-2978 (comments) | "Retry placement directly (bypass _place_limit_triple_exits to avoid recursion)"; "Recalculate TGT price from actual fill (same logic as _place_limit_triple_exits)"; "FIX-165d: Success path — dedented to be reachable after try/except"; "Persist SL + TGT rows atomically. Use product derived from intent (same as _persist_entry_orders)." | RQ-47 |
| IS-135 | core/time_authority.py L96-97 (docstring) | "Return the current time in IST. This is the ONLY function any module should call to get the current time." | RQ-43 |
| IS-136 | OP L3370-3374 (docstring); main.py L3080 (comment) | "FIX-061: Add exit order to retry queue and subscribe to LiveFeed. Called when SL/SL-M placement fails with LTP validation error."; "FIX-061: LTP retry for exit validation errors" | RQ-44 |

Sources added at the check (AU2 check, section D.2; HISTORICAL legacy texts unless marked; their words are in the intent-sources file; each is listed with the records it bears on, and where a record's verdict was CONFIRMED its text is unchanged): IS-426 (RQ-01, A-036; RQ-13; section 8 D-01), IS-427 (A04 OA-04, an approved record: RQ-07 to RQ-11, RQ-24, RQ-29, RQ-31; RQ-51; section 5 A04; section 7 item 16), IS-428 (RQ-12; RQ-07), IS-429 (RQ-20; RQ-07, RQ-24), IS-430 (RQ-07), IS-431 (RQ-07), IS-432 (RQ-21, A-057; section 8 D-06), IS-433 (RQ-26), IS-434 (RQ-50), IS-435 (RQ-50), IS-436 (RQ-25, RQ-16; RQ-07, RQ-27; section 1.3), IS-009 (RQ-22), IS-437 (RQ-14, RQ-17, A-050; section 5 A13), IS-438 (RQ-48; RQ-50), IS-439 (A04 OA-16's quotation of a dated change record: RQ-20), IS-440 (RQ-51; a test's stated expectation, never run), IS-441 (RQ-50; a legacy audit and a test's stated expectation, never run); AU2C-IS-011 and AU2C-IS-015 withdrawn by the check (retired; RESOLUTION 8.6). Corrections to cited sources (AU2 check D.3): IS-001, IS-113 and IS-133 as marked in their rows; IS-085 weighed in RQ-27; IS-095 against OP L3982 in RQ-21 (IS-432); IS-120 cited as L3870-3871 in RQ-48 and section 7 item 6; IS-115's file has stale line references in its emergency row too (records observation, AUDIT section 13.2). (added at check: AU2 check D; RESOLUTION 6 (AU2))
