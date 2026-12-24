# Working notes 1: framework (read in full 24-Dec-2026: __init__, base, orchestrator, autofix, sentinel, startup_hook, deliver, report, checks/__init__)
Not evidence; raw points to verify and place.
- orchestrator: re-check in autofix.attempt L150 is outside any try; run_phase L112-113 calls attempt outside its try -> a re-check that raises ends the run (base L6-8 says never).
- FAILED fix: record keeps the first run's detail; recheck's text is dropped (L121-122). Refused (dry run / not on list): nothing in the report.
- AUTOFIXED when re-check is WARN: warning is lost (not PASS, not WARN); phase status PASSED.
- sentinel overall_status = this phase only (report L414-420, comment says worst across phases). Counts, blocking_failures, warnings too. A later clean phase replaces an earlier CRITICAL.
- sentinel docstring: rewritten after each auto-fix: no code does it. RUNNING never written; hook L55 reads it. Default object overall READY with run_date "".
- load catches FileNotFound/JSON/Type/Value; not PermissionError/IsADirectory, not a JSON list (AttributeError).
- order: print, sentinel, log, deliver. Failure of sentinel read/write ends the run before delivery.
- --as-of-date without --dry-run writes the file for that date. ctx.app_up never set. expected_duration_ms unused? is_trading_day exception -> run.
- startup hook: window 06:00-09:20, A>=08:30, B>=09:14; no lock against a cron run in progress; A and B launched together (read-modify-write of one file); C branch in _launch unreachable; output discarded; Popen without new session.
- deliver: send only if CRITICAL or phase C; phase C report holds only the C checks ("final consolidated"). ban lookup failure -> False. "sent" = flag file written.
- docstrings out of date: orchestrator L13-14; report L10-11; autofix L12-13 (v33 table: check).
- whitelist 8 actions: which have a check?
