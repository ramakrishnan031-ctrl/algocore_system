# A13 evidence: intended-behaviour sources for the A13 AUDIT

**Status:** APPROVED — the intent-sources evidence file of the A13 AUDIT (Document 04, section 4, step 6; D-65, M3), Revision 1, approved by Rama on 2026-12-23 with the A13 topic package (Decision Register, D-66). Checked by an independent helper and corrected (AUDIT, section 13.2); passed by ChatGPT's step-7 review (23-Dec-2026).
**Date:** 2026-12-22
**Revision history:** First version, 22-Dec-2026: written by Claude with the AUDIT (223 rows, 19 conflicts). Revision 1, 23-Dec-2026, after the independent check (AUDIT, section 13.2): 34 rows added (IS-244 to IS-278, IS-259 not used), the conflicts IC-20 and IC-21 added, lines, quotations and subjects of earlier rows and conflicts corrected, section 4 completed. Approved by Rama on 2026-12-23 with the A13 topic package (Decision Register, D-66): status marked APPROVED; content unchanged.
**Purpose and scope:** The inventory of the admitted sources that state or imply the intended behaviour of A13's kill switch, breakers, flatten, halt, resume and recovery code, as the AUDIT found and cited them; the conflicts between those sources, side by side, none chosen; and Rama's recorded intent on A13 behaviour.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (written `970aabf3`), read from the local read-only clone with grep, sed and read-only `git` commands; Claude excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` from every search and opened none of them (D-07; for the helpers see the AUDIT, section 13.2); nothing in the clone was written, run, imported, tested or installed; no broker, scanner, webhook or other endpoint was contacted and no web page was read. Project records: algocore_system `main` at `42ea5a156b01ee3ff134f3d846686187193662d3` (written `42ea5a15`), read only.
**Related documents:** the A13 STUDY (`A13_STUDY_2026-12-22.md`) and its five evidence files, cited for what they record, never as intent; `A13_AUDIT_2026-12-22.md`, which cites these rows as IS-nnn and IC-nn.

## 1. Scope and method

- One IS number stands for one passage, or a group of near passages of one file, with one subject. Numbers have gaps between the families. Line numbers are at `970aabf3`; a path that begins with `NEW:` is a file of algocore_system at `42ea5a15`.
- Every legacy source is HISTORICAL as a source of intent: it says what someone intended at the time. A comment or docstring describes intent; the code itself is the actual behaviour. A sentence that a legacy file attributes to Rama is a HISTORICAL legacy attribution, not a decision of this project (section 4).
- Quoted words stand in the named file at the named lines. A script compared every row with those lines (257 rows, no difference left). In quotations the signs ₹, ≥, ⇒, arrows and long dashes can be written Rs, >=, =>, -> and --, and markup is left out. A Word file has no line numbers: "par." counts its paragraphs from 0, empty ones included.
- "Cited by" lists the AUDIT records and sections that name the row; a script filled it.
- Short names are those of the AUDIT, section 1.7. No account identifier, server address or machine path is reproduced: where a cited document contains one, the row says only what the passage is about.

## 2. Sources by family

### 2.1 The texts in A13's own three files (docstrings, comments, alert and log texts)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-001 | KS L5-7 | three modes: SOFT_KILL "block new entries, allow exits", HARD_KILL "block ALL orders, attempt broker cancellation"; "Last-mile gate per Project Rule 13" | KE-01, KE-07, KE-33, IC-02 |
| IS-002 | KS L11-12, L510-517 | KS1 and the `is_active` text: "exit" is "True only for HARD_KILL (soft_kill allows exits)" | KE-01, IC-02 |
| IS-003 | KS L12-16, L1004-1009, L1043-1047 | KS2, KS3: the state is persisted "for restart recovery"; a start keeps the kill; "Operator must call resume() to clear" | KE-06, RV-06, KE-31, IC-04 |
| IS-004 | KS L27-28, L791-797, L882-883 | KS7: "api_failure_threshold consecutive failures trigger soft_kill()"; `record_success` resets the counter "on any successful API call" | KE-04 |
| IS-005 | KS L29-31 | KS8: `KillSwitchActivated` "on every state change including resume()" | KE-17 |
| IS-006 | KS L32-34, L563-572 | KS9: persist before the memory; "If persist fails, abort: no state change, no event"; a second soft kill is a no-op, one under a HARD_KILL is ignored | KE-03, KE-05, BK-08, KE-32, KE-34 |
| IS-007 | KS L35-36, L40 | KS10 `get_kill_info` "for startup_checks / --status flag"; KS12 "is_active() depends ONLY on current state" | KE-48 |
| IS-008 | KS L41-54, L56-62 | KS13 and "What This Module Does NOT Do": no restart after a halt ("manual resume() only"), "Does not send Telegram alerts"; the note of 22-Jul-2026 that marks the flatten texts as superseded | KE-02, BK-07, IC-04, IC-05 |
| IS-009 | KS L81-98 | the retry limit of 2 hours, "escalate (instead of looping forever ...)"; one set of live trade statuses and one of final order statuses | KE-08, BK-05, KE-43, IC-03 |
| IS-010 | KS L119-125, L139-141, L366-376, L384-407 | the two scheduled reasons may be cleared at a start without open positions; every other kill is an emergency kill: "they require manual --resume"; "HARD_KILL is never auto-cleared" | RV-02, RV-32, IC-04, IC-08 |
| IS-011 | KS L144-168, L604-633, L645-683 | the alert of a soft kill: CRITICAL, "so a trading halt reaches the operator via the notifier's CRITICAL email-fallback path"; the two scheduled kills route "at WARNING instead"; the body "Intraday positions: managed to SL/TGT/EOD" is wrong for a missing exit, which gets its own text; delivery "is carried by design" | KE-45, IC-05 |
| IS-012 | KS L286, L301-310 | the memory is "authoritative after construction"; the flatten's own lock must not delay `is_active()` | KE-38, KE-48 |
| IS-013 | KS L315-329 | `clear_stale_state`: "HEADLESS GUARANTEE (Rama's 2026-06-20 decision)": every kill of an earlier day is cleared, HARD_KILL included; "the safety net shifts from "block startup" to the EOD report's analysis of what was cleared"; the event row gives that report its data; a kill of the same day stays | KE-17, BK-02, BK-03, RV-01, RV-15, IC-01, IC-04, IC-19 |
| IS-014 | KS L693-720, L738-742 | `hard_kill`: the state is set before it returns; the flatten is asynchronous; one worker; "the running loop already re-derives from broker truth on every retry, so it covers late-appearing positions"; the WARNING "re-running cancellation" | KE-09, KE-38, IC-16 |
| IS-015 | KS L756-767 | `resume`: "Manual operator action only"; a name is "required for audit trail" | KE-02, KE-17, IC-04 |
| IS-016 | KS L798-824, L828-843 | FIX-185 and FIX-191: only connectivity errors count; an authentication error or a business refusal must not trip this breaker | KE-35, KE-46, BK-43, IC-06 |
| IS-017 | KS L852-879 | M-C4: count and decide inside the lock, trip outside it, so that no network call holds up the last order check | KE-36 |
| IS-018 | KS L887-897 | the IP alert: one an hour, "an alert, not a halt"; entries recover by themselves once the address is allowed | KE-46 |
| IS-019 | KS L941-960 | the time of the kill's write is measured; the write stays inside the lock "ON PURPOSE (a failed write must not leave a believed-active kill unrecorded)" | KE-05, BK-08, KE-32, KE-37 |
| IS-020 | KS L1075-1108 | `_run_cancel`: "failed trades are retried infinitely"; "during HARD_KILL the system MUST NOT give up on flattening"; MARKET orders | KE-08, KE-10, BK-05, RV-06, IC-03, IC-20 |
| IS-021 | KS L1152-1161, L1189-1192, L1203-1222, L1230-1236 | the self-exit must ask whether a flatten runs; the worker is not a daemon; without a thread the flatten runs on the caller's thread, because "an unflattened book is far worse than a blocked caller"; the state always ends in COMPLETE | KE-05, RV-05, KE-38, RV-41 |
| IS-022 | KS L1169-1186 | one worker at a time, because the running one "already picks up anything that appeared after it started" | KE-09, KE-38, IC-16 |
| IS-023 | KS L1239-1256 | the closing lines: "UNEXITED trade(s) ... MANUAL INTERVENTION REQUIRED", "attempted position(s) flat", "worker CRASHED" | KE-08 |
| IS-024 | KS L1260-1273 | `drain_flatten`: "Called by main._shutdown before tearing anything down"; an outside stop gets a limited time only | RV-05, RV-40 |
| IS-025 | KS L1308-1332 | "the kill switch must always err toward flattening, never toward leaving a position open"; an exit on a flat position would open a new one | KE-05, KE-11, KE-13, IC-02 |
| IS-026 | KS L278-281, L1369-1376 | FIX-181: exits are LIMIT orders at the last price less or plus the buffer, "so they fill but cap worst-case slippage", else MARKET | KE-16, IC-03 |
| IS-027 | KS L1395-1407, L1439-1452 | a position without a known product: "FLATTEN + CRITICAL -- never soften, never silently spare"; a cover order that cannot be closed must reach the operator | KE-15, KE-40, KE-41 |
| IS-028 | KS L293-295, L1479-1483, L1522-1535 | an exit that failed for the whole limit is escalated by Telegram, once in 5 minutes per trade, "so we do not spam the channel every retry cycle"; the EXITING mark keeps a second flatten from selling twice | KE-10, KE-11, KE-18, KE-43 |
| IS-029 | KS L1599-1601, L1855-1857 | FIX-190 (Bug E): cancel the resting stop and target "BEFORE flattening, so they don't survive as orphans that later re-fire into a naked position" | KE-10, KE-11 |
| IS-030 | KS L1671-1684 | the exit loop: "after all trades are flat (or the retry deadline is hit ...)" | KE-10 |
| IS-031 | KS L1712-1716, L1726-1728, L1911-1916 | FIX-181 LAYER A: "A HARD_KILL must leave NO live broker position, even one with no matching local ... trade -- e.g. an entry LIMIT that filled during/after the kill" | KE-08, KE-12 |
| IS-032 | KS L1741-1760, L1923-1937 | the delivery rule Q4: "no live INTRADAY position"; a delivery trade survives a HARD_KILL | KE-10, KE-39, IC-10 |
| IS-033 | KS L1762-1772, L1938-1968 | a cover order is closed only by the cancel of its bracket, never by a reverse order | KE-40, section 4 |
| IS-034 | KS L1860-1866, L2081-2094 | FIX-190 (Bug A) and H-4: side and quantity come from the broker's position at every try; on a read error the intended exit is sent | KE-13, KE-42 |
| IS-035 | RSH L4-14, L25-36 | the script: stop, clear, start under the service manager; "Use this instead of a standalone `main.py --resume`"; plain for a SOFT_KILL, `--force` "also clears HARD_KILL (emergency)"; "fix the root cause FIRST ... otherwise it re-trips"; a refused clear: "NOT starting the service" | RV-03, RV-08, RV-09, RV-36, RV-37, IC-13 |
| IS-036 | CKS L5-21, L65-72, L78-79 | the clear without the trading loop; `--dry-run`: "report current state, do NOT clear"; `--force`: "confirm root cause first"; the next step it prints is a start of the service "or use deploy/resume.sh" | RV-03, RV-36, RV-45 |

### 2.2 The callbacks and the halt, start and stop steps (MAIN `main.py`, SU `utils/startup_checks.py`)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-037 | MAIN L11-20, L184-191 | exit codes: 1 "TradingSystemError", 4 "HALT scenario without --resume"; the default mode is paper; `--resume`: "Clear HARD_KILL/SOFT_KILL and allow startup from HALT scenario" | RV-03, RV-07, RV-30, IC-11 |
| IS-038 | MAIN L167-172, L657-672 | FIX-062: an authentication failure marks the token for invalidation "at shutdown"; the failure callback raises a soft kill and a message | BK-39 |
| IS-039 | MAIN L688-701 | the 15:15 callback: "soft_kill, EOD squareoff handles positions" | BK-31 |
| IS-040 | MAIN L727-737 | "circuit breaker hard_kill on 3 consecutive API failures" | BK-01, BK-02, BK-30 |
| IS-041 | MAIN L762-773 | the daily-loss order: message, `fire_now` ("cancels pending entries + market-closes all positions"), then "SOFT_KILL (not HARD_KILL -- positions are being closed)" | BK-02, RV-13, BK-32 |
| IS-042 | MAIN L1060-1077, L1244-1262, L1628-1655 | the self-exit waits for a running flatten; an outside stop drains it first, 15 seconds, then "POSITIONS MAY REMAIN OPEN AT THE BROKER"; "Draining last would pull the DB out from under a live flatten" | RV-05, RV-40, RV-41 |
| IS-043 | MAIN L1079-1086 | why the self-exit no longer waits for a delivery position (Rama, 25-Aug-2026): no start on the next day, "the 15:15 SOFT_KILL never auto-cleared", no entries "IN BOTH BOOKS" | RV-41, section 4 |
| IS-044 | MAIN L2257-2265 | the two clears at the start: "if the trigger was legitimate, startup reconciliation will re-trigger it within seconds"; "Emergency kills still require manual --resume" | RV-01, RV-02, RV-31, RV-34, RV-46 |
| IS-045 | MAIN L2283-2292 | HALT: "kill switch active; use --resume to clear"; with the flag a clear and a CRITICAL line | RV-30 |
| IS-046 | MAIN L3848-3852 | the drift handler: "Only fund_manager-sourced events trigger kill_switch escalation" | IC-07 |
| IS-047 | MAIN L3869-3880, L3895-3900 | the first reconciliation must run before any signal; "Kill switch active after startup reconciliation -- aborting", exit 1 | RV-04, RV-35, RV-46 |
| IS-048 | MAIN L4007-4028, L4122-4128 | the rule of 27-Jul-2026: "Halting does not prevent the bad outcome; it ENLARGES it"; "fail-fast when the failing condition can only arise from a DELIBERATE ACT; degrade-and-alarm when the ENVIRONMENT can cause it"; a start with `--resume` "is never auto-stopped" | RV-07, RV-41, IC-15 |
| IS-049 | SU L217-219, L242, L262 | "HARD_KILL -> always HALT"; "SOFT_KILL -- check if condition has cleared"; no session row: COLD | RV-01, IC-01 |

### 2.3 Configuration (CFG `config/system_config.yaml`; other files by path)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-050 | CFG L183-190 | the clock tiers: 30 seconds "fire on_critical_skew -> soft_kill"; the probe every 60 seconds | BK-40 |
| IS-051 | CFG L206 | `emergency_exit_buffer_pct` 0.01: "emergency/kill exits use marketable LIMIT ... so they fill but cap worst-case slippage" | KE-16, IC-03 |
| IS-052 | CFG L309-317 | the daily limit of delivery is a check before an entry only; "The post-close portfolio circuit breaker in fund_manager stays GLOBAL"; `max_consecutive_losses` 4: "halt after N consecutive losses"; `daily_loss_limit_pct` 0.03: "SOLE daily-loss authority" | BK-12, BK-32, BK-44, IC-18, IC-21 |
| IS-053 | CFG L355-357 | `api_failure_threshold` 3: "consecutive API failures before auto soft_kill"; `enable_auto_trip` | KE-04, BK-30 |
| IS-054 | CFG L362 | `auto_resume_kill_switch` true: "if true, resume SOFT_KILL after EOD fire completes" | BK-09 |
| IS-055 | CFG L726-730 | the drift steps Rs 250, 1,000 and 2,500 and `consecutive_cycles_before_escalate` 3 | BK-33 |
| IS-056 | CFG L732-736 | the strategy pause: loss above 2.0 times the average daily loss, not after 12:00, 10 days | BK-44 |
| IS-057 | CFG L738-741 | `partial_fill_timeout_minutes` 5: "cancel stuck PARTIAL-fill entry orders after this many minutes"; `force_close_time` 15:15: "force-cancel all pending entries + close all positions at this IST time"; `max_api_failures` 3: "consecutive broker API errors before HARD_KILL" | BK-01, BK-30, BK-31 |
| IS-058 | CFG L743-744 | `live_feed.max_reconnect_attempts` 10: "after this many consecutive failures, trigger SOFT_KILL" | BK-09, BK-11, BK-39 |
| IS-059 | `config/broker_limits.yaml` L5, L25-29 | "On 429 from broker, apply backoff_sequence_sec then soft_kill (G7)"; "4th step is soft_kill -- handled in code, not here" | BK-09 |
| IS-060 | `config/expected_managers.yaml` L31-37, L275-295 | the 15:15 kill gives at least one kill per trading day; the hard routes for a failed commit and for drift are expected to stay silent | BK-10 |
| IS-061 | `docs/foundation_engineering_rules.md` L31-38, L66-69 | "Zero Hardcoding": no settings in the code; "System behavior must be fully controlled via configuration" | BK-05 |
| IS-062 | `docs/foundation_engineering_rules.md` L43-53 | logs: "No silent failures." | BK-08 |
| IS-243 | `config/expected_managers.yaml` L31-37 | the counter of kills: "count ONLY SOFT_KILL/HARD_KILL states (clears excluded)"; "15:15 circuit-breaker guarantees >=1 per trading day" | KE-49 |

### 2.4 Module instructions (`docs/web_claude/01_module_instructions/`; HISTORICAL build texts)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-070 | M18 L5-9, L13-21 | the kill switch is "the system-wide STOP button"; HARD_KILL "block ALL orders + attempt to cancel open broker orders"; `is_active` "used by every order dispatch" | KE-01, IC-02, IC-20 |
| IS-071 | M18 L23-33 | KS2, KS3: "DO NOT overwrite with INACTIVE on startup. Manual operator must call resume() to clear. Old bug: startup re-init overwrote operator's manual halt" | KE-06, RV-11, KE-31, IC-04 |
| IS-072 | M18 L35-42 | KS4: one lock that the same thread may take again | KE-36 |
| IS-073 | M18 L62-79 | KS6: a second soft kill "is no-op", one under a HARD_KILL "ignored"; `hard_kill` "MUST attempt to cancel all known open orders", failed cancels give a CRITICAL alert; a second `hard_kill` "re-runs cancellation attempt (in case orders re-appeared)" | KE-03, KE-07, KE-09, KE-34, IC-16, IC-20 |
| IS-074 | M18 L81-96 | `resume`: "Manual operator action", refused when INACTIVE; the counter: "Counter resets on any successful API call" | KE-02, KE-04, RV-44 |
| IS-075 | M18 L100-120 | KS8 the event "on every state change", `resume` included; KS9 the row | KE-17 |
| IS-076 | M18 L122-138 | KS10 the state for `--status`; KS12 no time-based logic; KS13: no restart after a halt ("manual resume() only"), "Telegram alerts (logger CRITICAL fires alerter elsewhere)" | BK-07, IC-04, IC-05, IC-20 |
| IS-077 | M18 L166-184 | the tests it asks for: `resume` from either kill, the counter reset, no change of state when the write fails | KE-02, KE-04 |
| IS-078 | `docs/web_claude/01_module_instructions/module_14_order_monitor.txt` L87-92, L162 | an authentication error stops the monitor thread; "3 consecutive cycles with auth error -> call on_critical_failure callback" | BK-06 |
| IS-079 | `docs/web_claude/01_module_instructions/module_15_fund_manager.txt` L131-139, `docs/web_claude/01_module_instructions/module_34_main.txt` L109-114 | capital sums off by more than 0.01: "This is CRITICAL severity. Fires on_critical_failure callback before raising"; the main module gives the fund manager this callback, "on_critical_failure=_on_critical_failure_cb" | BK-07, BK-34 |
| IS-080 | `docs/web_claude/01_module_instructions/module_17_risk_engine.txt` L53, L58, L108-116, L124-128 | the kill is the first check of the risk engine, "defense in depth, not duplication"; the losing streak is check 6 of the same list (RE10), a refusal, no kill | KE-30, BK-44 |
| IS-081 | `docs/web_claude/01_module_instructions/module_19_webhook_receiver.txt` L54, L212-213 | 403 while a kill is active, soft or hard | KE-30 |
| IS-082 | `docs/web_claude/01_module_instructions/module_20_signal_processor.txt` L66, L173-176 | the entry question at the start; a kill during the work is found "at next pre-flight on next signal"; "record_api_failure called on any BrokerError caught" | KE-30, IC-06 |
| IS-083 | `docs/web_claude/01_module_instructions/module_21_order_placer.txt` L45-53 | OP4: the last kill check "IMMEDIATELY before adapter.place_order() call" | KE-30, IC-02 |
| IS-084 | `docs/web_claude/01_module_instructions/module_22_eod_squareoff.txt` L128-133, L159-161, L195-199 | the end of day sets its own soft kill and clears only that one; "Don't auto-resume if operator had triggered hard_kill"; `fire_now` for an "operator emergency shutdown" | KE-02, BK-04, IC-04, IC-09 |
| IS-085 | `docs/web_claude/01_module_instructions/module_25_order_reconciler.txt` L77-83, L98-112, L114-117, L131, L143-144, L180-186 | a soft kill for an unknown position, a position that grew, an orphan order that cannot be cancelled, a stop that cannot be placed, capital drift; authentication: after 3 cycles in a row "trigger soft_kill via kill_switch.record_api_failure"; "Do NOT halt system for transient errors" | BK-37, BK-42 |
| IS-086 | `docs/web_claude/01_module_instructions/module_26_live_feed_candle_store.txt` L45-47, L60, L70-76 | the failure callback after the last reconnect attempt and for a gap above 10 minutes; a full queue only drops its oldest tick, with a WARNING | BK-11, BK-39 |
| IS-087 | `docs/web_claude/01_module_instructions/module_32_smart_tgt_manager.txt` L122-124 | three failed changes of one trade's stop: CRITICAL and the failure callback | BK-39 |
| IS-088 | `docs/web_claude/01_module_instructions/module_33_startup_checks.txt` L58-77 | SC4: HARD_KILL gives HALT, "NO auto-recovery"; a SOFT_KILL asks whether its condition still applies: HALT, or WARM; only then the date | RV-01, RV-07, RV-30, IC-01, IC-11, IC-15 |
| IS-089 | `docs/web_claude/01_module_instructions/module_34_main.txt` L24, L71-75, L229-235, L338-346 | `--resume` "clears HARD_KILL, allows startup"; HALT without it: exit 4; an active kill after the first reconciliation: "log CRITICAL, exit 1"; both failure callbacks: soft kill and a CRITICAL message | BK-01, RV-03, RV-04, BK-38, RV-30, RV-35, IC-11 |

### 2.5 Locked decisions (LD `docs/locked_decisions.yaml`) and the design specification (DS `docs/v2_design_spec.md`); HISTORICAL design records

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-090 | LD G4 L80-83 | the clock: "Four-tier skew thresholds: <2s normal; 2-5s warn; 5-30s alert + continue trading; >30s halt" | BK-40 |
| IS-091 | LD G5a L91-94 | four start scenarios; "Halt restart (kill_switch fired)" | RV-30 |
| IS-092 | LD G5c L113-122 | "hard_kill ALWAYS requires manual --resume flag. soft_kill auto-resumes on next startup IF the original triggering condition has cleared"; "hard_kill is 'rules were broken' (manual review)" | KE-03, RV-01, RV-03, IC-01 |
| IS-093 | LD G7 L135-138 | "4-step backoff on 429: 1s/5s/30s/soft_kill"; "Soft_kill on persistent 429s catches systemic problems" | BK-09 |
| IS-094 | LD EV6 L590-607 | the event `KillSwitchActivated`: kind and reason | BK-02 |
| IS-095 | LD OP-LM1 L626-646 | the last kill check before the entry order: trade FAILED, reservation released, no broker call | KE-01, KE-30, IC-02 |
| IS-096 | LD EOD4 L1442-1456 | the end-of-day kill only when none is active; `resume` only when the setting is on and the routine set the kill itself; "Conditional resume avoids overriding an operator's deliberate kill" | KE-02, IC-04 |
| IS-097 | LD RC12 L2318-2327 | the reconciler: a soft kill after 3 cycles in a row with an authentication error | BK-01, BK-42 |
| IS-098 | DS L593-612 | the choice of the scenario: "HALT takes precedence -- never auto-start from a hard kill" | RV-01, RV-07 |
| IS-099 | DS L614-638 | after a halt: HARD_KILL needs `--resume`, else the reason is printed and the exit code is 1; SOFT_KILL "Auto-resume IF triggering condition has cleared", with a condition per cause ("Daily loss limit → check date is new day"; "Consecutive losses → reset counter on new day"; the capital check only by hand); a Telegram message for each kind; "always treat manual resume as crash recovery" | KE-17, RV-01, RV-13, BK-44, IC-01, IC-11 |
| IS-100 | DS L700, L766-770, L823-829 | HARD_KILL when the capital check fails or the drift is above 0.5 percent | BK-07, BK-33 |
| IS-101 | DS L704-705, L861-865 | the kill state is read at the start; the main loop ends under a HARD_KILL, goes on under a SOFT_KILL | IC-17 |

### 2.6 Decision records, dated investigation notes and the legacy audits (HISTORICAL)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-110 | `docs/decisions/11_absolute_kill_ladder.md` L21-38 | Rama, 28-Jul-2026: "I'll stick with existing amounts -- Rs 1,000 (soft kill) and Rs 2,500 (hard kill). Point 3 CLOSED." No change of code | BK-33, section 4 |
| IS-111 | `docs/decisions/11_absolute_kill_ladder.md` L50-69 | what each step does: SOFT "blocks new ENTRIES, ALLOWS EXITS"; HARD "blocks ALL orders and dispatches an async FLATTEN that cancels resting orders and exits OPEN/PARTIAL/PENDING_FILL trades" | KE-01, KE-07, KE-33, IC-02, IC-17, IC-20 |
| IS-112 | `docs/decisions/11_absolute_kill_ladder.md` L71-83 | same-day restart after an emergency kill: exit 4, "no exit management and no 15:15 / EOD squareoff"; every kill of an earlier day clears "regardless of type", "Rama's own earlier decision" | RV-01, RV-07, IC-01, IC-15 |
| IS-113 | `docs/decisions/11_absolute_kill_ladder.md` L85-99 | the three cycles are not a gate: "A single >= Rs 1,000 sample soft-kills; a single >= Rs 2,500 sample hard-kills"; the opening sync alone can never reach three | BK-33 |
| IS-114 | `docs/decisions/11_absolute_kill_ladder.md` L174-181 | the order of the steps is enforced when the configuration is loaded; "Only three sources can escalate at all" | BK-33, IC-07 |
| IS-115 | `docs/decisions/ACTIONS_not_decisions.md` L63-119 | K1: "EMERGENCY KILL + SAME-DAY RESTART => THE SERVICE DOES NOT COME BACK"; the class, not one cause; the behaviour stays open "after 4-Aug" | RV-07, RV-10, IC-12, IC-15 |
| IS-116 | `docs/decisions/ACTIONS_not_decisions.md` L121-143 | K2 the two drift events of Rs 10,000 that the ladder ignored; K3 a drift below Rs 250 is not visible | BK-10 |
| IS-117 | `docs/audit/q4_hard_kill_delivery_decision_30jul2026.md` L27-46 | Rama, 30-Jul-2026: "HARD_KILL flattens ONLY MIS/intraday. Delivery (CNC) positions SURVIVE HARD_KILL"; "Force-closing delivery must be a SEPARATE explicit action (DELIVERY_HARD_KILL / FORCE_EXIT_ALL), not part of normal HARD_KILL"; the new rule: "leaves no live INTRADAY position" | KE-07, KE-10, KE-22, BK-02, BK-04, RV-06, KE-39, IC-10, IC-20, section 4 |
| IS-118 | `docs/audit/q4_hard_kill_delivery_decision_30jul2026.md` L96-118, L206-219, L237-296, L349, `docs/MASTER_PENDING_30-Jul-2026.md` L69, L143 | the check that belongs to the rule Q4: a HARD_KILL "MUST VERIFY that every delivery holding carries a live protective GTT, and raise CRITICAL for any that does not", the quantity in both directions; status "DESIGNED", to ship "with or shortly after" the product filter; an unknown product: "keep flattening the unknown ... and raise a CRITICAL whenever the fallback path is taken" (Rama, 30-Jul-2026) | KE-15, KE-21, KE-41, section 4 |
| IS-119 | `docs/audit/mc8_async_hardkill_16jul2026.md` L24-44, L98-150 | the flatten left the caller's thread because it could "starve the fill/event pipeline for up to two hours"; the state is set first; one worker; COMPLETE in a `finally`; inline when no thread can start | KE-38, IC-16 |
| IS-120 | `docs/audit/mc8_async_hardkill_16jul2026.md` L152-168 | each write depends on the expected earlier status, so that the losing side of a race writes nothing | KE-44 |
| IS-121 | `docs/audit/mc8_async_hardkill_16jul2026.md` L170-210 | the self-exit must not read a running flatten as flat; the stop waits for the worker first; an outside stop waits 15 seconds and then writes a CRITICAL | RV-05, RV-40 |
| IS-122 | `docs/audit/f1_daily_loss_after_halt_21jul2026.md` L15-46, L64-76 | the daily-loss figure counts one date only; the reset at 15:17 is "a same-day, post-squareoff zeroing", not what separates the days: "HARMLESS" | BK-32 |
| IS-123 | `docs/audit/f2_dropped_and_halt_reality_25jul2026.md` L1-6, L39-69 | F2, the operator route for a kill, "DROPPED" (Rama, 25-Jul-2026); stopping the service is "THE ONLY HALT THAT WORKS TODAY"; what is lost with it | BK-04, RV-14, IC-09, section 4 |
| IS-124 | `docs/audit/f2_dropped_and_halt_reality_25jul2026.md` L73-122 | a write to the table halts nothing in the running process, because the memory decides | KE-48 |
| IS-125 | `docs/audit/mc4_killswitch_lock_16jul2026.md` L9-17, L40-46 | the lock of the last order check must not be held during a publish or a message; a failed message never undoes a kill | KE-36, BK-45 |
| IS-126 | `docs/audit/q9_batch2_killswitch_toctou_18jul2026.md` L60-69, L87-93, L125-140 | the last kill check stands "immediately before" the broker call; the exit question is true only under a HARD_KILL ("a soft kill must still allow exits"); the reservation is released after a late kill | KE-30 |
| IS-127 | `docs/audit/exit_rejection_hard_kill_forensics_22jul2026.md` L41-58, L117-150 | Rama, Decision 7, 22-Jul-2026: "the day-halt STAYS"; the kill after an exit that cannot be placed is an "anomaly circuit-breaker", after the emergency exit has run; a missing target alone raises no kill | KE-19, BK-36, BK-43, section 4 |
| IS-128 | `docs/audit/kill_drill_03aug2026.md` L49-69 | the mixed book of three products: intraday and unknown closed, delivery spared, each with its CRITICAL (9 of 9) | KE-39 |
| IS-129 | `docs/audit/kill_drill_03aug2026.md` L71-101, L127-145 | the red cell: one symbol held intraday (10) and as delivery (5): the first pass sold 15, "the extra 5 come out of the SPARED delivery holding"; "A card for the fix" is owed | KE-39 |
| IS-130 | `docs/audit/kill_persist_busy_timeout_25jul2026.md` L8-22, L82-110 | the kill's write may wait up to 30 seconds with the lock held; "Slow, not dangerous"; the shape "trades worst-case latency for atomicity, deliberately" | KE-05, KE-19, KE-37 |
| IS-131 | `docs/audit/liveness_alarm_17jul2026.md` L1, L50-102 | title: "trading-system can no longer die silently"; the liveness check: window 09:00 to 16:00, silent under an active kill because "parked ⇒ inactive is expected"; an unreadable kill state "cannot mute a real death" | RV-10, RV-11, IC-12 |
| IS-132 | `docs/audit/f2_surface_recheck_25jul2026.md` L19-24, L120-154 | a kill from outside must reach the live object; the clear at the next start "is the guarantee, chosen deliberately"; four options for a halt over the night, none chosen | RV-01, KE-48 |
| IS-133 | `docs/audit/integrity_audit_2026.md` L2410-2432 | IA-P7-01: "HARD_KILL's flatten claims an invariant it never verifies"; a resting exit counts as success until the reconciler's pass about 30 minutes later | KE-10 |
| IS-134 | `docs/audit/integrity_audit_2026.md` L2459-2480, L2539-2541 | IA-P7-03: the reconciler's protective orders mostly do not ask the kill; the open question whether they should | KE-01, KE-10, KE-11, IC-02 |
| IS-135 | `docs/audit/integrity_audit_2026.md` L2483-2495 | IA-P7-04: the setting `auto_resume_kill_switch` "is dead config" | KE-02, BK-09 |
| IS-136 | `docs/audit/integrity_audit_2026.md` L3228-3245 | IA-P10-03: an emergency HALT after 16:00 has no CRITICAL until 09:00; "a HUNG-but-active process has NO external detector at all" | RV-10, RV-38 |
| IS-137 | `docs/audit/audit_05jul2026.md` L573, L576, L583, L597, L610 | the clear of a HARD_KILL over the night is a decision of the operator, its backstops hold only for conditions that can be found again; an exception for HARD_KILL is proposed; after a daily-loss kill a clear and a restart "grants a fresh 3% budget the same day"; "No remote/API kill trigger"; the clear script and the evening script "write a DB row the running process never sees", and the evening kill "is then auto-cleared by next-boot `clear_stale_state` anyway (advisory only)" | BK-03, BK-04, RV-01, RV-13, IC-19 |
| IS-138 | `docs/audit/system_security_audit_02jul2026.md` L123-127 | the two clears are sound, "but has no reason-allowlist"; "else document that manual overnight halts do not survive the morning boot" | RV-01, RV-14 |
| IS-139 | `docs/audit/full_system_audit_04july2026.md` L178 | an unreadable time "makes a prior-day kill immortal (silent no-trade day)"; the scheduled clear "ignores EXITING trades" | KE-06, RV-02 |
| IS-140 | `docs/audit/ledger2e_design_03aug2026.md` L3-8, L15-20, L47-58, L64-75 | Rama, 03-Aug-2026: the oversell on a symbol held in two products does not hold the push but "IS a HARD GATE on the CARRY PILOT"; "NOT IMPLEMENTED, NOT AUTHORISED"; a careless filter would reopen the double sale of 19-Jun | KE-39, section 4 |
| IS-141 | `docs/SYSTEM_MAP.md` L195 | 16-Jul-2026: a planned pause by a SOFT_KILL of the operator with the service halted, "the designed halt-on-active-kill" | KE-19, RV-14, RV-16 |
| IS-142 | `docs/SYSTEM_MAP.md` L304 | locked, Rama, 02-Jul-2026: the dashboard gets "safe controls", among them "emergency halt" and "manual square-off" | BK-04, IC-09, section 4 |
| IS-143 | `docs/SYSTEM_MAP.md` L865, L878-885 | "no live halt/flatten API": a stop during the day needs stop, set the kill, start, HALT; "broker-truth before every manual intervention" | RV-14 |
| IS-144 | `docs/SYSTEM_MAP.md` L895-902 | why the watcher and systemd do not restart after exit 4; "Resume cleanly with `deploy/resume.sh`" | RV-09, RV-38 |
| IS-145 | `docs/MASTER_PENDING_01-Aug-2026.md` L604-614 | on an evening with an open delivery position a restart gives a HALT that only a clear by hand ends; without a start "clear_stale_state never runs" | RV-32 |
| IS-146 | `docs/MASTER_PENDING_01-Aug-2026.md` L879-905 | two steps of a start can raise a kill after the clears and before trading: the rebuild of the capital (hard kill, exit 3) and the reconciler's missing-stop check (soft kill) | RV-04 |
| IS-147 | `UNPUSHED_LEDGER.md` L2914-2930 | 01-Sep-2026: the control plane was "DESIGNED ON 17-Aug AND NEVER BUILT ON THE TRADING SIDE"; building it "is a separate decision" | BK-04, IC-09 |
| IS-148 | `docs/MASTER_PENDING_01-Aug-2026.md` L1999 | "F2 operator soft-kill -> DROPPED (Rama)": "a separate process writing the DB row HALTS NOTHING" | BK-04, IC-09, section 4 |
| IS-149 | `docs/SYSTEM_MAP.md` L1746-1763 | Rama, 20-Jun-2026: "EVERY prior-day kill auto-clears at next-day startup regardless of type (scheduled, emergency, HARD_KILL, loss-limit, System Manager EOD)"; the evening kill "is dated its RUN time ... so it clears as prior-day"; the analysis in the end-of-day report is "Task B, later" | BK-03, BK-10, RV-01, RV-15, RV-16, RV-31, RV-33, IC-19, section 4 |
| IS-199 | `docs/audit/ledger10_deployed_tree_check_03aug2026.md` L58-60 | the evening script "can trip tomorrow's SOFT_KILL" | BK-03, IC-19 |
| IS-236 | `docs/campaign_practices.md` L622-626 | the same: "can trip tomorrow's SOFT_KILL" | BK-03, IC-19 |
| IS-237 | `docs/CONFIG_GUIDE.md` L537-540 | the same: "can trip tomorrow's SOFT_KILL on a real violation" | BK-03, IC-19 |
| IS-238 | `docs/SYSTEM_MAP.md` L2038-2039 | the same: "Trips tomorrow's SOFT_KILL only on a real violation" | BK-03, IC-19 |
| IS-241 | `docs/audit/check1_w8_design_26jul2026.md` L56-65 | the closure sources: `OWN_KILL`, "kill-switch flatten / sweep", written by `kill_switch` | KE-20 |
| IS-242 | `docs/audit/check1_w8_build_order_26jul2026.md` L75-80 | one central finalizer; a manual close "needs the caller to disambiguate `OWN_KILL`" | KE-20 |
| IS-244 | `docs/audit/fix_sprint_21jul2026.md` L15-58, L146-151 | 21-Jul-2026: Rama asked to "soft-kill the system for the entire day", "a state the architecture cannot occupy"; a stored kill is "HALT-ON-STARTUP", exit 4; "running + entries blocked" is "unreachable by an operator"; the liveness check "treats a persisted `SOFT_KILL` as `OPERATOR_HALT` and stays silent"; item F2, "The operator soft-kill gap" | KE-19, BK-04, RV-07, RV-10, RV-16, IC-09, IC-12, section 4 |
| IS-245 | `docs/audit/morning_verify_16jul2026.md` L19-25, L53-62, L84-87 | 16-Jul-2026: Rama's decision "Soft-kill + flatten ACI", answered by "no live halt/flatten API"; the kill was then stored with the service stopped, and the start ended in HALT with exit 4; a system without a "running-but-soft-killed" state at a start | KE-19, BK-04, RV-14, RV-16, IC-09, section 4 |
| IS-246 | `docs/audit/f2_config_reload_investigation_24jul2026.md` L46-56, L67-69, L81, `docs/audit/c6_auth_collapse_25jul2026.md` L98 | F2 before the drop: 23 automatic clears, "no in-place mid-session clear has ever occurred"; the one row of the kill table keeps no history, and raised kills "are not written to `system_events` at all"; one row for each operator kill is proposed, not built; Rama's intent of a "config-controlled" mechanism; then "Option 2, Rama's choice", "an authenticated in-process operator trigger into the existing `KillSwitch`" | KE-17, KE-19, BK-04, RV-15, IC-09, section 4 |
| IS-247 | `docs/audit/locked_contract_staleness_sweep_22jul2026.md` L46-48, L80-88, L94-99 | 22-Jul-2026: a check of the module's rules KS1 to KS13 found KS5, KS11 and KS13 out of date and "KS1–KS4, KS6–KS10, KS12" "CURRENT (reason still holds — verified, no change)" | KE-04, KE-14, IC-04 |
| IS-248 | `docs/audit/STOP_PROCEDURE_06-Aug-2026.md` L117-120, L136-196 | both clears run at a start only; a process that is not stopped over the evening "opens in `SOFT_KILL`" on the next day: "no new entries all day"; the clear by date as seen in the log of 06-Aug-2026 | RV-41 |
| IS-249 | `docs/audit/ledger8b_check_vm_state_step1_02aug2026.md` L11-20, `scripts/check_vm_state.py` L4-21, `docs/MASTER_PENDING_01-Aug-2026.md` L936 | Rama's ruling R5(a), 02-Aug-2026 (the script dates it 03-Aug-2026): the raw reset of the stored kill is removed, because it changed nothing in a running service, went round the `--force` question and left no event; the "SANCTIONED PATH" is `resume.sh`, or the clear script on a PC | RV-43, section 4 |
| IS-250 | `docs/audit/ledger_3a_9_5_step1_03aug2026.md` L655-686, `docs/expected_alarms.md` L355-379, `tests/unit/test_kill_alerts_delivery_carveout.py` L126-140 | "RULED BY RAMA 03-Aug": the two 15:15 messages name the delivery exception instead of "all positions" | BK-02, KE-45, section 4 |
| IS-251 | `docs/audit/ledger_3a_9_5_step1_03aug2026.md` L549-642 | the steps for a capital difference: "The ladder is not deaf. It is never spoken to"; the one comparison with the broker's figure runs at 09:15; 33 comparisons, "No rung has ever fired" | BK-33 |
| IS-252 | `docs/gui_project/G0_BACKEND_INVESTIGATION_REPORT.md` L95-126, `ops_dashboard/docs/G3_0_CONTROL_PLANE_INVESTIGATION.md` L9-49, L128-145 | 02 and 03-Jul-2026: every trigger is automatic, no operator can raise a halt except by a raw write; the object in memory is "the SOLE authority while the process runs"; the clear script beside a running process: "DB = INACTIVE, trader memory = still killed"; the "Emergency Halt" that exists is the stop of the service | BK-04, RV-08, RV-14, KE-48, IC-09 |
| IS-253 | `docs/SYSTEM_MAP.md` L1431-1449 | 23-Jun-2026, FIX-191: only connectivity errors count; the alert of a soft kill becomes CRITICAL; "`hard_kill` has no notifier send" | BK-07, KE-35, KE-45 |
| IS-254 | `docs/SYSTEM_MAP.md` L82, `data/live_feed.py` L731-734, `docs/audit/integrity_audit_2026.md` L2500-2502 | 25-Jul-2026: the live feed is "DELIBERATELY DORMANT", "0 tokens, 0 ticks, ever"; with nothing subscribed a missing tick "is not an anomaly"; IA-P7-05 (b): the feed's kill "can halt entries on behalf of a feed nothing consumes" | BK-11 |
| IS-255 | `docs/design/sizing/sizing_thread_conclusions_06aug2026.md` L399-408 | 06-Aug-2026: Rama's requirement that "a max-loss halt should apply only to the affected pipeline", answered by "THE SEGMENT HALT IS A GATE, NOT A KILL": refuse new entries of one book, "keep the kill portfolio-wide"; the rest "OPEN — GOVERNANCE DEPENDENCY" | BK-12, IC-21, section 4 |
| IS-256 | `docs/audit/system_security_audit_02jul2026.md` L159, L173 | the kill's dependence on a writable database: "the primary safety cannot engage during a DB outage", with the suggestion of a halt kept in memory; a refused emergency exit raises a SOFT_KILL only, "worth escalation" | KE-05, BK-37 |
| IS-257 | `alerts/delivery.py` L3-6, L32-38, KS L1496-1507 | the alert delivery contract of 09-Aug-2026: "A trading safety action must NEVER depend on a notification succeeding"; "A notification failure must ALWAYS remain observable"; made first for the flatten's alert and one other | KE-18 |
| IS-258 | `docs/trading_system_project_specific_rules.md` L124-129 | Project Rule 13: the kill is asked again "immediately before any order dispatch" to the broker, "not just at signal entry"; `hard_kill()` "MUST attempt to cancel all known open broker orders" and verify it; "Uncancelable orders MUST trigger a critical alert" | KE-01, KE-07, KE-30, IC-02 |
| IS-276 | `docs/MASTER_PENDING_01-Aug-2026.md` L1660 | 04 and 05-Aug-2026, "Rama's target architecture: one command centre, TWO independent execution pipelines", which share among others "the kill switch's EXISTENCE"; unintended is "anything where one pipeline's activity changes the other's behaviour"; "THE DAILY-LOSS LIMIT IS GLOBAL AND IT IS THE CLEAREST VIOLATION": "a DELIVERY loss cancels pending INTRADAY entries, market-closes INTRADAY positions, and soft-kills the day" | BK-12, IC-21, section 4 |
| IS-277 | RE L45-52 | 22-Aug-2026 (RE18): the daily loss is checked per book before an entry; the "post-close portfolio circuit breaker stays global, because one account-wide realized P&L exists and there is no per-book attribution to split it with" | BK-12, IC-21 |
| IS-278 | `docs/design/sizing/delivery_config_surface_06aug2026.md` L78-83 | 06-Aug-2026: "Rama found a real gap": the limit is 3 percent of the whole capital, "a delivery loss soft-kills the intraday day" | IC-21, section 4 |

### 2.7 Operator documents (HISTORICAL)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-150 | `docs/03_daily_operations_runbook.md` L59-72 | "Kill switch activation: System auto-stops new trades"; SOFT_KILL "No new trades. Existing positions managed. Check reason."; HARD_KILL "All positions being closed. Verify in Zerodha."; "API failure (3 consecutive)" | BK-02, BK-09, IC-10 |
| IS-151 | `docs/03_daily_operations_runbook.md` L124, L140-172 | a kill of an earlier day clears at the next start, "every type, including HARD_KILL"; "Only a SAME-DAY kill needs clearing by hand"; the way is `deploy/resume.sh`; never by the database, never by a restart | RV-01, RV-03, RV-08, RV-09, RV-12, RV-33, RV-36, RV-43, IC-01, IC-14 |
| IS-152 | `docs/03_daily_operations_runbook.md` L180-200 | a restart under a kill of the same day gives exit 4; "the COMMON case after 15:15, when the daily circuit-breaker SOFT_KILL is active and persists overnight by design" | IC-11, IC-13 |
| IS-153 | `docs/05_incident_response.md` L25-62 | SOFT_KILL: "Existing positions continue to be managed (SL/TGT still active). EOD squareoff still fires"; causes "3+ consecutive broker API failures", "Daily loss limit exceeded (5% of capital)"; the recovery steps; "Fix the root cause FIRST" | KE-03, KE-04, BK-02, BK-09, KE-33, IC-08, IC-13, IC-18 |
| IS-154 | `docs/05_incident_response.md` L62-86 | what the operator sees after a halt: `failed`, no loop; every kill but two is an emergency kill; one CRITICAL within about 5 minutes between 09:00 and 16:00 | RV-10, RV-16, IC-08, IC-12 |
| IS-155 | `docs/05_incident_response.md` L88-114 | HARD_KILL: "All open positions are being force-closed. System halts completely after closure"; causes: drift, invariant failure, "Manual trigger"; "DO NOT restart immediately", check the broker, compare trades and capital, fix the cause; "Restart with: `sudo systemctl start trading-system`" | BK-04, BK-09, RV-03, RV-06, RV-09, IC-09, IC-10, IC-13, IC-17 |
| IS-156 | `docs/RUNBOOK.md` L36-42 | emergency shutdown: SOFT = stop the service; HARD = kill the process; NUCLEAR = the same and cancel all orders at the broker by hand | RV-14 |
| IS-157 | `docs/RUNBOOK.md` L44-64 | kill switch recovery: `--dry-run` first; `resume.sh` for the service, `clear_kill_switch.py` for "PAPER/PC"; HARD_KILL: "verify capital + positions, confirm the root cause is handled" | RV-03, RV-08, RV-09, RV-43, IC-13, IC-14 |
| IS-158 | `docs/RUNBOOK.md` L139-140 | exit 4: `resume.sh`, "NOT `systemctl restart` and NOT `main.py --resume` -- both fail"; the 15:15 kill: "auto-clears on restart (no open positions); manual: clear DB + restart" | RV-09, RV-32, IC-11, IC-14 |
| IS-159 | `docs/disaster_recovery.md` L13-108, L155-180 | the restore of a backup and the empty database, without a word on the kill; the "Force Clear Kill Switch" section | RV-12 |
| IS-160 | `docs/expected_alarms.md` L22-90 | the 15:15 kill and its four CRITICAL lines are expected; the start writes the CRITICAL "operator must call resume()" and the automatic clear some milliseconds later; "Do NOT run `deploy/resume.sh`" | RV-32, IC-01 |
| IS-161 | `docs/expected_alarms.md` L183-205 | exit 3 and 4 give a WARNING only; an emergency HALT after 16:00 gets no strong message until 09:00; "a HUNG-but-active process has no external detector at all" | RV-10, IC-17 |
| IS-162 | `docs/expected_alarms.md` L306-335 | the strategy pause: a restart before the cut-off pauses again, one at or after it resumes the strategy; ruling D3: the pause should persist | RV-42, section 4 |
| IS-163 | `docs/CONFIG_GUIDE.md` L50, L69, L238-246, L376-396 | the API threshold 3; the soft kill after a closed trade once the realised loss reaches the limit; "On HTTP 429 the backoff sequence (1, 5, 30 s then soft_kill) kicks in"; `enable_auto_trip: false` "removes a guard"; an authentication error "won't crash-loop the kill switch"; what the reconciler publishes "was never a kill path" | BK-05, BK-09, KE-35, BK-32, IC-06 |
| IS-164 | `docs/SYSTEM_ASSUMPTIONS.md` L29-32 | A18 the kill survives a restart, else "System runs without safety protection"; A20 the breaker of 15:15, else "Trades left open overnight"; A21 scheduled kills clear at a restart | KE-06, RV-02, RV-12, RV-13, KE-31, RV-32, IC-04 |
| IS-261 | `docs/05_incident_response.md` L210-233, `docs/06_deployment_guide.md` L211-216, `docs/RUNBOOK.md` L96-99 | three more restore steps: stop, copy a backup over the live file, start; none names the kill | RV-12 |
| IS-262 | `docs/05_incident_response.md` L257-276 | "Emergency Stop": stop the service, "manually close ALL positions" at the broker, count the open trades; no word on the kill switch | RV-14 |
| IS-263 | `README.md` L52-53, `docs/01_system_architecture.md` L85-86 | overview texts: "HARD_KILL blocks everything and flattens the book"; "HARD_KILL (close everything)" | KE-01, BK-09, IC-02, IC-10 |
| IS-264 | `docs/audit/THURSDAY_CONTINGENCY_06-Aug-2026.md` L229-306 | the only operator text with a branch per exit code: at 4 first find out which kill it is, then `resume.sh` without `--force` and for a scheduled reason only; at 3 "Do NOT run `resume.sh`" | RV-04, RV-08, RV-09 |
| IS-265 | `docs/web_claude/04_post_build_ops/pending_items_snapshot.txt` L61-64, L217-221, `docs/web_claude/02_phase_instructions/phase_i_final_verdict.txt` L324-325 | April 2026: the operator is to "Know the command to trigger soft_kill / hard_kill manually" ("we'll document this"); a `/kill` command by Telegram as later work; a condition for live use: "Kill switch manually triggered at least once in paper" | BK-04, IC-09 |
| IS-260 | `docs/web_claude/06_live_operations/monday_commands_runbook.docx` par. 289-298, `docs/web_claude/06_live_operations/monday_paper_playbook.docx` par. 7, par. 217-224, par. 230, `docs/web_claude/06_live_operations/paper_to_live_transition_plan.docx` par. 64-65, par. 138-139 | the operator documents of 18-Apr-2026 (Word files; counted by paragraph): two commands, a POST to "/kill-switch" ("SOFT KILL (Safest -- Use First)") and to "/hard-kill" ("HARD KILL (cancel everything)"); "If something surprises you -> SOFT KILL"; a soft kill "Resets next morning"; a hard kill "Positions Abandoned in Paper; Real Orders Cancelled in Live", "attempts to cancel all open broker orders"; a "Kill-switch drill": "all open orders attempted cancel + verify"; "AT ANY SIGN OF SYSTEM MISBEHAVIOUR IN LIVE: ... (2) SOFT KILL" | KE-07, BK-04, BK-09, IC-01, IC-09, IC-20 |

### 2.8 Crash-test documents, chaos tests and the pre-live audit (HISTORICAL)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-170 | `docs/crash_test_info_04jun2026.md` L247-260 | ten triggers with kind, effect and recovery; clock skew: "Automatic when skew drops"; the daily loss: "Auto-clears next day"; a hard kill stops "ALL orders + exits" | KE-01, BK-01, BK-09, RV-13, BK-38, IC-02, IC-08 |
| IS-171 | `docs/crash_test_info_04jun2026.md` L262-283 | the order of a hard kill with the cancel of "all open broker orders"; resume by `main.py --resume` or by a changed start line of the service | KE-07, RV-09 |
| IS-172 | `docs/crash_test_info_04jun2026.md` L285-308 | a kill during the broker call: the call ends by itself, the reconciler takes the fill; thirteen breakers with their settings, two of them for three API failures (SOFT_KILL and HARD_KILL) | BK-30 |
| IS-173 | `docs/web_claude/07_crash_test/03_detailed_scenarios.md` L740-852 | test scenarios 52 to 61: "After failure 3: SOFT_KILL"; "After attempt 10: SOFT_KILL"; the 15:15 kill cancels the entries and the 15:17 run closes; a hard kill cancels "ALL open orders" and "requires --resume to restart" | KE-07, RV-09, BK-31 |
| IS-174 | `docs/web_claude/07_crash_test/03_detailed_scenarios.md` L856-912 | test scenarios 62 to 66: after a restart the "System starts in killed state" and rejects signals; the stale clear; `--resume` clears a HARD_KILL; a kill in the middle of an order | IC-11 |
| IS-175 | `docs/web_claude/07_crash_test/00_index_and_addendum.md` L268-277 | the operator's recovery: fix the cause and "restart with --resume", for either kill | RV-09 |
| IS-176 | `docs/web_claude/07_crash_test/01_framework_bible.md` L509-512, L545-556 | a stuck order monitor or reconciler: SOFT_KILL; a dead database: stop; a wrong clock: pause | BK-09 |
| IS-177 | `docs/web_claude/02_phase_instructions/phase_h_chaos_tests.txt` L64-134, L150-162 | one time-out raises no kill, "After 3 consecutive timeouts: kill switch fires"; stop and target filled together: "Kill switch fires"; a kill in the middle of a signal: no broker order; a broker order without a local record is cancelled or taken over | BK-43 |
| IS-178 | `docs/web_claude/03_audit_responses/trading_system_v2_audit_report.md` L335-404 | BL-2: capital drift is a hard kill, because further exits work on wrong capital figures; "hard_kill stops everything, attempts broker cancels, requires operator --resume" | BK-45 |
| IS-179 | `docs/web_claude/03_audit_responses/trading_system_v2_audit_report.md` L501-571, L985-1060, L1692-1708 | BL-4, BL-8, H-9: a failed commit, a failed order record and a broken capital sum are hard kills | BK-34 |
| IS-198 | `docs/web_claude/03_audit_responses/trading_system_v2_audit_report.md` L2774 | BL-2: the drift subscriber "calls hard_kill + sends CRITICAL alert" | BK-07 |
| IS-266 | `docs/web_claude/03_audit_responses/trading_system_v2_audit_report.md` L1710-1727 | H-10: the unused question for a HARD_KILL only is to be deleted; `is_active("entry")` "is correct", and the texts "per Project Rule 13" are to say so | KE-01, KE-14, KE-30, IC-02 |
| IS-267 | `docs/web_claude/03_audit_responses/pre_live_audit_response.txt` L37-43, L162-167, L194 | the pre-live audit's "IF SL missing -> HALT SYSTEM", answered by a repair and a proposed switch `halt_on_missing_sl`; "Have kill switch bound to a hotkey (operator-accessible)" | BK-04, BK-37, IC-09 |
| IS-268 | `docs/web_claude/02_phase_instructions/consolidated_pre_phase_c.txt` L427-429, `docs/web_claude/03_audit_responses/response_54_audit_accounts_nse.txt` L93 | item 16: `resume` called with the name "operator" without a check that the option was given, "Should validate"; "KillSwitch.resume no args check", DEFERRED to v2.1, "Rarely triggered" | KE-02 |
| IS-269 | `docs/web_claude/07_crash_test/03_detailed_scenarios.md` L1436-1448, `docs/web_claude/07_crash_test/02_scenario_catalog.md` L830-832, `docs/crash_test_info_04jun2026.md` L265-272 | crash cases 108 and 139 and the sequence of a hard kill: the orders are cancelled, "Positions remain at broker" | IC-20 |
| IS-270 | `docs/audit/system_audit_14jun2026.md` L68-74 | F03 and F22: until then the exit loop read wrong columns and had no adapter; "Hard_kill can now exit positions" | IC-20 |

### 2.9 Texts in the code of other topics that speak about a kill, a stop or a restart

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-210 | `deploy/token_watcher.sh` L4-16 | the exit-code contract: 4 today "do NOT restart (manual --resume needed); alert once/day", of an earlier day "one clean start attempt"; 3 the same; 1 and 2 "restart with backoff (max 3/hour)" | RV-39 |
| IS-211 | `deploy/token_watcher.sh` L41-51, L146-150 | the window 08:00 to 16:00 "Mirrors the main.py guard"; the alert text "Fix root cause, then: main.py --resume" | RV-09 |
| IS-212 | `deploy/systemd/trading-system.service` L22-35 | exit 4: "kill switch active, manual --resume required -- no restart"; 1 and 2: "restart so system can recover mid-day" | RV-04, RV-38, IC-11 |
| IS-213 | `scripts/liveness_probe.py` L32-48, L184-187 | silent under an active kill: "a deliberate, recorded halt"; "an active kill makes main() halt by design"; "a missed real death costs a trading session" | RV-10, RV-11, RV-14, IC-12 |
| IS-214 | `scripts/system_manager.py` L10-22, L950-951 | the end-of-day report trips "SOFT_KILL for tomorrow on a genuine safety violation", also when a HARD_KILL has fired today | BK-03, IC-19 |
| IS-215 | `data/live_feed.py` L302, L427-440, L481, L626-634 | the feed's three kills: full queue, reconnect attempts used up ("During market hours this is a genuine incident"), dead consumer thread | BK-11, BK-39 |
| IS-216 | `broker/token_monitor.py` L6-14, L19-23, L175-178, L205-211 | an expired token: message and SOFT_KILL, the process goes on; no hard kill, "that is reserved for capital/DB drift"; a transient error raises no kill; the message: "Order monitor continues managing existing SL/TGT orders." | BK-01, BK-06, BK-41 |
| IS-217 | `broker/order_monitor.py` L193-198, L524-527, L664-666 | the monitor's two failure callbacks and the 15:15 callback; the monitor "deliberately stops itself after 3 consecutive auth failures"; "3 consecutive -> fire hard_kill" | BK-01, BK-06, BK-30 |
| IS-218 | `orders/order_placer.py` L38-41, L1320-1326 | OP-LM1 and A-3: the last kill check and its repeat; "soft_kill has no order-cancellation backstop; only hard_kill cancels" | KE-01, KE-07, KE-30, IC-02 |
| IS-219 | `orders/order_placer.py` L62-67, L77-81 | a hard kill when the order rows cannot be stored after the broker accepted them, and only then | BK-35 |
| IS-220 | `orders/order_placer.py` L141-160, L2850-2861 | OP-NS5: an exit that cannot be placed: emergency exit, then HARD_KILL as an "ANOMALY CIRCUIT-BREAKER that halts the trading day"; "the reconciler is the backstop" | KE-19, BK-36, BK-43 |
| IS-221 | `orders/order_placer.py` L1802-1804 | a partial entry whose exits fail four times: "trigger soft_kill (not hard_kill) to allow manual intervention while preventing new trades" | BK-36 |
| IS-222 | `orders/order_reconciler.py` L45-47, L2785-2786 | RC12: the third authentication error in a row: soft kill; a stop missing at the broker: "CRITICAL log + soft_kill()", the new stop "is G5b's job on the next cycle once soft_kill clears" | BK-01, BK-37, BK-42 |
| IS-223 | `orders/order_reconciler.py` L1504-1517 | a trade that stays in EXITING: closed when flat, else back to OPEN, so that the stop, the target, the end of day "or an active kill switch's own flatten loop then closes it" | KE-10 |
| IS-224 | `orders/order_reconciler.py` L2014-2021, L2036-2041, L2114-2121, L4409-4411, L4486 | an entry filled during or after a HARD_KILL: "FLATTEN immediately"; delivery spared; a cover order refused with a CRITICAL each cycle; in the recovery "FLATTEN, never resume" | KE-01, KE-07, KE-22, BK-06, IC-02 |
| IS-225 | `orders/order_reconciler.py` L600-603, L3748-3755 | what the reconciler measures against the broker's margin "is informational here"; it "cannot change kill escalation in either direction" | BK-33 |
| IS-226 | `capital/drift_handler.py` L15-24, L29-40, L66-70 | DH1 to DH4: the sources that escalate ("Today that's {"fund_manager"}" in the header, three in the code), the four steps, the count of N cycles (3 by the setting, IS-055) | IC-07 |
| IS-227 | `capital/fund_manager.py` L51-67 | FM19, FM20: a broken capital sum "cancels open orders immediately rather than just blocking new ones"; a failed commit is a hard kill as well | KE-07, BK-07, BK-34 |
| IS-228 | `capital/strategy_governor.py` L4-12, L144-159 | the strategy pause "for the rest of the trading day", "in-memory only"; the ruling of 04-Aug-2026 that it should persist | BK-44, RV-42, section 4 |
| IS-229 | `signals/signal_processor.py` L1384-1387, `orders/tgt_retry_manager.py` L29 | the second kill check before the placement; no target retry while the kill is active | KE-30 |
| IS-230 | `orders/eod_squareoff.py` L21-23, L29, L536 | the end of day raises its own soft kill and clears it "ONLY if WE set it"; `fire_now` "for emergency/manual fire" | BK-04, IC-04 |
| IS-231 | `core/time_authority.py` L28-40 | a wrong clock only calls the callback: "Does not halt the system" | BK-40 |
| IS-232 | `ops_dashboard/backend/services/controls.py` L4-6, L306-312 | the operator's screen of 17-Aug-2026: a pause of entries that "clears on restart" and a "Full Trading Stop" that "uses the persisted kill switch" | BK-04, IC-09, section 4 |
| IS-233 | `ops_dashboard/frontend/templates/controls.html` L254-268, L534-539, L651-661 | "exits are always permitted unless a HARD kill is set"; "No runtime owner exists for an active flatten. Reported, not offered."; recovery by `resume.sh` | IC-02 |
| IS-234 | `utils/startup_checks.py` L1017-1030 | a live start refuses a risk engine without a kill switch | KE-23 |
| IS-235 | `core/closure_source.py` L46, `docs/closure_source_contract.md` L48 | `OWN_KILL`: "kill-switch flatten / orphan sweep", written by `kill_switch` | KE-20 |
| IS-239 | `reports/daily_report.py` L254-272 | the row of an automatic clear is "routine" and leaves the count of critical events, but stays visible as a "Kill Switch Events" tally, "reclassified, not hidden"; "A genuine future KILL/CRITICAL" event would count | RV-15 |
| IS-240 | `orders/eod_squareoff.py` L358-363 | M-3: a recovery run that also fails "stays IN_PROGRESS and alerts the operator"; "(no auto-retry loop)" | RV-04 |

### 2.10 Test names that state an expected behaviour (`tests/unit/`, `tests/integration/`; the tests were read by name, none was run)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-200 | `tests/unit/test_kill_switch.py` L203-242, L280-301, L357, L795 | what each state blocks; a repeated soft kill does nothing; a second hard kill runs the cancel again (legacy path); a failed write changes no state | KE-05, KE-32 |
| IS-201 | `tests/unit/test_kill_switch.py` L453, L542, L574, L682 | the automatic kill at the threshold; authentication errors and refused orders are not counted; a success sets the counter back | KE-04, KE-35 |
| IS-202 | `tests/unit/test_kill_switch.py` L847-929, L949, L1001, L1018, L1047, L1110 | the clears at a start: an earlier day always, HARD_KILL included ("test_clear_stale_state_hard_kill_also_cleared"); a scheduled kill of the day only without open positions; an emergency kill and a kill of the same day stay | RV-01, RV-32, RV-33 |
| IS-203 | `tests/unit/test_clear_kill_switch.py` L46, L53, L60 | a HARD_KILL needs `--force`; "test_dry_run_does_not_clear" | RV-36 |
| IS-204 | `tests/unit/test_mc8_async_hardkill.py` L169, L197, L238, L279, L414, L516, L546, L698, L715 | the flatten beside the caller; one worker; a new flatten after the end of one; the drain; the self-exit; a crash still reaches COMPLETE | KE-38 |
| IS-205 | `tests/unit/test_kill_switch_product_filter.py` L65-179, `tests/unit/test_h5_killswitch_sweep_product.py` L73-108 | intraday and unknown closed, delivery spared, no reverse order for a cover order; `determine_close_direction` is replaced by a stub in the first file (L40-41) | KE-39 |
| IS-206 | `tests/unit/test_fix128_circuit_breaker.py` L137-201, L294-330 | three broker errors in a row fire the failure callback; time-outs do not count; the 15:15 event once a day, without the exit legs | BK-31 |
| IS-207 | `tests/unit/test_drift_handler.py` L111-253, L364, L390 | the four steps; the sources that escalate; the count of cycles | BK-33 |
| IS-208 | `tests/unit/test_startup_checks.py` L238-350, L1142, `tests/unit/test_main.py` L404, L650, L659, L881 | the four scenarios; exit 4 without the flag; `resume` with it; exit 1 for a kill after the first reconciliation | RV-30, RV-35 |
| IS-209 | `tests/integration/test_q9_post_restart_capital_wired.py` L397, L432, L463 | "test_a_same_day_kill_is_still_armed_after_a_restart"; an earlier day's kill is cleared; the restored kill still blocks an entry | RV-30, RV-33 |
| IS-271 | `tests/unit/test_a3_entry_kill_recheck.py` L124-207, `tests/integration/test_q9_killswitch_lastmile_wired.py` L129, L209-210 | the kill is asked again before each submit: "test_kill_armed_inside_toctou_window_blocks_before_broker"; also at the repeat after a 429 | KE-30 |
| IS-272 | `tests/unit/test_scheduled_kill_severity.py` L96-161, `tests/unit/test_kill_persist_timing.py` L130, L147, L189 | WARNING for the two scheduled kills, CRITICAL for every other reason; the slow write is reported and "test_slow_failing_persist_is_timed_and_still_aborts" | KE-37, KE-45 |
| IS-273 | `tests/unit/test_p1_killswitch_cancel_resting.py` L69, `tests/unit/test_h4_killswitch_retry_rederive.py` L114-137, `tests/integration/test_hard_kill_flatten_chain.py` L114 | the resting stop and target are cancelled by the order ID; a retry takes side and quantity from the broker and sends nothing when flat | KE-42 |
| IS-274 | `tests/unit/test_fix128_daily_loss_sequence.py` L82-180 | "Correct sequence: Telegram alert -> eod.fire_now() -> soft_kill"; "test_soft_kill_always_fires_even_if_eod_raises" | RV-13, BK-32 |
| IS-275 | `tests/unit/test_system_manager.py` L295-354 | the evening script does not ask for `resume.sh` for a kill of an earlier day, HARD_KILL included ("test_8c_prior_day_HARD_KILL_also_auto_clears") | BK-03, RV-01 |

### 2.11 Approved project records (prior decisions and Phase 2 inputs; not legacy intent, and not read as a fact about the old system)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-180 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L262 | A01-14: the principle that a kill stops unsafe trading and that "stop trading" is not the same as ending the process is AGREED for the new system; the exact effect of a soft and of a hard kill stays OPEN, left to Phase 2, A12 and A13 | context; no record |
| IS-181 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L217 | A01-11: a stop of the service must not cut off orders that reduce risk; A13 first establishes how the flatten treats the rate limiter's abort | context; no record |
| IS-182 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L337 | A01-19: each start reconciliation that can raise a kill is followed by a kill question before "System Active" | context; no record |
| IS-183 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L232 | A01-12: a deposit is told apart from an unexplained capital difference | context; no record |
| IS-184 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L1680 | A04-09: one policy for a rejected broker session, with the kill and recovery rules left to Phase 2 with A13; history OPEN | context; no record |
| IS-185 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L1890 | A04-23: the 15:15 action kept across restarts; history OPEN | context; no record |
| IS-186 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L1950, L1980, L1995 | A04-27, A04-29, A04-30: 429s, client-side time-outs and refused calls in a stop as separate kinds; history OPEN | context; no record |
| IS-187 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L2284-2312 | A05-09, A05-10: the live feed's routes to a kill and the full queue; history OPEN | context; no record |
| IS-188 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L6713-6726 | A11-04 (P7-S132 SQ2): the rate-limit route in the shutdown window, OPEN FOR RAMA; not assigned here | context; no record |
| IS-189 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L6788-6802, L6848-6877, L6923-6937, L7148-7162 | A11-09, A11-13, A11-14, A11-18, A11-33: protective orders and the exits of other parts under a kill; Rama answered OPEN | context; no record |
| IS-190 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L8057-8070 | A12-05: whether a quantity or capital difference should stop new trades; OPEN FOR RAMA, not asked again | context; no record |
| IS-191 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L8087-8100, L8132-8145 | A12-07 and A12-10: the contested readings of EQ-02 and AR-28; OPEN QUESTION, not asked again | context; no record |
| IS-192 | `NEW:doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A01_SYSTEM_ORCHESTRATION_STARTUP_RUNTIME_AND_SHUTDOWN/A01_AUDIT_2026-11-05.md` L2261-2271 | R14, R15, R18, R19 and R24: the stop and the flatten, the self-exit of a `--resume` start, the operator's route after a HALT ("ANSWERED BY EVIDENCE: `resume.sh`"), the second start reconciliation | context; no record |
| IS-193 | `NEW:doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A01_SYSTEM_ORCHESTRATION_STARTUP_RUNTIME_AND_SHUTDOWN/evidence/A01_AUDIT_INTENT_SOURCES_2026-11-05.md` L699-712, L800-806, L836-846, L889-900, L909-916, L942-956 | the conflicts IC-27, IC-28, IC-43, IC-48, IC-56, IC-57, IC-59, IC-64 and IC-65, which keep their numbers | context; no record |
| IS-194 | `NEW:doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A12_END_OF_DAY_SQUARE_OFF_CLOSURE_AND_RECONCILIATION/evidence/A12_AUDIT_INTENT_SOURCES_2026-12-21.md` L277-291 | the conflicts IC-07 to IC-21 of A12, among them IC-09 (HARD_KILL "any date"), IC-11 and IC-21 (Q-05) and IC-14 (EQ-23), which keep their numbers | context; no record |
| IS-195 | `NEW:doc/01_PRE_PHASE/03_OPERATIONAL_WORKFLOW/OPERATIONAL_WORKFLOWS_2026-11-04.md` L86-93 | workflow 8: halt controls, restart and manual recovery as read in the Pre-Phase | context; no record |
| IS-196 | `NEW:doc/01_PRE_PHASE/04_MASTER_SYSTEM_INVESTIGATION_INDEX/MASTER_SYSTEM_INVESTIGATION_INDEX_2026-11-04.md` L161-168 | the scope of A13: "safe state restoration" among it | context; no record |
| IS-197 | `NEW:doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A12_END_OF_DAY_SQUARE_OFF_CLOSURE_AND_RECONCILIATION/evidence/A12_AUDIT_INTENT_SOURCES_2026-12-21.md` L135, L165 | as recorded in A12 (its rows IS-118 and IS-151): the exit-path design of 03-Sep-2026 and the broker forum's text that market orders "need a non-zero market protection from 1-Apr-2026" | KE-16 |

## 3. Conflicts between sources (IC)

No source is chosen here. "Recorded in" names the AUDIT records.

| IC | Sources in conflict | Subject | Recorded in |
|---|---|---|---|
| IC-01 | LD G5c, M33 SC4, DS L614-638 and SU L262 (a soft kill ends at the next start only if its cause has gone; DS gives a condition per cause) against KS L315-329, decision 11 L79-83, the daily runbook L140-143, expected_alarms (every kill of an earlier day ends by its date) and the operator documents of April 2026 (a soft kill "Resets next morning") (IS-092, IS-088, IS-099, IS-049; IS-013, IS-112, IS-151, IS-160, IS-260) | a SOFT_KILL of an earlier day | RV-01 |
| IC-02 | KS L6-7, M18, Project Rule 13, decision 11 L58-69, README L52-53 and the crash-test texts (HARD_KILL blocks ALL orders, exits included; the kill is asked before any order) against ORC (an entry filled under a HARD_KILL: "FLATTEN immediately"), KS L1308-1332, the open question of IA-P7-03, the review of April 2026 (H-10: the entry question is the right one) and the last kill check that is defined for entries only (IS-001, IS-002, IS-070, IS-111, IS-170, IS-233, IS-258, IS-263; IS-224, IS-025, IS-134, IS-266, IS-083, IS-095, IS-218) | which orders a HARD_KILL blocks | KE-01, KE-30 |
| IC-03 | KS L1075-1108 ("retried infinitely", MARKET orders) against KS L81-98 (a limit of 2 hours, then an alert) and KS L278-281, L1369-1376 and CFG L206 (LIMIT orders with a buffer) (IS-020; IS-009, IS-026, IS-051) | how long and with which order the flatten works | KE-14, KE-43 |
| IC-04 | M18 KS3 and KS13, KS L14-16 and L61, KS L756-767, the check of the rules of 22-Jul-2026 (KS3 "CURRENT") (an active kill ends only by `resume` of an operator) against KS L119-125 and L315-407, SYSTEM_ASSUMPTIONS A21 and the end-of-day texts (automatic clears; the end of day clears its own) (IS-003, IS-008, IS-015, IS-071, IS-076, IS-247; IS-010, IS-013, IS-164, IS-084, IS-096, IS-230) | who ends a kill | KE-02, KE-14 |
| IC-05 | M18 KS13 and KS L62 ("Does not send Telegram alerts") against KS L144-168 and L645-683 (the alert and its texts) (IS-008, IS-076; IS-011) | the kill switch's own alert | KE-14 |
| IC-06 | M20 L173-176 ("on any BrokerError caught") against KS L798-843, FIX-185 and FIX-191 (only connectivity errors count) (IS-082; IS-016, IS-163) | what counts toward the automatic kill | KE-35 |
| IC-07 | the drift handler's header and MAIN L3850-3851 (only the fund manager's events escalate) against its own code list and decision 11 L174-181 (three sources) (IS-046, IS-226; IS-226, IS-114) | which capital difference can raise a kill | BK-33 |
| IC-08 | the crash-test table ("Automatic when skew drops") against KS L119-125 and the incident guide L48-59, L73-79 (every kill outside the two scheduled reasons is an emergency kill and needs an operator on the same day) (IS-170; IS-010, IS-153, IS-154) | the end of a kill for a wrong clock | BK-09, BK-40 |
| IC-09 | a stop for the operator: the two kill commands of the operator documents of April 2026, the decision of 02-Jul-2026 ("emergency halt"), the end-of-day module (`fire_now` for an "operator emergency shutdown"), the incident guide ("Manual trigger"), Rama's requests of 16 and 21-Jul-2026, the choice of a trigger inside the process (recorded on 25-Jul-2026), and the screen of 17-Aug-2026 against F2 "DROPPED" (25-Jul-2026), "a state the architecture cannot occupy", "THE ONLY HALT THAT WORKS TODAY" and "NEVER BUILT" (01-Sep-2026) (IS-260, IS-265, IS-267, IS-142, IS-084, IS-155, IS-245, IS-244, IS-246, IS-232; IS-123, IS-148, IS-252, IS-147) | an operator control that raises a kill | BK-04, BK-09, RV-14 |
| IC-10 | the daily runbook L59-72, the incident guide L88-114, README L52-53 and the architecture overview ("All positions being closed", "All open positions are being force-closed", "flattens the book", "close everything") against the decision Q4 of 30-Jul-2026 and KS (delivery survives a HARD_KILL) (IS-150, IS-155, IS-263; IS-117, IS-032) | delivery positions at a HARD_KILL | BK-09, KE-39 |
| IC-11 | crash-test scenario 62 (after a restart the system runs "in killed state" and rejects signals) and the specification's exit code 1 against M33, M34, MAIN L16, L190, the unit file, the runbooks (HALT, exit 4) (IS-174, IS-099; IS-088, IS-089, IS-037, IS-212, IS-152, IS-158) | a start with a kill of the same day | RV-09, RV-30 |
| IC-12 | the incident guide L80-86 and ACTIONS K1 (the liveness check raises ONE CRITICAL within about 5 minutes after an emergency HALT between 09:00 and 16:00) against the liveness check's own text, its design and the note of 21-Jul-2026 (silent under an active kill) (IS-154, IS-115; IS-213, IS-131, IS-244) | how a HALT is noticed | RV-10 |
| IC-13 | the incident guide L113-114 (after a HARD_KILL: `systemctl start`) against its own L51-59, the runbooks and the script (`resume.sh`; a plain start ends with exit 4) (IS-155; IS-153, IS-152, IS-157, IS-035) | the operator's restart after a HARD_KILL | RV-09 |
| IC-14 | RUNBOOK L140 ("clear DB + restart") against the daily runbook L160 and RUNBOOK L56-63 (never by the database) (IS-158; IS-151, IS-157) | clearing the 15:15 kill by hand | RV-09 |
| IC-15 | the rule of 27-Jul-2026 (a start degrades and raises an alarm when the environment can cause the failure; halting "ENLARGES" the bad outcome) against the HALT for every emergency kill of the same day, which leaves open positions without management (kept open "after 4-Aug") (IS-048; IS-112, IS-115, IS-088) | whether a start should halt while positions are open | RV-07 |
| IC-16 | module 18 KS6 and the WARNING of KS L738-742 (a second `hard_kill` cancels again) against KS L1169-1186 and the asynchronous design (one worker; the second call starts nothing) (IS-073, IS-014; IS-022, IS-119) | a second HARD_KILL | KE-09, KE-14 |
| IC-17 | DS L861-865 (the main loop ends under a HARD_KILL) and the incident guide ("System halts completely after closure") against decision 11 and the operator texts that keep the process alive (IS-101, IS-155; IS-111, IS-161) | the process after a HARD_KILL: the same subject as A01 IC-48, whose number is kept; the incident guide's sentence is added here | BK-09 |
| IC-18 | the incident guide L32 ("Daily loss limit exceeded (5% of capital)") against CFG L316 (0.03, "SOLE daily-loss authority") (IS-153; IS-052) | the daily-loss limit an operator reads | BK-09 |
| IC-19 | the evening script's header and report ("SOFT_KILL for tomorrow", "manual deploy/resume.sh required") and four later texts ("can trip tomorrow's SOFT_KILL") against Rama's decision of 20-Jun-2026, KS L315-329 (every kill of an earlier day ends at the next start, the evening one named) and the audit of 05-Jul-2026 ("advisory only") (IS-214, IS-199, IS-236 to IS-238; IS-149, IS-013, IS-137) | the evening kill | BK-03 |
| IC-20 | M18 KS1, KS6 and KS13, the operator documents of April 2026 ("Positions Abandoned in Paper; Real Orders Cancelled in Live") and the crash-test papers of 04-Jun-2026 (a HARD_KILL cancels the orders, "Positions remain at broker") against FIX-087 in KS, the system audit of 14-Jun-2026 ("Hard_kill can now exit positions"), decision 11 L60 and Rama's rule Q4 (the flatten closes the intraday positions) (IS-070, IS-073, IS-076, IS-260, IS-269; IS-020, IS-270, IS-111, IS-117) | what a HARD_KILL does with open positions | KE-38, KE-39 |
| IC-21 | Rama's requirement of 06-Aug-2026 (a halt at the loss limit "should apply only to the affected pipeline") and the target architecture of 04-Aug-2026 against the answer written down on 06-Aug-2026 ("keep the kill portfolio-wide", the question left open) and the rule and configuration of 22-Aug-2026 (the breaker "stays global") (IS-255, IS-276, IS-278; IS-255, IS-277, IS-052) | how far the daily-loss kill reaches | BK-12 |

Conflicts of earlier topics that A13 uses keep their numbers: A01 IC-27, IC-28, IC-43, IC-48, IC-56, IC-57, IC-59, IC-64, IC-65 (IS-193); A04 IC-19; A12 IC-07 to IC-21 (IS-194).

## 4. Rama's recorded intent

The legacy files attribute these statements to Rama. They are HISTORICAL and are not decisions of this project.

| Date in the legacy file | What it says | Row | AUDIT record |
|---|---|---|---|
| 20-Jun-2026 | every kill of an earlier day clears at the next start, whatever its kind; the analysis of the cleared kills is a later task | IS-149 | RV-01, BK-03, RV-15 |
| 02-Jul-2026 | the dashboard gets "safe controls", an emergency halt among them | IS-142 | BK-04 |
| 16-Jul-2026 | asked during a session for "Soft-kill + flatten ACI"; answered by "no live halt/flatten API" | IS-245 | BK-04, RV-14 |
| 21-Jul-2026 | asked for a soft kill for the whole day; asked to choose, kept the evening's checks, so the service ran on | IS-244 | BK-04, RV-07 |
| 22-Jul-2026 (Decision 7) | the halt of the day after an exit that cannot be placed stays | IS-127 | BK-36 |
| 25-Jul-2026 | F2, the operator's kill of the running system: first the choice of a trigger inside the process (its day is not stated), then, on 25-Jul-2026, the drop | IS-246, IS-123, IS-148 | BK-04, RV-14 |
| 28-Jul-2026 | the drift steps stay at Rs 1,000 (soft) and Rs 2,500 (hard) | IS-110 | BK-33 |
| 30-Jul-2026 (Q4) | a HARD_KILL closes intraday positions only; delivery survives it | IS-117 | KE-39, KE-21, KE-22 |
| 30-Jul-2026 (Q4) | closing delivery by force must be a separate, explicit action | IS-117 | BK-04 |
| 30-Jul-2026 (Q6) | an unknown product is flattened too, each time with a CRITICAL | IS-118 | KE-15, KE-41 |
| 02-Aug-2026 (R5(a)) | the direct reset of the stored kill is removed; a clear goes through `resume.sh` or the clear script only | IS-249 | RV-43 |
| 03-Aug-2026 | the two 15:15 messages name the delivery exception instead of "all positions" | IS-250 | KE-45, BK-02 |
| 03-Aug-2026 | the oversell on a symbol held in two products is a hard gate on the carry pilot, not on the push | IS-140 | KE-39 |
| 03-Aug-2026 (D1; a ruling by delegation, as the file says) | a cover order is closed by the cancel of its bracket; the sweep refuses and escalates | IS-033; `docs/MASTER_PENDING_01-Aug-2026.md` L954 | KE-40 |
| 03-Aug-2026 (D3; a ruling by delegation, as the file says; the code dates it 04-Aug-2026) | the strategy pause should be kept across a restart | IS-162, IS-228 | RV-42, BK-44 |
| 04-Aug-2026 | the target architecture: two independent pipelines that share, among others, the existence of the kill switch (as the legacy register gives it) | IS-276 | BK-12 |
| 06-Aug-2026 | a halt at the loss limit should apply only to the affected pipeline; the answer written beside it is a gate for entries and a kill that stays for the whole portfolio; the question was left open | IS-255, IS-278 | BK-12 |
| 17-Aug-2026 | Screen 17 is the operational control surface | IS-232 | BK-04 |
| 25-Aug-2026 | the self-exit no longer waits for a delivery position | IS-043 | RV-41 |

What the Open Issues Register records of Rama's answers on A13's subject in this project stands in the entries of the AUDIT's section 10.3 (the rows IS-180 to IS-191 give the register lines of a part of them). Those entries keep their status.

## 5. Coverage of the families of Document 04, section 5.1

| Family | Searched | Rows |
|---|---|---|
| Configuration (YAML, JSON, CSV, environment variables by key) | `config/system_config.yaml` and the two files that A13's limits name; excluded: the files of D-07 | section 2.3 |
| Documents: manuals, legacy technical records, README files | the operator documents, `docs/SYSTEM_MAP.md`, the pending lists, the crash-test documents | sections 2.4, 2.6, 2.7, 2.8 |
| Comments and docstrings | A13's three files, the callbacks, the start and stop steps, the texts of other topics that speak about a kill | sections 2.1, 2.2, 2.9 |
| Function and variable names | `is_active`, `record_success`, `clear_stale_state`, `auto_clear_scheduled_kill`, `drain_flatten`, `auto_resume_kill_switch`: used where a text explains them | sections 2.1, 2.2, 2.9 |
| Log and alert texts | the closing lines of the flatten, the messages of the callbacks, the answers of the two scripts | sections 2.1, 2.2, 2.9 |
| Earlier recorded decisions | `docs/locked_decisions.yaml`, `docs/v2_design_spec.md`, `docs/decisions/`, the dated notes | sections 2.5, 2.6 |
| Tests, read by name | `tests/unit/`, `tests/integration/`: names as stated expectations; none was run | section 2.10 |
| Rama's answers in this project | the Open Issues Register, the Decision Register | section 2.11 |
