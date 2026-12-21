## 8. Part EJ — The end-of-day jobs, the report chain, the 15:15 force close, the broker rules and the next session (STUDY sections 7 to 11; evidence file `A12_EOD_SCRIPTS_RECONCILIATION_REPORTS_AND_NEXT_SESSION_2026-12-21.md`)

### 8.1 Scope, method and the intent-source search record

- Scope: the six scripts `scripts/reconcile_positions.py` (RP), `scripts/eod_cleanup.py` (EC), `scripts/eod_verify.py` (EVF), `scripts/reconcile_pnl.py` (RPL), `scripts/eod_broker_reconcile.py` (EBR) and `scripts/backfill_closure_source_w8.py` (BF); the effect of the 15:15 force close on the close (D-61 D3: mechanics A04, kill state A13); the broker rules read for the close; the next-session handoff, with the restart route of lead 2 (HO-P02). The cron declarations (A16), the kill switch's clears (A13), the order monitor (A04) and the service self-exit (A01) are cited at the interface.
- Method: as section 5.1; every statement SN-S001 to SN-S118 compared with its sources; each point SN-P01 to SN-P17 and each item SN-U01 to SN-U06 disposed of in section 8.2.
- Intent-source search record: the scripts' docstrings and comments (IS-033 to IS-039); MAIN's force-close callback (IS-040); the schema comments (IS-042); configuration and the cron registry (IS-057 to IS-059, IS-061); the P1 broker-reconcile design (IS-119), the reconciliation redesign (IS-120), the integrity audit's P8 items (IS-122) and SYSTEM_MAP's P1 entry (IS-125); the operator documents (IS-130 to IS-133); the paper-mode crash-test reports (IS-140, HISTORICAL, paper); the broker pages (IS-150 to IS-152); the order placer's restart rehydration docstring (OP L773-800, IS-180; A11's file, interface only). Search terms: "reconcile", "VERIFIED", "PENDING", "ledger", "invariant", "holdings", "delivery", "force_close", "15:15", "resume", "HALT", "exit 4", "rehydrate", "market_protection" over `docs/`, `config/` and `scripts/`.

### 8.2 Disposition of every allocated item

#### 8.2.1 STUDY points allocated to EJ

| Point | Subject (short) | Record(s) | Result |
|---|---|---|---|
| SN-P01 | RPL and BF unscheduled; texts describe a 16:15 cron job | EJ-01; EJ-12 | ISSUE (minor) |
| SN-P02 | RP's credential fallback, literal default account, "CRITICAL alert" text | EJ-02 | ISSUE |
| SN-P03 | RP's broker failure writes no row; duplicate rows; symbol-keyed map | EJ-02 | ISSUE |
| SN-P04 | RP and EBR compare with `net` only: delivery and human positions | EJ-03 | ISSUE |
| SN-P05 | EC's local cancels, dry-run count, EXITING SmartTgt deletion, ">7 days", `localtime` | EJ-04 | ISSUE (with minor parts) |
| SN-P06 | EVF local only, never VERIFIED when scheduled, INFO for ISSUES_FOUND, narrow counts, no heartbeat on exception | EJ-05 | ISSUE |
| SN-P07 | RPL's soft kill never wired; generic credentials | EJ-01 | ISSUE |
| SN-P08 | EBR: LEDGER always VERIFIED, MARGIN always NOT_CHECKED, orders unlike counts, shadow mismatch by construction, exit 0 and INFO, "VARIANCE" | EJ-06 | ISSUE |
| SN-P09 | BF fixed to the live database; HISTORICAL figures; unmapped `exit_mechanism` | EJ-12 | ISSUE (minor) |
| SN-P10 | the force-close soft kill held after EOD; EOD's resume only on days without it; CFG "close all positions" | EJ-08 | ISSUE |
| SN-P11 | MARKET exits without `market_protection` | EQ-08; AR-16 | ISSUE (recorded there; question Q-03) |
| SN-P12 | the basis of the P&L comparisons | EJ-07 | ISSUE; OPEN QUESTION (basis) |
| SN-P13 | the order dependency of the report chain; alert levels after the close | EJ-09 | ISSUE |
| SN-P14 | a same-day restart with an open delivery trade ends in HALT | EJ-10 | ISSUE (documentation conflict IC-09) |
| SN-P15 | RPL skips on broker-API availability, not holidays; the VARIANCE_MAJOR note claims a SOFT_KILL | EJ-01 | ISSUE |
| SN-P16 | EBR's double count through two ENTRY rows; EBR loads `.env` itself | EJ-06 | ISSUE (latent part) |
| SN-P17 | in-memory state lost at a restart; the crash-test "Kill switch inactive at EOD (auto_resume)" | EJ-11; EJ-08 | ISSUE |

#### 8.2.2 STUDY UNKNOWN items allocated to EJ

| Item | Record | Result |
|---|---|---|
| SN-U01 | EJ-13 | UNKNOWN / NOT ESTABLISHED |
| SN-U02 | EJ-01, EJ-12, EJ-13 | UNKNOWN / NOT ESTABLISHED |
| SN-U03 | EQ-08, AR-16, EJ-13 | UNKNOWN / NOT ESTABLISHED |
| SN-U04 | EJ-10, EJ-13 | UNKNOWN / NOT ESTABLISHED |
| SN-U05 | EJ-04, EJ-13 | UNKNOWN / NOT ESTABLISHED (A01's and A17's) |
| SN-U06 | EJ-06, EJ-13 | UNKNOWN / NOT ESTABLISHED |

#### 8.2.3 The restart route of lead 2 (HO-P02)

Examined in EJ-11 (section 8.3): which A12 rows are rebuilt into A11's fill map after a restart, and how a trade they close is classified.

### 8.3 ISSUE and UNKNOWN records

##### EJ-01 — `reconcile_pnl.py` is not scheduled although its docstring and the schema comment say it runs at 16:15; it uses the generic credentials that RP's own docstring says are never set; its soft kill is never wired, yet its VARIANCE_MAJOR note says "SOFT_KILL triggered"; it skips on broker-API availability, not on holidays (ISSUE)
- **Area and flow:** RPL (L9-397) and its schedule (CRG, CRT).
- **Issue category:** documentation against code; configuration; record keeping.
- **Intended behaviour and source:** RPL's docstring: "Run by cron at 16:15 IST"; a SOFT_KILL on a large variance (RPL L9, L16, L25, IS-036); SCH L841 (IS-042); the P1 design: EBR "subsumes the orphaned reconcile_pnl", whose generic `ZERODHA_API_KEY` "is never set in this deployment" (IS-119); SYSTEM_MAP: RPL retired after the shadow weeks (IS-125). HISTORICAL. The P1 design and SYSTEM_MAP intend RPL's retirement; RPL's own texts were not updated.
- **Actual code path:** CRG and CRT have no RPL entry (SN-S003); RPL L99-100 (generic variables); L273-285, L366 (`kill_switch=None`); L230-235, L287-296 (the note); L315-324 (`is_broker_api_available`).
- **Actual behaviour and effective value:** FACT: SN-S003, SN-S004, SN-S040, SN-S043. INTERPRETATION: a manual RPL run in this deployment would fail on credentials (SN-S010); a stored VARIANCE_MAJOR row would claim a kill that did not happen. Whether RPL was ever run is UNKNOWN / NOT ESTABLISHED (SN-U02).
- **Evidence:** SN-S003, SN-S004, SN-S010, SN-S040 to SN-S044.
- **Result and classification:** ISSUE (the stored note is a false record; the rest is text). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (c) fails (RPL is not run under the documented set-up). Not given.
- **Severity or impact:** minor for the schedule texts (basis: no order, exit, close, status, capital or alert changes); the note would mislead a reader of `pnl_reconciliation` if RPL were run.
- **Owner:** A12 (RPL); A16 (the schedule declarations).
- **Cross-reference:** SN-P01, SN-P07, SN-P15; SN-U02; EJ-06 (EBR writes the same table).
- **Rama:** not needed.

##### EJ-02 — `reconcile_positions.py`: a broker failure writes no row and is alerted only by the cron wrapper; a mismatch (exit 2) is reported as a FAILED job; a re-run duplicates the day's rows; the docstring's "CRITICAL alert" is an ERROR from RP; a generic-credential fallback and a literal default account (ISSUE)
- **Area and flow:** RP (L67-451) under the cron wrapper (A16's).
- **Issue category:** failure handling; alerting; record keeping (examined: consistency across components).
- **Intended behaviour and source:** RP's docstring: three statuses and a "CRITICAL alert"; the generic variables "are never set in this deployment" (RP L9-14, L86-88, IS-033); the schema comment lists ERROR among the stored statuses (SCH L909, L917, IS-042); the alarm debt list: "exit 2 is a business finding ... ⇒ a correct job reports as broken" (expected_alarms AD-2, L458-459, IS-133); the P1 design: EBR reads RP's rows, "if reconcile_positions was skipped/errored" EBR compares itself (IS-119). HISTORICAL.
- **Actual code path:** RP L244-254 (failure result, no row, no notifier call); L327-345 (plain INSERT); SCH L911-921 (no unique key); L300-315 (`severity="ERROR"`); L366-451 (exit codes and the wrapper); L67-72, L80-139 (credentials).
- **Actual behaviour and effective value:** FACT: SN-S010 to SN-S017. INTERPRETATION: on a broker failure EBR finds no RP rows and raises nothing from them (SN-S101).
- **Evidence:** SN-S010 to SN-S017, SN-S101; A04 CL-29, A02 K-32, A03 D-09 (inherited).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails (the wrapper's CRITICAL meets the docstring's "CRITICAL alert"; SN-S017). Not given.
- **Severity or impact:** not minor: a failed position check leaves no row for the 15:58 job and a correct mismatch is reported as a failure.
- **Owner:** A12 (RP); A16 (the wrapper's mapping).
- **Cross-reference:** SN-P02, SN-P03; EJ-03; EJ-09; AR-01 (the same symbol key in process).
- **Rama:** not needed.

##### EJ-03 — RP and EBR compare local trades of every product with the broker's `net` positions only, so a delivery trade raises MISSING_AT_BROKER on every day after its purchase (it is in holdings), a delivery sale raises ORPHAN_AT_BROKER, and a human position raises ORPHAN_AT_BROKER; the redesign's scope-to-intraday fix was not built (ISSUE)
- **Area and flow:** RP (L141-199) and EBR's positions dimension (L216-282).
- **Issue category:** intended against actual (the redesign); consistency with the broker's data model.
- **Intended behaviour and source:** FACT (web, 21-Dec-2026): "Equity positions carried overnight move to the holdings portfolio the next day" (IS-152); the operator's alarm list: the reconciler "is blind to delivery at T+1 ... will fire daily on a healthy book until the D-4(a) scope-to-intraday redesign ships" (IS-133); the redesign D-4 (a) (IS-120); the integrity audit IA-P8-04 (the sell-day face, IS-122); the P1 design's detection 1 (IS-119). HISTORICAL apart from the web fact.
- **Actual code path:** RP L141-199; EBR L216-282; no "holdings" in either (SN-S095).
- **Actual behaviour and effective value:** INTERPRETATION: SN-S095; every such case makes RP exit 2 (a CRITICAL job alert) and EBR's positions dimension ISSUES.
- **Evidence:** SN-S012, SN-S013, SN-S053, SN-S054, SN-S094, SN-S095.
- **Result and classification:** ISSUE. FACT; FACT (web); HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails (the legacy records accept the alarm as known debt until a redesign). Not given.
- **Severity or impact:** not minor: a healthy delivery book produces daily CRITICAL position alerts, which hide a real one.
- **Owner:** A12 (RP, EBR).
- **Cross-reference:** SN-P04; EJ-02; EJ-06; AR-10 (human positions).
- **Rama:** not needed.

##### EJ-04 — `eod_cleanup.py` cancels earlier-day orders locally without asking the broker, deletes the SmartTgt state of EXITING trades, previews a wider count in dry run than it changes, states ">7 days" against the configured 90, and stamps `localtime` (ISSUE, with minor parts)
- **Area and flow:** EC steps 1 to 4 (L105-272).
- **Issue category:** state; record keeping; documentation against code.
- **Intended behaviour and source:** EC's docstring (">7 days"; "after square-off, before EOD report", EC L9-11, IS-034); CFG `eod_cleanup.signal_retention_days` 90, trade-linked rows never pruned (CFG L481-484, IS-058); the store's time rule (A03 M-K1; A03 H-11, Q-14 inherited). HISTORICAL.
- **Actual code path:** EC L130-169 (local CANCELLED, no broker call); L138 (dry-run count without the trade-status condition); L172-189 (deletes `smart_tgt_state` of trades not OPEN or PARTIAL); L149, L161 (`datetime('now','localtime')`).
- **Actual behaviour and effective value:** FACT: SN-S020 to SN-S024. INTERPRETATION: an EXITING trade that stuck EXITING later reverts to OPEN (AR-30) without its SmartTgt state; an order still live at the broker is recorded CANCELLED (as AR-20).
- **Evidence:** SN-S020 to SN-S024, SN-S117; A03 H-04, U-09 (inherited).
- **Result and classification:** ISSUE (the docstring, the dry-run count and the time stamp are minor). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (c) not established. Not given.
- **Severity or impact:** not minor for the EXITING deletion and the local cancels (protection state and live orders); minor for the rest (texts and a preview count).
- **Owner:** A12 (EC); A11 (the SmartTgt state, boundary); A01 and A17 (the host zone, SN-U05).
- **Cross-reference:** SN-P05; SN-U05; AR-20; AR-30.
- **Rama:** not needed.

##### EJ-05 — `eod_verify.py` reads only the local database although its docstring and the runbook say it confirms all positions closed and sends "EOD VERIFIED"; when scheduled it can never record VERIFIED, because its P&L row is written three minutes later; ISSUES_FOUND goes out at INFO; it counts only 'PENDING' orders and has no product filter; an exception ends the run without a summary or heartbeat (ISSUE)
- **Area and flow:** EVF (L5-258) in the schedule.
- **Issue category:** intended against actual; alerting; documentation against code.
- **Intended behaviour and source:** EVF's docstring: "confirms all positions closed, orders settled" and its HONEST-VERIFY note (EVF L5-18, IS-035); the daily runbook: 15:55 "Confirms all positions closed"; "Check Telegram for 'EOD VERIFIED' message (15:55)" (IS-130); the P1 design: `eod_verify` is "local-only by design", to be retired at cutover (IS-119); the integrity audit IA-P8-01 (stuck PENDING since 08-Jul; HISTORICAL runtime claim, IS-122). HISTORICAL.
- **Actual code path:** EVF L80-128 (local reads); L144-159 (verdict, INSERT OR REPLACE); L206 (no `try`); L209-226 (`send_info` for every verdict); EBR writes `pnl_reconciliation` at 15:58 (SN-S056).
- **Actual behaviour and effective value:** FACT: SN-S030 to SN-S033, SN-S036. INTERPRETATION: SN-S035 (never VERIFIED in the scheduled sequence); a carried delivery trade opened today counts as an issue.
- **Evidence:** SN-S030 to SN-S036, SN-S102.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails (EVF's own HONEST-VERIFY note states that the live verdict is PENDING). Not given.
- **Severity or impact:** not minor: the operator's documented "EOD VERIFIED" check cannot pass, and ISSUES_FOUND is not raised above INFO.
- **Owner:** A12 (EVF); A16 (the schedule).
- **Cross-reference:** SN-P06; EJ-06 (the mismatch built on EVF's status); EJ-09.
- **Rama:** not needed.

##### EJ-06 — `eod_broker_reconcile.py`, the job built to "never false-VERIFY": its LEDGER dimension is always VERIFIED; its capital total is the last ledger row's `balance_after`; MARGIN is NOT_CHECKED at every scheduled run; its orders dimension compares unlike counts; its shadow `mismatch` follows EVF's construction (1 on clean days); the design's fourth detection (manual broker-side actions) is absent; it exits 0 and reports at INFO in shadow; a trade with two ENTRY rows counts twice (ISSUE)
- **Area and flow:** EBR (L4-475).
- **Issue category:** intended against actual (the design and the docstring); alerting; record keeping.
- **Intended behaviour and source:** EBR's docstring: "fm_ledger 3-balance invariant"; "DETECT + VERIFY + ALERT ONLY"; exit 0 for any recorded verdict (EBR L4-35, IS-037); the P1 design: four detections (orphan positions, capital drift, ledger drift with the 3-balance invariant, manual broker-side actions), "never a false VERIFIED", cron `critical: true` (IS-119); CFG `eod_reconcile.authoritative` false, SHADOW, alerts INFO (IS-057); the integrity audit IA-P8-01 to IA-P8-03 (IS-122); SYSTEM_MAP: retirement of EVF and RPL after "≥2 clean shadow weeks" (IS-125). HISTORICAL.
- **Actual code path:** EBR L441-458 (`(True, total)` and `(True, 0.0)`); L205-209 (margin window to 15:45); L216-282 (the counts; the LEFT JOIN of SS L1432-1466); L291-295, L392-402 (`mismatch`); L304-313 ("VARIANCE"); L337-430 (exit 0); L410-420 (`send_info` in shadow); L52-53 (loads `.env`).
- **Actual behaviour and effective value:** FACT: SN-S052 to SN-S059, SN-S062. INTERPRETATION: SN-S060, SN-S061; no code compares broker exit fills with the local closure labels (repository search of EBR); the capital comparison would compare the broker's net with a per-bucket value (0.0 after the RESET_PNL row, IA-P8-03) once the margin window allowed it. Whether a trade was counted twice is UNKNOWN / NOT ESTABLISHED (SN-U06).
- **Evidence:** SN-S050 to SN-S062; A03 U-22, Q-22 and OIR A03-37 (inherited).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered for the LEDGER dimension: (a), (b) and (c) hold (every scheduled run); (d) fails (the code's own comment treats a readable ledger as OK and leaves the invariant to CHECK7). Not given.
- **Severity or impact:** not minor: the shadow evidence that was to justify retiring EVF and RPL cannot show agreement, and two of the design's checks never report.
- **Owner:** A12 (EBR); A09 (the ledger's meaning, as recorded).
- **Cross-reference:** SN-P08, SN-P16; SN-U06; EJ-03; EJ-05; EJ-07.
- **Rama:** not needed.

##### EJ-07 — The P&L checks after the close use three tolerances (the runbook's Rs 5, RPL's 10 and 100, EVF's and EBR's 100) and compare the broker's `realised` with the local net P&L, whose basis against the broker's figure is not established (ISSUE; OPEN QUESTION on the basis)
- **Area and flow:** RPL, EVF and EBR's P&L comparisons; the runbook's manual check.
- **Issue category:** intended against actual (conflicting sources); capital and P&L.
- **Intended behaviour and source:** the daily runbook: "Compare against Zerodha 'Today's P&L' — must match within Rs 5" (IS-130); CFG `eod_reconcile.pnl_tolerance` 100.0 (IS-057); RPL L47-48 (10 and 100, IS-036); EVF L55 (100.0, IS-035). HISTORICAL. The sources differ (IC-10).
- **Actual code path:** RPL L210-240; EVF L55-98; EBR L108-202 with CFG L477-479.
- **Actual behaviour and effective value:** FACT: SN-S031, SN-S041, SN-S042, SN-S055. OPEN QUESTION: SN-S096 (whether `realised` is before or after charges; the pages read do not say).
- **Evidence:** SN-S031, SN-S041, SN-S042, SN-S055, SN-S096; A04 CG-05, CG-15 (inherited).
- **Result and classification:** ISSUE (intent conflict IC-10); OPEN QUESTION (the basis). FACT; HISTORICAL. KNOWN DEFECT not considered.
- **Severity or impact:** not established: depends on the basis (SN-S096).
- **Owner:** A12 (RPL, EVF, EBR); A10 and A11 (the local `net_pnl`, boundary).
- **Cross-reference:** SN-P12; AR-04 (CHECK1's exit price); EJ-06.
- **Rama:** not needed for the record; the basis stays an OPEN QUESTION for the broker's documentation.

##### EJ-08 — On a normal day the 15:15 force close's soft kill is active when EOD fires, so EOD neither sets nor resumes a kill and the kill stays on with the force-close reason; the config comment says the force close will "close all positions", which it does not; the paper-mode crash-test reports expect "Kill switch inactive at EOD (auto_resume)" (ISSUE)
- **Area and flow:** the force close (OM L794-867; MAIN L688-724; A04's and A13's) and its effect on EOD (EOD L380-392, L536-544).
- **Issue category:** documentation against code; consistency across components.
- **Intended behaviour and source:** CFG `circuit_breaker.force_close_time` comment: "force-cancel all pending entries + close all positions at this IST time" (CFG L738-740, IS-059); MAIN's callback comment: the earlier "will close all positions" wording removed; EOD closes intraday at 15:17 (MAIN L688-724, IS-040); M22 EOD5 and LD EOD4: resume only a kill EOD set (IS-071, IS-094); the crash-test report: "Kill switch inactive at EOD (auto_resume)" (IS-140; paper, earlier code, HISTORICAL; outside the live-only scope). HISTORICAL.
- **Actual code path:** OM L794-867 (cancels tracked entry legs, then the callback); MAIN L688-724 (`soft_kill(reason="circuit_breaker_force_close_15:15")`); EOD L380-392 (no soft kill when one is active), L536-544 (resume only if EOD set it); KS L119-125 (scheduled reasons).
- **Actual behaviour and effective value:** FACT: SN-S080 to SN-S083. INTERPRETATION: SN-S083 (the kill held for the rest of the day; EOD's resume reached only when the force close had not fired by 15:17); the CFG comment does not match the code (SN-S084).
- **Evidence:** SN-S080 to SN-S085; EM-S003 (the CFG comment); EM-S047; A04 MO-17, OIR A04-23 (inherited).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT not considered (the held kill matches LD EOD4's rule; the text does not).
- **Severity or impact:** not minor for the operator's reading of the kill state after the close (it is on every evening, IA-P8-05 (a), HISTORICAL); minor for the CFG comment.
- **Owner:** A12 (the effect on the close); A04 (the force-close mechanics, MO-17); A13 (the kill state).
- **Cross-reference:** SN-P10, SN-P17; EQ-01, EQ-02; EJ-10.
- **Rama:** not needed.

##### EJ-09 — The report chain after the close depends on its order (EVF reads a P&L row written after it; a failed RP leaves EBR without RP evidence), and only RP raises a position difference above INFO; EVF and EBR send INFO and their failures show only as a missing heartbeat, while the P1 design declares EBR `critical: true` (ISSUE)
- **Area and flow:** the 15:45 to 15:58 jobs and their alerts (SN-S100 to SN-S103).
- **Issue category:** alerting; consistency across components.
- **Intended behaviour and source:** the P1 design: EBR cron `critical: true`, "monitored (writes a cron_heartbeat)"; ISSUES and UNVERIFIED at CRITICAL "once authoritative, INFO in shadow" (IS-119); CRG declares EBR `critical: true` (IS-061); the runbook's EOD table (IS-130). HISTORICAL.
- **Actual code path:** EVF L209-226, L241; EBR L410-420, L337-430; no HeartbeatTimer in EVF or EBR (SN-S004, SN-S017).
- **Actual behaviour and effective value:** INTERPRETATION: SN-S101, SN-S103. With `critical: true` declared, the wrapper that would raise a CRITICAL for a failed critical job is not used by EVF and EBR.
- **Evidence:** SN-S004, SN-S006 (no script reads the in-process close's log row), SN-S017, SN-S033, SN-S051, SN-S100 to SN-S103.
- **Result and classification:** ISSUE (with a MATCH part: INFO in shadow is what the design and CFG intend). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT not considered.
- **Severity or impact:** not minor: a failing verification job raises no alert of its own.
- **Owner:** A12 (EVF, EBR); A16 (the heartbeat wrapper and drift check).
- **Cross-reference:** SN-P13; EJ-02; EJ-05; EJ-06.
- **Rama:** not needed.

##### EJ-10 — The operator documents disagree with each other and with the code on a restart after 15:15: the daily runbook says exit 4 is "the COMMON case" and the kill "persists overnight by design"; RUNBOOK says it "auto-clears on restart (no open positions)"; the code clears a same-day scheduled kill only when no OPEN, PARTIAL or PENDING_FILL trade exists, and clears any earlier-day kill at the next boot (ISSUE; documentation conflict IC-09)
- **Area and flow:** the next-session clear (MAIN L2257-2290; KS L315-441; A13's code at the interface) as it affects the close.
- **Issue category:** documentation against code; consistency across components.
- **Intended behaviour and source:** the daily runbook L186-195 (IS-131); RUNBOOK L140 (IS-132); the integrity audit IA-P8-05 (a): the nightly report's "needs deploy/resume.sh before market open" is wrong because the kill "auto-clears overnight" (IS-122). HISTORICAL. The sources conflict.
- **Actual code path:** MAIN L2257-2265 (`clear_stale_state(today)`, `auto_clear_scheduled_kill()`); KS L366-441 (scheduled reason, not HARD_KILL, no OPEN, PARTIAL or PENDING_FILL trade of any product); MAIN L2268-2290 (HALT, exit 4 without `--resume`).
- **Actual behaviour and effective value:** FACT: SN-S110, SN-S112. INTERPRETATION: SN-S111 (a same-day restart after 15:15 with a carried delivery trade open stops in HALT until a manual resume; with no open trade it clears; the next day's boot clears it). Whether such a restart happened is UNKNOWN / NOT ESTABLISHED (SN-U04).
- **Evidence:** SN-S110 to SN-S112.
- **Result and classification:** ISSUE (documentation conflict IC-09). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT not considered.
- **Severity or impact:** not minor: an operator following either document can misjudge a restart.
- **Owner:** A13 (the clears and the HALT); A12 (the effect on the close); the documents' owner (A13 and A16, boundary).
- **Cross-reference:** SN-P14; SN-U04; EJ-08.
- **Rama:** not needed.

##### EJ-11 — The next session: the state the close relies on is kept in memory and restarts empty (CHECK6's cycle count, CHECK9's block list, the alert backoff, the human-order set, the MIS pass flags, the force-close date); after a restart A12's non-terminal 'EOD' and 'SL' rows are rebuilt into A11's fill map, so their fills close the trade through the order placer as OWN_EOD or OWN_SL, while without a restart the same fills close nothing until CHECK1 (ISSUE)
- **Area and flow:** restart and boot (MAIN L3880-3961, L3952-3955); ORC L340-413; OP L773-834 and SS L1041-1078 (A11's and A03's code at the interface).
- **Issue category:** restart and recovery; consistency across components.
- **Intended behaviour and source:** the order placer's B.1 docstring: after a restart, non-terminal SL, TGT and EOD exit legs of open trades are put back so that a fill "closes in DB" (OP L773-800, IS-180); the vocabulary's "OWN_EOD ... written by eod_squareoff" (IS-112); M22 EOD1 "PositionClosed via order_monitor fill flow" (IS-071). HISTORICAL. No source states that the reconciler's counters must survive a restart.
- **Actual code path:** ORC L340-413 (counters and sets in memory); MAIN L3952 (`order_monitor.rehydrate_from_store`), L3955 (`order_placer.rehydrate_fill_map`); SS L1041-1078 (non-terminal orders of any trade, statuses PENDING, SUBMITTED, OPEN, PARTIAL, TRIGGER_PENDING); OP L816-834 (legs SL, TGT, EOD); OP L415-419, L2299 (leg EOD → exit reason EOD_SQUAREOFF); `orders/order_manager.py` L99-109 (EOD_SQUAREOFF → OWN_EOD, SL_HIT → OWN_SL).
- **Actual behaviour and effective value:** FACT: SN-S115; after a restart the EOD PASS 2 and promotion rows (status 'OPEN'), CHECK9's emergency row and G5b's SL row (status 'PENDING') are re-tracked and put in the fill map. INTERPRETATION (HO-P02, lead 2's restart route, re-proved on the A12 side by static reading): a fill of such a row after a restart closes the trade through the order placer's exit-fill handler with closure OWN_EOD or OWN_SL; the same fill without a restart leaves the trade OPEN until CHECK1 (AR-07, EQ-17); EOD residual exits and MIS exits have no row and are not rebuilt. Whether the restart route occurred is UNKNOWN / NOT ESTABLISHED (HO-U02).
- **Evidence:** SN-S113 to SN-S117; HO-S010; RC-S071, RC-S074; A04 MO-09 (inherited).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT not considered. Who follows exits placed by A12 stays OPEN FOR RAMA under OIR A11-03 (carried; not resolved here).
- **Severity or impact:** not minor: the closing path, the capital release and the closure label of one exit depend on whether the process restarted.
- **Owner:** A12 (ORC, EOD rows); A11 and A10 (the fill map and handler, boundary); A04 (the order monitor).
- **Cross-reference:** SN-P17; HO-P02; HO-U02 (occurrence, EJ-13); lead 2 and lead 6 (section 4.3); EQ-17; AR-07; AR-15; OIR A11-03, A11-64 (inherited).
- **Rama:** not needed (OIR A11-03 carried).

##### EJ-12 — `backfill_closure_source_w8.py` is fixed to the live database with no `--db` option, its `--revert-file` writes without `--commit`, it leaves `exit_mechanism` NULL, and its figures "against production" are HISTORICAL; it is unscheduled and "NOT RUN" by its own text (ISSUE (minor))
- **Area and flow:** BF (L4-316).
- **Issue category:** record keeping; operational safety (examined: consistency).
- **Intended behaviour and source:** BF's docstring: dry run by default, `--commit` to write, "NOT RUN. WRITTEN FOR REVIEW ... it is Rama's decision, not mine" (BF L4-41, IS-039; HISTORICAL attribution); the contract's `exit_mechanism` "never guessed" (IS-113). HISTORICAL.
- **Actual code path:** BF L66, L95-109 (fixed path); L195-196, L299-316 (revert before the commit test); L240-247 (no mechanism).
- **Actual behaviour and effective value:** FACT: SN-S070 to SN-S074. Whether BF was run is UNKNOWN / NOT ESTABLISHED (SN-U02).
- **Evidence:** SN-S070 to SN-S075.
- **Result and classification:** ISSUE (minor). FACT; HISTORICAL. KNOWN DEFECT not considered.
- **Severity or impact:** minor: basis — a one-shot script, unscheduled; `closure_source` is read by the dashboard and the backfill only (RC-S072).
- **Owner:** A12 (BF).
- **Cross-reference:** SN-P01, SN-P09; SN-U02; AR-08 (the re-typed literals).
- **Rama:** not needed.

##### EJ-13 — Runtime of the end-of-day jobs and the next session (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** all of part EJ.
- **Issue category:** evidence gap.
- **Intended behaviour and source:** Document 06, section 4.2.
- **Actual code path:** not applicable.
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED: SN-U01 to SN-U06; HO-U02. The legacy's own runtime claims (IA-P8-01's counts, BF's figures, the crash-test reports) are HISTORICAL and not surviving evidence in the clone.
- **Evidence:** SN-U01 to SN-U06; HO-U02.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED.
- **Severity or impact:** not established.
- **Owner:** A12.
- **Cross-reference:** HO-U01; EJ-01, EJ-04, EJ-06, EJ-10, EJ-11, EJ-12; lead 7 (section 4.3).
- **Rama:** not needed.

### 8.4 MATCH records

| ID | Area and flow | Intended behaviour and source (HISTORICAL) | Actual code path and behaviour (FACT unless marked) | Evidence | Result; owner; cross-reference |
|---|---|---|---|---|---|
| EJ-30 | The four scheduled jobs and their order | CRG (IS-061); the P1 design's cron slot: EBR after RP and after settle, alongside EVF in shadow (IS-119) | RP 15:45, EC 15:50, EVF 15:55, EBR 15:58, market days only | SN-S001, SN-S002, SN-S005 (the later jobs and the scripts' stated places in the order) | MATCH (the dependency issues are EJ-09). Owner A16 (declarations); A12 |
| EJ-31 | EBR standalone with its own credentials | The P1 design: standalone, process-independent, `_resolve_credentials` (IS-119); EBR L4-8 (IS-037) | EBR L376-384, L432-438 | SN-S050, SN-S052 | MATCH. Owner A12 |
| EJ-32 | EBR never VERIFIED on an unread broker dimension | The P1 design: "broker-unreachable ⇒ UNVERIFIED ... never a false VERIFIED" (IS-119) | EBR L108-202: a None broker field makes its dimension UNVERIFIED and the overall UNVERIFIED | SN-S055 | MATCH for positions, orders and P&L (LEDGER and MARGIN are EJ-06). Owner A12 |
| EJ-33 | EBR consumes RP's rows | The P1 design: any non-OK `position_reconciliation` row stops VERIFIED (IS-119) | EBR L249-282 (`position_recon_issue`); L108-202 | SN-S054, SN-S055 | MATCH (a failed RP leaves no rows, EJ-02). Owner A12 |
| EJ-34 | EBR writes the day's P&L row | The P1 design: "Subsumes the orphaned reconcile_pnl" (IS-119) | EBR L304-313 (`upsert_pnl_reconciliation`) | SN-S056 | MATCH (the "VARIANCE" status is EJ-06). Owner A12 |
| EJ-35 | EBR's shadow alert level | CFG `eod_reconcile.authoritative` false, alerts INFO (IS-057); the P1 design's phase S (IS-119) | EBR L410-420 | SN-S051 | MATCH. Owner A12 |
| EJ-36 | EC's retention and protection of trade-linked rows | CFG L481-484 (90 days; trade-linked never pruned, IS-058) | EC L211-272 (retention from CFG; rows with a linked trade kept) | SN-S023 | MATCH (the ">7 days" text is EJ-04). Owner A12 |
| EJ-37 | EVF's P&L states | EVF's HONEST-VERIFY note: no usable row → NOT CHECKED → PENDING (IS-035) | EVF L65-98, L144-153 | SN-S031, SN-S032, SN-S034 | MATCH (its place in the schedule is EJ-05). Owner A12 |
| EJ-38 | The force-close alert text and delivery carry | EOD6; the alert texts changed 03-Aug (expected_alarms L361-371, IS-133); MAIN's comment (IS-040) | MAIN L688-724: "EOD squareoff closes INTRADAY (MIS/CO) positions at 15:17"; delivery "carried by design" | SN-S082, SN-S118 | MATCH (the CFG comment is EJ-08). Owner A13; A12 |
| EJ-39 | BF's safety structure | BF's docstring: dry run by default, backup and verify, refusal on two own legs (IS-039) | BF L95-316 | SN-S071 | MATCH (the revert path and the fixed database are EJ-12). Owner A12 |
| EJ-40 | The carried positions at the close | EOD6; M22 EOD6 (IS-013, IS-072); the force-close alert (IS-040) | EOD selects intraday ENTRY products (EM-S048); MIS selects MIS positions (EM-S018); the startup CNC check warns only (RC-S066) | SN-S118 | MATCH. Owner A12; A11 (the next session's protection) |

### 8.5 Handoffs to other topics

- A13: the restart clears and the HALT (EJ-10), and the operator documents' conflict on them.
- A16: the jobs' declared `critical` flags against the absence of the heartbeat wrapper in EVF and EBR (EJ-09); the RPL and BF entries absent from the registry (EJ-01).
- A04: the 15:15 mechanics (A04 MO-17; OIR A04-23), as recorded.
- A11 and A10: the fill-map rebuild after a restart (EJ-11), as recorded in OIR A11-64.

### 8.6 Totals

EJ records: ISSUE 12 (EJ-01 to EJ-12), UNKNOWN / NOT ESTABLISHED 1 (EJ-13), MATCH 11 (EJ-30 to EJ-40). KNOWN DEFECT (provisional) given 0. IDs EJ-14 to EJ-29 are not used.

### 8.7 Could not establish

- Whether the broker's `realised` is before or after charges (EJ-07; SN-S096).
- The runtime of the jobs and of the restart route (EJ-13).
