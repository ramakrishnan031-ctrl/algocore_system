import sys; sys.path.insert(0,'.')
from fixlib import F
f=F('fi_tpl.md')
f.sub('"Lines cited" and "Main statements" of section 2 come from the citations of the other evidence files.','"Lines cited" and "Main statements" of section 2 come from the citations of the other evidence files. Corrected on 24-Dec-2026 after the check by three independent helpers (the A17 STUDY, section 1.5).')
f.st("FI-S010",'FI-S010 FACT: the table lists @@NI@@ files: those of other topics that the UL, HD, SG and DK files cite, that A17\'s programs run or import, or that act on A17\'s units, and one file of no topic (`.gitignore`; index rule 11). Legacy texts (`docs/`, `README.md`, `PATHS.md`, `UNPUSHED_LEDGER.md`) and tests (section 3) are not in it. No file changes its owner (D-70). "Lines cited" joins the line ranges that the four files or FI-S011 cite (ranges with at most eight lines between them are joined). Owners are those of the index and its Appendix A.')
f.sub("| A04 token tooling | TKV starts A04's script as root; the script loads `.env` for its messages and starts TSV; the token job needs a package of REQ | UL-S020 to UL-S023, DK-S001 |",
"""| A04 token tooling | TKV starts A04's script as root; the script loads `.env` for its messages and starts TSV; the token job needs a package of REQ; two morning files on the PC ask the machine over `ssh` whether TSV is active (`deploy/zerodha_morning.bat` L71, `deploy/zerodha_morning.ps1` L81) | UL-S020 to UL-S023, DK-S001 |
| A05 market data | a push gives its instrument-direction file the committed text again | HD-S028 |""")
f.sub("| A13 recovery | `deploy/resume.sh` and the end codes 3, 4 and 5, which TSV excepts from a restart |","| A13 recovery | `deploy/resume.sh`, which stops, resets and starts TSV with `sudo` (L25-26, L38), and the end codes 3, 4 and 5, which TSV excepts from a restart |")
f.sub("the alert watcher's unit, which INS installs | UL-S033, SG-S027, SG-S057 |","the alert watcher's unit, which INS installs; DAS warns when the alert watcher's marker of a failed mail exists | UL-S033, SG-S027, SG-S057, HD-S056 |")
f.sub("the watchman's and the dashboard's units; the second `/health` server | SG-S070, SG-S071, UL-S051 |","the evening check of the running folder against the commit; the watchman's and the dashboard's units; the second `/health` server; the liveness job, which asks for the state of TSV every five minutes from 09 to 15 h on weekdays (`scripts/liveness_probe.py` L82, L211-216; `config/cron_registry.yaml` L346-358); the dashboard, which asks for the state of six units, four of them A17's (`ops_dashboard/backend/readers/host_reader.py` L29-54; `ops_dashboard/backend/config/gui_config.yaml` L53-59) | SG-S070, SG-S071, HD-S024, UL-S051 |")
f.sub("| A16 scheduler | POST puts the crontab in place; PRE compares it; CWS and CWT start the watchdog |","| A16 scheduler | POST puts the crontab in place; PRE compares it; POST, PRE and PCM run A16's crontab generator; CWS and CWT start the watchdog |")
f.sub("| A20 preflight | asks the state of six services, the age of the monitor's file and the switch of the copy protection; may start a service |","| A20 preflight | asks the state of six supporting services before the market and of TSV at 09:14 (this one it never starts), the age of the monitor's file, the switch and the closed hours of the copy protection; may start a supporting service |")
f.st("FI-S021","FI-S021 FACT: no test of the baseline names INS, LRT, UPT, CGD, ICP, JAIL, SSHD, AUD, ASK, DEP or the AI-tool files, and none reads one of the five unit files, REQ or RQD of the baseline (the test of the package version makes its own list). The hooks POST, PRE and PCM are not run by any test: PRE and POST are read as text (does the hook call MHG?), and one test repeats POST's step `git checkout -f` in a folder of its own. MHG is run with given times.")
f.sub("FI-S031 FACT: the baseline holds no copy of an installed unit, hook, crontab, firewall rule, log-in setting or package list from the machine,","FI-S031 FACT: the baseline holds no file taken from the machine: no installed unit, hook, crontab, firewall rule, log-in setting or package list,")
f.sub("no audit record and no state file of the monitor.","no audit record and no state file of the monitor. One text quotes the machine's crontab of 18-May-2026, eight lines (`docs/archive/CRON_FIX_2026_05_18.md` L49-77; HISTORICAL; A16 SI-S050).")
f.after("FI-S031","""FI-S032 HISTORICAL, the project's older technical records of the legacy system (`00_EXISTING_LEGACY_TECHNICAL_RECORDS/`; D-12, D-21): the checks of these records by A01 to A04 left the passages on units, hook, log rotation and the machine's time zone with A17 (A01's check L60, L102-105, L110, L197, L201, L214, L221-222; A02's L273, L322-323; A03's L287-288, L376, L413; A04's L203-204, L224, L227, L252). Compared with the baseline for this STUDY, they fit it except in two points. (a) Record 03 L39 and record 03A L90 say that `gui-dashboard.service` "exists only on the machine — there is no file for it anywhere in the tree"; the baseline has `ops_dashboard/deployment/gui-dashboard.service` (UL-S001). (b) Record 03 L32 calls "the file's own comment in the unit" the only declaration that `.env` is needed; the unit has the setting without a comment (TSV L13), and DEP L110-141 declares it too (DK-S045). The question of A01's check (L103), "3 4" in program comments against "3 4 5" in the unit, is answered by UL-S013. What the records say of installed files was read from a TESTING machine on 17-Sep-2026 (UL-S061); of the production machine they hold nothing. The correction itself belongs to the RECONCILED TOPIC RECORD (Document 08, section 9).""")
f.sub("FI-S040 FACT: 173 of the 474 files under `docs/` name a unit, a hook, a part of `deploy/`, the package list, DEP, the monitor or one of the services (text search of 23-Dec-2026). The ones that state an intent or a rule:",
"FI-S040 FACT: 156 of the 474 files under `docs/` name a unit, a hook, a part of `deploy/`, a package list, DEP or a program of A17. The search of 24-Dec-2026 used these words: `deploy/`, `DEPLOYMENT.md`, `requirements.txt`, `requirements-dev`, `post-receive`, `pre-receive`, `pre-commit`, `trading-system.service`, `token-watcher`, `security-watcher`, `cron-watchdog`, `security_monitor`, `approve_ssh_keys`, `copy_gate`, `request_copy`, `request-copy`, `copy-guard`, `deploy_assert`, `deploy_preflight`, `logrotate`. The text of the three `.docx` files is packed and is not in the count; two of them were read for this table. The ones that state an intent or a rule:")
f.sub("`docs/campaign_practices.md` L1572-1674; `docs/ops/offmarket_deploy_plan_03jul2026.md`;","`docs/campaign_practices.md` L1569-1708 (the standing rules of August 2026); `README.md` L16-22; `PATHS.md` L636-655; `docs/audit/HANDOFF_30-Aug-2026_night.md` L49-58; `docs/audit/flip_push_plan_04aug2026.md` L190-216; `docs/ops/offmarket_deploy_plan_03jul2026.md`; `docs/web_claude/06_live_operations/monday_commands_runbook.docx` (both sides must show the same commit);")
f.sub("| MHG L1-20; `docs/ops/offmarket_deploy_plan_03jul2026.md` L18, L49;","| `docs/web_claude/06_live_operations/monday_paper_playbook.docx`, to which DEP L205 points (April 2026: \"Do not push code during market hours. Not even a comment fix.\"); MHG L1-20; `README.md` L18-22; `docs/campaign_practices.md` L1693-1695 (no push before 18:15 and only with a flat book); `docs/DEPLOY_CALENDAR_28-JUL_TO_04-AUG.txt` L942-954; `docs/phase_c_cutover_runbook.md` L14-15; `docs/ops/offmarket_deploy_plan_03jul2026.md` L18, L46-53;")
f.sub("`docs/disaster_recovery.md` L185-243;","`docs/disaster_recovery.md` L185-227;")
f.sub("| INS L34-47; `config/system_config.yaml` L328-335; DEP L298-403; SMAP L1365 |","| INS L34-47; `config/system_config.yaml` L328-335; DEP L298-403; SMAP L1365; `docs/web_claude/05_deployment/step3_systemd_and_firewall.txt` L16, L44-72, L309-313 (the provider's own list of open ports); `docs/crash_test_info_04jun2026.md` L326, L744-750, L818; `docs/audit/audit_b_phase9_ops_phase10_security_16jul2026.md` L132-151; `PATHS.md` L262-263 |")
f.sub("| LRT L1-12; SMAP L420-421;","| LRT L1-12; SMAP L519-522, L1367; `docs/locked_decisions.yaml` L1965-1971 (TG8), L2145-2151 (AW8);")
f.sub("| headers of SSHD and JAIL; `docs/audit/integrity_audit_2026.md` L4297-4301 |","| headers of SSHD and JAIL; `docs/audit/integrity_audit_2026.md` L4297-4301; `docs/audit/operator_backup_and_ssh_27jul2026.md` L91-141 and `docs/decisions/ACTIONS_not_decisions.md` L17 (closing port 22 to all but a private network: planned, then refused on 27-Jul-2026) |")
f.sub("`docs/web_claude/00_source_documents/locked_decisions.yaml` L196-205, L395-396;","`docs/locked_decisions.yaml` L195-205, L419-422 (the same texts in its older copy, `docs/web_claude/00_source_documents/locked_decisions.yaml` L196-205, L395-396);")
f.sub("`scripts/check_tz.sh` L1-20; `PATHS.md` L222-229;","`scripts/check_tz.sh` L1-20; `PATHS.md` L219-226;")
f.sub("| TCA, TRD; `docs/disaster_recovery.md` L225-231; `docs/GEMINI.md` |","| TCA, TRD; SMAP L411-421; `docs/disaster_recovery.md` L219-225; `docs/expected_alarms.md` L219-245; `docs/GEMINI.md` |")
f.sub("- FI-S041 FACT, texts that do not agree with each other (left to the AUDIT):","- FI-S041 FACT, nine subjects on which texts do not agree with each other (left to the AUDIT):")
f.sub("the state of the units after a set-up (DK-S043).","the state of the units after a set-up (DK-S043); the firewall tool (UL-S039); the end codes that are not restarted, \"3 4\" or \"3 4 5\" (UL-S013).")
f.sub("FI-P01: 173 texts name","FI-P01: 156 texts name")
f.after("FI-P02","FI-P03: two passages of the project's older technical records that the baseline contradicts (FI-S032).")
f.save()
g=F('build_fi.py')
g.sub('need={p for p in S if p not in A17 and not p.startswith(("docs/","tests/")) and p not in("PATHS.md","UNPUSHED_LEDGER.md","scripts/copy_token_to_vm.bat")}','need={p for p in S if p not in A17 and not p.startswith(("docs/","tests/","ops_dashboard/docs/")) and p not in("PATHS.md","UNPUSHED_LEDGER.md","README.md")}')
g.sub("for p,ow,why in itf:","for p,ow,why,*ex in itf:\n    ex=(ex+[\"\",\"\"])[:2]; assert S.get(p) or ex[1],p")
g.sub("{M.get(p) or 'named, no line cited'} | {why} | {ids(S.get(p,[]))} |","{ex[0] or M.get(p) or 'named, no line cited'} | {why} | {'; '.join(x for x in((ids(S[p]) if p in S else ''),ex[1]) if x)} |")
g.sub('("test_control_tower_phase1a.py","the reader of the last-run file (A15)"),("test_deploy_assert.py","DAS with three small databases")','("test_control_tower_phase1a.py","the last-run file that SMN writes and the count of its checks, next to A15\'s tables"),("test_control_tower_phase1b.py","the reader of the last-run file (A15), among other things"),("test_deploy_assert.py","DAS with two small databases and with a missing one"),("test_registry_seed_state_split.py","that a state file below `data_store/` survives POST\'s step `git checkout -f` (A05, A16), among other things"),("test_generate_crontab.py","the crontab generator (A16); its test data still hold the AI tool\'s cron line")')
g.save()
i=F('itf17.txt')
def row(p,new):
    global i
    L=i.t.split("\n"); k=[n for n,l in enumerate(L) if l.split("|")[0]==p]; assert len(k)==1,p
    L[k[0]]=p+"|"+new; i.t="\n".join(L); i.n+=1
row("core/state_store.py","A03|the schema version that DAS reads (L102) and what a program does with an older database")
row("main.py","A01|where the web server is started (its package), what a stop signal does, the address of `/health`, the names that the start requires, the end codes")
row("signals/webhook_receiver.py","A06|imports the web, duplicate-check and YAML packages|L51-53")
row("deploy/token_watcher.sh","A04|what TKV starts: the names it takes over, the start of the trading unit, end codes")
row("deploy/zerodha_morning.ps1","A04|asks the machine whether TSV is active|L81|FI-S011")
row("deploy/resume.sh","A13|stops, resets and starts TSV; the way of clearing a HALT that the unit's comment does not name|L25-29, L38|FI-S011")
row("ops_dashboard/backend/config/gui_config.yaml","A15|the dashboard's address of `/health`; the six units it asks for|L43-44, L53-59|FI-S011")
row("config/cron_registry.yaml","A16|the lines on the log folder and retention next to LRT; the liveness job|L8-21, L33, L48, L346-358|FI-S011")
row("scripts/preflight/checks/services.py","A20|the state of six supporting services; the start of a stopped one|L13-14, L23-46, L71-74")
row("scripts/preflight/checks/security.py","A20|the age of the state file; the switch and the closed hours of the copy protection|L17, L54-83, L104-127")
row("scripts/preflight/checks/engine.py","A20|asks `/health`; a clock check at 09:14")
row("scripts/preflight/checks/vm_health.py","A20|imports a package that no list holds; the least memory and disk; a clock check")
row("core/config_loader.py","A02|imports two pinned packages; imported by DPF (DPF L42-51)")
row("core/time_authority.py","A01|the fixed distance from UTC; imported by DPF (DPF L42-51)")
i.t=i.t.rstrip("\n")+"\n"+"\n".join("""core/market_windows.py|A01|the exchange's hours, imported by DPF (DPF L42-51)|named, no line cited|HD-S053
core/account_registry.py|A01|names a second, testing machine onto which the machine's disk had been copied
broker/clock_skew_probe.py|A04|what the broker's time is that the start compares with
scripts/copy_token_to_vm.bat|A04|copies the token file to the machine by hand (named)
deploy/zerodha_morning.bat|A04|asks the machine whether TSV is active|L71|FI-S011
config/strategy_direction_registry.yaml|A02|gets its committed text again with each push (named)
config/scoring_weights.yaml|A02|named in a HISTORICAL route for one settings file
alerts/critical.py|A14|writes the alert file for SMN and CPG
scripts/generate_crontab.py|A16|the crontab generator that POST (L34), PRE (L49-54) and PCM (L25-26) run|named, no line cited|HD-S020
deploy/systemd/trading-watchman.service|A15|one of the other units (named)|named, no line cited|UL-S001, UL-S006; DK-S022
ops_dashboard/deployment/gui-dashboard.service|A15|one of the other units (named)|named, no line cited|UL-S001, FI-S032
scripts/liveness_probe.py|A15|asks for the state of TSV|L82, L211-216|FI-S011
ops_dashboard/backend/readers/host_reader.py|A15|asks for the state of six units|L29-54|FI-S011
scripts/forward_shadow_record.py|A18|an evening job whose output a push at the wrong time can prevent
scripts/preflight/checks/__init__.py|A20|the second run asks for the state of TSV
run_tests.py|A19|imports `pytest`""".split("\n"))+"\n"
i.save()
h=F('../ev/A17_HOOKS_DEPLOY_CHECKS_AND_ROUTES_2026-12-23.md')
h.sub("equals the constant that it imports from `core/state_store.py` (L37-67).","equals the constant that it imports (DAS L37-67; `core/state_store.py` L102).")
h.save()
