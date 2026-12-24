# Working notes 5: legacy texts that speak about pre-flight (HISTORICAL; 24-Dec-2026)
- docs/audit/monday_post_session_results_20jul2026.md L265-303 webhook_responsive false CRITICAL every day (401), from logs/preflight.log; fix aff5256 21-Jul (fix_sprint_21jul2026 L83-112).
- docs/audit/THURSDAY_CONTINGENCY_06-Aug-2026.md L26-50 and docs/MASTER_PENDING_01-Aug-2026.md L836-850: Phase B check of the trading service passes on "activating" = crash loop / no boot; auto_fixable False there.
- docs/audit/boot_path_pair_design_20jul2026.md L256-275 13 consecutive PASSes in logs/preflight.log.
- docs/audit/capital_snapshot_verify_2026-07-25.md L43-78 two paths, INIT row 08:15; sentinel has two consumers.
- docs/audit/fix2_preflight_capital_checks_10aug2026.md 432.3 % PASS on 10-Aug; floor 2000.
- docs/audit/alert_stream_fixes_26jul2026.md L225-249: C mail always, 4 pre-flight mails seen.
- docs/audit/system_health_audit_15jul2026.md L42, L75: markers present; drift check false flag (A16).
- SYSTEM_MAP L1412-1413 24-Jun caps 4/6 vs 5/10 false CRITICAL; L1561-1580 build text "55 checks / 10 groups"; approvals/preflight/21-Jun-2026.
- docs/audit/audit_05jul2026.md L104, L127, L148: predecessor "12 days overdue" for deletion; L86 raw sqlite3; L189 auditor G5 dead code (A02).
