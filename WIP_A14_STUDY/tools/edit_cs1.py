import sys
p="/home/user/a14/study/ev/A14_ALERT_CALL_SITES_IN_OTHER_TOPICS_2026-12-24.md"
t=open(p,encoding="utf-8").read()
def r(a,b):
    global t
    n=t.count(a)
    assert n==1,(n,a[:90])
    t=t.replace(a,b)
r("Unless the remark says otherwise: the part has a notifier, the caller catches every error of the call, writes an ERROR log line and goes on, and it does not read the result of the send.",
  "Unless the remark says otherwise: the part has a notifier, the caller catches every error of the call, writes an ERROR log line and goes on, and it does not read the result of the send. The six calls of `send_alert_recorded` stand without a guard, because that function raises nothing (DEL).")
r("| review text; review failed: date | 16:20 |","| review text; review failed: date | 16:20; after an error L251 leaves a DEBUG log line, L284 nothing |")
r("| once per incident, marked before the send (L242-243); reads the result |","| once per incident, marked before the send (L242-243); reads the result; for the file only file errors are caught |")
r("| a watching path failed; names | 08:20; reads the result |","| a watching path failed; names | 08:20; reads the result; for the file only file errors are caught |")
r("| instrument list not valid; errors | never sent: the caller gives no notifier (CS-S041) |","| instrument list not valid; errors | never sent: the caller gives no notifier (CS-S041); errors swallowed |")
r("| per signal; three lines of the text are fixed words (A06's records) |","| per signal; three lines of the text hold fixed words (L536, L537, L543; A09's AUDIT, referral R3) |")
r("By a word search, production code holds 242 calls that write a CRITICAL log line. The project's log set-up hands none of them to the alert code (LOG; SR file).",
  "Production code outside A14's files holds 237 calls that write a CRITICAL log line (counted with the syntax reader). The project's log set-up hands none of them to the alert code (LOG; SR file).")
r("- CS-S064 FACT, successes reported as such: `eod_verify.py` sends its summary with `send_info` for every result, also \"EOD ISSUES FOUND\" (L221-227), so it drops without a trace when Telegram is down (NS-S011).",
  "- CS-S064 FACT, a fault sent as INFO: `eod_verify.py` sends its summary with `send_info` for every result, also for \"EOD ISSUES FOUND\" (L208-227), so it is dropped without a trace when Telegram is down (NS-S011). `eod_broker_reconcile.py` chooses between CRITICAL and INFO (L415-418).")
r("| wrong protection of a delivery position | soft-kill alert, `orders/cnc_gtt_monitor.py` L727 |",
  "| two protective orders active for one delivery position | soft-kill alert, `orders/cnc_gtt_monitor.py` L727 |\n| low liquidity before an entry | OPL L4110 or L4136, then OPL L4427 (L1300-1304 does not leave it out); both WARNING |\n| positions differ from the broker's in the evening | `reconcile_positions.py` L308 (ERROR), then the job alert (CRITICAL; CM-S005) |")
r("""Nine give a `context`, seven none. AW reads the word of severity from `context.severity` and takes CRITICAL when it is missing (SW file). So the alerts of these places are named CRITICAL in the subject even when their own text is not: `strategy_registry_officer.py` L210 (gives a ready subject instead), and the alerts without that field.""",
  """AW reads the word of severity from `context.severity` and takes CRITICAL when it is missing (AW L192, L253). Six calls give it: `copy_gate.py`, OFF, `cron_watchdog.py`, `gemini_log_review.py`, `system_manager.py` and `preflight/deliver.py`. Ten do not: three give a `context` without it (MAIN L4039, `core/state_store.py`, `reconstruct_excursions.py` L402), seven give no `context`. So the e-mail calls these ten CRITICAL. That differs from the place's own word at two of them: the Telegram message of `monitoring_canary.py` is a WARNING (L297), that of `strategy_registry_officer.py` a WARNING or INFO (L201).""")
open(p,"w",encoding="utf-8").write(t)
print("ok",len(t))
