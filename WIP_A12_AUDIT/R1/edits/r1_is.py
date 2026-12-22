import sys, re
sys.path.insert(0, "/home/user/a12_work/audit/tools")
from r1lib import Part
F = Part("IS_file.md")
def cell(k, lines=None, subj=None):
    s, e = F.row(k); c = [x.strip() for x in F.t[s:e].strip("|").split(" | ")]
    c = [x.strip("| ").strip() for x in c]; assert len(c) == 4, (k, c)
    if lines: c[1] = lines
    if subj: c[2] = subj
    F.rset(k, "| " + " | ".join(c) + " |")
# corrections (C-111, C-113)
cell("IS-003", "MIS L35, L59-62; L37-46", "PASS_2, the certainty pass; the 03-Sep schedule move")
cell("IS-005", "MIS L48-57, L64-72, L706-716", "the cancel-before-exit order and its verification; PASS_2's own protocol, two exits in flight")
cell("IS-006", "MIS L80-89", "the product boundary: MIS only, no cover orders")
cell("IS-008", "MIS L573-590, L706-716", "PASS_2's gate on a working PASS_1 order; cancel, verify, only then exit")
cell("IS-011", "MST L87 (L36-37 is the fail-closed error)", "the timing example (pre-03-Sep schedule)")
cell("IS-012", "MBL L14-15", "the blocklist's self-correction after the TTL")
cell("IS-014", "EOD L245-252, L276-277, L281-284", "`fire_now`'s docstring and the re-arm comment")
cell("IS-015", "EOD L330-331", "who calls `_fire`")
cell("IS-016", "EOD L224-226, L358-362, L416-424, L1740-1744", "M-3: write-ahead, \"no auto-retry loop\", IN_PROGRESS recovery; the FIX-063 pause")
cell("IS-018", "EOD L1174-1186, L1209-1214", "CO: \"fall through to MARKET reverse\"; the marker row")
cell("IS-019", "EOD L1409-1443, L1474-1480, L1612-1660 (L1624-1626)", None)
cell("IS-024", "ORC L2251-2261, L2263-2290", "`_flatten_broker_position`: callers exclude CNC and CO; the fixed INTRADAY intent")
cell("IS-034", "EC L4-11, L110-112", "the steps; \">7 days\"; place in the chain; the rule on the SmartTgt rows")
cell("IS-039", "BF L4-51, L95-102, L125-132, L231-234, L248-253", "\"NOT RUN ... Rama's decision\"; `--commit`; the backup, the receipt and the undo; figures; no mechanism mapping")
cell("IS-051", None, "`mis_squareoff_cutoff` 15:09; \"Rama's stated objective\" (legacy attribution); broker set; closing-auction stocks 15:10-15:12, others 15:25; \"CAS also accepts NO orders 15:15-15:20\"")
cell("IS-075", "M22 L208-212, L245-252, L265-268, L271-272", None)
cell("IS-080", "M25 L47-54", None)
cell("IS-094", "L1414-1425, L1427-1456 (EOD2 to EOD4)", None)
cell("IS-095", "L1458-1496 (EOD5 to EOD7), L1527-1540 (EOD10)", None)
cell("IS-118", "`docs/design/2026-09-03_exit_path_design.md` L29-69, L74-115, L177-191, L222-259, L312-319", "RC-1, RC-2; the broker re-read before every exit; the error classes; re-protection or force exit first (open question, L108-115); the requirement to store rejected orders; MIS persistence")
cell("IS-120", "`docs/audit/reconciliation_redesign_design_30jul2026.txt` L263-264, L279-335", None)
cell("IS-122", "`docs/audit/integrity_audit_2026.md` L2693-2813", "IA-P8-01 to IA-P8-05; M-SC1; the open question on EVF")
cell("IS-133", "`docs/expected_alarms.md` L5, L17-59, L115-131, L262-275, L359-377, L441-460", "the 15:15 messages and the resume rule; delivery-blind reconciliation; alert texts; AD-2 and \"alert debt\"")
cell("IS-162", "A02 K-14, K-21, L-02, L-06, V-09; A01's time contract", None)
cell("IS-170", "`tests/unit/test_closure_source_contract.py` L152-173", None)

rows = """
181|MIS L549-557|the rule for the legs that a pass may cancel
182|MIS L184-187|an inconclusive pass \"stays retryable\"
183|MIS L664-683, L846-847|the check that accepts a leg that has already ended
184|MIS L745-751|PASS_2's fresh broker quantity
185|MIS L102-105, L1178, L1216-1220|the verification step and its text
186|MIS L422-427|`is_alive`: \"must be visible to /health like the EOD one\"
187|MBL L94|\"counted after the persist succeeded\"
188|MAIN L3252-3254; `docs/SYSTEM_MAP.md` L1404-1405|the blocklist's effect count and its use
189|LD L434-437 (`fail_fast_no_silent`)|no silent failure
190|`alerts/mis_squareoff_notifier.py` L2-16, L138-146|the MIS alert's delivery
191|ORC L120-134|FIX-186: the classes of a failed cancel
192|MIS L442-448, L608-652|\"A FAILURE IS NEVER FLAT\"
193|`docs/v3/V3_STEP9_EXIT_ENGINE_GAPMAP.md` L5-30|\"retry + CRITICAL; never a silent orphan or a position left open past intended flat\"
194|`docs/decisions/ACTIONS_not_decisions.md` L63-68|K1: the restart after a kill
195|MAIN L2262-2264; KS L366-372; `deploy/systemd/trading-system.service` L30-31|FIX-154: a same-day kill with an open trade stops the start
196|EOD L1053-1069, L1096-1103|Audit 5.2: the broker quantity; E.5: the filter on every fire
197|MAIN L767, L787; EOD L866|the daily-loss callback's texts; the daily summary
198|EOD L576-582, L653-656|FIX-182 on EXITING trades in the daily summary
199|EOD L402-406, L947-958; SS L1140-1142|Audit #6: cancel the resting legs first
200|OP L403-404|the 'EOD' leg in the order placer's fill map
201|LD L255-261 (P2); LD L1557-1563 (EOD12)|special sessions; the EOD configuration keys
202|KS L1522-1524|FIX-190: the EXITING mark keeps a second flatten away
203|`docs/audit/mo5_investigation_22jul2026.md` L94-99|M-O5: a failed `fire_now` re-arms the 15:17 run
204|M22 L87-91, L145-146, L168-172, L179, L246-252|EOD's MARKET exits, no waiting; \"One row per fire\"; tests
205|`docs/report_data_contract.md` L233-239|what the daily report counts as closed
206|ORC L1198-1202, L1614-1618|FIX-148: the order of the exit-price sources
207|`docs/audit/check1_external_close_decision_27jul2026.md` L11-24, L125, L129-130; `docs/audit/check1_manual_mislabel_impact_27jul2026.md` L177-197|\"CLASSIFY\": CHECK1's label (legacy attribution to Rama)
208|`docs/audit/check1_w8_design_26jul2026.md` L56-65; `docs/audit/check1_w8_build_order_26jul2026.md` L75-80|the classifier's design and build order
209|ORC L1828-1831, L1893-1901, L1940-1942; `docs/SYSTEM_MAP.md` L1393|the over-sell cover; the re-placement through G5b
210|ORC L2351-2389; `docs/SYSTEM_MAP.md` L1342|CHECK4's docstring; M-O2
211|ORC L2548-2554|CHECK5's docstring (FIX-038)
212|`docs/audit/ledger3_design_registration_03aug2026.md` L146-166; `docs/audit/ledger3b_separability_step1_04aug2026.md` L73-77; `docs/audit/reconciler_product_filter_build_02aug2026.md` L387-413; `docs/audit/integrity_audit_2026.md` L1673-1690, L1829-1838; `docs/MASTER_PENDING_01-Aug-2026.md` L1656|the reconciler's product blindness (ledger #3; IA-P5-02, IA-P5-09)
213|ORC L342-346, L364-395, L3021-3026, L3118-3120|state kept in memory by design; the emergency close's docstring
214|ORC L28-29, L3170|the stop-limit order type (15-Jun)
215|`docs/audit/check1_product_skip_step1_05aug2026.md` L212-268, L294-302; `docs/audit/holdings_blind_readers_verdicts_04aug2026.md` L24-74|CHECK1 on carried delivery; the readers that do not see holdings
216|`docs/design/a1_e1_orphan_fix_design_02jul2026.md` L82, L99; `docs/SYSTEM_MAP.md` L1378|the in-flight recovery's design
217|ORC L2963-2983|CHECK9's naked confirmation
218|M25 L133-146, L301-303 (RC8)|G3: the drift rule, its percentage and `soft_kill`
219|LD L2278-2286 (RC8)|G3: event and alert
220|`docs/decisions/11_absolute_kill_ladder.md` L166-172|the capital-drift ladder; the allowance for human orders
221|ORC L744-754|the cycle's exception route
222|ORC L2008-2026|FIX-181: the kill flatten's price cap
223|ORC L3175-3181, L3578-3580|FIX-186 in G5b: no stop without a position
224|`orders/cnc_gtt_monitor.py` L13-14, L466-472|the monitor on the sold CNC row
225|`docs/expected_alarms.md` L262-275; `docs/audit/integrity_audit_2026.md` L1774-1795, L2756-2768; `docs/audit/ledger_3a_9_5_step1_03aug2026.md` L318-333|false naked and orphan warnings on delivery (IA-P5-06, IA-P8-04)
226|ORC L1686-1692, L1755-1759; OP L2427-2428|a leg \"left for retry\"
227|ORC L1133-1136; `docs/audit/check1_deferral_26jul2026.md` L74-78|CHECK1's deferral
228|ORC L3472-3490, L3509-3517, L3530-3533|the duplicate-exit rule
229|SCH L656-658; `ops_dashboard/backend/services/audit.py` L13|`reconciliation_log.success`
230|ORC L466-469|FIX-155: the guard's reason
231|ORC L3046-3051; `broker/position_helpers.py` L9-13; `docs/audit/rulings_1_2_verification_07aug2026.md` L175-199; `docs/audit/spandana_net_short_24jul2026.md` L50|the over-sell guard; which position row counts (H5b)
232|`docs/MASTER_PENDING_01-Aug-2026.md` L371-389; SS L773-784; `signals/signal_processor.py` L841-847|Ruling 2: one simultaneous open position per symbol (legacy attribution to Rama)
233|`docs/audit/rulings_1_2_verification_07aug2026.md` L180-181, L775-785; `docs/design/f6_delivery_exit_predicate_design_06aug2026.md` L60-64, L87; `tests/unit/test_ramcoind_dup_exit_fix.py` L358-389|the negative CNC row on the day of a delivery sale
234|ORC L1846-1851, L1986-1991|CHECK2's own-order test and protective-stop test
235|`docs/audit/full_system_audit_04july2026.md` L126; `docs/audit/wave7_triage_21jul2026.md` L68; `docs/audit/pending_reconciliation_14jul2026.md` L52; `docs/audit/wave7_reachability_recheck_22jul2026.md` L11-25|M-O4: the reconciler's and EOD's exits at the same time
236|EOD L1073-1077, L1606-1607|FIX-015: only intraday products are squared off
237|LD L220-224 (P1)|all times from `core/market_windows.py`
238|`docs/design/p1_eod_broker_sync_assessment_02jul2026.md` L84; `docs/audit/integrity_audit_2026.md` L1829-1838|one position reading; its age
240|`docs/audit/w8_backfill_run_28jul2026.md` L3-8, L30-76|the backfill's run record of 28-Jul-2026
241|EVF L34, L238-240; CRG L467-476; `docs/audit/integrity_audit_2026.md` L2799; `docs/audit/full_system_audit_04july2026.md` L162; `docs/audit/wave7_triage_21jul2026.md` L51|EVF's exit code \"so cron/monitoring catches it\" (M-SC1)
242|`docs/MASTER_PENDING_01-Aug-2026.md` L1857|F1: the after-close checks
243|`docs/ops/offmarket_deploy_plan_03jul2026.md` L216, L219; `docs/audit/ledger6_eod_verify_measurement_03aug2026.md` L52-77|EBR's `mismatch` flag and its reading
244|`docs/audit/ledger6_eod_verify_measurement_03aug2026.md` L11-50; `docs/MASTER_PENDING_01-Aug-2026.md` L1659|EVF's PENDING by schedule
245|`docs/expected_alarms.md` L24-59|a restart after the 15:15 kill; `resume.sh`
246|`docs/first_day_live_runbook.md` L113-115|the first live day's close
247|EOD L349-350|the parked retest candidates are cleared
"""
new = "\n".join("| IS-%s | %s | %s | x |" % tuple(x.replace('\\"', '"').split("|")) for x in rows.strip().split("\n"))
F.gsub("\n## 3. Conflicts between sources (IC)", "\n### 2.12 Rows added in Revision 1 (all families; HISTORICAL unless the row is a project record)\n\nFamily by file: MIS, MBL, EOD, ORC, EVF are A12 code texts; MAIN, KS, OP, SS, SCH and the other `.py` and `.service` files are texts outside A12 at the interface; CRG is configuration; M22 and M25 are module instructions; LD is the locked decisions; `docs/` files are design, audit, incident or operator records; the test file is read, not run.\n\n| IS | File and lines | Subject (short) | Cited by |\n|---|---|---|---|\n" + new + "\n\nRead during the check of the AUDIT and relied on by no record (they only repeat what a listed row states): the crash-test scenarios CT044, CT045, CT073, CT074, CT106 and CT109 (`docs/web_claude/07_crash_test/03_detailed_scenarios.md`; paper mode), `docs/audit/mc8_investigation_16jul2026.md`, `docs/audit/flip_push_plan_04aug2026.md` L252-268, `docs/CONFIG_GUIDE.md` L192-211, `orders/order_manager.py` L387-398 and the integrity audit's Phase 5 to 7 items on the reconciler that no record cites.\n\n## 3. Conflicts between sources (IC)")

# conflicts
F.rset("IC-01", "| IC-01 | the MIS docstring (LIMIT_THEN_MARKET) and the 03-Sep design's shared LIMIT against CFG L366-377 and the 10-Sep protected MARKET (IS-002, IS-118, IS-055, IS-126) | PASS_1's order type | AM-01 |")
F.rset("IC-02", "| IC-02 | CHECK2's \"manages only system trades\", EOD's sweep of system symbols only and the orphan note's \"system-only account\" against MIS squaring every MIS position and the IDEA record's operator position (IS-022, IS-019, IS-121, IS-116) | positions the system did not open | AM-03; AR-10; Q-01 |")
F.rset("IC-03", "| IC-03 | LD P1 (15:20) against CFG L47-57 and L58-89 (closing-auction stocks 15:10-15:12, all others 15:25) against the broker's page (3:25 PM for equity; closing-auction stocks not named there) (IS-092, IS-050, IS-051, IS-150). For ordinary stocks CFG and the broker's page agree | the broker's MIS square-off time | AM-10; Q-02 |")
F.rset("IC-09", "| IC-09 | the daily runbook (exit 4 for every restart with a soft kill of the same day, and for a HARD_KILL of any date) and expected_alarms (only a same-day emergency kill needs `resume.sh`) against RUNBOOK (the 15:15 kill auto-clears on restart) and the code, which clears a scheduled kill of the same day only without an open trade and every kill of an earlier day (IS-131, IS-245, IS-132, IS-122) | a restart after 15:15 | EJ-10 |")
ics = """
IC-14|EOD9 and M-3 (the recovery fires after a restart) against FIX-154 (a same-day kill with an open trade stops the start) (IS-073, IS-096, IS-016, IS-195)|a restart after a crash with an open trade|EQ-23
IC-15|LD EOD6 (the trade's `qty_filled`) against Audit 5.2 (the broker's quantity) (IS-095, IS-196)|the quantity of EOD's exit|EQ-09; EQ-35; EQ-45
IC-16|M22, LD EOD5 and EOD's docstring (MARKET at once, no waiting) against CFG L363-365 (aggressive LIMIT, then MARKET) (IS-204, IS-095, IS-013, IS-054)|the type of EOD's first exit|EQ-08; EQ-36
IC-17|FIX-182 (EXITING counts as closed) against SYSTEM_MAP and the schema (EXITING is transitional, the position may still be held) (IS-198, IS-124)|EXITING in the daily summary|EQ-15
IC-18|FIX-182's comment (\"that we did not already exit\") against its docstring on what the sweep covers (IS-019)|a symbol whose PASS 2 exit failed|EQ-18
IC-19|Audit #6 (exit although a cancel failed) against the MIS unit's rule (two exits in flight reverse a position) and EOD's own docstring (IS-199, IS-005, IS-013)|an exit beside a live leg|EQ-27
IC-20|ORC L861-863 (CHECK1 \"would wrongly mark it CLOSED_MANUAL\") against ORC L867 and the 05-Aug record (a missed skip is accepted) (IS-021, IS-215)|a carried delivery trade without an ACTIVE GTT row|AR-22
IC-21|M25 RC8 (`soft_kill`, a percentage) against LD RC8 (event and alert) and the code's wider band in session (IS-218, IS-219, IS-220)|G3's reaction and tolerance|AR-42; Q-05
IC-22|ORC L983-985 (CHECK9 runs before G5b) against the 03-Sep design's open question whether re-protection comes first (IS-217, IS-118)|stop first or exit first|AR-17; Q-04
IC-23|M22 EOD8 and EOD L26 (one row per fire) against LD EOD8 (one row per trading day) (IS-204, IS-013, IS-096)|the log row after a second fire on one day|EQ-05
IC-24|M22 EOD9 \"Do NOT auto-fire on restart even if past 15:17\" against its own edge case \"DO fire\" (IS-073)|the restart recovery|EQ-42
IC-25|the daily runbook (\"Closes all open positions\") against EOD6 and the 03-Aug alert texts (delivery is carried) (IS-130, IS-072, IS-133)|what 15:17 closes|EJ-08; EJ-40
IC-26|CHECK4's docstring and alert (the stop comes back) against LD RC7 (G5b places the stop only) and M25 (only the quantity changes) (IS-210, IS-098, IS-076)|the target after a partial close|AR-12
IC-27|EBR L291 (`mismatch` 1 when EVF was clean and EBR was not) against the deploy plan's reading (IS-243)|the meaning of the shadow flag|EJ-06
IC-28|Option 1 (MARGIN is NOT_CHECKED) against the P1 design's detection 2 (margin still used after the close) (IS-037, IS-119)|the margin check|EJ-06
"""
F.rins("IC-13", "\n".join("| " + " | ".join(x.replace('\\"', '"').split("|")) + " |" for x in ics.strip().split("\n")))
F.gsub("| IC-28 |", "| IC-28 |")  # sanity
S, E = F.row("IC-28")
F.t = F.t[:E] + "\n\nNot recorded as a conflict: the exit price at CHECK1. The earlier rule (the entry price as proxy) was replaced by FIX-148 with its reason stated in the code (IS-206), so no two standing sources disagree.\n" + F.t[E:].lstrip("\n").join(["\n", ""]) if False else F.t[:E] + "\n\nNot recorded as a conflict: the exit price at CHECK1. The earlier rule (the entry price as proxy) was replaced by FIX-148 with its reason stated in the code (IS-206), so no two standing sources disagree." + F.t[E:]
# section 4
F.gsub("BF L4-6 (\"it is Rama's decision\"), the redesign's \"Rama's five requirements\" (IS-120) and the orphan note's system-only account (IS-121). Where these conflict (IC-02, IC-07), the AUDIT raises questions for Rama (AUDIT section 11) and chooses none.",
"BF L4-6 (\"it is Rama's decision\") and the backfill's run record (the answer of 27-Jul-2026, option (a), IS-240), the redesign's \"Rama's five requirements\" (IS-120), the orphan note's system-only account (IS-121), the answer \"CLASSIFY\" of 27-Jul-2026 on CHECK1's label (IS-207), Ruling 2 of 07-Aug-2026 (one simultaneous open position per symbol, IS-232), the ruling that CHECK1 stays unchanged at the change to delivery trading (`docs/audit/flip_push_plan_04aug2026.md` L222-268), the ruling \"persist BROKER TRUTH ONLY\" on `orders.qty_filled` (`docs/MASTER_PENDING_01-Aug-2026.md` L955), the kill rules of 30-Jul-2026 (`docs/audit/q4_hard_kill_delivery_decision_30jul2026.md` L25-61, L245: a delivery position survives a HARD_KILL; an unknown product is flattened with a CRITICAL), the allowance for human orders in G3 (IS-220), CFG L178 (the blocklist stays in shadow), KS L318 (every kill of an earlier day is cleared) and the alert texts of 03-Aug-2026 (IS-133). Where these conflict (IC-02, IC-07), the AUDIT raises questions for Rama (AUDIT section 11) and chooses none.")
# section 5
F.gsub("| Code docstrings and comments | IS-001 to IS-048 |", "| Code docstrings and comments | IS-001 to IS-048; in 2.12 the rows of MIS, MBL, EOD, ORC and EVF |")
F.gsub("| Module instructions | IS-070 to IS-080 | EQ, AR |", "| Module instructions | IS-070 to IS-080, IS-204, IS-218 | EQ, AR, EJ |")
F.gsub("| Locked decisions | IS-090 to IS-100 | AM, EQ, AR |", "| Locked decisions | IS-090 to IS-100, IS-189, IS-201, IS-219, IS-237 | AM, EQ, AR, EJ |")
F.gsub("| Design, audit and incident records | IS-110 to IS-126 |", "| Design, audit and incident records | IS-110 to IS-126; in 2.12 the `docs/` rows |")
F.gsub("| Operator documents | IS-130 to IS-133 | AR, EJ |", "| Operator documents | IS-130 to IS-133, IS-245, IS-246 | EQ, AR, EJ |")
F.gsub("| Tests | IS-170 | AR |", "| Tests | IS-170, IS-233 (part) | AR |")
F.gsub("| Code texts outside A12 | IS-049, IS-180 | AR, EJ |", "| Code texts outside A12 | IS-049, IS-180; in 2.12 the rows of MAIN, KS, OP, SS, SCH and the other files | AM, EQ, AR, EJ |")
# header
F.gsub("**Status:** DRAFT — Claude's A12 AUDIT fieldwork (D-61, M3); not yet checked; not reviewed; not approved.", "**Status:** DRAFT — Claude's A12 AUDIT fieldwork (D-61, M3); checked independently on 22-Dec-2026 and revised (Revision 1); not yet reviewed by ChatGPT at step 7; not approved.")
F.gsub("**Revision history:** First version, [DATE]: written by Claude with the four AUDIT parts (AM, EQ, AR and EJ): every source that a part's search record or its records cite, numbered once (IS-001 to IS-180, with gaps between families), the conflicts between sources (IC-01 to IC-13) and Rama's recorded intent (section 4).",
"**Revision history:** First version, 21-Dec-2026: written by Claude with the four AUDIT parts (AM, EQ, AR and EJ): every source that a part's search record or its records cite, numbered once (IS-001 to IS-180, with gaps between families), the conflicts between sources (IC-01 to IC-13) and Rama's recorded intent (section 4). Revision 1, 22-Dec-2026: after the independent check of the AUDIT (AUDIT section 15.2): lines or subjects of 26 rows corrected; section 2.12 added (IS-181 to IS-247, IS-239 not used); four conflicts corrected and fifteen added (IC-14 to IC-28); section 4 completed; the coverage table of section 5 corrected.")
F.gsub("2.11 code texts outside A12 at the interface); 3", "2.11 code texts outside A12 at the interface; 2.12 rows added in Revision 1); 3")
F.gsub("EJ-08; EJ-40\n", "EJ-08; EJ-40\n") if False else None
F.save()
