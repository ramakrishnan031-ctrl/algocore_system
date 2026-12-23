A={
'f8':['IS-323 | `docs/chatgpt_project_clarification.md` L369; `ops/control_tower/runner.py` L95-100; `reports/daily_trade_review.py` L2884-2888; `docs/audit/batch_classification_16jul2026.md` L107, L191 | "no false alerts on non-trading days."; "FOUNDATION RULE — no real alerts on non-trading days"; the note of 16-Jul-2026 on the guard\'s weekday fallback: it "collides with the" rule "no real alerts on non-trading days"',
 'IS-341 | `docs/SYSTEM_MAP.md` L1565, L1569-1570 | the pre-flight run is "ALERT-ONLY"; the officer\'s briefing "embeds a pre-flight banner"; "NOT_RUN/stale → briefing CRITICAL"',
 'IS-342 | `docs/SYSTEM_MAP.md` L1405 | 24-Jun-2026: the time of the briefing "is a FIXED 09:20 (not wall-clock)"; the grace of two minutes; "A genuine miss (due > grace ago) still → MISSED → CRITICAL"',
 'IS-343 | `docs/SYSTEM_MAP.md` L1410-1411; RND L289-291 | 24-Jun-2026: "full job list in email"; the briefing\'s Telegram text ends with "Full list → email"',
 'IS-344 | `docs/CONFIG_GUIDE.md` L16-21 | "Changes apply on the next service restart — NOT immediately."; the running process "keeps its old values until it restarts"; the service ends "at EOD (16:00 IST once flat)", "so an edit made in the evening is normally live by next morning"',
 'IS-346 | `docs/SYSTEM_MAP.md` L1621 | 20-Jun-2026: "legacy `build_eod_summary`/`build_briefing` kept"'],
'f10':['IS-324 | `docs/audit/sweep_done_17jul2026.md` L183-190 | 17-Jul-2026: whether "nothing to do" is a good result is "a judgment about alert semantics"; `daily_trade_review` escapes a false issue "only because the Officer self-guards and doesn\'t run on holidays"',
 'IS-329 | `docs/audit/monday_post_session_results_20jul2026.md` L322-330 | 15-Jul-2026: `eod_cleanup` "crashed and wrote no heartbeat at all — so it appears as *MISSED*, never as *FAILED*"; "A failure that leaves no failure record"; earlier on that day a SUCCESS row of "a separate invocation"',
 'IS-330 | `utils/instance_lock.py` L17-24; `docs/audit/batch3_done_17jul2026.md` L189-197 | 17-Jul-2026, the lock of the trading process: "a stale lock file naming a **recycled PID** refuses a legitimate start"; "PIDs are recycled"; since then the number is "informational only" there',
 'IS-333 | `docs/audit/full_system_audit_04july2026.md` L162; `docs/audit/integrity_audit_2026.md` L2799 | M-SC1: on ISSUES_FOUND `eod_verify` "exits 0, writes a SUCCESS heartbeat, and only alerts at INFO; the Cron Officer sees a healthy job while a real EOD breach is downgraded"; later "STANDS + WORSE", "heartbeats stay SUCCESS"',
 'IS-334 | `docs/audit/integrity_audit_2026.md` L3088-3092, L3270-3271, L3289 | 01-Aug-2026: the hook before a push "remains UNARMED and must stay so as-is"; "DO-NOT-ARM"; the hook after a push equal to its file',
 'IS-335 | `docs/audit/pre_receive_hook_investigation_20jul2026.md` L169-172 | 20-Jul-2026: the drift check "alerts daily at 18:00 on live-vs-registry drift"; the hook after a push "already refuses to install a drifted crontab"',
 'IS-336 | `docs/audit/integrity_audit_2026.md` L3272-3276 | 01-Aug-2026: the hook "prints a WARNING to the PUSH OUTPUT only"; a crontab that differs "would deploy code but keep the OLD crontab with no persistent alert"',
 'IS-337 | `docs/audit/audit_05jul2026.md` L196-197 | 05-Jul-2026, under "Gaps": "No schema validation for" `cron_registry.yaml`, "generator round-trip is the only structural check"',
 'IS-347 | `docs/audit/deploy_done_15jul2026.md` L101; `docs/audit/integration_deploy_15jul2026.md` L133-135 | what the operator is to see after the deployment of 15-Jul-2026: "Cron Officer shows FUNCTIONAL status (F2)"; "functional status visible in the Cron Officer"'],
'f4':['IS-325 | DRF L24-26; `tests/crash_test/scenarios/ct130.yaml` L26-28 | the drift check by hand is the command line: "python scripts/check_cron_drift.py"; a manual step: "Run: python3 scripts/check_cron_drift.py"'],
'f6':['IS-326 | `scripts/monitoring_canary.py` L203-205, L336-337 | a restart loop is a jump of the counter "since the previous canary run"; a path that is down is recorded "as functional-degraded so it never reads as clean"',
 'IS-327 | `scripts/forward_shadow_record.py` L48-51; `docs/MASTER_PENDING_01-Aug-2026.md` L1995; `docs/audit/EVENING_OPERATOR_CARD_05-Aug-2026.md` L561-564; `tests/unit/test_n907_forward_shadow_encoding.py` L12-15, L22-23 | the shadow recorder: its output "CANNOT BE REGENERATED, so a missed day is a permanent hole"; "NEVER RUN MANUALLY"; "A gap is a loss; a manufactured day is a CORRUPTION"',
 'IS-328 | `signals/webhook_receiver.py` L819-823; `scripts/forward_shadow_record.py` L172-182; `docs/audit/silent_failure_gaps_2026-07-25.md` L208, L216-218 | a heartbeat that fails is swallowed on purpose: "Observability must never be able to break the thing it observes", "so a heartbeat failure can never turn a clean empty day into a failure"; since 25-Jul-2026 "A MISSING forward_shadow_record HEARTBEAT MEANS DEAD"',
 'IS-331 | `scripts/capture_metrics_baseline.py` L344-347 | "this ONE script backs TWO registry jobs"; the skip "must be attributed to the job that actually ran, or the heartbeat would land under the wrong name"',
 'IS-332 | `docs/SYSTEM_MAP.md` L1380; `tests/unit/test_control_tower_phase1d.py` L99-109; `scripts/premarket_healthcheck.py` L3-9; `signals/webhook_receiver.py` L809-817 | the other heartbeat names: `control_tower_size_logger` "is REPLACED by `control_tower`"; the health check is "DEPRECATED: subsumed by scripts/preflight (Phase A)"; `pb01_capture` is "one cron_heartbeat row per EOD alert"',
 'IS-340 | `scripts/preflight/orchestrator.py` L8-11, L235-237; `scripts/preflight/deliver.py` L9-12 | "ALERT-ONLY": the marker says "did pre-flight run", not "did the system pass"; critical findings "go to the report/sentinel/alert, not the exit code"; the status of phases A and B "surfaces in the Cron Officer briefing banner"'],
'f5':['IS-338 | PRE L51 | the hook before a push lets a commit pass that lacks the registry: the "push doesn\'t touch cron"'],
'f2':['IS-339 | GEN L250-251 | `--bootstrap`: "STOP on any registry job that has no live line"'],
'f11':['IS-345 | `docs/web_claude/07_crash_test/03_detailed_scenarios.md` L1601; `docs/crash_test_info_04jun2026.md` L41, L674 | the crash test, scenario 117: "weekend: only check_cron_drift (daily)"; the list of jobs: "18:00 IST daily", "30 12 * * *"'],
}
for f,r in A.items():
    p='is_rows/%s.txt'%f; t=open(p,encoding='utf-8').read().rstrip('\n')
    for x in r:
        assert x.split(' | ')[0]+' |' not in t
        t+='\n'+x
    open(p,'w',encoding='utf-8').write(t+'\n')
print(sum(len(v) for v in A.values()))
