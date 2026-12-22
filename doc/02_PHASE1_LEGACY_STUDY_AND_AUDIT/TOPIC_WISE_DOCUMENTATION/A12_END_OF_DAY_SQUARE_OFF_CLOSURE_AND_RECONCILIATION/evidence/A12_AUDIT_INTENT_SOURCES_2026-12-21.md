# A12 evidence: intended-behaviour sources for the A12 AUDIT

**Status:** APPROVED — the intent-sources evidence file of the A12 AUDIT (Document 04, section 4, step 6), approved by Rama on 2026-12-22 with the A12 topic package (Decision Register, D-64). Checked independently on 22-Dec-2026 and revised (Revision 1; D-63); passed by ChatGPT's step-7 review (22-Dec-2026).
**Date:** 2026-12-21
**Revision history:** First version, 21-Dec-2026: written by Claude with the four AUDIT parts (AM, EQ, AR and EJ): every source that a part's search record or its records cite, numbered once (IS-001 to IS-180, with gaps between families), the conflicts between sources (IC-01 to IC-13) and Rama's recorded intent (section 4). Revision 1, 22-Dec-2026: after the independent check of the AUDIT (AUDIT section 15.2): lines or subjects of 25 rows corrected; section 2.12 added (IS-181 to IS-247, IS-239 not used); four conflicts corrected and fifteen added (IC-14 to IC-28); section 4 completed; the coverage table of section 5 corrected. At the commit, 2026-12-22, after ChatGPT's step-7 review passed this file: the Status line brought up to date; no row changed. Approved by Rama on 2026-12-22 with the A12 topic package (Decision Register, D-64): status marked APPROVED; content unchanged.
**Purpose and scope:** The inventory of the admitted sources that state or imply the intended behaviour of A12's end-of-day, square-off, closure and reconciliation code, as the four AUDIT parts found and cited them; the conflicts between those sources, side by side, none chosen; and Rama's recorded intent on A12 behaviour.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (written `970aabf3`), read from the local read-only clone with Read, grep, sed and read-only `git` commands; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened; nothing in the clone was written, run, imported, tested or installed; no broker, scanner, webhook or other endpoint was contacted. Broker pages read on 21-Dec-2026 (section 2.8). Project records: algocore_system `main` at `b3bea6fd8f6a9c832e0c80fbc01cc60f8182ed8a` (written `b3bea6fd`), read only.
**Factual baseline:** the A12 STUDY (`A12_STUDY_2026-12-21.md`, DRAFT at `b3bea6fd`) and its five evidence files (statement IDs EM-, RC-, SN-, INV- and HO-), cited for what they record, never as intent.
**Layout:** 1 Scope and method; 2 Sources by family (2.1 A12 code texts; 2.2 configuration; 2.3 module instructions; 2.4 locked decisions; 2.5 design, audit and incident records; 2.6 operator documents; 2.7 the paper-mode crash-test record; 2.8 broker pages; 2.9 approved project records; 2.10 tests; 2.11 code texts outside A12 at the interface; 2.12 rows added in Revision 1); 3 Conflicts between sources (IC); 4 Rama's recorded intent; 5 Coverage of the Document 04 section 5.1 families. The AUDIT cites these rows as IS-nnn and IC-nn.

## 1. Scope and method

- One IS number per passage or group of adjacent passages of one file with one subject. Line numbers are at `970aabf3`.
- Every legacy source is HISTORICAL as an intent source (a statement of what someone intended at the time); a code text describes intent, the code itself is the actual behaviour. The broker pages are FACT (web, 21-Dec-2026) for what they say on that date. Attributions to Rama inside legacy files are HISTORICAL legacy attributions, not project decision records (section 4).
- Short names: as in the AUDIT, section 1.7 (MIS, MST, MBL, EOD, ORC, CC, CS, RP, EC, EVF, RPL, EBR, BF, MAIN, SCH, KS, OM, OP, ZA, SS, CFG, CRG, M22, M25, LD).
- No identifier of the legacy broker account and no machine path from the crontab is reproduced (D-07).

## 2. Sources by family

### 2.1 A12 code texts (docstrings and comments)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-001 | MIS L16-30 | the unit's purpose: MIS positions squared before the broker's own square-off | AM-10, EQ-24, section 5.1 |
| IS-002 | MIS L32-35, L1265-1276 | PASS_1 price-seeking with a grace; retries | AM-01, section 5.1 |
| IS-003 | MIS L35, L59-62; L37-46 | PASS_2, the certainty pass; the 03-Sep schedule move | AM-04, AM-09, AM-10, section 5.1 |
| IS-004 | MIS L50-57, L95-108 | F1: "re-places the SL leg on EVERY failure path" | AM-06, AM-07, AM-28, section 5.1 |
| IS-005 | MIS L48-57, L64-72, L706-716 | the cancel-before-exit order and its verification; PASS_2's own protocol, two exits in flight | AM-08, AM-22, EQ-06, EQ-20, EQ-26, section 5.1 |
| IS-006 | MIS L80-89 | the product boundary: MIS only, no cover orders | AM-23, section 5.1 |
| IS-007 | MIS L581-583 | "this unit writes no orders row at all" | AM-05, section 5.1 |
| IS-008 | MIS L573-590, L706-716 | PASS_2's gate on a working PASS_1 order; cancel, verify, only then exit | AM-07, AM-08, AM-25, EQ-19, EQ-20, EQ-26, EQ-27, section 5.1 |
| IS-009 | MIS L917-935 | the restore docstring | AM-06, section 5.1 |
| IS-010 | MIS L1295-1324 | `_emit`: notifier and critical sink | AM-02, section 5.1 |
| IS-011 | MST L87 (L36-37 is the fail-closed error) | the timing example (pre-03-Sep schedule) | AM-20, section 5.1 |
| IS-012 | MBL L14-15 | the blocklist's self-correction after the TTL | AM-11, section 5.1 |
| IS-013 | EOD L1-40 | the module docstring: EOD1 to EOD12, delivery carried (EOD6), restart rule (EOD9) | EJ-40, EQ-03, EQ-05, EQ-12, EQ-16, EQ-17, EQ-21, EQ-23, EQ-34, EQ-36, EQ-41, section 6.1 |
| IS-014 | EOD L245-252, L276-277, L281-284 | `fire_now`'s docstring and the re-arm comment | EQ-28, section 6.1 |
| IS-015 | EOD L330-331 | who calls `_fire` | EQ-06, section 6.1 |
| IS-016 | EOD L224-226, L358-362, L416-424, L1740-1744 | M-3: write-ahead, "no auto-retry loop", IN_PROGRESS recovery; the FIX-063 pause | EQ-03, EQ-04, EQ-14, EQ-21, EQ-23, EQ-27, EQ-33, EQ-39, section 6.1 |
| IS-017 | EOD L1041, L1048 | "Register exit order with state_machine" | EQ-16, section 6.1 |
| IS-018 | EOD L1174-1186, L1209-1214 | CO: "fall through to MARKET reverse"; the marker row | EQ-12, section 6.1 |
| IS-019 | EOD L1409-1443, L1474-1480, L1612-1660 (L1624-1626) | FIX-182 residual sweep; "safer to over-square"; promotion | AM-03, EQ-14, EQ-18, EQ-19, EQ-26, EQ-28, section 6.1 |
| IS-020 | ORC L1-62 | the module docstring: RC1 to RC20 | AR-02, AR-03, AR-42, AR-45, section 7.1 |
| IS-021 | ORC L860-864 | CHECK1 "would wrongly mark it CLOSED_MANUAL" for a carried CNC | AR-22, AR-29, section 7.1 |
| IS-022 | ORC L1800-1809 | CHECK2: "Per Rama's decision the system manages only system trades" | AM-03, AR-10, AR-28, section 7.1 |
| IS-023 | ORC L2059-2067, L2124-2145 | the same-symbol collapse; FIX-B's live position routed as human | AR-01, AR-14, section 7.1 |
| IS-024 | ORC L2251-2261, L2263-2290 | `_flatten_broker_position`: callers exclude CNC and CO; the fixed INTRADAY intent | AR-03, AR-11, AR-19, AR-31, section 7.1 |
| IS-025 | ORC L2503-2505 | CHECK4: G5b re-places the SL next cycle | AR-12, AR-47, section 7.1 |
| IS-026 | ORC L2457-2467 | CHECK4: round-trip costs for the closed slice | AR-12, section 7.1 |
| IS-027 | ORC L4203 (with L835-843) | "never FAILED / release on a blind poll"; the prepass replaces the blind FAILED | AR-14, AR-23, section 7.1 |
| IS-028 | ORC L2712-2725 | T2: the rejection text TERMINAL; the 03-Sep rejections | AR-15, AR-16, EQ-08, section 7.1 |
| IS-029 | ORC L3622-3623 | MTM "for the pre-trade daily-loss gate" | AR-43, section 7.1 |
| IS-030 | ORC L4087-4091 | CHECK8: "alert_watcher relays to Telegram" | AR-21, section 7.1 |
| IS-031 | CC L1-19 | the classifier's docstring | section 7.1 |
| IS-032 | CS L1-113 | the vocabulary module's values and rules | section 7.1 |
| IS-033 | RP L9-14, L86-88 | three statuses, "CRITICAL alert"; generic variables never set | EJ-02, EJ-03, section 8.1 |
| IS-034 | EC L4-11, L110-112 | the steps; ">7 days"; place in the chain; the rule on the SmartTgt rows | EJ-04, EJ-41, section 8.1 |
| IS-035 | EVF L5-18, L55 | "confirms all positions closed"; HONEST-VERIFY; tolerance | EJ-05, EJ-07, EJ-14, EJ-37, section 8.1 |
| IS-036 | RPL L9, L16, L25, L47-48, L366 | 16:15 cron; SOFT_KILL; thresholds; standalone | EJ-01, EJ-07, section 8.1 |
| IS-037 | EBR L4-35 | broker-authoritative; ledger invariant; detect only; exit codes | EJ-06, EJ-31, section 8.1 |
| IS-038 | EBR L304-313, L441-458 | "Subsume reconcile_pnl"; the ledger comment | section 8.1 |
| IS-039 | BF L4-51, L95-102, L125-132, L231-234, L248-253 | "NOT RUN ... Rama's decision"; `--commit`; the backup, the receipt and the undo; figures; no mechanism mapping | EJ-12, EJ-39, section 8.1 |
| IS-040 | MAIN L688-724, L3323-3327 | the force-close callback and its comment; the MIS wiring comment | EJ-08, EJ-38, EJ-40, section 8.1 |
| IS-041 | MAIN L774-815 | the daily-loss callback's `fire_now` | (searched; no record relies on it) |
| IS-042 | SCH comments (L841-853, L909-921, L1010, L1514-1515) | status lists of the reconciliation tables | EJ-01, EJ-02, section 8.1 |
| IS-043 | KS L756-765 | `resume`: "Manual operator action only" (A13's file; contract only) | EQ-02, section 6.1 |
| IS-044 | ORC L2780-2790 | CHECK9: "Does not auto-place a new SL order" | AR-03, AR-18, section 7.1 |
| IS-045 | ORC L472-484 | the stale-order sweep's docstring | AR-20, section 7.1 |
| IS-046 | ORC L2884-2885 | FIX-155: "Guard against cascade" | AR-15, AR-18, section 7.1 |
| IS-047 | ORC L3194-3198 | FIX-190: "One SL authority per trade" | AR-17, section 7.1 |
| IS-048 | ORC L3994-4004 | CHECK7's docstring | AR-41, section 7.1 |

### 2.2 Configuration (CFG `config/system_config.yaml`; CRG `config/cron_registry.yaml`)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-050 | CFG L47-57 | 15:17 is "EOD ACCOUNTING + EMERGENCY BACKSTOP"; reset "must NOT be moved earlier"; the 28-Aug correction | AM-10, EQ-07, EQ-24, EQ-40, section 5.1, section 6.1 |
| IS-051 | CFG L58-89 | `mis_squareoff_cutoff` 15:09; "Rama's stated objective" (legacy attribution); broker set; closing-auction stocks 15:10-15:12, others 15:25; "CAS also accepts NO orders 15:15-15:20" | AM-09, AM-10, EQ-24, section 5.1 |
| IS-052 | CFG L90-102 | offsets, margin | AM-01, AM-04, AM-09, AM-20, AM-21, section 5.1 |
| IS-053 | CFG L103-122 | market close 15:30 and the session keys | AM-04, section 5.1, section 6.1 |
| IS-054 | CFG L359-365 | `eod_squareoff`: delay, poll, `auto_resume_kill_switch`, `exit_protocol`, LIMIT percent, grace | AM-01, AM-27, EJ-08, EQ-01, EQ-10, EQ-19, EQ-36, section 5.1, section 6.1 |
| IS-055 | CFG L366-377 | MIS market-protection percents, "Chosen by Rama 10-Sep-2026" (legacy attribution) | AM-01, AM-26, section 5.1 |
| IS-056 | CFG L468-475 | `order_reconciler` keys and comments | AR-30, AR-42, section 7.1 |
| IS-057 | CFG L477-479 | `eod_reconcile`: shadow, `pnl_tolerance` 100 | AR-04, EJ-06, EJ-07, EJ-35, section 8.1 |
| IS-058 | CFG L481-484 | `eod_cleanup`: retention 90; trade-linked never pruned | EJ-04, EJ-36, section 8.1 |
| IS-059 | CFG L738-740 | `force_close_time` "close all positions" | EJ-08, EQ-13, section 8.1 |
| IS-060 | CFG L170-181 | `mis_filter` (blocklist) keys | AM-11, AM-30, section 5.1 |
| IS-061 | CRG L439-498 | the four end-of-day jobs (account argument not reproduced) | EJ-09, EJ-15, EJ-30, EQ-21, section 8.1 |
| IS-062 | CFG L142, L324 | `force_intraday_only: false`; `daily_loss_include_unrealized: false` | (searched; no record relies on it) |

### 2.3 Module instructions (HISTORICAL design texts)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-070 | M22 L87-91 | EOD1 purpose | EQ-13, EQ-36, section 6.1 |
| IS-071 | M22 L129-161 (with L104-127) | EOD3 to EOD5: the flag, the poll, the ordered fire, the resume rule | AR-18, EJ-08, EJ-11, EQ-01, EQ-02, EQ-08, EQ-13, EQ-14, EQ-25, EQ-30, EQ-31, EQ-36, EQ-38, EQ-40, section 6.1 |
| IS-072 | M22 L163-166 | EOD6: only intraday and cover orders exit | EJ-40, EQ-34, section 6.1 |
| IS-073 | M22 L182-193 | EOD9 restart | EQ-03, EQ-21, section 6.1 |
| IS-074 | M22 L195-199 | EOD10 `fire_now` | EQ-06, EQ-07, section 6.1 |
| IS-075 | M22 L208-212, L245-252, L265-268, L271-272 | EOD12 config; tests | EQ-01, EQ-02, EQ-03, EQ-13, EQ-17, EQ-21, EQ-23, EQ-42, EQ-43, section 6.1 |
| IS-076 | M25 L62-117 | RC5 the six checks; RC6 the tiers | AR-01, AR-03, AR-04, AR-06, AR-10, AR-12, AR-13, AR-14, AR-17, AR-36, AR-48, section 7.1 |
| IS-077 | M25 L119-131 | RC7 G5b: last DB-known SL; failure → CRITICAL and soft kill | AR-17, section 7.1 |
| IS-078 | M25 L159-186 | RC10 log; RC12 error handling | AR-02, AR-35, AR-51, section 7.1 |
| IS-079 | M25 L203-235, L325-337 | RC15 idempotency; RC17 config; RC19 positions; edge cases | AR-01, AR-09, AR-13, AR-17, AR-33, AR-36, EQ-09, section 7.1 |
| IS-080 | M25 L47-54 | RC3 the lock | AR-32, section 7.1 |

### 2.4 Locked decisions (LD `docs/locked_decisions.yaml`; HISTORICAL design record)

| IS | Lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-090 | L34 onward (G1) | hybrid cadence, six checks | section 7.1 |
| IS-091 | L102-104 (G5b) | "last DB-known SL level" | AR-17, section 7.1 |
| IS-092 | L220 onward (P1), L229 onward (P1_market_windows_api) | 15:17 with a buffer before 15:20; the caller edge-triggers | AM-10, EQ-30, section 5.1, section 6.1 |
| IS-093 | L343 onward (P14) | poll 15 s | AR-33, section 7.1 |
| IS-094 | L1414-1425, L1427-1456 (EOD2 to EOD4) | gates; restart; soft kill and the conditional resume | AR-18, EJ-08, EQ-01, EQ-02, EQ-03, EQ-05, EQ-06, EQ-23, EQ-30, EQ-31, EQ-41, section 6.1 |
| IS-095 | L1458-1496 (EOD5 to EOD7), L1527-1540 (EOD10) | the fire's steps; "MARKET orders guarantee fill" | AM-27, EQ-08, EQ-09, EQ-11, EQ-13, EQ-14, EQ-16, EQ-25, EQ-35, EQ-36, EQ-37, EQ-38, section 6.1 |
| IS-096 | L1498-1525 (EOD8, EOD9) | the log row; restart after 15:30 | EQ-03, EQ-05, EQ-21, EQ-23, EQ-39, EQ-42, EQ-43, section 6.1 |
| IS-097 | L2242-2253 (RC5) | the six checks as built | AR-01, AR-10, AR-12, AR-13, AR-14, section 7.1 |
| IS-098 | L2265-2276 (RC7) | G5b at `sl_initial`, SL-M | AR-17, AR-37, section 7.1 |
| IS-099 | L2299-2344 (RC10 to RC14) | log; timeout policy; auth counter; lock; startup | AR-02, AR-03, AR-32, AR-34, AR-35, AR-37, AR-45, AR-51, section 7.1 |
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
| IS-117 | `docs/incident/2026-09-03_naked_position_ANANTRAJ.md` L19, L91-101, L311-335, L418-424 | the 03-Sep naked position; defect sites | AM-06, AM-12, AR-15, AR-16, AR-40, AR-50, EQ-08, EQ-22, EQ-36, section 5.1, section 6.1, section 7.1 |
| IS-118 | `docs/design/2026-09-03_exit_path_design.md` L29-69, L74-115, L177-191, L222-259, L312-319 | RC-1, RC-2; the broker re-read before every exit; the error classes; re-protection or force exit first (open question, L108-115); the requirement to store rejected orders; MIS persistence | AM-01, AM-05, AM-06, AM-07, AM-08, AR-15, AR-16, AR-17, AR-18, EQ-08, EQ-10, EQ-19, EQ-20, section 5.1, section 6.1, section 7.1 |
| IS-119 | `docs/design/p1_eod_broker_reconcile_build_design_02jul2026.md` L5-31, L46-71, L85-92 | the P1 design: standalone, four detections, never false-VERIFIED, shadow | EJ-01, EJ-02, EJ-03, EJ-05, EJ-06, EJ-09, EJ-30, EJ-31, EJ-32, EJ-33, EJ-34, EJ-35, section 8.1 |
| IS-120 | `docs/audit/reconciliation_redesign_design_30jul2026.txt` L263-264, L279-335 | D-1 to D-5; D-4 (a) scope to intraday | EJ-03, section 7.1, section 8.1 |
| IS-121 | `docs/audit/orphan_adoption_22jul2026.md` L9-28 | the account system-only; the policy "inverted" (identifier not reproduced) | AM-03, AR-10, section 7.1 |
| IS-122 | `docs/audit/integrity_audit_2026.md` L2693-2813 | IA-P8-01 to IA-P8-05; M-SC1; the open question on EVF | EJ-03, EJ-05, EJ-06, EJ-10, section 8.1 |
| IS-123 | `docs/SYSTEM_MAP.md` L89-92 | M-O5, B1, F1 | EQ-05, EQ-07, EQ-09, EQ-11, EQ-20, EQ-28, EQ-35, EQ-44, EQ-45, section 6.1 |
| IS-124 | same, L1885-1897 | the stuck-EXITING design | AR-30, EJ-14, EQ-15, section 7.1 |
| IS-125 | same, L2060-2065 | P1 shadow; retirement of EVF and RPL | EJ-01, EJ-06, section 8.1 |
| IS-126 | `docs/audit/MIS_SQUAREOFF_REJECTION_IDEA_10-Sep-2026.md` L113-118 | Block A: protected MARKET | AM-01, AM-05, section 5.1 |

### 2.6 Operator documents (HISTORICAL)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-130 | `docs/03_daily_operations_runbook.md` L75-104 | the EOD table; "EOD VERIFIED"; P&L within Rs 5 | AR-04, EJ-05, EJ-07, EJ-08, EJ-09, EJ-14, section 5.1, section 6.1, section 8.1 |
| IS-131 | same, L184-195 | restart after 15:15: exit 4 "the COMMON case" | EJ-10, EQ-23, section 8.1 |
| IS-132 | `docs/RUNBOOK.md` L140 | the 15:15 kill "auto-clears on restart" | EJ-10, section 8.1 |
| IS-133 | `docs/expected_alarms.md` L5, L17-59, L115-131, L262-275, L359-377, L441-460 | the 15:15 messages and the resume rule; delivery-blind reconciliation; alert texts; AD-2 and "alert debt" | AR-46, EJ-02, EJ-03, EJ-38, EQ-34, section 5.1, section 6.1, section 8.1 |

### 2.7 The paper-mode crash-test record (HISTORICAL; paper; outside the live-only scope)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-140 | `reports/crash_test/day6_ct159_final.md` L1-4, L21-25, L109-110, L116 | expected "Kill switch inactive at EOD (auto_resume)" | EJ-08, EQ-22, section 6.1, section 8.1 |

### 2.8 Broker pages (FACT (web, 21-Dec-2026))

| IS | Page | Subject (short) | Cited by |
|---|---|---|---|
| IS-150 | Zerodha support page on the MIS square-off time; Zerodha post of 26-Dec-2025 | 3:25 PM for equity | AM-04, AM-10, section 5.1, section 8.1 |
| IS-151 | forum.kite.trade thread, opening post 25-Mar-2026 and reply 27-Mar-2026 | market orders need a non-zero market protection from 1-Apr-2026 | AM-26, AR-16, EQ-08, section 5.1, section 6.1, section 7.1, section 8.1 |
| IS-152 | Kite Connect v3 "Portfolio" page; Zerodha support article on delivery | `net` and `day`; overnight equity moves to holdings | AR-44, EJ-03, section 8.1 |

### 2.9 Approved project records (cited by ID)

| IS | Records | Subject (short) | Cited by |
|---|---|---|---|
| IS-160 | Operational Workflows, workflow 7 | the approved end-of-day workflow (as a project record) | (searched; no record relies on it) |
| IS-161 | A11 AUDIT and record; OIR A11-03, A11-64 | the A12 handoffs; who follows A12's exits | section 7.1 |
| IS-162 | A02 K-14, K-21, L-02, L-06, V-09; A01's time contract | configuration and time handoffs | AM-29, section 5.1, section 7.1 |
| IS-163 | A04 MO-17; OIR A04-23 | the 15:15 force close | section 7.1 |
| IS-164 | A10 STUDY 6.2; D-48 B2 | the unwired in-flight recovery | AR-23, section 7.1 |
| IS-165 | A03, A04 and A09 AUDIT records cited by ID in part AR (for example A04 RD-05, RD-07, CG-08) | the owners' findings at the interface | section 7.1 |

### 2.10 Tests

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-170 | `tests/unit/test_closure_source_contract.py` L152-173 | the pin test's scan (read, not run) | AR-08 |

### 2.11 Code texts outside A12 at the interface

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-049 | `scripts/alert_watcher.py` L4-8 | the watcher relays sentinel files by e-mail | AR-21, section 7.1 |
| IS-180 | OP L773-800 | the fill-map rebuild after a restart (B.1) | EJ-11, section 8.1 |

### 2.12 Rows added in Revision 1 (all families; HISTORICAL unless the row is a project record)

Family by file: MIS, MBL, EOD, ORC, EVF are A12 code texts; MAIN, KS, OP, SS, SCH and the other `.py` and `.service` files are texts outside A12 at the interface; CRG is configuration; M22 and M25 are module instructions; LD is the locked decisions; `docs/` files are design, audit, incident or operator records; the test file is read, not run.

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-181 | MIS L549-557 | the rule for the legs that a pass may cancel | AM-03, section 5.1 |
| IS-182 | MIS L184-187 | an inconclusive pass must stay retryable | AM-07, section 5.1 |
| IS-183 | MIS L664-683, L846-847 | the check that accepts a leg that has already ended | AM-08, AM-15, EQ-27, section 5.1 |
| IS-184 | MIS L745-751 | PASS_2's fresh broker quantity | AM-24, section 5.1 |
| IS-185 | MIS L102-105, L1178, L1216-1220 | the verification step and its text | AM-14, EQ-27, section 5.1 |
| IS-186 | MIS L422-427 | `is_alive`: "must be visible to /health like the EOD one" | AM-13, section 5.1 |
| IS-187 | MBL L94 | "counted after the persist succeeded" | AM-11, section 5.1 |
| IS-188 | MAIN L3252-3254; `docs/SYSTEM_MAP.md` L1404-1405 | the blocklist's effect count and its use | AM-02, section 5.1 |
| IS-189 | LD L434-437 (`fail_fast_no_silent`) | no silent failure | AM-02, AR-51, section 5.1 |
| IS-190 | `alerts/mis_squareoff_notifier.py` L2-16, L138-146 | the MIS alert's delivery | AM-02, EQ-25, section 5.1 |
| IS-191 | ORC L120-134 | FIX-186: the classes of a failed cancel | AM-15, AR-19, section 5.1 |
| IS-192 | MIS L442-448, L608-652 | "A FAILURE IS NEVER FLAT" | AM-16, EQ-29, section 5.1 |
| IS-193 | `docs/v3/V3_STEP9_EXIT_ENGINE_GAPMAP.md` L5-30 | "retry + CRITICAL; never a silent orphan or a position left open past intended flat" | EQ-23, EQ-25, section 6.1 |
| IS-194 | `docs/decisions/ACTIONS_not_decisions.md` L63-68 | K1: the restart after a kill | EQ-23, section 6.1 |
| IS-195 | MAIN L2262-2264; KS L366-372; `deploy/systemd/trading-system.service` L30-31 | FIX-154: a same-day kill with an open trade stops the start | EQ-23, section 6.1 |
| IS-196 | EOD L1053-1069, L1096-1103 | Audit 5.2: the broker quantity; E.5: the filter on every fire | EQ-09, EQ-29, EQ-35, EQ-45, section 6.1 |
| IS-197 | MAIN L767, L787; EOD L866 | the daily-loss callback's texts; the daily summary | EQ-13, section 6.1 |
| IS-198 | EOD L576-582, L653-656 | FIX-182 on EXITING trades in the daily summary | EQ-15, EQ-25, section 6.1 |
| IS-199 | EOD L402-406, L947-958; SS L1140-1142 | Audit #6: cancel the resting legs first | EQ-27, EQ-33, section 6.1 |
| IS-200 | OP L403-404 | the 'EOD' leg in the order placer's fill map | EQ-17, section 6.1 |
| IS-201 | LD L255-261 (P2); LD L1557-1563 (EOD12) | special sessions; the EOD configuration keys | EQ-01, section 6.1 |
| IS-202 | KS L1522-1524 | FIX-190: the EXITING mark keeps a second flatten away | EQ-26, section 6.1 |
| IS-203 | `docs/audit/mo5_investigation_22jul2026.md` L94-99 | M-O5: a failed `fire_now` re-arms the 15:17 run | EQ-28, section 6.1 |
| IS-204 | M22 L87-91, L145-146, L168-172, L179, L246-252 | EOD's MARKET exits, no waiting; "One row per fire"; tests | EQ-05, EQ-36, section 6.1 |
| IS-205 | `docs/report_data_contract.md` L233-239 | what the daily report counts as closed | EQ-40, section 6.1 |
| IS-206 | ORC L1198-1202, L1614-1618 | FIX-148: the order of the exit-price sources | AR-04, section 7.1 |
| IS-207 | `docs/audit/check1_external_close_decision_27jul2026.md` L11-24, L125, L129-130; `docs/audit/check1_manual_mislabel_impact_27jul2026.md` L177-197 | "CLASSIFY": CHECK1's label (legacy attribution to Rama) | AR-05, section 7.1 |
| IS-208 | `docs/audit/check1_w8_design_26jul2026.md` L56-65; `docs/audit/check1_w8_build_order_26jul2026.md` L75-80 | the classifier's design and build order | AR-08, section 7.1 |
| IS-209 | ORC L1828-1831, L1893-1901, L1940-1942; `docs/SYSTEM_MAP.md` L1393 | the over-sell cover; the re-placement through G5b | AR-11, AR-27, AR-29, section 7.1 |
| IS-210 | ORC L2351-2389; `docs/SYSTEM_MAP.md` L1342 | CHECK4's docstring; M-O2 | AR-12, section 7.1 |
| IS-211 | ORC L2548-2554 | CHECK5's docstring (FIX-038) | AR-13, section 7.1 |
| IS-212 | `docs/audit/ledger3_design_registration_03aug2026.md` L146-166; `docs/audit/ledger3b_separability_step1_04aug2026.md` L73-77; `docs/audit/reconciler_product_filter_build_02aug2026.md` L387-413; `docs/audit/integrity_audit_2026.md` L1673-1690, L1829-1838; `docs/MASTER_PENDING_01-Aug-2026.md` L1656 | the reconciler's product blindness (ledger #3; IA-P5-02, IA-P5-09) | AR-10, AR-14, section 7.1 |
| IS-213 | ORC L342-346, L364-395, L3021-3026, L3118-3120 | state kept in memory by design; the emergency close's docstring | AR-15, EJ-11, section 7.1 |
| IS-214 | ORC L28-29, L3170 | the stop-limit order type (15-Jun) | AR-17, section 7.1 |
| IS-215 | `docs/audit/check1_product_skip_step1_05aug2026.md` L212-268, L294-302; `docs/audit/holdings_blind_readers_verdicts_04aug2026.md` L24-74 | CHECK1 on carried delivery; the readers that do not see holdings | AR-22, AR-44, section 7.1 |
| IS-216 | `docs/design/a1_e1_orphan_fix_design_02jul2026.md` L82, L99; `docs/SYSTEM_MAP.md` L1378 | the in-flight recovery's design | AR-23, section 7.1 |
| IS-217 | ORC L2963-2983 | CHECK9's naked confirmation | AR-25, AR-40, section 7.1 |
| IS-218 | M25 L133-146, L301-303 (RC8) | G3: the drift rule, its percentage and `soft_kill` | AR-42, section 7.1 |
| IS-219 | LD L2278-2286 (RC8) | G3: event and alert | AR-42, section 7.1 |
| IS-220 | `docs/decisions/11_absolute_kill_ladder.md` L166-172 | the capital-drift ladder; the allowance for human orders | AR-42, section 7.1 |
| IS-221 | ORC L744-754 | the cycle's exception route | AR-44, section 7.1 |
| IS-222 | ORC L2008-2026 | FIX-181: the kill flatten's price cap | AR-26, AR-28, section 7.1 |
| IS-223 | ORC L3175-3181, L3578-3580 | FIX-186 in G5b: no stop without a position | AR-27, section 7.1 |
| IS-224 | `orders/cnc_gtt_monitor.py` L13-14, L466-472 | the monitor on the sold CNC row | AR-29, section 7.1 |
| IS-225 | `docs/expected_alarms.md` L262-275; `docs/audit/integrity_audit_2026.md` L1774-1795, L2756-2768; `docs/audit/ledger_3a_9_5_step1_03aug2026.md` L318-333 | false naked and orphan warnings on delivery (IA-P5-06, IA-P8-04) | AR-46, section 7.1 |
| IS-226 | ORC L1686-1692, L1755-1759; OP L2427-2428 | a leg "left for retry" | AR-47, section 7.1 |
| IS-227 | ORC L1133-1136; `docs/audit/check1_deferral_26jul2026.md` L74-78 | CHECK1's deferral | AR-48, section 7.1 |
| IS-228 | ORC L3472-3490, L3509-3517, L3530-3533 | the duplicate-exit rule | AR-49, AR-52, section 7.1 |
| IS-229 | SCH L656-658; `ops_dashboard/backend/services/audit.py` L13 | `reconciliation_log.success` | AR-50, section 7.1 |
| IS-230 | ORC L466-469 | FIX-155: the guard's reason | AR-51, section 7.1 |
| IS-231 | ORC L3046-3051; `broker/position_helpers.py` L9-13; `docs/audit/rulings_1_2_verification_07aug2026.md` L175-199; `docs/audit/spandana_net_short_24jul2026.md` L50 | the over-sell guard; which position row counts (H5b) | AR-15, EQ-09, section 7.1 |
| IS-232 | `docs/MASTER_PENDING_01-Aug-2026.md` L371-389; SS L773-784; `signals/signal_processor.py` L841-847 | Ruling 2: one simultaneous open position per symbol (legacy attribution to Rama) | AR-01, section 6.1, section 7.1 |
| IS-233 | `docs/audit/rulings_1_2_verification_07aug2026.md` L180-181, L775-785; `docs/design/f6_delivery_exit_predicate_design_06aug2026.md` L60-64, L87; `tests/unit/test_ramcoind_dup_exit_fix.py` L358-389 | the negative CNC row on the day of a delivery sale | AR-01, AR-29, AR-44, section 7.1 |
| IS-234 | ORC L1846-1851, L1986-1991 | CHECK2's own-order test and protective-stop test | AR-46, section 7.1 |
| IS-235 | `docs/audit/full_system_audit_04july2026.md` L126; `docs/audit/wave7_triage_21jul2026.md` L68; `docs/audit/pending_reconciliation_14jul2026.md` L52; `docs/audit/wave7_reachability_recheck_22jul2026.md` L11-25 | M-O4: the reconciler's and EOD's exits at the same time | EQ-09 |
| IS-236 | EOD L1073-1077, L1606-1607 | FIX-015: only intraday products are squared off | EQ-09 |
| IS-237 | LD L220-224 (P1) | all times from `core/market_windows.py` | AR-42, section 7.1 |
| IS-238 | `docs/design/p1_eod_broker_sync_assessment_02jul2026.md` L84; `docs/audit/integrity_audit_2026.md` L1829-1838 | one position reading; its age | AR-51, section 7.1 |
| IS-240 | `docs/audit/w8_backfill_run_28jul2026.md` L3-8, L30-76 | the backfill's run record of 28-Jul-2026 | EJ-12, section 8.1 |
| IS-241 | EVF L34, L238-240; CRG L467-476; `docs/audit/integrity_audit_2026.md` L2799; `docs/audit/full_system_audit_04july2026.md` L162; `docs/audit/wave7_triage_21jul2026.md` L51 | EVF's exit code "so cron/monitoring catches it" (M-SC1) | EJ-15, section 8.1 |
| IS-242 | `docs/MASTER_PENDING_01-Aug-2026.md` L1857 | F1: the after-close checks | EJ-03, section 8.1 |
| IS-243 | `docs/ops/offmarket_deploy_plan_03jul2026.md` L216, L219; `docs/audit/ledger6_eod_verify_measurement_03aug2026.md` L52-77 | EBR's `mismatch` flag and its reading | EJ-06, section 8.1 |
| IS-244 | `docs/audit/ledger6_eod_verify_measurement_03aug2026.md` L11-50; `docs/MASTER_PENDING_01-Aug-2026.md` L1659 | EVF's PENDING by schedule | EJ-05, section 8.1 |
| IS-245 | `docs/expected_alarms.md` L24-59 | a restart after the 15:15 kill; `resume.sh` | EJ-08, EJ-10, section 8.1 |
| IS-246 | `docs/first_day_live_runbook.md` L113-115 | the first live day's close | EJ-07, section 8.1 |
| IS-247 | EOD L349-350 | the parked retest candidates are cleared | EQ-46 |

Read during the check of the AUDIT and relied on by no record (they only repeat what a listed row states): the crash-test scenarios numbered 044, 045, 073, 074, 106 and 109 (`docs/web_claude/07_crash_test/03_detailed_scenarios.md`; paper mode), `docs/audit/mc8_investigation_16jul2026.md`, `docs/audit/flip_push_plan_04aug2026.md` L252-268, `docs/CONFIG_GUIDE.md` L192-211, `orders/order_manager.py` L387-398 and the integrity audit's Phase 5 to 7 items on the reconciler that no record cites.

## 3. Conflicts between sources (IC)

| IC | Sources in conflict | Subject | Where recorded |
|---|---|---|---|
| IC-01 | the MIS docstring (LIMIT_THEN_MARKET) and the 03-Sep design's shared LIMIT against CFG L366-377 and the 10-Sep protected MARKET (IS-002, IS-118, IS-055, IS-126) | PASS_1's order type | AM-01 |
| IC-02 | CHECK2's "manages only system trades", EOD's sweep of system symbols only and the orphan note's "system-only account" against MIS squaring every MIS position and the IDEA record's operator position (IS-022, IS-019, IS-121, IS-116) | positions the system did not open | AM-03; AR-10; Q-01 |
| IC-03 | LD P1 (15:20) against CFG L47-57 and L58-89 (closing-auction stocks 15:10-15:12, all others 15:25) against the broker's page (3:25 PM for equity; closing-auction stocks not named there) (IS-092, IS-050, IS-051, IS-150). For ordinary stocks CFG and the broker's page agree | the broker's MIS square-off time | AM-10; Q-02 |
| IC-04 | M-3's unqualified IN_PROGRESS recovery against LD EOD3 and EOD9 (no fire after 15:30) (IS-016, IS-094, IS-096) | the restart recovery's time bound | EQ-03 |
| IC-05 | M-O5's re-arm on failure against EOD9's restart rule (IS-123, IS-073) | a restart after a failed `fire_now` | EQ-05 |
| IC-06 | CFG L49-53 (the reset "must NOT be moved earlier") against M-O5's mid-day `fire_now` (IS-050, IS-123) | the mid-day P&L reset | EQ-07 |
| IC-07 | M25 CHECK 2 (CRITICAL, soft kill, no adoption) against LD RC5 (b) (`CapitalDriftDetected`) against FIX-182 (log once) against the orphan note (policy inverted) (IS-076, IS-097, IS-022, IS-121) | CHECK2's reaction | AR-10; Q-01 |
| IC-08 | LD G5b and M25 RC7 ("last DB-known SL") against LD RC7 (`sl_initial`) (IS-091, IS-077, IS-098) | the recovery stop's level | AR-17; Q-04 |
| IC-09 | the daily runbook (exit 4 for every restart with a soft kill of the same day, and for a HARD_KILL of any date) and expected_alarms (only a same-day emergency kill needs `resume.sh`) against RUNBOOK (the 15:15 kill auto-clears on restart) and the code, which clears a scheduled kill of the same day only without an open trade and every kill of an earlier day (IS-131, IS-245, IS-132, IS-122) | a restart after 15:15 | EJ-10 |
| IC-10 | the runbook's Rs 5 against RPL's 10 and 100 against EVF's and CFG's 100 (IS-130, IS-036, IS-035, IS-057) | the P&L tolerance | EJ-07 |
| IC-11 | M25 CHECK 5 (CRITICAL, soft kill) against LD RC5 (e) (`CapitalDriftDetected`) (IS-076, IS-097) | CHECK5's reaction | AR-13 |
| IC-12 | M25 CHECK 6 (cancel a broker order with no local order) against LD RC5 (f) (a PENDING_FILL order absent from the open orders) (IS-076, IS-097) | what CHECK6 checks | AR-14 |
| IC-13 | M25 RC12 (abort the cycle on an adapter error) against LD RC11 and ORC's RC11 (skip that check, continue) (IS-078, IS-099, IS-020) | the cycle's error policy | AR-02 |
| IC-14 | EOD9 and M-3 (the recovery fires after a restart) against FIX-154 (a same-day kill with an open trade stops the start) (IS-073, IS-096, IS-016, IS-195) | a restart after a crash with an open trade | EQ-23 |
| IC-15 | LD EOD6 (the trade's `qty_filled`) against Audit 5.2 (the broker's quantity) (IS-095, IS-196) | the quantity of EOD's exit | EQ-09; EQ-35; EQ-45 |
| IC-16 | M22, LD EOD5 and EOD's docstring (MARKET at once, no waiting) against CFG L363-365 (aggressive LIMIT, then MARKET) (IS-204, IS-095, IS-013, IS-054) | the type of EOD's first exit | EQ-08; EQ-36 |
| IC-17 | FIX-182 (EXITING counts as closed) against SYSTEM_MAP and the schema (EXITING is transitional, the position may still be held) (IS-198, IS-124) | EXITING in the daily summary | EQ-15 |
| IC-18 | FIX-182's comment ("that we did not already exit") against its docstring on what the sweep covers (IS-019) | a symbol whose PASS 2 exit failed | EQ-18 |
| IC-19 | Audit #6 (exit although a cancel failed) against the MIS unit's rule (two exits in flight reverse a position) and EOD's own docstring (IS-199, IS-005, IS-013) | an exit beside a live leg | EQ-27 |
| IC-20 | ORC L861-863 (CHECK1 "would wrongly mark it CLOSED_MANUAL") against ORC L867 and the 05-Aug record (a missed skip is accepted) (IS-021, IS-215) | a carried delivery trade without an ACTIVE GTT row | AR-22 |
| IC-21 | M25 RC8 (`soft_kill`, a percentage) against LD RC8 (event and alert) and the code's wider band in session (IS-218, IS-219, IS-220) | G3's reaction and tolerance | AR-42; Q-05 |
| IC-22 | ORC L983-985 (CHECK9 runs before G5b) against the 03-Sep design's open question whether re-protection comes first (IS-217, IS-118) | stop first or exit first | AR-17; Q-04 |
| IC-23 | M22 EOD8 and EOD L26 (one row per fire) against LD EOD8 (one row per trading day) (IS-204, IS-013, IS-096) | the log row after a second fire on one day | EQ-05 |
| IC-24 | M22 EOD9 "Do NOT auto-fire on restart even if past 15:17" against its own edge case "DO fire" (IS-073) | the restart recovery | EQ-42 |
| IC-25 | the daily runbook ("Closes all open positions") against EOD6 and the 03-Aug alert texts (delivery is carried) (IS-130, IS-072, IS-133) | what 15:17 closes | EJ-08; EJ-40 |
| IC-26 | CHECK4's docstring and alert (the stop comes back) against LD RC7 (G5b places the stop only) and M25 (only the quantity changes) (IS-210, IS-098, IS-076) | the target after a partial close | AR-12 |
| IC-27 | EBR L291 (`mismatch` 1 when EVF was clean and EBR was not) against the deploy plan's reading (IS-243) | the meaning of the shadow flag | EJ-06 |
| IC-28 | Option 1 (MARGIN is NOT_CHECKED) against the P1 design's detection 2 (margin still used after the close) (IS-037, IS-119) | the margin check | EJ-06 |

Not recorded as a conflict: the exit price at CHECK1. The earlier rule (the entry price as proxy) was replaced by FIX-148 with its reason stated in the code (IS-206), so no two standing sources disagree.

## 4. Rama's recorded intent

- Project records: rule 9 of the project instructions (live-only: no paper mode, no Paper/Live parity steps), which places the paper-mode crash-test record (IS-140) outside the scope; D-61 and D-62 (method only); OIR A11-03 (who follows exits placed by A12: OPEN FOR RAMA, carried). No project record states Rama's intent on the A12 behaviours audited here.
- Legacy attributions to Rama (HISTORICAL; not project decision records): CFG L58-89 ("Rama's stated objective"), CFG L366-377 ("Chosen by Rama 10-Sep-2026"), ORC L1800-1809 ("Per Rama's decision"), BF L4-6 ("it is Rama's decision") and the backfill's run record (the answer of 27-Jul-2026, option (a), IS-240), the redesign's "Rama's five requirements" (IS-120), the orphan note's system-only account (IS-121), the answer "CLASSIFY" of 27-Jul-2026 on CHECK1's label (IS-207), Ruling 2 of 07-Aug-2026 (one simultaneous open position per symbol, IS-232), the ruling that CHECK1 stays unchanged at the change to delivery trading (`docs/audit/flip_push_plan_04aug2026.md` L222-268), the ruling "persist BROKER TRUTH ONLY" on `orders.qty_filled` (`docs/MASTER_PENDING_01-Aug-2026.md` L955), the kill rules of 30-Jul-2026 (`docs/audit/q4_hard_kill_delivery_decision_30jul2026.md` L25-61, L245: a delivery position survives a HARD_KILL; an unknown product is flattened with a CRITICAL), the allowance for human orders in G3 (IS-220), CFG L178 (the blocklist stays in shadow), KS L318 (every kill of an earlier day is cleared) and the alert texts of 03-Aug-2026 (IS-133). Where these conflict (IC-02, IC-07), the AUDIT raises questions for Rama (AUDIT section 11) and chooses none.

## 5. Coverage of the Document 04 section 5.1 families

| Family | Sources | Parts that used it |
|---|---|---|
| Code docstrings and comments | IS-001 to IS-048; in 2.12 the rows of MIS, MBL, EOD, ORC and EVF | AM, EQ, AR, EJ |
| Configuration and the cron registry | IS-050 to IS-062 | AM, EQ, AR, EJ |
| Environment variables (by name only) | read in the code: `TRADING_MODE` (EBR L344, EVF L204, RPL L311, RP L352; default "live"; the paper branch is outside the scope), the generic `ZERODHA_API_KEY` and `ZERODHA_ACCESS_TOKEN` (RPL L99-100, RP L131-132) and the per-account variable that the account registry names (RP L109; the registry not opened); their intent texts are IS-033 and IS-119 | EJ (EJ-01, EJ-02) |
| Function and variable names; log and alert texts | read with the code texts of section 2.1 and the configuration keys of section 2.2 (for example the key name `auto_resume_kill_switch` in IS-054 and the alert and log texts of IS-006, IS-028, IS-030 and IS-033) | AM, EQ, AR, EJ |
| Module instructions | IS-070 to IS-080, IS-204, IS-218 | EQ, AR, EJ |
| Locked decisions | IS-090 to IS-100, IS-189, IS-201, IS-219, IS-237 | AM, EQ, AR, EJ |
| Design, audit and incident records | IS-110 to IS-126; in 2.12 the `docs/` rows | AM, EQ, AR, EJ |
| Operator documents | IS-130 to IS-133, IS-245, IS-246 | EQ, AR, EJ |
| Crash-test records (paper; HISTORICAL) | IS-140 | EQ, EJ |
| Broker pages | IS-150 to IS-152 | AM, EQ, AR, EJ |
| Approved project records | IS-160 to IS-165 | all parts and section 4 |
| Tests | IS-170, IS-233 (part) | AR |
| Code texts outside A12 | IS-049, IS-180; in 2.12 the rows of MAIN, KS, OP, SS, SCH and the other files | AM, EQ, AR, EJ |
| Rama's stated intent | section 4 | all parts |
