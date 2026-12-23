import re,glob
R={
'IS-031':'POST L13-20 | the file and the installed hook "must stay byte-identical"; "Nothing auto-installs this file"; "Editing without re-arming silently recreates the very drift this header documents"; "chmod +x" for the installed copy',
'IS-033':'PRE L3-8 | "NOT INSTALLED by default"; "chmod +x" for the installed copy; "Arm in DRY-RUN first"; "BREAK-GLASS (restore deploys instantly)"',
'IS-036':'PRE L36-46 | the older guard: "it had NEVER been live"; the present one: "A missing guard file FAILS OPEN"',
'IS-039':'PCM L2-4, L15-17 | the hook before a commit: "friction-remover so a normal commit never trips the pre-receive equality guard"; "BLOCK committing a real credential"; "Priority guard: runs first"; "chmod +x" for the installed copy',
'IS-064':'SEC L66-73 | the reason why the holiday check is in this program: "the one process that is always on"; the dates: "only Rama can commit them"',
'IS-065':'SMN L1045-1049, L1052, L1117-1119 | the rule for repeated messages: "every Finding.key encodes the IDENTITY of the condition"; "change to what is wrong produces a DIFFERENT key"; "IT DOES NOT GO QUIET"; and in each repeated message: "If anything about the condition changes it"; "gets a new alert identity and fires at full severity again"',
'IS-097':'AUD L3, L12-13, L39-44 | "File-integrity audit trail (the WHO/WHEN)"; ".env is NOT in git, so any env_change is always a manual/out-of-band edit"; the copy rules "flagged by security_monitor.check_copy_bypass()"; the check looks for "source mode / a host:path destination"',
'IS-098':'`alerts/telegram_notifier.py` L15, L19-21, L285, L373 | the master switch for Telegram "silences ALL alerts (main app AND cron) with no exceptions"; "when disabled the notifier is a silent no-op — no sentinel, no HTTP"; a failed message: "INFO/WARN: drop on failure", after repetitions "up to max_retries"',
'IS-104':'DEP L39, L68, L91-92 | "Pre-deploy diff check (MANDATORY)"; "Each step is idempotent"; "Units remain disabled and inactive at this point"; "Enable only after Gate D of Monday\'s paper trial passes"',
'IS-109':'DEP L243, L254, L264-272 | the clock: "slew mode required"; "`systemd-timesyncd` slews drift < 1s by default"; for chrony "`-1` as the second argument disables stepping after the initial sync"; "never step at runtime"',
'IS-125':'`docs/web_claude/05_deployment/step3_systemd_and_firewall.txt` L348-349, L379 | "Do NOT `systemctl enable` either service (Rama does Monday after first successful manual run)"; the zone "Must show Asia/Kolkata"',
'IS-126':'`docs/web_claude/05_deployment/fixes/fix4_requirements_split.txt` L22-23, L77-81, L101-108 | why the test packages have a list of their own: "tests don\'t run in production"; its own steps "On VM (after push)" install the list on the machine and run the tests there',
'IS-128':'`docs/CONFIG_GUIDE.md` L15, L19, L455, L744 | "Edit with"; "Restart to apply: `deploy/resume.sh`"; "Durable: edit `trading-system.service` `ExecStart` to `--mode paper`"; "Tokens/chat IDs live in `.env` + the systemd drop-in, never in this file."',
'IS-131':'`docs/web_claude/06_live_operations/monday_paper_playbook.docx` par. 8, par. 146 | April 2026: "Do not push code during market hours. Not even a comment fix."; "NEVER git push during market."',
'IS-142':'`PATHS.md` L616 | 23-Jun-2026: the crontab check before a push is not installed, "by choice"',
'IS-146':'SMAP L425-427 | the hook after a push "auto-installs" the crontab; the crontab check before a push: "DEFERRED — NOT installed (deliberate, 23-Jun)"',
'IS-149':'SMAP L718-721 | the copy protection: a pull that the PC starts "cannot be hard-blocked"; it is "detect+alert only"',
'IS-150':'SMAP L735-736 | "Never add an 18:00–08:00 SSH lock — that IS Rama\'s off-market deploy window"',
'IS-155':'SMAP L1365, L1367 | the audit of 05-Jul-2026: the firewall rule narrowed to one source; no log rotation for the program\'s logs on the machine; the hook on the machine without a package step ("no venv/pip sync"), an open item rated "[MED]"; difference between units',
'IS-163':'`docs/chatgpt_project_clarification.md` L380-397 | the rules for a deploy, 10-Jul-2026: restarts "never 09:15–15:30"; "`scripts/deploy_preflight.py` refuses a mid-session deploy"; a tag and a copy of both database files before a risky deploy; "Schema bumps apply at the next boot"',
'IS-166':'`docs/ops/offmarket_deploy_plan_03jul2026.md` L18, L46-68 | the plan of 03-Jul-2026 for one push: never from 15:30 to 17:05 ("Hard exclusion"), 09:15 to 15:30 to be avoided; when each part takes effect: the crontab "immediately on push", scripts at their "next invocation"',
'IS-173':'`docs/audit/HANDOFF_30-Aug-2026_night.md` L49-58 | the approval of one push: bound to one commit and a window from 18:00 to 23:00',
'IS-180':'`docs/decisions/ACTIONS_not_decisions.md` L17 | log-in only through the private network: "REFUSED 27-Jul-2026, deliberately"; by whom is not said',
'IS-183':'`docs/audit/pre_receive_hook_investigation_20jul2026.md` L1-60, L152-175 | the investigation of the hook before a push: its comparison of the crontab "WOULD FALSELY REJECT EVERY PUSH TODAY"; the market-hours guard "is the valuable part"; in the dry run the guard still refuses; four options, none recommended',
'IS-187':'`docs/audit/integrity_audit_2026.md` L4297-4301 | the log-in service on 1-Aug-2026: no password, no `root`; one `root` key with a fixed command; nothing checks the effective settings after an update of the packages; the message on log-in attempts as `root` has a name with the hour, so the longer waits "can never engage for this finding"',
'IS-201':'`docs/approvals/preflight/21-Jun-2026/AUTHENTIC/README.md` L22-25 | `ntplib` was not installed on the machine ("optional install to enable"), so the clock check was skipped; the report calls the skipped checks "all correct"',
'IS-212':'`tests/unit/test_t4_deploy_preflight.py` | "test_evaluate_fail_when_market_open_and_gated"; "test_evaluate_market_open_ok_when_not_gated"; "test_evaluate_clock_skew_boundary_inclusive"; "test_evaluate_tz_check_failure_never_blocks"',
'IS-214':'`tests/unit/test_security_monitor.py` | "test_authkeys_change_is_critical"; "test_copy_switch_seeds_silently_then_alerts_on_disable"; "test_is_outbound_copy", where a remote source counts as a copy to the outside; "test_copy_bypass_flags_unauthorized_outbound"; "test_copy_bypass_ignores_inbound_sink"; "test_copy_bypass_silent_within_token_window"; "test_send_writes_sentinel_when_telegram_disabled"',
'IS-215':'`tests/unit/test_security_monitor_realert.py` | "def test_repeat_of_an_unchanged_condition_is_never_critical"; "def test_a_monitoring_gap_is_treated_as_a_clear"; "def test_a_changed_condition_gets_a_new_identity_and_full_severity"; "def test_every_live_finding_key_carries_its_identity"',
}
N=[ # after, id, row
('IS-075','IS-076','SEC L44-46, L48-63 | repeated messages: "[1, 4, 28] = 6h, then 24h, then 7d forever"; "every repeat after the first is downgraded out of CRITICAL"; a condition that was absent for 300 seconds "counts as a RECURRENCE"'),
('IS-076','IS-077','SMN L15-16, L367-371 | the place of an address: "per-IP breakdown enriched with best-effort GeoIP"; no list of places is installed, so a free service is asked; "never blocks or delays the alert on lookup failure"'),
('IS-077','IS-078','SEC L41-42; SMN L303-306, L534-535 | the monitor\'s own calls through `sudo`: "needs sudo for the pid column"; "sudo is required for the process/pid column"; "Needs `sudo ausearch`"; an empty answer "on any error"'),
('IS-078','IS-079','ASK L4-5, L120-121 | the approval is to make the monitor "accept the current" key file; the second process runs "so the \'NEW SSH KEY DETECTED\' (sha-changed) flag clears now"'),
('IS-133','IS-134','`docs/foundation_engineering_rules.md` L258, L262; REQ L9; `docs/web_claude/03_audit_responses/full_system_audit_2026-04-26.md` L156-164 | the project\'s rule "Version Freeze": "Freeze Python version. Pin all dependency versions."; "Everything automated and verified."; a package that is imported and not listed: "HIGH (Foundation Rule 5: Version Freeze)"'),
('IS-134','IS-135','`docs/CONFIG_GUIDE.md` L605-607, L625-627 | two settings of a strategy file, the target and the switch, are changed by "commit → push → restart"'),
('IS-155','IS-156','SMAP L662, L696-725 | the controls as the map lists them: the watcher is a "file-integrity monitor"; the audit rules watch `.env`, `config/`, units, keys and `sudoers`; "git push (ssh) + interactive ssh are NOT wrapped"'),
('IS-156','IS-157','SMAP L1717-1718, L1805-1806 | 20-Jun-2026: the copy protection first as detection only ("Rama\'s choice"), then the block, with "Rama\'s go-ahead"'),
('IS-201','IS-202','`docs/audit/audit_05jul2026.md` L211 | the folder of additions to the unit: "one more `watched_files` row"'),
('IS-202','IS-203','`docs/gui_project/G0_BACKEND_INVESTIGATION_REPORT.md` L204, L211 | the copy protection knows three programs only; a file that is fetched by a web page "would bypass copy-protection entirely"'),
('IS-203','IS-204','`scripts/capture_metrics_baseline.py` L121-126 | 29-Jun-2026: "psutil is absent from the VM venv"; load, memory and open files "stay -1.0 -- separate ticket, intentionally untouched here"'),
]
done=set()
for f in sorted(glob.glob('is_src/*.txt')):
    out=[]
    for ln in open(f,encoding='utf8').read().split('\n'):
        m=re.match(r'(IS-\d+) \| ',ln)
        if m and m.group(1) in R: ln=m.group(1)+' | '+R[m.group(1)]; done.add(m.group(1))
        out.append(ln)
        cur=m.group(1) if m else None
        while cur:
            nx=[n for n in N if n[0]==cur and n[1] not in done]
            if not nx: break
            out.append(nx[0][1]+' | '+nx[0][2]); done.add(nx[0][1]); cur=nx[0][1]
    open(f,'w',encoding='utf8').write('\n'.join(out))
print('missing',(set(R)|{n[1] for n in N})-done)
