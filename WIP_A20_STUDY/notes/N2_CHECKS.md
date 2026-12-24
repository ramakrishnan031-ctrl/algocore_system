# Working notes 2: the 11 check modules and the predecessor (read in full 24-Dec-2026)
Not evidence; raw points to verify and place.
- vm_health: RAM unreadable -> WARN; disk raise -> FAIL by run_phase; root 5GB/90%; data disk = filesystem of the project folder, 2GB; NTP one server pool.ntp.org, 5 s, None -> SKIPPED; FAIL >30 s, WARN >0.5.
- services: 6 services; "activating"/"reloading" count as healthy; unknown -> FAIL; fix sudo -n systemctl start (25 s); fix success = healthy after start; "before" says inactive for unknown/failed. cron check runs from cron.
- database: schema DB<code WARN, > FAIL; journal fix needs exclusive lock; raw connect without mode=ro; connect creates file? guarded by exists(). db_writable BEGIN IMMEDIATE 5 s.
- recovery: _ensure_dir chmod 0700 on logs / cron_marks; alert backlog >50 flags; log_rotation by calendar yesterday (Monday -> Sunday -> SKIPPED), looks at system_<date>.log present.
- security: state file age 600 s; copy protection enabled; import of broker.auth_recovery; time lock hours.
- broker: token mtime date = as_of; fix runs "python scripts/auto_refresh_token.py" (timeout 120 inside an engine timeout of 30); instruments graded by trading days; IP baseline never replaced after a change (stays FAIL every day until the file is edited); funds floor 2000 from preflight.yaml; live checks SKIPPED without a session (no fail).
- broker: probe built before the checks, so a token refreshed by the fix in the same run is not used: profile/margins/funds/orders stay SKIPPED.
- state: kill earlier day -> WARN; unreadable -> WARN (RV-01, RV-11); missing row -> INACTIVE; open positions "MIS flat overnight" vs carried delivery positions; EXITING.
- config_integrity: 8 files, 3 secrets, caps 5/10 fixed in the code; LONG strategies WARN always while present.
- config_sanity: one auditor run cached on ctx.extra; groups A-G.
- engine: /health, /metrics on 8080; capital; ntp strict 2 s.
- signals: 5000/health 200 or 401; signals >=1; queue 90%.
- Names of whitelist actions with a check: systemctl_start_service, set_journal_mode_wal, trigger_token_refresh, run_refresh_instruments, ensure_dir_perms. Without a check: wal_checkpoint_passive, cancel_stale_orphan_order, kill_switch_prior_day_clear.
- Docstrings: broker "through broker/zerodha_adapter only" (__init__ L19) vs KiteConnect built directly (broker L141-158). state docstring promises Phase-B in-memory checks: none exist.
- Dashboard reads tables preflight_runs / _check_results / _autofix_log: find a writer.
- predecessor: 5 checks, exit 1 on problem, opened StateStore (could migrate), heartbeat, own Telegram; not in the crontab.
