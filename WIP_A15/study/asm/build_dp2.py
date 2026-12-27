import sys, re, os; sys.path.insert(0, "/home/user/a15/study/tools")
import asm, heads
PL = "/home/user/a15/plain/"
def lines(f): return open(PL + f, encoding="utf-8").read().count("\n")
a = asm.Asm("/home/user/a15/study/notes/P6_PAGES.md")
N = a.new; A = a.add
a.other("PAGES", "DP-S001..099", "DP-P001")
a.raw(heads.head("documents, tests and other files of A15",
 "The files of A15 that are not programs or pages: 23 documents (19 of the dashboard, 4 dated reports), read as statements of their time and of intent; 49 files of dashboard tests, read for the behaviour they want and not as proof; 33 files that were listed only; and 2 bought-in script libraries that were listed only (D-76, D3). They serve question group G of the A15 opening direction and give the AUDIT its sources of intent."))
a.h("## 0. Conventions")
a.raw(heads.CONV + """
- What a document says is HISTORICAL or intent. FACT is used where it is compared with a program of the snapshot, or for a property of the file itself.
- The documents hold machine and network addresses, an account number and names of traded shares in places; none is copied (project rule 7; the limits of the direction).
- Short names of programs are those of the dashboard parts 1 and 2. File names without a folder stand in `ops_dashboard/docs/` (section 1) or `ops_dashboard/tests/` (section 3).""")
# ---------------- 1
a.h("## 1. The documents of the dashboard")
D = [
 ("ops_dashboard/deployment/INSTALL.md", "how the dashboard is installed, started and taken back on the machine", "DP-S100"),
 ("ops_dashboard/docs/COMPONENTS.md", "the shared building parts and the rules for tables", "DP-S101"),
 ("ops_dashboard/docs/F_BACKLOG.md", "wishes F1 to F9 for later", "DP-S102"),
 ("ops_dashboard/docs/G2_READINESS_VERDICT.md", "verdict of 03-Jul-2026: ready, display only", "DP-S103"),
 ("ops_dashboard/docs/G5_SIGNOFF_EVIDENCE.md", "local checks of the July pages, 04-Jul-2026", "DP-S104"),
 ("ops_dashboard/docs/SOAK_EVIDENCE_TEMPLATE.md", "empty form for a trial on live market days, eight rules", "DP-S105"),
 ("ops_dashboard/docs/G5e_DEPLOYMENT_PLAN.md", "plan for bringing the July pages to the machine; table of the source of truth per page", "DP-S105, S106"),
 ("ops_dashboard/docs/G2b1_strategy_attribution.md", "which signal belongs to which strategy; six rules of counting", "DP-S107"),
 ("ops_dashboard/docs/G2a_capacity_inventory.md", "list of all limits with their values and sources; declared the authority on 07-Aug-2026", "DP-S108 to S110"),
 ("ops_dashboard/docs/G3_0_CONTROL_PLANE_INVESTIGATION.md", "study of a control address, 03-Jul-2026", "DP-S111, S112"),
 ("ops_dashboard/docs/G5_REDESIGN_PHASE_A.md", "study before the new pages, 04-Jul-2026", "DP-S113, S114"),
 ("ops_dashboard/docs/G5_REDESIGN_PHASE_B.md", "ten decisions and the plan of the new pages", "DP-S113 to S116"),
 ("ops_dashboard/docs/SEEDING.md", "what is known about the data behind an earlier check, 19-Aug-2026", "DP-S117, S118"),
 ("ops_dashboard/docs/redesign/01_login_asset_spec.md", "pictures of the login page", "DP-S119"),
 ("ops_dashboard/docs/redesign/01_login_gap.md", "what was missing on the login page", "DP-S119"),
 ("ops_dashboard/docs/redesign/02_dashboard_asset_spec.md", "pictures of screen 02", "DP-S119"),
 ("ops_dashboard/docs/redesign/03_strategies_asset_spec.md", "pictures of screen 03", "DP-S119"),
 ("ops_dashboard/docs/redesign/04_signals_asset_spec.md", "pictures of screen 04 and the names of the two scores", "DP-S119 to S122"),
 ("ops_dashboard/assets/README.md", "what the picture folders are for", "DP-S119"),
]
assert len(D) == 19
a.raw("| Document | Lines | What it is | Statements |\n|---|---|---|---|")
for f, w, s in D: a.raw(f"| `{f.replace('ops_dashboard/','',1)}` | {lines(f)} | {w} | {s} |")
a.h("### 1.1 Installation, verdicts, trial")
N("DP-S100", "HISTORICAL, INSTALL.md: an environment of its own without the broker's package (L14-20); the values of the machine and of the login in a local file that the repository does not hold (L22-79); how a value is changed (L81-95); a first check (L97-102); how the page is reached (L104-154, place only); the unit installed by hand, a drill with a restart of the machine, the way back (L156-172). L9-11: a push only lays the files out; the dashboard serves the old program until someone starts the unit again (compare DP-S099). L3-6: the download of reports stays off (\"Q3\", 03-Jul-2026).")
N("DP-S101", "HISTORICAL, COMPONENTS.md, a rule: \"Every later screen ... composes these\"; no table, filter or panel made by hand (L3-7); the download switch off; a panel without data never shows an invented value (L15-19). FACT: at the snapshot three of the thirteen parts are used by pages, and the pages carry their own tables and panels (DP-S005).")
N("DP-S102", "HISTORICAL, F_BACKLOG.md: \"appending is not scheduling\"; F5 = download of reports, F7 = other downloads, F9 = live price and unrealised result. No entry after F9.")
N("DP-S103", "HISTORICAL, G2_READINESS_VERDICT.md: \"display-only confirmed\", 240 tests passed, 29 addresses, the only addresses that receive something are the login and the logout. FACT: at the snapshot `POST /api/controls/action` exists as well (DB-S109), so the verdict no longer describes the program.")
N("DP-S104", "HISTORICAL, G5_SIGNOFF_EVIDENCE.md: 354 tests passed in a clean environment, 61 addresses called without an error, the check in a browser by Rama \"PENDING\", advice \"CONDITIONAL GO\" (L30-43, L49-64, L74, L105-121). No later version is among the files of A15.")
N("DP-S105", "HISTORICAL, the trial, useful as intent for the AUDIT (SOAK_EVIDENCE_TEMPLATE.md L8-19; G5e plan L209-223): eight rules, among them: shown values equal the database (S1), no read errors (S3), last signal, order and trade agree and advance (S5), one difference in the limits = failed (S7), the marks for silent and active agree with the signals (S8); three clean market days; \"Never fabricate an entry\". FACT: the form is empty, and no filled copy is among the files of A15. Whether the trial was completed is UNKNOWN / NOT ESTABLISHED.")
N("DP-S106", "HISTORICAL, G5e plan: only the dashboard's unit is started again (L186-189); go back at any \"busy\" error of the database that is tied to the dashboard (L191-197); 21 pages in the menu and 9 outside it (L260-273); a table with the source of truth for each page (L340-360).")
N("DP-S126", "HISTORICAL (`docs/SYSTEM_MAP.md` L316, L338, not a file of A15): the first dashboard was put on the machine on 03-Jul-2026 and the July pages on 04-Jul, with several pages compared with the real database, \"ALL MATCH\"; the trial was to go on from 06-Jul. No filled form and no final verdict was found (text search). For the pages of August and September see DP-S099.")
a.st("DP-S100..106", "DP-S126")
a.h("### 1.2 Counting rules and limits")
N("DP-S107", "HISTORICAL, G2b1: one scanner belongs to one strategy; \"accepted\" includes the states that begin with GATE_ and RETEST_, \"rejected\" means REJECTED_; received = receipts over the strategy's scanners; return = net result ÷ margin of today's trades; last failure = the later of a failed order and a losing close. It supports DB-S169.")
N("DP-S108", "HISTORICAL, with a decision: ruling 1 of Rama (07-Aug-2026) makes G2a the single source for the list of limits (L3-20); 44 rows, 8 of them on the capacity widget (L47-58, L286-291); decisions D1 to D8 (L277-284).")
N("DP-S109", "FACT, G2a against the programs of the snapshot: row 1 and D1 still count every trade that was not refused, while the program was changed on 14-Aug to the executed states (DB-S042); row 4 and D4 name `capital_snapshot`, which the program no longer reads (DB-S045); the formula of row 5 still says 5, while the value is 4; rows 7 and 8 agree. D5 (losses in a row over all days) differs from the engine (DB-S216). INTERPRETATION: the document that is declared the authority is out of date in rows 1, 4 and 5.")
N("DP-S110", "HISTORICAL: the numbers of refusals by reason in section F (July and August 2026) are statements of that document and are not used in this study.")
N("DP-S111", "HISTORICAL, G3_0 (03-Jul-2026): while the engine runs, the kill switch in its memory decides, and the row in the database is read once at the start; after the row is cleared a page can say INACTIVE while the engine still halts (L12-47). The switch of a strategy is read at the start, and an automatic pause lives in memory only (L49-66). INTERPRETATION: neither state can be seen in the database that the pages read. The control belongs to A13; the display to A15.")
N("DP-S112", "HISTORICAL, G3_0 L98-101: the watchman \"exits 0 at the 08:15 start and nothing re-starts it during market hours - pre-existing\": an independent statement of the behaviour in CL section 6 and SP section 2.")
a.st("DP-S107..112")
a.h("### 1.3 Decisions of July, names, pictures")
N("DP-S113", "HISTORICAL, Phase A and B (04-Jul-2026): ten decisions (Phase B L9-17), among them: keep existing addresses; show broker, system and difference side by side; show missing data as missing, never invented; the controls page only for reading (L4); report address untouched (L6); downloads behind a switch that is off (L7); one score (L8).")
N("DP-S114", "HISTORICAL: six named gaps G-1 to G-6 (Phase A L164-170; Phase B L298-309, L430-432): live price and unrealised result, holdings at the broker, time of each step, raw answer of the broker, author of a change, running time and load of the machine. Four proposals to store the missing data are \"NOT scheduled ... need Rama's explicit trigger\". FACT: the pages of the snapshot still name most of them as missing.")
N("DP-S115", "FACT, the July decisions against the snapshot: 16 workbook addresses without a test of the switch (against L7; a later ruling of 19-Aug asks for downloads, DP-S030); an address that sends control actions (against L4); new builders beside the old ones. The later rulings must be looked up before any of this is called a deviation.")
N("DP-S116", "HISTORICAL: Phase B plans a reader for the broker's side and a service for results (L338-342). FACT: neither file exists; their tasks lie in VAP and in the reader of the reconciliation table.")
N("DP-S117", "HISTORICAL, SEEDING.md (19-Aug-2026): the claim \"page-level horizontal overflow = 0 across all 21 authenticated screens\" rests on a tool that is not in the repository; its data \"cannot now be recovered\"; for 20 screens the document calls the result \"unverified\" (L17-30).")
N("DP-S118", "HISTORICAL, measured on the machine on 19-Aug-2026 (L43-50): `system_metrics` had 3,651 rows, 3,069 with a real disk value and none with a real processor or memory value. This agrees with CT-S013.")
N("DP-S119", "HISTORICAL: lists of pictures per page; two were stored as files, the rest are drawn in the pages. Two documents disagree about what existed before (`01_login_asset_spec.md` L36-42; `01_login_gap.md` L8-18). No effect on reports or monitoring.")
N("DP-S120", "HISTORICAL, with a decision (`04_signals_asset_spec.md` L33-68): Rama, 13-Aug-2026, for all pages: \"System Score\" = the score that was reached, \"Score Threshold\" = the score that was needed; \"Signal Score\" is retired. FACT: the pages follow it.")
N("DP-S121", "FACT: where the needed score was not stored, the pages 04 to 07 show today's setting (ATR L59-60, L128-129, L263-264, L473-474), without a mark. INTERPRETATION: an old signal can be shown with a threshold that was not applied to it. Screen 14 prints a dash instead (VTL L674, L696), so two pages answer differently for the same signal.")
N("DP-S122", "HISTORICAL: gaps named for screen 04 (L102-109): times of the steps, trade type without an entry order, the limit of 500 rows.")
a.st("DP-S113..122")
# ---------------- 2
a.h("## 2. Four dated reports in `reports/`")
R = [("reports/crash_test/day5_master_report.md", "report of 10-Jun-2026"), ("reports/crash_test/handoff_day5.md", "handover of 10-Jun-2026"), ("reports/crash_test/day6_ct159_final.md", "report of 11-Jun-2026"), ("reports/weekly_patterns/patterns_2026-06-03.md", "output of the weekly pattern job")]
a.raw("| File | Lines | What it is |\n|---|---|---|")
for f, w in R: a.raw(f"| `{f}` | {lines(f)} | {w} |")
a.raw("")
N("DP-S123", "HISTORICAL: three written reports of an exercise with provoked failures on 10 and 11-Jun-2026, in the retired paper mode, on the machine. No program of the snapshot writes these file names (text search). Results that touch A15: failed alerts stood in `failed_alerts.log` and in flag files while the messaging service was blocked (day 6 L14, L112); messages of the evening at the stated times (L21-26).")
N("DP-S124", "HISTORICAL: day 5 was closed with open points (L98); day 6 names two failing checks as known (L58-59): `capital_snapshot` unused; failed trades without a COMMIT row. None of this establishes behaviour at the snapshot.")
N("DP-S125", "FACT: the file of 03-Jun-2026 holds a title, two lines about period and time, and one sentence; the sentence is the program's own fixed text for the case that the model gives no answer (`scripts/gemini_weekly_patterns.py`; compared by a small program, not copied). The only surviving weekly report therefore holds no analysis, while the job's file and heartbeat path were reached (SP-S084). INTERPRETATION: a file and a heartbeat do not prove that an analysis exists.")
a.st("DP-S123..125")
# ---------------- 3
a.h("## 3. The tests of the dashboard")
T = """_js_syntax.py|helper: balance of brackets and quotes|DP-S133
conftest.py|invented databases for all tests|DP-S128, S129
test_isolation.py|no import from the trading program, no write to the database, no broker package, no outside address|DP-S132
test_nav.py|all screens can be reached from the menu|DP-S132
test_api_contract.py|addresses and their fields; refusal without a login|DP-S132
test_auth.py|login (names and places only)|DP-S132
test_s3_login_throttle.py|failed logins (names and places only)|DP-S132
test_screen01_login.py|texts of the login page|DP-S132
test_db_reader.py|reader of the database|DP-S133
test_trading_modules.py|addresses for signals, orders, positions|DP-S133
test_freshness.py|clock and phases|DP-S133
test_summary_bar.py|header bar|DP-S133
test_pipeline_state.py|13 stages|DP-S133
test_capacity.py|limits|DP-S133
test_strategy_tower.py|strategies|DP-S133
test_family_of_direction.py|families of signals|DP-S133
test_strategy_score.py|badge of a strategy|DP-S133
test_g5a_components.py|shared building parts|DP-S130, S133
test_g5b_reuse.py|added fields of July|DP-S133
test_g5c_analytics.py|period builders of July|DP-S133
test_g5d_operations.py|activity, trade logs, controls summary of July|DP-S133
test_g2b2_screens.py|older pages|DP-S133
test_global_table_rule.py|one rule for fixed table heads|DP-S133
test_b1_typography_floor.py|smallest letter size|DP-S133
test_s1011_chart_labels.py|labels of the curves of screens 10 and 11|DP-S133
test_b3_b4_spec_decisions.py|two points of the page plan: one confirmed (B4), one blocked (B3)|DP-S134
test_closure_screens04_08.py|closing checks of screens 04 to 08|DP-S134
test_screen02_dashboard.py|screen 02|DP-S135
test_screen03_strategies.py|screen 03|DP-S136
test_screen04_signals.py|screen 04|DP-S137
test_screen05_orders.py|screen 05|DP-S137
test_screen06_positions.py|screen 06|DP-S137
test_screen07_trades.py|screen 07|DP-S138
test_screen08_capital_risk.py|screen 08|DP-S138
test_screen09_pnl_analytics.py|screen 09|DP-S138
test_screen10_slippage.py|screen 10|DP-S138
test_screen11_execution.py|screen 11|DP-S138
test_screen12_system_health.py|screen 12|DP-S139
test_screen13_audit.py|screen 13|DP-S140
test_screen14_trade_logs.py|screen 14|DP-S140
test_screen15_system_logs.py|screen 15|DP-S140
test_screen16_config.py|screen 16|DP-S141
test_screen17_controls.py|screen 17|DP-S142
test_screen17_export.py|download of screen 17|DP-S142
test_screen18_live_activity.py|screen 18|DP-S143
test_screen19_strategy_ranking.py|screen 19|DP-S144
test_screen20_strategy_health.py|screen 20|DP-S144
test_screen21_scanner_attribution.py|screen 21|DP-S144
test_screen22_holdings.py|screen 22|DP-S144""".split("\n")
assert len(T) == 49 == len([f for f in os.listdir(PL + "ops_dashboard/tests") if f.endswith(".py")])
tot = tt = 0; rows = []
for x in T:
    f, w, s = x.split("|"); src = open(PL + "ops_dashboard/tests/" + f, encoding="utf-8").read()
    n = src.count("\n"); k = len(re.findall(r"^\s*(?:async )?def test_", src, re.M)); tot += n; tt += k
    rows.append(f"| `{f}` | {n:,} | {k} | {w} | {s} |")
print("tests", tot, tt)
N("DP-S127", "FACT: no declared automatic run includes these tests. `run_tests.py` names `tests/` only (L18); no unit, cron line, hook or shell script names `ops_dashboard/tests` (text search). No test is marked as skipped or expected to fail. HISTORICAL: `sweep_done_17jul2026.md` L244: \"pytest tests/ does not cover ops_dashboard/tests; both were run\".")
N("DP-S128", "FACT: every test works on invented data. `conftest.py` makes its databases from its own table texts, marked as schema 41 and 42 (L808-810); the snapshot's schema is 45 (`core/schema.sql` L1610). Of its 29 tables 21 have the columns of the real ones; two have a column that the real table lacks, and seven have fewer (for example `trades` 34 of 59). INTERPRETATION: a passed test shows that the program agrees with the invented tables, not with the real database (see DB-S220).")
N("DP-S129", "HISTORICAL, written in the test files: errors that earlier invented tables hid: a disk curve that was empty on the machine and shown as \"NOT INSTRUMENTED\" (`conftest.py` L683-692); a doubled opening capital (L463-476); numbers from `capital_snapshot`, a table with 0 rows on the machine (L487-492).")
N("DP-S130", "FACT: the tests check texts and answers; \"this stack has no JS runner\" (`test_g5a_components.py` L1), so what a browser does with the pages is not tested.")
N("DP-S131", "HISTORICAL, results in documents: 240 passed (03-Jul), 354 (04-Jul), 357 (17-Jul), and on 02-Sep-2026 2,171 passed and 1 failed (`UNPUSHED_LEDGER.md` L502-3489); the one failure is named each time and comes from a run in another environment than the dashboard's own.")
a.st("DP-S127..131")
a.raw(f"\n| File | Lines | Tests | Covers | Statements |\n|---|---|---|---|---|")
a.raw("\n".join(rows))
a.raw(f"| **49 files** | **{tot:,}** | **{tt:,}** | | |")
a.h("### 3.1 The behaviour that the tests ask for")
N("DP-S132", "Intent, frame and safety: a write to the database must fail; the dashboard's environment holds no broker package; no page loads anything from outside; a caller without a login is refused except at the named addresses. Adequacy is not assessed (D-07).")
N("DP-S133", "Intent, shared pieces: the state of a stage follows its count; a hard stop wins over everything; an older page may gain fields but lose none; one rule for table heads (Rama, 02-Sep-2026).")
N("DP-S134", "OPEN QUESTION, recorded in `test_b3_b4_spec_decisions.py` L33-60 and `test_closure_screens04_08.py` L314: the \"RR Damage %\" of screen 07 is blocked, because the name in the page plan fits one stored value (`rr_damage_pct`) and the calculation another (`rr_degradation_pct`); it waits for Rama's ruling and a join of data.")
N("DP-S135", "Intent, screen 02: recent events come from the trading events, not from `system_events` (HISTORICAL: on 18-Aug-2026 that table held four kinds of events only); a burst of signals may not fill the panel; the time of a service is its own change of state, never the clock of the page; unknown stays unavailable; a zero is neutral.")
N("DP-S136", "Intent, screen 03: 16 strategies in 12 families; a download exists although the shared button is off; the remaining capital per row uses the shared intraday amount and cannot be added over the rows (named there as known, L521-545); a share that is not set is never shown as zero.")
N("DP-S137", "Intent, screens 04 to 06: \"Total Orders\" = filled orders (ruling of 12-Aug-2026); without a price source, price, unrealised result and current R must read unavailable, never zero; the second stop and target column is the order that stands at the broker, because the filled price is empty on every order (HISTORICAL claim); positions without a price are counted, not hidden; the dialog for closing cannot act; login, logout and one address for controls are the only ones that receive something.")
N("DP-S138", "Intent, screens 07 to 11: planned and reached ratio apart; money paid in and out unavailable, not 0; realised results only; no silent row limit; each trade against its own allowed slippage; an unmeasured trade is never a pass, an unmeasured step never \"fast\"; three of seven steps declared as gaps.")
N("DP-S139", "Intent, screen 12, the clearest rules for health in A15: unknown ranks above healthy in every summary, and an empty set is unknown (L57-65); a machine without `systemctl` gives unknown, not failed (L69); the overall state is never fixed as healthy; \"not instrumented\" and \"no data\" are two states and neither is a number or green (L95-107, L298-320); a failed required service forces NOT READY even after a good check in the morning (ruling of 15-Aug-2026, L504-548); a good verdict without rows of checks is degraded (L664); an attempted recovery is not a success (L692).")
N("DP-S140", "Intent, screens 13 to 15: user, source and steps are declared gaps; the row of the kill switch is the present state, not a history; events are derived from stored times; the nine filters must exist (their choices are not tested, compare DP-S091); records of another shape are skipped and counted; the effect on trading is never guessed; the running time of a job is never shown as a recovery time.")
N("DP-S141", "Intent, screen 16: the page shows and never changes; a missing file means unavailable; a limit with a delivery value shows both and never borrows the intraday one; every key of the stored copy can be reached from a tab.")
N("DP-S142", "Intent, screen 17: \"a control may never look applied unless the running system said it was\"; without an answer 503 and \"applied false\"; a shadow strategy is marked and cannot be switched. The other side does not exist (DP-S081).")
N("DP-S143", "Intent, screen 18: every tile is a stored fact or \"not instrumented\"; no claim that all systems work; receipts of the webhook and stored signals are never mixed (L308); orders that belong to no strategy are counted and named (L484).")
N("DP-S144", "Intent, screens 19 to 22: scores with fixed weights; reasons of refusals by the stored state, never by free text (HISTORICAL: free text once gave 1,189 capital refusals when the true number was 0, `test_screen21_scanner_attribution.py` L281); no stored history of health; the broker side of screen 22 is the latest run of the reconciliation; \"no record\" is never \"matched\"; an old time must show its date.")
N("DP-S145", "INTERPRETATION: these tests are the clearest written statement of what the pages of August and September should do. As sources of intent they come after Rama's rulings and the texts they quote; as proof of behaviour they are limited by DP-S127, S128 and S130. The quality of the tests belongs to A19.")
a.st("DP-S132..145")
# ---------------- 4
a.h("## 4. Files that were listed only")
N("DP-S146", "INVENTORY, `frontend/static/style.css`: 6,813 lines, 438,424 bytes, 3,235 rules; it loads nothing from outside and prints no words of its own. It was not read line by line. Three rules hide something (page parts before the script starts, the names of a folded menu, one picture of a date box) and 50 cut long text with three dots.")
N("DP-S147", "INVENTORY, two pictures: `assets/branding/logos/algocore-mark.web.webp` (8,062 bytes) and `assets/illustrations/login/login-chip-eagle.web.webp` (108,860 bytes). No page loads them; the pages carry the pictures inside their text (`login.html` L120, `base.html` L45). They were not opened.")
N("DP-S148", "INVENTORY, `ops_dashboard/.gitignore` (16 lines, read): keeps the environment, caches, the local settings file and raw pictures out of the repository. 29 marker files `.gitkeep` hold folders open: 28 empty ones under `ops_dashboard/assets/` and `reports/output/.gitkeep` with one line. `reports/output/` is the folder of the generated reports; the snapshot holds none.")
N("DP-S149", "FACT, package markers (read with their programs): `ops/__init__.py` (7 lines), `ops/control_tower/__init__.py` (8), `ops_dashboard/backend/__init__.py` (5) and those of `api` (1), `readers` (5) and `services` (5), `reports/__init__.py` (empty): text only.")
N("DP-S150", "INVENTORY, two bought-in libraries: `frontend/static/htmx.min.js` (48,101 bytes, version text 1.9.12) and `alpine.min.js` (44,659 bytes, version text 3.14.1). The repository itself calls them \"minified libs\" (`test_isolation.py` L80) and says \"self-hosted Alpine+htmx, no CDN\". Where they came from is UNKNOWN / NOT ESTABLISHED; how they work was not studied. The third script, `components.js`, is the project's own and was read (DP-S007).")
a.st("DP-S146..150")
# ---------------- 5
a.h("## 5. Points for the AUDIT")
PT = [
 ("DP-P023", "Rules in documents against the snapshot: shared building parts, downloads behind a switch, controls only for reading; look up the later rulings first", "DP-S101, S103, S113, S115"),
 ("DP-P024", "The list of limits that is declared the authority is out of date in three rows", "DP-S108, S109"),
 ("DP-P025", "The pages show the stored row of the kill switch and the switches of the files, not the engine's memory", "DP-S111"),
 ("DP-P026", "The threshold of old signals taken from today's setting, without a mark; two pages answer differently", "DP-S121"),
 ("DP-P027", "A report file and a heartbeat without an analysis", "DP-S125"),
 ("DP-P028", "The dashboard's tests are in no declared run and work on invented tables that differ from the real schema (quality of tests: A19)", "DP-S127, S128, S130"),
 ("DP-P029", "OPEN QUESTION on \"RR Damage %\" of screen 07", "DP-S134"),
 ("DP-P030", "The trial on live market days: rules exist, no result", "DP-S105, S126"),
]
a.raw("| ID | Point | Statements |\n|---|---|---|")
for i, t, s in PT: a.raw(f"| {i} | {t} | {s} |")
a.write("/home/user/a15/study/ev/A15_DOCUMENTS_TESTS_AND_OTHER_FILES_2026-12-27.md")
