# A11 AUDIT — PART AU2: PROTECTION FAILURE, RETRIES AND THE EMERGENCY EXIT (WRITER'S DRAFT)

- Topic: A11 (position management, protection and trade exits), Phase 1 AUDIT, Round 1, part AU2 (record prefix RQ).
- Baseline: legacy clone trading-system-prod-snapshot at 970aabf (970aabf3c78d777d9d34549e021f7c8e756c7bdb), read
  statically; project records algocore_system at 5537631 (5537631d1fcfc732617cc02c9da02064518fbf51), read only.
- STUDY part audited: P2 (STUDY section 4; evidence/A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md).
- Method: Decision Register D-54; AUDIT plan Revision 1; BRIEF_AUDIT_COMMON; BRIEF_AU2. Writer's draft for Claude's
  checking and assembly; it decides nothing for the project.

## 1. Scope, method and intent-source search record
STATUS: DONE (start checks; the end checks are added in 1.1 at the close)

Abbreviations (BRIEF_AU2): TRM orders/tgt_retry_manager.py; OP orders/order_placer.py; FEE orders/full_entry_engine.py;
LIM orders/order_protocol_limit.py; OM orders/order_manager.py; SS core/state_store.py; KS capital/kill_switch.py;
ZA broker/zerodha_adapter.py; PH broker/position_helpers.py; PM orders/price_math.py; MW core/market_windows.py;
CL core/config_loader.py; SYS config/system_config.yaml; ORC orders/order_reconciler.py; SEM
orders/structure_exit_manager.py; LF data/live_feed.py; IC core/instrument_cache.py. EV-P2 is the STUDY's P2 evidence
file; EV-HO the prior-topic handoffs evidence file; EV-INV the source-file inventory. All line numbers are at 970aabf
unless marked otherwise.

### 1.1 Clone checks, inputs read, code read, searches run
Clone checks at start (13-Dec-2026 19:30 IST, AU2/START_LOG.md):
| Check | Expected | Found | Result |
|---|---|---|---|
| (i) algocore_system HEAD | 5537631d1fcfc732617cc02c9da02064518fbf51 | same | MATCH |
| (ii) algocore_system `git --no-optional-locks status --short` | empty | empty | MATCH |
| (iii) legacy clone HEAD | 970aabf3c78d777d9d34549e021f7c8e756c7bdb | same | MATCH |
| (iv) legacy clone status | empty | empty | MATCH |
| (v) legacy clone writable files (`find ! -type l -perm /222 -print -quit`) | none | none | MATCH |
| 19 pinned files (briefs, inputs, tools, STUDY, nine evidence files, Decision Register), SHA-256 | as pinned | as pinned | MATCH (all 19) |
| Tool pins re-checked on resume (19:37 IST) | as pinned | as pinned | MATCH |

Clone checks at end: section 1.1, "End checks" (added at the close).

Inputs read: BRIEF_AUDIT_COMMON.md and BRIEF_AU2.md (in full); the investigation direction (FOCUSED AUDIT QUESTIONS 1 to 8;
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
lines each record cites.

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

### 1.2 Method as applied
The eight steps of BRIEF_AUDIT_COMMON section 4 were applied to every allocated item and to every component and flow of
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

### 1.3 Intent-source search table (one row per Document 04 section 5.1 family)
| Family | How searched | What was found (section 9 IDs) |
|---|---|---|
| Configuration by key (YAML, schema comments, loaders) | git grep of `tgt_retry`, `emergency_exit_buffer_pct`, `market_protection`, `product_map` in config files and *.py; CL model read | SYS L486-490 (`tgt_retry`, four keys with comments, AU2-IS-040); SYS L206 (`capital.emergency_exit_buffer_pct: 0.01`, comment, AU2-IS-040); CL L1931-1960 TgtRetryConfig docstring and validators (AU2-IS-041); SYS L157-162 product_map; config/expected_managers.yaml L191-197 (census row, HISTORICAL runtime text, AU2-IS-049). No key for the exit retry, its TTL, MAX_RETRIES, the emergency order type or the market-hours window of the TGT retry (`trading_hours` not read, lead: P2-S184 (f)). |
| Environment variables (by name only) | `os.environ` / `getenv` in TRM, OP, LIM, FEE, PH, PM, MW | None in P2's code. |
| Strategy files | config/strategies/* for protocol, intent, emergency, retry, kill, risk_reward | Per-strategy `intent`, `order_protocol` and `tgt_risk_reward` only (for example first_pullback_long.yaml L9, L11, L28); no key for P2's mechanisms. |
| Documents and legacy technical records | docs/* and *.md (terms listed in 1.1) | docs/CONFIG_GUIDE.md L418-423 (AU2-IS-042); docs/SYSTEM_MAP.md L1860-1880 (TGT retry design, 19-Jun, AU2-IS-043), L1375 (H-3 fix, 05-Jul, AU2-IS-044), L1408-1414 (crash-loop post-mortem, 24-Jun, AU2-IS-045); docs/audit/exit_rejection_hard_kill_forensics_22jul2026.md L34-56, L125-142, L250-266 (Decision 7 and the failure ladder, AU2-IS-046). |
| Comments and docstrings | read in every function of the allocation | TRM (AU2-IS-001 to AU2-IS-007, AU2-IS-062, AU2-IS-063); OP (AU2-IS-012 to AU2-IS-030, AU2-IS-053, AU2-IS-054, AU2-IS-056, AU2-IS-059, AU2-IS-061); LIM (AU2-IS-031 to AU2-IS-034); FEE (AU2-IS-035, AU2-IS-036); KS (AU2-IS-008 to AU2-IS-011); PH (AU2-IS-037); PM (AU2-IS-038); MW (AU2-IS-039); SS (AU2-IS-050, AU2-IS-051); main.py L1628 (AU2-IS-055); LF register docstring (AU2-IS-058). |
| Function and variable names | read with the code | `_fire_hard_kill_for_unprotected_position`, `_emergency_market_exit` ("MARKET" in the name; the order is a marketable LIMIT unless no LTP), `_EXIT_RETRY_TTL_SEC`, `MAX_RETRIES`, `_LEG_TO_EXIT_REASON`, `skipped_unplaceable`; used in records only as corroboration, never alone. |
| Log and alert texts | read with the code | for example "LIMIT_TRIPLE_EXITS_FAILED_POSITION_UNPROTECTED" (OP L3612-3613, L3633-3634), "SL placement failed permanently" (OP L4016), "TGT retry gave up" (TRM L360-370); cited in the records where they state intent. |
| Tests (stated expectations only; never run) | tests/* (terms in 1.1) | tests/unit/test_tgt_retry.py (AU2-IS-047: never raises on a BrokerError reject, backoff schedule, skip guards, crash loop, health); tests/unit/test_h3_exit_retry_guard.py named in AU2-IS-044 (T1 to T4); no test states an expectation for SOFT_KILL, holidays, a failed candidate read, an SL-only result on the exit retry or a failed emergency order. |
| Earlier approved records | EV-HO entries; A01, A03, A04, A05, A09, A10 records as EV-HO quotes them | A01 C11, B-36; A03 P-05, P-36, P-37; A04 PR-10, PR-11, OA-16, OA-07, CS-10, RD-34; A05 IN-07, LF-13, LF-17; A09 GA-02, PD-05, PD-19; A10 AL-09, AX-09, AL-15, AL-20; A02 K-59, K-07 (section 2.3). |
| Rama's recorded intent | Decision Register (terms in 1.1); Open Issues Register rows; legacy texts recording Rama | Decision Register: only D-49 and D-52 (boundaries); no decision on these legacy behaviours. OIR A01-09 (history OPEN), A04-17 (history OPEN), A09-37 (treatment OPEN), A10-40 (history not asked; treatment OPEN): cited only. Rama's legacy "Decision 7" (22-Jul-2026: the hard kill is retained as an anomaly circuit-breaker) is recorded in OP L147-155 and the forensics document L49-56 (AU2-IS-012, AU2-IS-046), HISTORICAL. |

Stale or contradictory intent sources named (each in its record): FIX-028 docstring OP L1802-1804 and FIX-061 docstring
OP L3496 ("soft_kill") against OP-NS5 L141-160 (RQ-12); TRM L29-30 and L272 against KS L514-515 (RQ-01); OP L2726-2732
("single chokepoint") and LIM L552-556 ("NEVER") against LIM L253-254 and L317-318 ("fails open") (RQ-05); LIM
L114-120 and L543-546 ("NEVER raises") against LIM L589 (RQ-06); OP L431-437 (five terminal statuses) against KS L94-98
(four) (RQ-15); KS L1527-1533 (M-C8 conditional EXITING write) against OP L3817-3829 (RQ-14); OP L400-405 (EOD leg
reserved for EOD square-off) against OP L3982 (RQ-21); TRM L347 "(DEBUG only)" against L349 (RQ-30); config/expected_managers.yaml
L193 ("ctor: main.py:2722") against main.py L3144 (section 11).

### 1.4 Focused questions of AU2 and the records that answer them
| Question (direction, FOCUSED AUDIT QUESTIONS) | Records |
|---|---|
| Q2 (a) For every failure branch: protection live at the broker, local persistence, what the emergency exit or kill switch can observe | RQ-09, RQ-11, RQ-13, RQ-14, RQ-17, RQ-18, RQ-19, RQ-20, RQ-22, RQ-23, RQ-29; MATCH RQ-37, RQ-38, RQ-47, RQ-48 |
| Q2 (b) Retry eligibility, queueing, persistence, delivery, cancellation and stale items across SL and target paths | RQ-01 to RQ-08, RQ-10, RQ-24, RQ-25, RQ-27, RQ-28, RQ-30; MATCH RQ-31 to RQ-36, RQ-39, RQ-43, RQ-44, RQ-45, RQ-46 |
| Q2 (c) Exceptions losing a batch, suppressing later entries, preventing redelivery, leaving an untracked order | RQ-06, RQ-07, RQ-09, RQ-11, RQ-18, RQ-23, RQ-28, RQ-29 |
| Q2 (d) Soft-kill and hard-kill routes, intent arguments, rate limits, shutdown, emergency exit against documented intent | RQ-01, RQ-12, RQ-13, RQ-14, RQ-22, RQ-29; MATCH RQ-36, RQ-37, RQ-38 |
| Q2 (e) Prices and quantities before or after the adapter's snapping; recorded value against the broker order value | RQ-16, RQ-26; MATCH RQ-40 |
| Q7 (AU2 share) Failure-path states and transitions; sources of truth; divergence points | RQ-04, RQ-11, RQ-14, RQ-16, RQ-17, RQ-23, RQ-24, RQ-27, RQ-29 (summary in section 12, point 1) |
| Q8 (AU2 keys) Definition, schema, loader, default, validation, read sites, overrides, fallbacks, effectiveness | MATCH RQ-31 (`tgt_retry`, four keys, R-21), RQ-40 (`capital.emergency_exit_buffer_pct`, L1-011 added side); RQ-02 (no key for the market window); section 1.3 row 1 |

## 2. Disposition of every allocated item
STATUS: IN PROGRESS

## 3. ISSUE and UNKNOWN records
STATUS: IN PROGRESS

## 4. MATCH records
STATUS: IN PROGRESS

## 5. Handoffs to other topics
STATUS: IN PROGRESS

## 6. Totals
STATUS: IN PROGRESS

## 7. Could not establish
STATUS: IN PROGRESS

## 8. Draft questions about intent for Rama (NOT asked)
STATUS: IN PROGRESS

## 9. Intent sources cited
STATUS: IN PROGRESS

## 10. Records depending on P7-S129, P7-S130 or P7-S132
STATUS: IN PROGRESS

## 11. Records observations (not counted)
STATUS: IN PROGRESS

## 12. Scope notes and open points for Claude
STATUS: IN PROGRESS
