# A12 evidence: intended-behaviour sources for the A12 AUDIT

**Status:** DRAFT — Claude's A12 AUDIT fieldwork (D-61, M3); not yet checked; not reviewed; not approved.
**Date:** 2026-12-21
**Revision history:** First version, 2026-12-21: written by Claude with the four AUDIT parts (AM, EQ, AR and EJ): every source that a part's search record or its records cite, numbered once (IS-001 to IS-180, with gaps between families), the conflicts between sources (IC-01 to IC-13) and Rama's recorded intent (section 4).
**Purpose and scope:** The inventory of the admitted sources that state or imply the intended behaviour of A12's end-of-day, square-off, closure and reconciliation code, as the four AUDIT parts found and cited them; the conflicts between those sources, side by side, none chosen; and Rama's recorded intent on A12 behaviour.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (written `970aabf3`), read from the local read-only clone with Read, grep, sed and read-only `git` commands; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened; nothing in the clone was written, run, imported, tested or installed; no broker, scanner, webhook or other endpoint was contacted. Broker pages read on 21-Dec-2026 (section 2.8). Project records: algocore_system `main` at `b3bea6fd8f6a9c832e0c80fbc01cc60f8182ed8a` (written `b3bea6fd`), read only.
**Factual baseline:** the A12 STUDY (`A12_STUDY_2026-12-21.md`, DRAFT at `b3bea6fd`) and its five evidence files (statement IDs EM-, RC-, SN-, INV- and HO-), cited for what they record, never as intent.
**Layout:** 1 Scope and method; 2 Sources by family (2.1 A12 code texts; 2.2 configuration; 2.3 module instructions; 2.4 locked decisions; 2.5 design, audit and incident records; 2.6 operator documents; 2.7 the paper-mode crash-test record; 2.8 broker pages; 2.9 approved project records; 2.10 tests; 2.11 code texts outside A12 at the interface); 3 Conflicts between sources (IC); 4 Rama's recorded intent; 5 Coverage of the Document 04 section 5.1 families. The AUDIT cites these rows as IS-nnn and IC-nn.

## 1. Scope and method

- One IS number per passage or group of adjacent passages of one file with one subject. Line numbers are at `970aabf3`.
- Every legacy source is HISTORICAL as an intent source (a statement of what someone intended at the time); a code text describes intent, the code itself is the actual behaviour. The broker pages are FACT (web, 21-Dec-2026) for what they say on that date. Attributions to Rama inside legacy files are HISTORICAL legacy attributions, not project decision records (section 4).
- Short names: as in the AUDIT, section 1.7 (MIS, MST, MBL, EOD, ORC, CC, CS, RP, EC, EVF, RPL, EBR, BF, MAIN, SCH, KS, OM, OP, ZA, SS, CFG, CRG, M22, M25, LD).
- No identifier of the legacy broker account and no machine path from the crontab is reproduced (D-07).

## 2. Sources by family

### 2.1 A12 code texts (docstrings and comments)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-001 | MIS L16-30 | the unit's purpose: MIS positions squared before the broker's own square-off | AM-10, section 5.1 |
| IS-002 | MIS L32-35, L1265-1276 | PASS_1 price-seeking with a grace; retries | AM-01, section 5.1 |
| IS-003 | MIS L37-46 | PASS_2 certainty pass | AM-04, AM-09, AM-10, section 5.1 |
| IS-004 | MIS L50-57, L95-108 | F1: "re-places the SL leg on EVERY failure path" | AM-06, AM-07, AM-28, section 5.1 |
| IS-005 | MIS L59-72 | the cancel-before-exit order and verification | AM-08, AM-22, EQ-06, EQ-20, section 5.1 |
| IS-006 | MIS L80-89 | alerts and the critical sink | AM-23, section 5.1 |
| IS-007 | MIS L581-583 | "this unit writes no orders row at all" | AM-05, AM-24, section 5.1 |
| IS-008 | MIS L700-712 | PASS_2's gate on a working PASS_1 order | AM-07, AM-08, AM-25, EQ-19, EQ-20, section 5.1 |
| IS-009 | MIS L917-935 | the restore docstring | AM-06, section 5.1 |
| IS-010 | MIS L1295-1324 | `_emit`: notifier and critical sink | AM-02, section 5.1 |
| IS-011 | MST L36-37, L87 | the timing example (pre-03-Sep schedule) | AM-20, section 5.1 |
| IS-012 | MBL L15 | the blocklist's self-correction claim | AM-11, section 5.1 |
| IS-013 | EOD L1-40 | the module docstring: EOD1 to EOD12, delivery carried (EOD6), restart rule (EOD9) | EJ-40, EQ-03, EQ-05, EQ-12, EQ-16, EQ-17, EQ-21, EQ-34, EQ-41, section 6.1 |
| IS-014 | EOD L253-256, L282-287 | `fire_now`'s docstring and re-arm comment | section 6.1 |
| IS-015 | EOD L330-331 | the fire's step labels | EQ-06, section 6.1 |
| IS-016 | EOD L221-224, L356-361, L416-424, L1740-1744 | M-3: write-ahead, "no auto-retry loop", IN_PROGRESS recovery | EQ-03, EQ-04, EQ-21, EQ-33, EQ-39, section 6.1 |
| IS-017 | EOD L1041, L1048 | "Register exit order with state_machine" | EQ-16, section 6.1 |
| IS-018 | EOD L1173-1186 | CO: "fall through to MARKET reverse" | EQ-12, section 6.1 |
| IS-019 | EOD L1409-1443, L1474-1480, L1612-1660 | FIX-182 residual sweep; "safer to over-square"; promotion | AM-03, EQ-18, EQ-19, section 6.1 |
| IS-020 | ORC L1-62 | the module docstring: RC1 to RC20 | AR-02, AR-03, AR-42, AR-45, section 7.1 |
| IS-021 | ORC L860-864 | CHECK1 "would wrongly mark it CLOSED_MANUAL" for a carried CNC | AR-22, section 7.1 |
| IS-022 | ORC L1800-1809 | CHECK2: "Per Rama's decision the system manages only system trades" | AM-03, AR-10, section 7.1 |
| IS-023 | ORC L2059-2067, L2124-2145 | the same-symbol collapse; FIX-B's live position routed as human | AR-01, AR-14, section 7.1 |
| IS-024 | ORC L2263-2290 | `_flatten_broker_position`: callers exclude CNC and CO | AR-03, AR-11, AR-19, AR-31, section 7.1 |
| IS-025 | ORC L2503-2505 | CHECK4: G5b re-places the SL next cycle | AR-12, section 7.1 |
| IS-026 | ORC L2457-2467 | CHECK4: round-trip costs for the closed slice | AR-12, section 7.1 |
| IS-027 | ORC L4203 (with L835-843) | "never FAILED / release on a blind poll"; the prepass replaces the blind FAILED | AR-14, AR-23, section 7.1 |
| IS-028 | ORC L2712-2725 | T2: the rejection text TERMINAL; the 03-Sep rejections | AR-15, AR-16, EQ-08, section 7.1 |
| IS-029 | ORC L3622-3623 | MTM "for the pre-trade daily-loss gate" | AR-43, section 7.1 |
| IS-030 | ORC L4087-4091 | CHECK8: "alert_watcher relays to Telegram" | AR-21, section 7.1 |
| IS-031 | CC L1-19 | the classifier's docstring | section 7.1 |
| IS-032 | CS L1-113 | the vocabulary module's values and rules | section 7.1 |
| IS-033 | RP L9-14, L86-88 | three statuses, "CRITICAL alert"; generic variables never set | EJ-02, EQ-15, section 8.1 |
| IS-034 | EC L9-11 | ">7 days"; place in the chain | EJ-04, section 8.1 |
| IS-035 | EVF L5-18, L55 | "confirms all positions closed"; HONEST-VERIFY; tolerance | EJ-05, EJ-07, EJ-37, EQ-15, section 8.1 |
| IS-036 | RPL L9, L16, L25, L47-48, L366 | 16:15 cron; SOFT_KILL; thresholds; standalone | EJ-01, EJ-07, section 8.1 |
| IS-037 | EBR L4-35 | broker-authoritative; ledger invariant; detect only; exit codes | EJ-06, EJ-31, section 8.1 |
| IS-038 | EBR L304-313, L441-458 | "Subsume reconcile_pnl"; the ledger comment | section 8.1 |
| IS-039 | BF L4-41 | "NOT RUN ... Rama's decision"; figures; no mechanism mapping | EJ-12, EJ-39, section 8.1 |
| IS-040 | MAIN L688-724, L3323-3327 | the force-close callback and its comment; the MIS wiring comment | EJ-08, EJ-38, EJ-40, section 8.1 |
| IS-041 | MAIN L774-815 | the daily-loss callback's `fire_now` | (searched; no record relies on it) |
| IS-042 | SCH comments (L841-853, L909-921, L1010, L1514-1515) | status lists of the reconciliation tables | EJ-01, EJ-02, section 8.1 |
| IS-043 | KS L756-765 | `resume`: "Manual operator action only" (A13's file; contract only) | EQ-02, section 6.1 |
| IS-044 | ORC L2780-2790 | CHECK9: "Does not auto-place a new SL order" | AR-03, section 7.1 |
| IS-045 | ORC L472-484 | the stale-order sweep's docstring | AR-20, section 7.1 |
| IS-046 | ORC L2884-2885 | FIX-155: "Guard against cascade" | AR-15, AR-18, section 7.1 |
| IS-047 | ORC L3194-3198 | FIX-190: "One SL authority per trade" | AR-17, section 7.1 |
| IS-048 | ORC L3994-4004 | CHECK7's docstring | AR-41, section 7.1 |

### 2.2 Configuration (CFG `config/system_config.yaml`; CRG `config/cron_registry.yaml`)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-050 | CFG L47-57 | 15:17 is "EOD ACCOUNTING + EMERGENCY BACKSTOP"; reset "must NOT be moved earlier"; the 28-Aug correction | AM-10, EQ-07, EQ-40, section 5.1, section 6.1 |
| IS-051 | CFG L58-89 | `mis_squareoff_cutoff` 15:09; "Rama's stated objective" (legacy attribution); broker set | AM-09, AM-10, section 5.1 |
| IS-052 | CFG L90-102 | offsets, margin | AM-04, AM-09, AM-20, AM-21, section 5.1 |
| IS-053 | CFG L103-122 | market close 15:30 and the session keys | AM-04, section 5.1, section 6.1 |
| IS-054 | CFG L359-365 | `eod_squareoff`: delay, poll, `auto_resume_kill_switch`, `exit_protocol`, LIMIT percent, grace | AM-01, AM-27, EQ-01, EQ-10, EQ-19, EQ-36, section 5.1, section 6.1 |
| IS-055 | CFG L366-377 | MIS market-protection percents, "Chosen by Rama 10-Sep-2026" (legacy attribution) | AM-01, AM-26, section 5.1 |
| IS-056 | CFG L468-475 | `order_reconciler` keys and comments | AR-30, section 7.1 |
| IS-057 | CFG L477-479 | `eod_reconcile`: shadow, `pnl_tolerance` 100 | AR-04, EJ-06, EJ-07, EJ-35, section 8.1 |
| IS-058 | CFG L481-484 | `eod_cleanup`: retention 90; trade-linked never pruned | EJ-04, EJ-36, section 8.1 |
| IS-059 | CFG L738-740 | `force_close_time` "close all positions" | EJ-08, EQ-13, section 8.1 |
| IS-060 | CFG L170-181 | `mis_filter` (blocklist) keys | AM-11, AM-30, section 5.1 |
| IS-061 | CRG L439-498 | the four end-of-day jobs (account argument not reproduced) | EJ-09, EJ-30, EQ-21, section 8.1 |
| IS-062 | CFG L142, L324 | `force_intraday_only: false`; `daily_loss_include_unrealized: false` | (searched; no record relies on it) |

### 2.3 Module instructions (HISTORICAL design texts)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-070 | M22 L87-91 | EOD1 purpose | EQ-13, section 6.1 |
| IS-071 | M22 L129-161 (with L104-127) | EOD3 to EOD5: the flag, the poll, the ordered fire, the resume rule | AR-18, EJ-08, EJ-11, EQ-01, EQ-02, EQ-08, EQ-13, EQ-14, EQ-30, EQ-31, EQ-32, EQ-33, EQ-38, EQ-40, section 6.1 |
| IS-072 | M22 L163-166 | EOD6: only intraday and cover orders exit | EJ-40, EQ-34, section 6.1 |
| IS-073 | M22 L182-193 | EOD9 restart | EQ-03, EQ-21, section 6.1 |
| IS-074 | M22 L195-199 | EOD10 `fire_now` | EQ-06, EQ-07, section 6.1 |
| IS-075 | M22 L208-212, L245-249, L265-268, L271-272 | EOD12 config; tests | EQ-01, EQ-02, EQ-03, EQ-17, EQ-21, EQ-42, section 6.1 |
| IS-076 | M25 L62-117 | RC5 the six checks; RC6 the tiers | AR-01, AR-03, AR-04, AR-06, AR-10, AR-12, AR-13, AR-14, AR-36, section 7.1 |
| IS-077 | M25 L119-131 | RC7 G5b: last DB-known SL; failure → CRITICAL and soft kill | AR-17, section 7.1 |
| IS-078 | M25 L159-186 | RC10 log; RC12 error handling | AR-02, AR-35, section 7.1 |
| IS-079 | M25 L203-235, L325-337 | RC15 idempotency; RC17 config; RC19 positions; edge cases | AR-01, AR-09, AR-13, AR-33, AR-36, EQ-09, section 7.1 |
| IS-080 | M25 L41-55 | RC3 the lock | AR-32, section 7.1 |

### 2.4 Locked decisions (LD `docs/locked_decisions.yaml`; HISTORICAL design record)

| IS | Lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-090 | L34 onward (G1) | hybrid cadence, six checks | section 7.1 |
| IS-091 | L102-104 (G5b) | "last DB-known SL level" | AR-17, section 7.1 |
| IS-092 | L220 onward (P1), L229 onward (P1_market_windows_api) | 15:17 with a buffer before 15:20; the caller edge-triggers | AM-10, EQ-30, section 5.1, section 6.1 |
| IS-093 | L343 onward (P14) | poll 15 s | AR-33, section 7.1 |
| IS-094 | L1427-1456 (EOD2 to EOD4) | gates; restart; soft kill and the conditional resume | AR-18, EJ-08, EQ-01, EQ-02, EQ-03, EQ-05, EQ-06, EQ-30, EQ-31, EQ-41, section 6.1 |
| IS-095 | L1458-1496 (EOD5 to EOD7, EOD10) | the fire's steps; "MARKET orders guarantee fill" | AM-27, EQ-08, EQ-09, EQ-11, EQ-13, EQ-14, EQ-32, EQ-37, EQ-38, section 6.1 |
| IS-096 | L1498-1525 (EOD8, EOD9) | the log row; restart after 15:30 | EQ-03, EQ-05, EQ-21, EQ-39, EQ-42, EQ-43, section 6.1 |
| IS-097 | L2242-2253 (RC5) | the six checks as built | AR-10, AR-12, AR-13, AR-14, section 7.1 |
| IS-098 | L2265-2276 (RC7) | G5b at `sl_initial`, SL-M | AR-17, AR-37, section 7.1 |
| IS-099 | L2299-2344 (RC10 to RC14) | log; timeout policy; auth counter; lock; startup | AR-02, AR-32, AR-34, AR-35, AR-37, AR-45, section 7.1 |
| IS-100 | CL2, CL3 | fail fast; `extra='forbid'` | (searched; no record relies on it) |

### 2.5 Design, audit and incident records (HISTORICAL)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-110 | `docs/closure_source_contract.md` L6-10 | "the ONLY two places these values may appear"; the 4-way collision | AR-05, AR-07, AR-08, section 7.1 |
| IS-111 | same, L14-23 | the first principle; the acceptance test | AR-06, AR-07, section 7.1 |
| IS-112 | same, L41-57 | `closure_source` values and "written by" | AM-05, AR-05, AR-07, AR-08, AR-39, EJ-11, EQ-17, section 6.1, section 7.1 |
| IS-113 | same, L59-62 | `exit_mechanism`; UNKNOWN "never guessed" | AR-05, EJ-12, section 7.1 |
| IS-114 | same, L66-109 | the ladder, row 4 expiry, the contradiction rule | AM-05, AR-04, AR-38, AR-39, section 7.1 |
| IS-115 | same, L113-123 | what the vocabulary does not do; dependence on FIX-183 | AR-22, section 7.1 |
| IS-116 | `docs/audit/MIS_SQUAREOFF_REJECTION_IDEA_10-Sep-2026.md` L1-107 | the IDEA incident; restore failure; "choose a policy deliberately" | AM-02, AM-03, AM-06, AM-12, AR-10, section 5.1 |
| IS-117 | `docs/incident/2026-09-03_naked_position_ANANTRAJ.md` L19, L91-101, L311-335, L418-424 | the 03-Sep naked position; defect sites | AM-06, AM-12, AR-15, AR-16, AR-40, EQ-08, EQ-22, EQ-36, section 5.1, section 6.1, section 7.1 |
| IS-118 | `docs/design/2026-09-03_exit_path_design.md` L74-102, L237-259, L312-319 | RC-1, RC-2; MIS persistence | AM-01, AM-05, AM-06, AM-07, AR-11, AR-16, AR-18, AR-40, EQ-08, EQ-10, EQ-20, section 5.1, section 6.1, section 7.1 |
| IS-119 | `docs/design/p1_eod_broker_reconcile_build_design_02jul2026.md` L5-31, L46-71, L85-92 | the P1 design: standalone, four detections, never false-VERIFIED, shadow | EJ-01, EJ-02, EJ-03, EJ-05, EJ-06, EJ-09, EJ-30, EJ-31, EJ-32, EJ-33, EJ-34, EJ-35, section 8.1 |
| IS-120 | `docs/audit/reconciliation_redesign_design_30jul2026.txt` L279-335 | D-1 to D-5; D-4 (a) scope to intraday | EJ-03, section 7.1, section 8.1 |
| IS-121 | `docs/audit/orphan_adoption_22jul2026.md` L9-28 | the account system-only; the policy "inverted" (identifier not reproduced) | AM-03, AR-10, section 7.1 |
| IS-122 | `docs/audit/integrity_audit_2026.md` L2693-2797 | IA-P8-01 to IA-P8-05 | EJ-03, EJ-05, EJ-06, EJ-10, section 8.1 |
| IS-123 | `docs/SYSTEM_MAP.md` L89-92 | M-O5, B1, F1 | EQ-05, EQ-07, EQ-09, EQ-11, EQ-20, EQ-35, EQ-44, EQ-45, section 6.1 |
| IS-124 | same, L1885-1897 | the stuck-EXITING design | AR-30, EQ-15, section 7.1 |
| IS-125 | same, L2060-2065 | P1 shadow; retirement of EVF and RPL | EJ-01, EJ-06, section 8.1 |
| IS-126 | `docs/audit/MIS_SQUAREOFF_REJECTION_IDEA_10-Sep-2026.md` L113-118 | Block A: protected MARKET | AM-01, section 5.1 |

### 2.6 Operator documents (HISTORICAL)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-130 | `docs/03_daily_operations_runbook.md` L75-104 | the EOD table; "EOD VERIFIED"; P&L within Rs 5 | AR-04, EJ-05, EJ-07, EJ-09, section 5.1, section 6.1, section 8.1 |
| IS-131 | same, L184-195 | restart after 15:15: exit 4 "the COMMON case" | EJ-10, section 8.1 |
| IS-132 | `docs/RUNBOOK.md` L140 | the 15:15 kill "auto-clears on restart" | EJ-10, section 8.1 |
| IS-133 | `docs/expected_alarms.md` L115-131, L361-371, L455-460 | delivery-blind reconciliation; alert texts; AD-2 | EJ-02, EJ-03, EJ-38, EQ-34, section 5.1, section 6.1, section 8.1 |

### 2.7 The paper-mode crash-test record (HISTORICAL; paper; outside the live-only scope)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-140 | `reports/crash_test/day6_ct159_final.md` L1-4, L21-25, L109-110, L116 | expected "Kill switch inactive at EOD (auto_resume)" | EJ-08, EQ-22, section 6.1, section 8.1 |

### 2.8 Broker pages (FACT (web, 21-Dec-2026))

| IS | Page | Subject (short) | Cited by |
|---|---|---|---|
| IS-150 | Zerodha support page on the MIS square-off time; Zerodha post of 26-Dec-2025 | 3:25 PM for equity | AM-04, AM-10, section 5.1, section 8.1 |
| IS-151 | forum.kite.trade thread, opening post 25-Mar-2026 and reply 27-Mar-2026 | market orders need a non-zero market protection from 1-Apr-2026 | AM-26, AR-16, EQ-08, section 5.1, section 6.1, section 7.1, section 8.1 |
| IS-152 | Kite Connect v3 "Portfolio" page; Zerodha support article on delivery | `net` and `day`; overnight equity moves to holdings | EJ-03, section 8.1 |

### 2.9 Approved project records (cited by ID)

| IS | Records | Subject (short) | Cited by |
|---|---|---|---|
| IS-160 | Operational Workflows, workflow 7 | the approved end-of-day workflow (as a project record) | (searched; no record relies on it) |
| IS-161 | A11 AUDIT and record; OIR A11-03, A11-64 | the A12 handoffs; who follows A12's exits | section 7.1 |
| IS-162 | A02 K-14, L-06, V-09; A01's time contract | configuration and time handoffs | AM-29, section 5.1, section 7.1 |
| IS-163 | A04 MO-17; OIR A04-23 | the 15:15 force close | section 7.1 |
| IS-164 | A10 STUDY 6.2; D-48 B2 | the unwired in-flight recovery | AR-23, section 7.1 |
| IS-165 | A03, A04 and A09 AUDIT records cited by ID in part AR (for example A04 RD-05, RD-07, CG-08) | the owners' findings at the interface | section 7.1 |

### 2.10 Tests

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-170 | `tests/unit/test_closure_source_contract.py` L152-174 | the pin test's scan (read, not run) | AR-08 |

### 2.11 Code texts outside A12 at the interface

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-049 | `scripts/alert_watcher.py` L4-8 | the watcher relays sentinel files by e-mail | AR-21, section 7.1 |
| IS-180 | OP L773-800 | the fill-map rebuild after a restart (B.1) | EJ-11, section 8.1 |

## 3. Conflicts between sources (IC)

| IC | Sources in conflict | Subject | Where recorded |
|---|---|---|---|
| IC-01 | MIS docstring and CFG `exit_protocol` (LIMIT_THEN_MARKET) against the 10-Sep protected MARKET (IS-002, IS-054, IS-126) | PASS_1's order type | AM-01 |
| IC-02 | CHECK2's "manages only system trades" and the orphan note's "system-only account" against MIS squaring every MIS position and the IDEA record's operator position (IS-022, IS-121, IS-116) | positions the system did not open | AM-03; AR-10; Q-01 |
| IC-03 | LD P1 (15:20) against CFG L47-57 (correction) and CFG L58-89 (15:10-15:12) against the broker's pages (3:25 PM) (IS-092, IS-050, IS-051, IS-150) | the broker's MIS square-off time | AM-10; Q-02 |
| IC-04 | M-3's unqualified IN_PROGRESS recovery against LD EOD3 and EOD9 (no fire after 15:30) (IS-016, IS-094, IS-096) | the restart recovery's time bound | EQ-03 |
| IC-05 | M-O5's re-arm on failure against EOD9's restart rule (IS-123, IS-073) | a restart after a failed `fire_now` | EQ-05 |
| IC-06 | CFG L49-53 (the reset "must NOT be moved earlier") against M-O5's mid-day `fire_now` (IS-050, IS-123) | the mid-day P&L reset | EQ-07 |
| IC-07 | M25 CHECK 2 (CRITICAL, soft kill, no adoption) against LD RC5 (b) (`CapitalDriftDetected`) against FIX-182 (log once) against the orphan note (policy inverted) (IS-076, IS-097, IS-022, IS-121) | CHECK2's reaction | AR-10; Q-01 |
| IC-08 | LD G5b and M25 RC7 ("last DB-known SL") against LD RC7 (`sl_initial`) (IS-091, IS-077, IS-098) | the recovery stop's level | AR-17; Q-04 |
| IC-09 | the daily runbook (exit 4 common; persists overnight) against RUNBOOK (auto-clears on restart) against the integrity audit (auto-clears overnight) (IS-131, IS-132, IS-122) | a restart after 15:15 | EJ-10 |
| IC-10 | the runbook's Rs 5 against RPL's 10 and 100 against EVF's and CFG's 100 (IS-130, IS-036, IS-035, IS-057) | the P&L tolerance | EJ-07 |
| IC-11 | M25 CHECK 5 (CRITICAL, soft kill) against LD RC5 (e) (`CapitalDriftDetected`) (IS-076, IS-097) | CHECK5's reaction | AR-13 |
| IC-12 | M25 CHECK 6 (cancel a broker order with no local order) against LD RC5 (f) (a PENDING_FILL order absent from the open orders) (IS-076, IS-097) | what CHECK6 checks | AR-14 |
| IC-13 | M25 RC12 (abort the cycle on an adapter error) against LD RC11 and ORC's RC11 (skip that check, continue) (IS-078, IS-099, IS-020) | the cycle's error policy | AR-02 |

## 4. Rama's recorded intent

- Project records: rule 9 of the project instructions (live-only: no paper mode, no Paper/Live parity steps), which places the paper-mode crash-test record (IS-140) outside the scope; D-61 and D-62 (method only); OIR A11-03 (who follows exits placed by A12: OPEN FOR RAMA, carried). No project record states Rama's intent on the A12 behaviours audited here.
- Legacy attributions to Rama (HISTORICAL; not project decision records): CFG L58-89 ("Rama's stated objective"), CFG L366-377 ("Chosen by Rama 10-Sep-2026"), ORC L1800-1809 ("Per Rama's decision"), BF L4-6 ("it is Rama's decision"), the redesign's "Rama's five requirements" (IS-120) and the orphan note's system-only account (IS-121). Where these conflict (IC-02, IC-07), the AUDIT raises questions for Rama (AUDIT section 11) and chooses none.

## 5. Coverage of the Document 04 section 5.1 families

| Family | Sources | Parts that used it |
|---|---|---|
| Code docstrings and comments | IS-001 to IS-048 | AM, EQ, AR, EJ |
| Configuration and the cron registry | IS-050 to IS-062 | AM, EQ, AR, EJ |
| Environment variables (by name only) | read in the code: `TRADING_MODE` (EBR L344, EVF L204, RPL L311, RP L352; default "live"; the paper branch is outside the scope), the generic `ZERODHA_API_KEY` and `ZERODHA_ACCESS_TOKEN` (RPL L99-100, RP L131-132) and the per-account variable that the account registry names (RP L109; the registry not opened); their intent texts are IS-033 and IS-119 | EJ (EJ-01, EJ-02) |
| Function and variable names; log and alert texts | read with the code texts of section 2.1 and the configuration keys of section 2.2 (for example the key name `auto_resume_kill_switch` in IS-054 and the alert and log texts of IS-006, IS-028, IS-030 and IS-033) | AM, EQ, AR, EJ |
| Module instructions | IS-070 to IS-080 | EQ, AR |
| Locked decisions | IS-090 to IS-100 | AM, EQ, AR |
| Design, audit and incident records | IS-110 to IS-126 | AM, EQ, AR, EJ |
| Operator documents | IS-130 to IS-133 | AR, EJ |
| Crash-test records (paper; HISTORICAL) | IS-140 | EQ, EJ |
| Broker pages | IS-150 to IS-152 | AM, EQ, AR, EJ |
| Approved project records | IS-160 to IS-165 | all parts and section 4 |
| Tests | IS-170 | AR |
| Code texts outside A12 | IS-049, IS-180 | AR, EJ |
| Rama's stated intent | section 4 | all parts |
