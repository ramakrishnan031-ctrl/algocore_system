"""Parses 'SHORT L12-15, L20' and '`path` L12' citations from the A14 evidence and STUDY. Import only."""
import re
SH={"TN":"alerts/telegram_notifier.py","CRT":"alerts/critical.py","DEL":"alerts/delivery.py","CRA":"alerts/cron_alerts.py","MSN":"alerts/mis_squareoff_notifier.py","AW":"scripts/alert_watcher.py","AWU":"deploy/systemd/alert-watcher.service","INI":"alerts/__init__.py",
"MAIN":"main.py","CFL":"core/config_loader.py","SYC":"config/system_config.yaml","LOG":"core/logger.py","TMA":"core/time_authority.py","ACR":"core/account_registry.py","SCH":"core/schema.sql","KSW":"capital/kill_switch.py","MIS":"orders/mis_autosquareoff.py","MST":"core/mis_squareoff_timing.py","OPL":"orders/order_placer.py","ORR":"orders/order_reconciler.py","OFF":"scripts/cron_officer.py","HBT":"utils/cron_heartbeat.py","REG":"config/cron_registry.yaml","CRON":"deploy/cron/trading-system.cron"}
OWN8=["INI","TN","CRT","DEL","CRA","MSN","AW","AWU"]
R=r"L\d+(?:-\d+)?(?:(?:, | and )L\d+(?:-\d+)?)*"
P=re.compile(r"(?:\b("+"|".join(sorted(SH,key=len,reverse=True))+r")(?: `[^`]+`)?|`([\w./\-]+\.\w+)`) ("+R+")")
def rng(t): return [(int(a),int(b or a)) for a,b in re.findall(r"L(\d+)(?:-(\d+))?",t)]
import os
ROOT="/home/user/a14/plain/"
def full(p):
    if os.path.exists(ROOT+p): return p
    for pre in ("scripts/","scripts/preflight/","ops_dashboard/backend/","ops_dashboard/frontend/","ops_dashboard/","docs/","docs/audit/"):
        if os.path.exists(ROOT+pre+p): return pre+p
    return p
def find(text):
    """yields (path,(a,b)) for named citations; short paths of the tables are completed"""
    for m in P.finditer(text):
        p=SH.get(m.group(1)) or full(m.group(2))
        for r in rng(m.group(3)): yield p,r
