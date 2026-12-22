## 8. Part EJ — The end-of-day jobs, the report chain, the 15:15 force close, the broker rules and the next session (STUDY sections 7 to 11; evidence file `A12_EOD_SCRIPTS_RECONCILIATION_REPORTS_AND_NEXT_SESSION_2026-12-21.md`)

### 8.1 Scope, method and the intent-source search record

- Scope: the six scripts `scripts/reconcile_positions.py` (RP), `scripts/eod_cleanup.py` (EC), `scripts/eod_verify.py` (EVF), `scripts/reconcile_pnl.py` (RPL), `scripts/eod_broker_reconcile.py` (EBR) and `scripts/backfill_closure_source_w8.py` (BF); the effect of the 15:15 force close on the close (D-61 D3: mechanics A04, kill state A13); the broker rules read for the close; the next-session handoff, with the restart route of lead 2 (HO-P02). The cron declarations (A16), the kill switch's clears (A13), the order monitor (A04) and the service self-exit (A01) are cited at the interface.
- Method: as section 5.1; every statement SN-S001 to SN-S118 compared with its sources; each point SN-P01 to SN-P17 and each item SN-U01 to SN-U06 disposed of in section 8.2.
- Intent-source search record: the scripts' docstrings and comments (IS-033 to IS-039); MAIN's force-close callback (IS-040); the schema comments (IS-042); configuration and the cron registry (IS-057 to IS-059, IS-061); the P1 broker-reconcile design (IS-119), the reconciliation redesign (IS-120), the integrity audit's P8 items (IS-122) and SYSTEM_MAP's P1 entry (IS-125); the operator documents (IS-130 to IS-133); the paper-mode crash-test reports (IS-140, HISTORICAL, paper); the broker pages (IS-150 to IS-152); the order placer's restart rehydration docstring (OP L773-800, IS-180; A11's file, interface only); the sources added in Revision 1 (IS-240 to IS-246). Search terms: "reconcile", "backfill", "VERIFIED", "PENDING", "ledger", "invariant", "holdings", "delivery", "force_close", "15:15", "resume", "HALT", "exit 4", "rehydrate", "market_protection" over `docs/`, `config/` and `scripts/`.

### 8.2 Disposition of every allocated item

#### 8.2.1 STUDY points allocated to EJ

| Point | Subject (short) | Record(s) | Result |
|---|---|---|---|
| SN-P01 | RPL and BF unscheduled; texts describe a 16:15 cron job | EJ-01; EJ-12 | ISSUE (minor) |
| SN-P02 | RP's credential fallback, literal default account, "CRITICAL alert" text | EJ-02 | ISSUE |
| SN-P03 | RP's broker failure writes no row; duplicate rows; symbol-keyed map | EJ-02 | ISSUE |
| SN-P04 | RP and EBR compare with `net` only: delivery and human positions | EJ-03 | ISSUE |
| SN-P05 | EC's local cancels, dry-run count, EXITING SmartTgt deletion, ">7 days", `localtime` | EJ-04 | ISSUE (with minor parts; the time stamp KNOWN DEFECT (provisional) as A03 U-07, inherited) |
| SN-P06 | EVF local only, never VERIFIED when scheduled, INFO for ISSUES_FOUND, narrow counts, no heartbeat on exception | EJ-05; EJ-14; EJ-15 | ISSUE |
| SN-P07 | RPL's soft kill never wired; generic credentials | EJ-01 | ISSUE |
| SN-P08 | EBR: LEDGER always VERIFIED, MARGIN always NOT_CHECKED, orders unlike counts, shadow mismatch by construction, exit 0 and INFO, "VARIANCE" | EJ-06 | ISSUE |
| SN-P09 | BF fixed to the live database; HISTORICAL figures; unmapped `exit_mechanism` | EJ-12 | ISSUE (minor) |
| SN-P10 | the force-close soft kill held after EOD; EOD's resume only on days without it; CFG "close all positions" | EJ-08 | ISSUE (minor), with a MATCH part |
| SN-P11 | MARKET exits without `market_protection` | EQ-08; AR-16 | ISSUE (recorded there; question Q-03) |
| SN-P12 | the basis of the P&L comparisons | EJ-07 | ISSUE; OPEN QUESTION (basis) |
| SN-P13 | the order dependency of the report chain; alert levels after the close | EJ-09 | ISSUE |
| SN-P14 | a same-day restart with an open delivery trade ends in HALT | EJ-10 | ISSUE (documentation conflict IC-09) |
| SN-P15 | RPL skips on broker-API availability, not holidays; the VARIANCE_MAJOR note claims a SOFT_KILL | EJ-01 | ISSUE |
| SN-P16 | EBR's double count through two ENTRY rows; EBR loads `.env` itself | EJ-06 | ISSUE (latent part) |
| SN-P17 | in-memory state lost at a restart; the crash-test "Kill switch inactive at EOD (auto_resume)" | EJ-11; EJ-08 | ISSUE (EJ-08 minor) |

#### 8.2.2 STUDY UNKNOWN items allocated to EJ

| Item | Record | Result |
|---|---|---|
| SN-U01 | EJ-13 | UNKNOWN / NOT ESTABLISHED |
| SN-U02 | EJ-01, EJ-12, EJ-13 | RPL: UNKNOWN / NOT ESTABLISHED. BF: HISTORICAL record of one committed run on 28-Jul-2026, 09:09:15 IST (`docs/audit/w8_backfill_run_28jul2026.md` L3-8, L30-40) |
| SN-U03 | EQ-08, AR-16, EJ-13 | UNKNOWN / NOT ESTABLISHED |
| SN-U04 | EJ-10, EJ-13 | UNKNOWN / NOT ESTABLISHED |
| SN-U05 | EJ-04, EJ-13 | UNKNOWN / NOT ESTABLISHED (A01's and A17's) |
| SN-U06 | EJ-06, EJ-13 | UNKNOWN / NOT ESTABLISHED |

#### 8.2.3 The restart route of lead 2 (HO-P02)

Examined in EJ-11 (section 8.3): which A12 rows are rebuilt into A11's fill map after a restart, and how a trade they close is classified.

### 8.3 ISSUE and UNKNOWN records

##### EJ-01 — `reconcile_pnl.py` is not scheduled although its docstring and the schema comment say it runs at 16:15; it uses the generic credentials that RP's own docstring says are never set; its soft kill is never wired, yet its VARIANCE_MAJOR note says "SOFT_KILL triggered"; it skips on broker-API availability, not on holidays (ISSUE)
- **Area and flow:** RPL (L9-397) and its schedule (CRG, CRT).
- **Issue category:** intended against actual (documentation; a schedule and a kill that are not wired); flow and state (a false stored note) (examined: failure handling).
- **Intended behaviour and source:** RPL's docstring: "Run by cron at 16:15 IST"; a SOFT_KILL on a large variance (RPL L9, L16, L25, IS-036); SCH L841 (IS-042); the P1 design: EBR "subsumes the orphaned reconcile_pnl", whose generic `ZERODHA_API_KEY` "is never set in this deployment" (IS-119); SYSTEM_MAP: RPL retired after the shadow weeks (IS-125). HISTORICAL. The P1 design and SYSTEM_MAP intend RPL's retirement; RPL's own texts were not updated.
- **Actual code path:** CRG and CRT have no RPL entry (SN-S003); RPL L99-100 (generic variables); L273-285, L366 (`kill_switch=None`); L230-235, L287-296 (the note); L315-324 (`is_broker_api_available`).
- **Actual behaviour and effective value:** FACT: SN-S003, SN-S004, SN-S040, SN-S043. INTERPRETATION: a manual RPL run in this deployment would fail on credentials (SN-S010); a stored VARIANCE_MAJOR row would claim a kill that did not happen. Whether RPL was ever run is UNKNOWN / NOT ESTABLISHED (SN-U02). INTERPRETATION: a manual run at 16:15, the time its docstring names, would also replace the day's row that EBR wrote at 15:58 by an ERROR row without a broker figure (RPL L99-105, L187-208; SCH L846; SS L3249-3255). FACT: a `positions()` answer that is not a dictionary is read as a broker P&L of 0.0 (L115-119).
- **Evidence:** SN-S003, SN-S004, SN-S010, SN-S040 to SN-S044.
- **Result and classification:** ISSUE (the stored note is a false record; the rest is text). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (c) fails (RPL is not run under the documented set-up); for the kill (d) also fails: RPL's own comment says "standalone: log CRITICAL, manual intervention" (L366), against its docstring (L16, L25, L48). Not given.
- **Severity or impact:** minor for the schedule texts (basis: no order, exit, close, status, capital or alert changes); not minor for a manual run: a stored status and figure are lost, and the note would mislead a reader of `pnl_reconciliation`.
- **Owner:** A12 (RPL); A16 (the schedule declarations).
- **Cross-reference:** SN-P01, SN-P07, SN-P15; SN-U02; EJ-06 (EBR writes the same table).
- **Rama:** not needed.

##### EJ-02 — `reconcile_positions.py`: a broker failure writes no row, and neither does a flat day, and the failure is alerted only by the cron wrapper; a mismatch (exit 2) is reported as a FAILED job; a re-run duplicates the day's rows; the docstring's "CRITICAL alert" is an ERROR from RP; a generic-credential fallback and a literal default account (ISSUE)
- **Area and flow:** RP (L67-451) under the cron wrapper (A16's).
- **Issue category:** failure handling (an ERROR result that is not stored); flow and state (rows that a re-run repeats); consistency across components (the exit status's meaning) (examined: intended against actual).
- **Intended behaviour and source:** RP's docstring: three statuses and a "CRITICAL alert"; the generic variables "are never set in this deployment" (RP L9-14, L86-88, IS-033); the schema comment lists ERROR among the stored statuses (SCH L909, L917, IS-042); the alarm debt list: "exit 2 is a business finding ... ⇒ a correct job reports as broken" (expected_alarms AD-2, L458-459, IS-133); the P1 design: EBR reads RP's rows, "if reconcile_positions was skipped/errored" EBR compares itself (IS-119). HISTORICAL.
- **Actual code path:** RP L244-254 (failure result, no row, no notifier call); L327-345 (plain INSERT); SCH L911-921 (no unique key); L300-315 (`severity="ERROR"`); L366-451 (exit codes and the wrapper); L67-72, L80-139 (credentials).
- **Actual behaviour and effective value:** FACT: SN-S010 to SN-S017. (1) The result with status ERROR is built (L248-254) and returned before the insert loop (L296-298), so the failed day has no row; a credential failure returns 1 earlier, also without a row (L401-407). (2) A flat day writes no row either (L256-298), so the table cannot tell "checked, nothing open" from "failed". (3) Differing quantities give QTY_MISMATCH (L270-272). Two product rows of one symbol leave one entry, the last one read (RP L163-168; EBR L227-230; SN-P03). (4) A second run on the same day adds rows (RP L327-345), and EBR reads all rows of the date (EBR L272-278), so an early non-OK row keeps its positions dimension at ISSUES after a clean re-run (A03 H-13, inherited). INTERPRETATION: on a broker failure EBR finds no RP rows and raises nothing from them (SN-S101).
- **Evidence:** SN-S010 to SN-S017, SN-S101; A04 CL-29, A02 K-32, A03 D-09, U-23, H-13 (inherited); `docs/audit/audit_05jul2026.md` L261, L281, L759, L801 and IA L2778-2779 (HISTORICAL).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered. Alert word: (d) fails (the wrapper's CRITICAL meets the docstring's "CRITICAL alert"; SN-S017). Lost ERROR row: (c) fails (the script does not state that it stores the error case; the schema comment lists a value set only; A03 U-23, inherited). Not given.
- **Severity or impact:** not minor: a failed position check leaves no row for the 15:58 job and a correct mismatch is reported as a failure.
- **Owner:** A12 (RP); A16 (the wrapper's mapping).
- **Cross-reference:** SN-P02, SN-P03; EJ-03; EJ-09; AR-01 (the same symbol key in process).
- **Rama:** not needed.

##### EJ-03 — RP and EBR compare local trades of every product with the broker's `net` positions only, so a delivery trade raises MISSING_AT_BROKER on every day after its purchase (it is in holdings), a delivery sale raises ORPHAN_AT_BROKER, and a human position raises ORPHAN_AT_BROKER, while a carried holding without an open local trade raises nothing, so an OK result does not show a flat book; the redesign's scope-to-intraday fix was not built (ISSUE)
- **Area and flow:** RP (L141-199) and EBR's positions dimension (L216-282).
- **Issue category:** intended against actual (the redesign); consistency across components (the broker's data model) (examined: weakness).
- **Intended behaviour and source:** FACT (web, 21-Dec-2026): "Equity positions carried overnight move to the holdings portfolio the next day" (IS-152); RP's docstring: missing means "in system but not at broker" (L5-7, IS-033); the operator's alarm list "lowers the ALARM, never the CHECK" (L5) and says that the reconciler "is blind to delivery at T+1 ... will fire daily on a healthy book until the D-4(a) scope-to-intraday redesign ships" (IS-133); the redesign D-4 (a): it "removes the false CRITICAL, removes the green-check-that-cannot-go-red" (IS-120); the pending list, F1: "a 15:45 SUCCESS is NOT evidence the book is flat" (IS-242); the integrity audit IA-P8-04 (the sell-day face, IS-122); the P1 design's detection 1 (IS-119). HISTORICAL apart from the web fact.
- **Actual code path:** RP L141-199; EBR L216-282; no "holdings" in either (SN-S095).
- **Actual behaviour and effective value:** INTERPRETATION: SN-S095; every such case makes RP exit 2 (a CRITICAL job alert) and EBR's positions dimension ISSUES. INTERPRETATION: a carried holding whose local trade is closed or absent is in neither symbol map, so RP writes no row and returns 0 and EBR's positions dimension is VERIFIED (RP L256-298; EBR L126-141). Delivery trading is switched on in the committed configuration (CFG L142, L149, L155), so neither half is latent.
- **Evidence:** SN-S012, SN-S013, SN-S053, SN-S054, SN-S094, SN-S095.
- **Result and classification:** ISSUE. FACT; FACT (web); HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) and (d) hold: RP's docstring defines missing as "in system but not at broker", the redesign wants "the false CRITICAL" removed, and the alarm list "lowers the ALARM, never the CHECK". (c), and with it (b), is not established: that a carried holding is absent from `positions()` is known only from a published page and HISTORICAL records (as EQ-08 and AR-16). Not given.
- **Severity or impact:** not minor: a healthy delivery book produces daily CRITICAL position alerts, which hide a real one, and a holding that the system no longer tracks is not reported by RP or EBR.
- **Owner:** A12 (RP, EBR).
- **Cross-reference:** SN-P04; EJ-02; EJ-06; AR-10 (human positions). AR-44 (the start-up check with the same blind spot).
- **Rama:** not needed.

##### EJ-04 — `eod_cleanup.py` writes CANCELLED on earlier-day order rows without asking the broker, so an order that was filled or rejected can get a false final status, deletes the SmartTgt state of EXITING trades, previews a wider count in dry run than it changes, states ">7 days" against the configured 90, and stamps `localtime` (ISSUE, with minor parts; the time stamp KNOWN DEFECT (provisional) as A03 U-07, inherited)
- **Area and flow:** EC steps 1 to 4 (L105-272).
- **Issue category:** flow and state (a final status without a broker read; a state deleted too early); intended against actual (documentation) (examined: consistency across components).
- **Intended behaviour and source:** EC's docstring names the four steps: "Mark stale PROCESSING signals as EXPIRED", "Mark stale OPEN/SUBMITTED/PENDING/TRIGGER_PENDING orders as CANCELLED", "Delete orphaned smart_tgt_state rows", "Prune old signal fingerprints (>7 days)" (EC L4-9), "after square-off, before EOD report" (L11) (IS-034); CFG `eod_cleanup.signal_retention_days` 90, trade-linked rows never pruned (CFG L481-484, IS-058); the store's time rule (A03 M-K1; A03 H-11, Q-14 inherited). HISTORICAL.
- **Actual code path:** EC L130-169 (local CANCELLED, no broker call); L138 (dry-run count without the trade-status condition); L172-189 (deletes `smart_tgt_state` of trades not OPEN or PARTIAL); L149, L161 (`datetime('now','localtime')`).
- **Actual behaviour and effective value:** FACT: SN-S020 to SN-S024. INTERPRETATION: (1) step 2 does what its own text says; the row of an earlier day that was filled or rejected without a local update is recorded CANCELLED. No live order is involved: the system's regular orders are day orders and only earlier days are taken; the in-process sweep marks the rows of terminal trades first, at boot and in each EOD fire (AR-20). (2) Step 3 also deletes the state of an EXITING trade; if that trade reverts to OPEN (AR-30) it has no SmartTgt state. (3) The dry-run count of step 2 is wider than the action (A03 U-04, inherited). (4) PARTIAL and "TRIGGER PENDING" rows and active orders of REJECTED* trades are never cleaned, and the next morning's pre-flight counts them (A03 U-05, inherited). (5) The time stamp is host-local text without an offset (A03 U-07, inherited).
- **Evidence:** SN-S020 to SN-S024, SN-S117; A03 H-04, U-04, U-05, U-06, U-07, U-09 (inherited).
- **Result and classification:** ISSUE (the docstring's ">7 days" and the dry-run count are minor). Basis: step 2, a weakness shown by the code (a final status written without a broker read); step 3, "orphaned" against a predicate that takes EXITING trades. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered. Step 2: (d) fails (the docstring says "Mark stale ... as CANCELLED"). Dry-run count: (c) fails (A03 U-04, inherited). Step 3: (d) not established (what "orphaned" includes; A03 U-06, inherited; section 8.7). Not given for these three. The time stamp: KNOWN DEFECT (provisional) as A03 U-07 (owner A12), inherited and counted there.
- **Severity or impact:** not minor for step 2 (a stored order status can be false; no order, position or capital figure changes) and for the EXITING deletion (trailing state lost); minor for the rest (texts and a preview count).
- **Owner:** A12 (EC); A11 (the SmartTgt state, boundary); A01 and A17 (the host zone, SN-U05).
- **Cross-reference:** SN-P05; SN-U05; AR-20 (the same write on orders of the same day); AR-30; EJ-36 (step 4); A03 U-04 to U-07 (inherited).
- **Rama:** not needed.

##### EJ-05 — `eod_verify.py` reads only the local database although its docstring and the runbook say it confirms all positions closed and sends "EOD VERIFIED"; when scheduled it can never record VERIFIED, because its P&L row is written three minutes later; ISSUES_FOUND goes out at INFO; it counts only 'PENDING' orders and has no product filter; an exception ends the run without a summary or heartbeat (ISSUE)
- **Area and flow:** EVF (L5-258) in the schedule.
- **Issue category:** intended against actual; flow and state (a verdict that cannot be reached in the schedule); weakness (alerting) (examined: failure handling).
- **Intended behaviour and source:** EVF's docstring: "confirms all positions closed, orders settled" and its HONEST-VERIFY note (EVF L5-18, IS-035); the daily runbook: 15:55 "Confirms all positions closed"; "Check Telegram for 'EOD VERIFIED' message (15:55)" (IS-130); the P1 design: `eod_verify` is "local-only by design", to be retired at cutover (IS-119); the integrity audit IA-P8-01 (stuck PENDING since 08-Jul; HISTORICAL runtime claim, IS-122); a later legacy measurement calls this part a misdiagnosis: PENDING is the honest state while no broker P&L row exists (`docs/audit/ledger6_eod_verify_measurement_03aug2026.md` L11-50; `docs/MASTER_PENDING_01-Aug-2026.md` L1659) (IS-244). HISTORICAL.
- **Actual code path:** EVF L80-128 (local reads); L144-159 (verdict, INSERT OR REPLACE); L206 (no `try`); L209-226 (`send_info` for every verdict); EBR writes `pnl_reconciliation` at 15:58 (SN-S056).
- **Actual behaviour and effective value:** FACT: SN-S030 to SN-S033, SN-S036. INTERPRETATION: SN-S035 (never VERIFIED in the scheduled sequence); a carried delivery trade opened today counts as an issue.
- **Evidence:** SN-S030 to SN-S036, SN-S102.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails (EVF's own HONEST-VERIFY note states that the live verdict is PENDING). Not given.
- **Severity or impact:** not minor: the operator's documented "EOD VERIFIED" check cannot pass, and ISSUES_FOUND is not raised above INFO.
- **Owner:** A12 (EVF); A16 (the schedule).
- **Cross-reference:** SN-P06; EJ-06 (the mismatch built on EVF's status); EJ-09. EJ-14 (EXITING and older trades are not counted); EJ-15 (the exit status that nobody reads).
- **Rama:** not needed.

##### EJ-06 — `eod_broker_reconcile.py`, the job built to "never false-VERIFY": LEDGER is always VERIFIED, also when the ledger cannot be read; the shadow `mismatch` is inverted while EVF says PENDING; a failed local read can end as VERIFIED; the orders dimension compares unlike counts; its capital total is the last ledger row's `balance_after`; the design's fourth detection and half of the third are absent; a trade with two ENTRY rows counts twice (ISSUE, with MATCH parts)
- **Area and flow:** EBR (L4-475).
- **Issue category:** intended against actual (the design and the docstring); failure handling (a silent fallback); logic (unlike counts; an inverted flag); flow and state.
- **Intended behaviour and source:** EBR's docstring: "fm_ledger 3-balance invariant"; "DETECT + VERIFY + ALERT ONLY"; exit 0 for any recorded verdict (EBR L4-35, IS-037); the P1 design: four detections (orphan positions, capital drift, ledger drift with the 3-balance invariant, manual broker-side actions), "never a false VERIFIED", cron `critical: true` (IS-119); CFG `eod_reconcile.authoritative` false, SHADOW, alerts INFO (IS-057); the integrity audit IA-P8-01 to IA-P8-03 (IS-122); SYSTEM_MAP: retirement of EVF and RPL after "≥2 clean shadow weeks" (IS-125). HISTORICAL. The deploy plan of 03-Jul: "DEEPEN the LEDGER dimension BEFORE authoritative" (L219) and, on `mismatch=1` rows, "these are exactly the `eod_verify` false-VERIFYs" (L216); the measurement of 03-Aug: the flag is wrong "BY CONSTRUCTION" (L52-77) (IS-243); SYSTEM_MAP L2063-2064 "ledger-dimension deepening" (IS-125). HISTORICAL. The code's comment (EBR L291, "VERIFIED vs not") and the deploy plan differ on what `mismatch` means (IC-27).
- **Actual code path:** EBR L441-458 (`(True, total)` and `(True, 0.0)`); L205-209 (margin window to 15:45); L216-282 (the counts; the LEFT JOIN of SS L1432-1466); L291-295, L392-402 (`mismatch`); L304-313 ("VARIANCE"); L337-430 (exit 0); L410-420 (`send_info` in shadow); L52-53 (loads `.env`).
- **Actual behaviour and effective value:** FACT: SN-S052 to SN-S059, SN-S062. MATCH parts: exit 0 for every recorded verdict (EBR L35); INFO in shadow (EBR L27-29; the P1 design L59; EJ-35); MARGIN NOT_CHECKED at 15:58 (EBR L16-21, "approved 02-Jul, Option 1"; SCH L1513-1514); only the design's detection 2 ("drift that accrued after close", L77) wants more (IC-28). ISSUE parts: (i) LEDGER: `_local_capital_snapshot` returns True after a good read (EBR L455) and after a failed one (L456-458), so the dimension can never be ISSUES (SN-S057). (ii) `mismatch` (L292-294 and again L400-402): with EVF PENDING, its normal state in the schedule (SN-S060), it is 1 on a day EBR verifies and 0 on a day with ISSUES. (iii) `gather_local` passes every failed read silently (L253-280) and keeps the default (empty, 0, False), so an unread local side equals a flat broker and gives VERIFIED. (iv) The broker count takes every open order of the account, the local count only ENTRY rows of PENDING_FILL trades (SS L1015-1039), while an entry at work is PENDING (OP L1060-1071); the P1 design names "PENDING/PENDING_FILL `orders`" (L19). (v) The capital total is the last ledger row's `balance_after`, a per-bucket value (0.0 after the RESET_PNL row, IA-P8-03; A09 LR-09, inherited). (vi) An answer of `positions()` that is no dictionary, or an empty answer of `orders()`, is taken as a flat book (L226, L231, L236), against "NEVER a false VERIFIED" (L14); latent: the form of such an answer is not established. (vii) No code compares broker exit fills with the local closure labels (detection 4), and the ledger half of detection 3 (`RELEASE_USED.pnl_delta` against the broker's day P&L) is not built: the P&L dimension reads `trades.net_pnl` (EBR L268). (viii) The verdict and the P&L row are written by two separate upserts; an exception in the second leaves the verdict without the P&L row and without a heartbeat (A03 U-22, inherited). (ix) A trade with two ENTRY rows counts twice; whether that happened is UNKNOWN / NOT ESTABLISHED (SN-U06). `human_orders_present` is never set (EBR L87, L175).
- **Evidence:** SN-S050 to SN-S062; A03 U-22, Q-22, A09 LR-09 and OIR A03-37 (inherited).
- **Result and classification:** ISSUE, with MATCH parts. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered part by part. LEDGER, readable: (d) fails (the comment L453-454 treats a readable ledger as OK and leaves the invariant to CHECK7). LEDGER, unreadable: (a), (b) and (d) hold; (c) is not established (EBR L18 and SCH L1514-1515 call the ledger "always available"; the case needs a database error beside an open store). `mismatch`: (a), (b) and (c) hold; (d) fails (the comment EBR L291 defines "VERIFIED vs not"; the deploy plan L216 differs). Failed local read: (b) fails (VERIFIED follows only when the broker side equals the default). Orders count: (b) fails (at 15:58 both counts are normally 0, SN-S061). Unexpected answer: (c) not established. Not given for any part.
- **Severity or impact:** not minor: the shadow evidence that was to justify retiring EVF and RPL cannot show agreement, and two of the design's checks never report.
- **Owner:** A12 (EBR); A09 (the ledger's meaning, as recorded).
- **Cross-reference:** SN-P08, SN-P16; SN-U06; EJ-03; EJ-05; EJ-07.
- **Rama:** not needed.

##### EJ-07 — The P&L checks after the close use three tolerances (the runbook's Rs 5, RPL's 10 and 100, EVF's and EBR's 100), the runbook's query omits CLOSED_MANUAL and earlier-day trades, and they compare the broker's `realised` with the local net P&L, whose basis against the broker's figure is not established (ISSUE; OPEN QUESTION on the basis)
- **Area and flow:** RPL, EVF and EBR's P&L comparisons; the runbook's manual check.
- **Issue category:** intended against actual (conflicting sources); logic and calculation (the figures compared); consistency across components.
- **Intended behaviour and source:** the daily runbook: "Compare against Zerodha 'Today's P&L' — must match within Rs 5" (IS-130), as the first-day runbook L113-115 (IS-246); CFG `eod_reconcile.pnl_tolerance` 100.0 (IS-057); RPL L47-48 (10 and 100, IS-036); EVF L55 (100.0, IS-035). HISTORICAL. The sources differ (IC-10).
- **Actual code path:** RPL L210-240; EVF L55-98; EBR L108-202 with CFG L477-479.
- **Actual behaviour and effective value:** FACT: SN-S031, SN-S041, SN-S042, SN-S055. OPEN QUESTION: SN-S096 (whether `realised` is before or after charges; the pages read do not say). FACT: the manual query of the runbooks (daily runbook L98-104; first_day_live_runbook L113-115) takes only trades with status CLOSED that were created today. It leaves out CLOSED_MANUAL trades, which is how the MIS passes and EOD end a trade (AM-05, EQ-17), and delivery trades created on an earlier day. RPL and EBR take both statuses by exit date (SS L3194-3230; RPL L151; EBR L268). The operator's figure therefore differs from the system's own figure by selection, whatever the P&L basis is. FACT (inherited; A04 CG-05): CHECK1 and CHECK4 cost a SHORT trade as a BUY followed by a SELL.
- **Evidence:** SN-S031, SN-S041, SN-S042, SN-S055, SN-S096; A04 CG-05, CG-15 (inherited).
- **Result and classification:** ISSUE (intent conflict IC-10); OPEN QUESTION (the basis). FACT; HISTORICAL. KNOWN DEFECT considered: (d) fails (the sources conflict). Not given.
- **Severity or impact:** not minor for the runbook's query: the operator's check can fail on a correct day; for the basis: not established (SN-S096).
- **Owner:** A12 (RPL, EVF, EBR); A10 and A11 (the local `net_pnl`, boundary).
- **Cross-reference:** SN-P12; AR-04 (CHECK1's exit price); EJ-06.
- **Rama:** not needed for the record; the basis stays an OPEN QUESTION for the broker's documentation.

##### EJ-08 — On a normal day the 15:15 force close's soft kill is active when EOD fires, so EOD neither sets nor resumes a kill and the kill stays on with the force-close reason; two config comments and the daily runbook say otherwise ("close all positions"; "resume SOFT_KILL after EOD fire completes"; "Closes all open positions"); the paper-mode crash-test reports expect "Kill switch inactive at EOD (auto_resume)" (ISSUE (minor), with a MATCH part)
- **Area and flow:** the force close (OM L794-867; MAIN L688-724; A04's and A13's) and its effect on EOD (EOD L380-392, L536-544).
- **Issue category:** intended against actual (documentation); consistency across components.
- **Intended behaviour and source:** CFG `circuit_breaker.force_close_time` comment: "force-cancel all pending entries + close all positions at this IST time" (CFG L738-740, IS-059); MAIN's callback comment: the earlier "will close all positions" wording removed; EOD closes intraday at 15:17 (MAIN L688-724, IS-040); M22 EOD5 and LD EOD4: resume only a kill EOD set (IS-071, IS-094); the crash-test report: "Kill switch inactive at EOD (auto_resume)" (IS-140; paper, earlier code, HISTORICAL; outside the live-only scope). HISTORICAL. expected_alarms L29-30: the 15:15 kill "persists overnight by design and auto-clears at the next 08:15 boot" (IS-245); CFG L362: "if true, resume SOFT_KILL after EOD fire completes" (IS-054); the daily runbook L80 (15:17, "Closes all open positions") and L97 ("Confirm Zerodha positions page is empty") (IS-130) against EOD6 and the alert texts of 03-Aug (IC-25).
- **Actual code path:** OM L794-867 (cancels tracked entry legs, then the callback); MAIN L688-724 (`soft_kill(reason="circuit_breaker_force_close_15:15")`); EOD L380-392 (no soft kill when one is active), L536-544 (resume only if EOD set it); KS L119-125 (scheduled reasons).
- **Actual behaviour and effective value:** FACT: SN-S080 to SN-S083. INTERPRETATION: SN-S083 (the kill held for the rest of the day; EOD's resume reached only when the force close had not fired by 15:17); the CFG comment does not match the code (SN-S084). FACT: EOD closes intraday positions only and carries delivery, and a delivery buy is in the broker's positions on its first day (HISTORICAL, IA L2796), so the runbook's "positions page is empty" is not reached on a day with delivery.
- **Evidence:** SN-S080 to SN-S085; EM-S003 (the CFG comment); EM-S047; A04 MO-17, OIR A04-23 (inherited).
- **Result and classification:** ISSUE (minor), with a MATCH part: the held kill is what LD EOD4 and expected_alarms L29-30 state. The ISSUE part is text only: CFG L740 ("close all positions"), CFG L362 (no word on the condition that EOD set the kill) and the daily runbook L80, L97. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT not considered: texts only.
- **Severity or impact:** minor: basis: no order, exit, close, stored status, capital figure or alert changes; two configuration comments and two runbook lines differ from the code. The report text named in IA-P8-05 (a) was corrected before the baseline (`scripts/system_manager.py` L693-744).
- **Owner:** A12 (the effect on the close); A04 (the force-close mechanics, MO-17); A13 (the kill state).
- **Cross-reference:** SN-P10, SN-P17; EQ-01, EQ-02; EJ-10. EQ-34, EJ-38, EJ-40 (delivery is carried).
- **Rama:** not needed.

##### EJ-09 — The report chain after the close depends on its order (EVF reads a P&L row written after it; a failed RP leaves EBR without RP evidence), and only RP raises a position difference above INFO; EVF and EBR send INFO and their failures show only as a missing heartbeat, while the P1 design declares EBR `critical: true` (ISSUE)
- **Area and flow:** the 15:45 to 15:58 jobs and their alerts (SN-S100 to SN-S103).
- **Issue category:** consistency across components (the order of the jobs; the declared flags); failure handling (a failure reported late); weakness (alerting).
- **Intended behaviour and source:** the P1 design: EBR cron `critical: true`, "monitored (writes a cron_heartbeat)", the cron entry "marker-verified" (L29); ISSUES and UNVERIFIED at CRITICAL "once authoritative, INFO in shadow" (IS-119); CRG declares EBR `critical: true` (IS-061); the runbook's EOD table (IS-130). HISTORICAL.
- **Actual code path:** EVF L209-226, L241; EBR L410-420, L337-430; no HeartbeatTimer in EVF or EBR (SN-S004, SN-S017).
- **Actual behaviour and effective value:** INTERPRETATION: SN-S101, SN-S103. With `critical: true` declared, the wrapper that would raise a CRITICAL for a failed critical job is not used by EVF and EBR. FACT: EBR's cron line stores no marker (cron L106). A missing heartbeat is reported later: WARNING by the drift check at 18:00 (`scripts/check_cron_drift.py` L57-80, L144-150) and CRITICAL by the cron officer's evening report at 18:50 (`scripts/cron_officer.py` L416, L429-434). FACT (inherited; A03 D-09, U-17, U-18): `--db` does not isolate a run of RP, EC, EVF or EBR. The holiday check and the heartbeat always use the live database path (`utils/cron_heartbeat.py` L61, L119, L179), so a run against a copy, or a dry run, writes a `cron_heartbeat` row into the live database (minor).
- **Evidence:** SN-S004, SN-S006 (no script reads the in-process close's log row), SN-S017, SN-S033, SN-S051, SN-S100 to SN-S103. A03 D-09, U-17, U-18 (inherited).
- **Result and classification:** ISSUE (with a MATCH part: INFO in shadow is what the design and CFG intend). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: the alert level: (d) fails (INFO in shadow is intended); the missing wrapper: no mechanism. Not given.
- **Severity or impact:** not minor: a failing verification job raises no alert of its own; it is reported two to three hours later as a missing heartbeat.
- **Owner:** A12 (EVF, EBR); A16 (the heartbeat wrapper and drift check).
- **Cross-reference:** SN-P13; EJ-02; EJ-05; EJ-06. EJ-15 (EVF's exit status).
- **Rama:** not needed.

##### EJ-10 — The daily runbook expects exit 4 for every restart with a soft kill of the same day and for a HARD_KILL of any date; the code clears a same-day scheduled kill when no OPEN, PARTIAL or PENDING_FILL trade exists, and clears every kill of an earlier day at the next start. expected_alarms says that only a same-day emergency kill needs `resume.sh`, while the code also needs `--resume` for the scheduled kill when such a trade exists (ISSUE; documentation conflict IC-09)
- **Area and flow:** the next-session clear (MAIN L2257-2290; KS L315-441; A13's code at the interface) as it affects the close.
- **Issue category:** intended against actual (documentation; conflicting sources); consistency across components.
- **Intended behaviour and source:** the daily runbook L190-195 (IS-131); RUNBOOK L139-140, "auto-clears on restart (no open positions)" (IS-132), which agrees with the code; expected_alarms L29-31: the kill "persists overnight by design", "auto-clears at the next 08:15 boot", and "only a same-day EMERGENCY kill needs" `resume.sh` (IS-245); the integrity audit IA-P8-05 (a), whose criticised report text was corrected before the baseline (IS-122). HISTORICAL. "Persists overnight" and "auto-clears at the next 08:15 boot" do not conflict.
- **Actual code path:** MAIN L2257-2265 (`clear_stale_state(today)`, `auto_clear_scheduled_kill()`); KS L366-441 (scheduled reason, not HARD_KILL, no OPEN, PARTIAL or PENDING_FILL trade of any product); MAIN L2268-2290 (HALT, exit 4 without `--resume`).
- **Actual behaviour and effective value:** FACT: SN-S110, SN-S112. INTERPRETATION: SN-S111 (a same-day restart after 15:15 with any OPEN, PARTIAL or PENDING_FILL trade, intraday or delivery, open stops in HALT until a manual resume; with no open trade it clears; the next day's boot clears it). Whether such a restart happened is UNKNOWN / NOT ESTABLISHED (SN-U04). For the recovery of EOD see EQ-23.
- **Evidence:** SN-S110 to SN-S112.
- **Result and classification:** ISSUE (documentation conflict IC-09). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT not considered: the texts are wrong, no mechanism fails.
- **Severity or impact:** not minor: an operator following the daily runbook or expected_alarms can misjudge a restart on the same day.
- **Owner:** A13 (the clears and the HALT); A12 (the effect on the close); the documents' owner (A13 and A16, boundary).
- **Cross-reference:** SN-P14; SN-U04; EJ-08. EQ-23.
- **Rama:** not needed.

##### EJ-11 — The next session: the state the close relies on is kept in memory and restarts empty (CHECK6's cycle count, the alert backoff, the human-order set, the set of covered over-sells, the MIS pass flags, the force-close date); after a restart that goes on, A12's non-terminal 'EOD' and 'SL' rows are rebuilt into A11's fill map, so a fill of an order that is still OPEN at the first poll closes the trade through the order placer as OWN_EOD or OWN_SL, while without a restart the same fill closes nothing until CHECK1 (ISSUE, with MATCH parts)
- **Area and flow:** restart and boot (MAIN L3880-3961, L3952-3955); ORC L340-413; OP L773-834 and SS L1041-1078 (A11's and A03's code at the interface).
- **Issue category:** failure handling (restart and recovery); flow and state (state lost at a restart; two closing routes); consistency across components.
- **Intended behaviour and source:** the order placer's B.1 docstring: after a restart, non-terminal SL, TGT and EOD exit legs of open trades are put back so that a fill "closes in DB" (OP L773-800, IS-180); the vocabulary's table names `eod_squareoff` as the writer of OWN_EOD ("our EOD square-off leg filled") (IS-112); ORC's comments on state that may be lost: the block list (L342-346) and the deferral clock (L364-380), and on state that should hold for a day: the covered over-sells ("so we never double-cover", L391-394) and the human orders ("Logged once per symbol per day", L387) (IS-213); M22 EOD1 "PositionClosed via order_monitor fill flow" (IS-071). HISTORICAL. No source states that the other counters must survive a restart.
- **Actual code path:** ORC L340-413 (counters and sets in memory); MAIN L3952 (`order_monitor.rehydrate_from_store`), L3955 (`order_placer.rehydrate_fill_map`); SS L1041-1078 (non-terminal orders of any trade, statuses PENDING, SUBMITTED, OPEN, PARTIAL, TRIGGER_PENDING); OP L816-834 (legs SL, TGT, EOD); OP L415-419, L2299 (leg EOD → exit reason EOD_SQUAREOFF); `orders/order_manager.py` L99-109 (EOD_SQUAREOFF → OWN_EOD, SL_HIT → OWN_SL).
- **Actual behaviour and effective value:** FACT: conditions. (1) After 15:15 the stored soft kill together with an OPEN, PARTIAL or PENDING_FILL trade ends a same-day start as HALT (exit 4) before the maps are rebuilt, unless an operator uses `--resume` (KS L397-404; MAIN L2283-2292). (2) CHECK9's own soft kill has a reason outside the scheduled list (ORC L2918-2924; KS L122-125), so a later start on the same day also stops. (3) On a start that goes on, `reconcile_once` and the stale-order sweep run first (MAIN L3880, L3891): an exit that filled while the process was down is closed by CHECK1 and its row is swept, not rebuilt (L3952-3955). MATCH parts: CHECK9's block list and CHECK1's deferral clock are lost by stated design (ORC L342-346, L364-380). FACT: SN-S115; after such a start the EOD PASS 2 and promotion rows (status 'OPEN'), CHECK9's emergency row and G5b's SL row (status 'PENDING') are re-tracked and put in the fill map. INTERPRETATION (HO-P02, lead 2's restart route, re-proved on the A12 side by static reading): a fill of such a row closes the trade through the order placer's exit-fill handler with closure OWN_EOD or OWN_SL only if the order is still OPEN at the first poll after the restart; an order that has already ended stays PENDING in the state machine and closes nothing (A04 MO-09, KNOWN DEFECT (provisional), inherited and counted there). The same fill without a restart leaves the trade OPEN until CHECK1 (AR-07, EQ-17); EOD residual exits and MIS exits have no row and are not rebuilt. INTERPRETATION: after a restart within 300 s of a trade's exit a second over-sell cover can follow (ORC L1889, L1914-1916). Whether the restart route occurred is UNKNOWN / NOT ESTABLISHED (HO-U02).
- **Evidence:** SN-S113 to SN-S117; HO-S010; RC-S071, RC-S074; A04 MO-09 (inherited).
- **Result and classification:** ISSUE, with MATCH parts (the block list and the deferral clock). The ISSUE rests on the closing route that depends on a restart, and on state whose loss differs from its own comment (the over-sell set and the human-order set). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT not considered here: no mechanism keeps the state; the monitor's one-step advance is A04 MO-09's KNOWN DEFECT (provisional), counted there. Who follows exits placed by A12 stays OPEN FOR RAMA under OIR A11-03 (carried; not resolved here).
- **Severity or impact:** not minor: the closing path, the capital release and the closure label of one exit depend on whether the process restarted.
- **Owner:** A12 (ORC, EOD rows); A11 and A10 (the fill map and handler, boundary); A04 (the order monitor).
- **Cross-reference:** SN-P17; HO-P02; HO-U02 (occurrence, EJ-13); lead 2 and lead 6 (section 4.3); EQ-17; EQ-23; AR-07; AR-11; AR-15; A04 MO-09; OIR A11-03, A11-64 (inherited).
- **Rama:** not needed (OIR A11-03 carried).

##### EJ-12 — `backfill_closure_source_w8.py`: `--revert-file` writes without `--commit`, against "writing requires an explicit --commit" (L6); the undo receipt is written only after all row commits, so an exception inside the write loop leaves changed rows without a receipt; the docstring still says "NOT RUN", while the legacy run record shows one committed run (ISSUE (minor))
- **Area and flow:** BF (L4-316).
- **Issue category:** failure handling (the undo receipt's place); intended against actual (one mode writes without the stated flag; documentation) (examined: consistency across components).
- **Intended behaviour and source:** BF's docstring: dry run by default, `--commit` to write, "NOT RUN. WRITTEN FOR REVIEW ... it is Rama's decision, not mine" (BF L4-41, IS-039; HISTORICAL attribution); the receipt's comment: "the one state this script must never be able to produce" (BF L248-253, IS-039); the run record of 28-Jul-2026 (IS-240); the contract's `exit_mechanism` "never guessed" (IS-113). HISTORICAL.
- **Actual code path:** BF L66, L95-109 (fixed path); L195-196, L299-316 (revert before the commit test); L240-247 (no mechanism).
- **Actual behaviour and effective value:** FACT: `_revert` is called before the `--commit` test (L195-196) and updates in one transaction (L299-316); each row of the normal run commits on its own (L245-246; SS L1772-1792) and the receipt follows the loop (BF L254), which the comment calls "the one state this script must never be able to produce" (L248-253). HISTORICAL: the run record states one run with `--commit` on 28-Jul-2026: 41 CLOSED_MANUAL rows, 35 written (OWN_EOD 22, OWN_SL 9, OWN_TGT 4), 6 left NULL, backup and receipt named. No database survives. Not issues, because the script states them as deliberate: no `--db` option (L95-102), `exit_mechanism` left NULL (L36-41).
- **Evidence:** SN-S070 to SN-S075; `docs/audit/w8_backfill_run_28jul2026.md` L3-8, L30-76 (IS-240); A03 U-20, U-21 (inherited).
- **Result and classification:** ISSUE (minor). FACT; HISTORICAL. KNOWN DEFECT considered. Revert path: (d) fails (the usage line L51 documents it; A03 U-21, inherited). Receipt order: (a), (b) and (c) hold; (d) is not certain, because the backup taken first is also an undo path (A03 U-20, inherited). Not given.
- **Severity or impact:** minor: basis: a one-shot script, unscheduled; `closure_source` is read by the dashboard and the backfill only (RC-S072).
- **Owner:** A12 (BF).
- **Cross-reference:** SN-P01, SN-P09; SN-U02; AR-08 (the re-typed literals). A03 U-20, U-21 (inherited).
- **Rama:** not needed.

##### EJ-13 — Runtime of the end-of-day jobs and the next session (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** all of part EJ.
- **Issue category:** UNKNOWN (runtime evidence needed).
- **Intended behaviour and source:** Document 06, section 4.2.
- **Actual code path:** not applicable.
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED: SN-U01 to SN-U06; HO-U02. The legacy's own runtime claims (IA-P8-01's counts, BF's run and its figures, the crash-test reports) are HISTORICAL and not surviving evidence in the clone.
- **Evidence:** SN-U01 to SN-U06; HO-U02.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED.
- **Severity or impact:** not established.
- **Owner:** A12.
- **Cross-reference:** HO-U01; EJ-01, EJ-04, EJ-06, EJ-10, EJ-11, EJ-12; lead 7 (section 4.3).
- **Rama:** not needed.

##### EJ-14 — The after-close checks do not count a trade in EXITING as open, and EVF does not count a trade opened on an earlier day; EVF then reports "positions/orders clear" (ISSUE)
- **Area and flow:** EVF's trade count (L117-122, L209-213); RP's and EBR's system side (RP L176-198; EBR L249-262).
- **Issue category:** intended against actual; consistency across components (status meanings); weakness (a clean report on an open position).
- **Intended behaviour and source:** EVF L4-6: "confirms all positions closed" (IS-035); the daily runbook, 15:55: "Confirms all positions closed" (IS-130); ORC L1504-1509 and SYSTEM_MAP: EXITING is an exit under way, not a close (IS-124). HISTORICAL.
- **Actual code path:** EVF L117-122, L134-136, L211-213; RP L181-190, L264-266; EBR L254-260; SS L1463; ORC L1524-1535; CFG L474.
- **Actual behaviour and effective value:** FACT: the three checks read OPEN and PARTIAL only; EVF also asks for `created_at` = the day. INTERPRETATION: a trade that is EXITING at 15:55 (its exit began less than 30 minutes earlier, or the process stopped during the exit), or an intraday trade left OPEN from an earlier day, gives "positions/orders clear" while the position may be open; at 15:45 and 15:58 the same position is reported as an orphan at the broker or as a difference, not as a known exit under way.
- **Evidence:** SN-S013, SN-S036; RC-S026 to RC-S029; EM-S063.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered (EVF): (a), (b) and (d) hold; (c) not established: no text of EVF names EXITING or an older trade. Not given.
- **Severity or impact:** not minor: the operator's evening check can report a clean state while a position is open. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A12 (EVF, RP, EBR).
- **Cross-reference:** SN-P06; EJ-03, EJ-05, EQ-15, AR-30.
- **Rama:** not needed.

##### EJ-15 — `eod_verify.py` returns 2 for ISSUES_FOUND "so cron/monitoring catches it", but nothing reads the code: the cron line stores no exit status, a SUCCESS heartbeat is written before the return, and the only outward sign is an INFO message (ISSUE)
- **Area and flow:** EVF's result at 15:55 and its monitoring (EVF L209-257; the cron line and the cron officer are A16's).
- **Issue category:** intended against actual; weakness (an exit status without a reader; alerting) (examined: failure handling).
- **Intended behaviour and source:** EVF L34 and L238-240: a real issue "must exit NON-ZERO so cron/monitoring catches it" (07-Jul); CRG L467-476: the job is `critical: true` and `monitored: true` (IS-061); the integrity audit: M-SC1 "STANDS + WORSE" (IA L2799); the audit of 04-Jul (`docs/audit/full_system_audit_04july2026.md` L162). The triage of 21-Jul (`docs/audit/wave7_triage_21jul2026.md` L51) lists M-SC1 as fixed (IS-241). HISTORICAL.
- **Actual code path:** EVF L209-227 (INFO message), L229-234 (heartbeat, default status SUCCESS), L241 (return 2), L244-257 (no HeartbeatTimer); `deploy/cron/trading-system.cron` L103 (exit status not stored); `utils/cron_heartbeat.py` L55-95; `scripts/cron_officer.py` L225-232 (counted as completed).
- **Actual behaviour and effective value:** FACT: a run with ISSUES_FOUND leaves a SUCCESS heartbeat and exit status 2, which no committed file reads; `record_heartbeat` has a parameter for this case, `functional_status`, which EVF does not pass. INTERPRETATION: the monitoring reports the job as done; the verdict is visible only in the INFO message, the log and the `eod_verification` row.
- **Evidence:** the lines above; SN-S004, SN-S033.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) holds (an exit status made for this case); (b) fails (the status is returned as written but has no reader: unwired, not failing; the reading of A06 WI-01 and A10 AX-01); (c) holds (any open trade or PENDING order of the day gives ISSUES_FOUND); (d) holds. Not given.
- **Severity or impact:** not minor: a verdict that the source wants caught raises no alert above INFO.
- **Owner:** A12 (EVF); A16 (the cron line and the officer).
- **Cross-reference:** SN-P06; EJ-05; EJ-09.
- **Rama:** not needed.

### 8.4 MATCH records

| ID | Area and flow | Intended behaviour and source (HISTORICAL) | Actual code path and behaviour (FACT unless marked) | Evidence | Result; owner; cross-reference |
|---|---|---|---|---|---|
| EJ-30 | The four scheduled jobs and their order | CRG (IS-061); the P1 design's cron slot: EBR after RP and after settle, alongside EVF in shadow (IS-119) | RP 15:45, EC 15:50, EVF 15:55, EBR 15:58, market days only | SN-S001, SN-S002, SN-S005 (the later jobs and the scripts' stated places in the order) | MATCH (the dependency issues are EJ-09). Owner A16 (declarations); A12 |
| EJ-31 | EBR standalone with its own credentials | The P1 design: standalone, process-independent, `_resolve_credentials` (IS-119); EBR L4-8 (IS-037) | EBR L376-384, L432-438 | SN-S050, SN-S052 | MATCH. Owner A12 |
| EJ-32 | EBR never VERIFIED on an unread broker dimension | The P1 design: "broker-unreachable ⇒ UNVERIFIED ... never a false VERIFIED" (IS-119) | EBR L108-202: a None broker field makes its dimension UNVERIFIED and the overall UNVERIFIED | SN-S055 | MATCH for a read that raises: the field stays None and the overall verdict is UNVERIFIED. Not covered: an answer without the expected form is read as "no positions, day P&L 0.0" or "0 orders" (EBR L226, L231, L236): EJ-06 (vi), latent (LEDGER and MARGIN are EJ-06). Owner A12 |
| EJ-33 | EBR consumes RP's rows | The P1 design: any non-OK `position_reconciliation` row stops VERIFIED (IS-119) | EBR L249-282 (`position_recon_issue`); L108-202 | SN-S054, SN-S055 | MATCH (a failed RP leaves no rows, EJ-02). Owner A12 |
| EJ-34 | EBR writes the day's P&L row | The P1 design: "Subsumes the orphaned reconcile_pnl" (IS-119) | EBR L304-313 (`upsert_pnl_reconciliation`) | SN-S056 | MATCH (the "VARIANCE" status is EJ-06). Owner A12 |
| EJ-35 | EBR's shadow alert level | CFG `eod_reconcile.authoritative` false, alerts INFO (IS-057); the P1 design's phase S (IS-119) | EBR L410-420 | SN-S051 | MATCH. Owner A12 |
| EJ-36 | EC's retention and protection of trade-linked rows | CFG L481-484 (90 days; trade-linked never pruned, IS-058) | EC L211-272 (retention from CFG; rows with a linked trade kept) | SN-S023 | MATCH for the retention window and for trade-linked rows; ISSUE as A03 U-08 (a signal with RESERVE and RELEASE ledger rows but no trade is deleted, against the comment's "must NEVER delete a signal linked to capital/P&L history") and A03 U-09 (a retention of 0 or less and any `--date` are accepted), both owned by A12, inherited and counted there (the ">7 days" text is EJ-04). Owner A12 |
| EJ-37 | EVF's P&L states | EVF's HONEST-VERIFY note: no usable row → NOT CHECKED → PENDING (IS-035) | EVF L65-98, L144-153 | SN-S031, SN-S032, SN-S034 | MATCH (its place in the schedule is EJ-05). Owner A12 |
| EJ-38 | The force-close alert text and delivery carry | EOD6; the alert texts changed 03-Aug (expected_alarms L361-371, IS-133); MAIN's comment (IS-040) | MAIN L688-724: "EOD squareoff closes INTRADAY (MIS/CO) positions at 15:17"; delivery "carried by design" | SN-S082, SN-S118 | MATCH (the CFG comment and the runbook's opposite text are EJ-08). Owner A13; A12 |
| EJ-39 | BF's safety structure | BF's docstring: dry run by default, backup and verify, refusal on two own legs (IS-039) | BF L95-316 | SN-S071 | MATCH for the dry run by default, the backup before the write, the refusal on two own legs and the verification (BF L95-153, L215-240, L257-287); the receipt's place and the revert path are EJ-12. Owner A12 |
| EJ-40 | The carried positions at the close | EOD6; M22 EOD6 (IS-013, IS-072); the force-close alert (IS-040) | EOD selects intraday ENTRY products (EM-S048); MIS selects MIS positions (EM-S018); the startup CNC check warns only (RC-S066) | SN-S118 | MATCH with EOD6 (the daily runbook's "Closes all open positions" is EJ-08, IC-25; what the startup check cannot see is AR-44). Owner A12; A11 (the next session's protection) |
| EJ-41 | Old signals left in PROCESSING | EC L6: "Mark stale PROCESSING signals as EXPIRED"; the M-SC3 comment (EC L110-112) (IS-034) | EC L105-127: only signals of an earlier day | SN-S020 | MATCH. Owner A12; A06 (the status) |

### 8.5 Handoffs to other topics

- A13: the restart clears and the HALT (EJ-10), and the operator documents' conflict on them.
- A16: the jobs' declared `critical` flags against the absence of the heartbeat wrapper in EVF and EBR (EJ-09); EVF's exit status and SUCCESS heartbeat (EJ-15); the RPL and BF entries absent from the registry (EJ-01).
- A01 and A17: the host time zone behind EC's `localtime` stamp (EJ-04; SN-U05), as recorded.
- A04: the 15:15 mechanics (A04 MO-17; OIR A04-23), as recorded.
- A11 and A10: the fill-map rebuild after a restart (EJ-11), as recorded in OIR A11-64.

### 8.6 Totals

EJ records: ISSUE 14 (EJ-01 to EJ-12, EJ-14, EJ-15), UNKNOWN / NOT ESTABLISHED 1 (EJ-13), MATCH 12 (EJ-30 to EJ-41). KNOWN DEFECT (provisional) given 0 (the time stamp of EJ-04 carries A03 U-07's label and is counted there), contested 0. OPEN FOR RAMA 1 (EJ-11, for OIR A11-03 only). IDs EJ-16 to EJ-29 are not used.

### 8.7 Could not establish

- Whether the broker's `realised` is before or after charges (EJ-07; SN-S096).
- The runtime of the jobs and of the restart route (EJ-13).
- What "orphaned smart_tgt_state rows" was meant to include (EJ-04; A03 U-06): no source found defines it.
