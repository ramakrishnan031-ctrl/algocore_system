"""Parses 'SHORT L12-15, L20' and '`path` L12' citations from the A20 evidence and STUDY. Import only."""
import re,glob
SH={"PKG":"scripts/preflight/__init__.py","BAS":"scripts/preflight/base.py","ORC":"scripts/preflight/orchestrator.py","AFX":"scripts/preflight/autofix.py","SNT":"scripts/preflight/sentinel.py","RPT":"scripts/preflight/report.py","DLV":"scripts/preflight/deliver.py","HOOK":"scripts/preflight/startup_hook.py","CKI":"scripts/preflight/checks/__init__.py","VMH":"scripts/preflight/checks/vm_health.py","SVC":"scripts/preflight/checks/services.py","DBC":"scripts/preflight/checks/database.py","BRK":"scripts/preflight/checks/broker.py","CIN":"scripts/preflight/checks/config_integrity.py","CSN":"scripts/preflight/checks/config_sanity.py","STA":"scripts/preflight/checks/state.py","SEC":"scripts/preflight/checks/security.py","REC":"scripts/preflight/checks/recovery.py","ENG":"scripts/preflight/checks/engine.py","SIG":"scripts/preflight/checks/signals.py","PMH":"scripts/premarket_healthcheck.py",
"OFF":"scripts/cron_officer.py","CRR":"scripts/cron_report_render.py","REG":"config/cron_registry.yaml","CRON":"deploy/cron/trading-system.cron","HCS":"scripts/healthcheck_server.py","HG":"utils/holiday_guard.py","ARV":"broker/auth_recovery.py","MAIN":"main.py","LOG":"core/logger.py","ACR":"core/account_registry.py","CAU":"core/config_auditor.py","SCH":"core/schema.sql","CRT":"alerts/critical.py","SPR":"signals/signal_processor.py","DBR":"ops_dashboard/backend/readers/db_reader.py","SYH":"ops_dashboard/backend/services/system_health.py","PFY":"config/preflight.yaml","SYC":"config/system_config.yaml","SCY":"config/security.yaml"}
R=r"L\d+(?:-\d+)?(?:(?:, | and )L\d+(?:-\d+)?)*"
P=re.compile(r"(?:\b("+"|".join(SH)+r")(?: `[^`]+`)?|`([\w./\-]+\.\w+)`) ("+R+")")
CB=re.compile(r"\((?:text )?("+R+")")
def rng(t): return [(int(a),int(b or a)) for a,b in re.findall(r"L(\d+)(?:-(\d+))?",t)]
def find(text):
    """yields (path,(a,b)) for named citations"""
    for m in P.finditer(text):
        p=SH.get(m.group(1)) or m.group(2)
        for r in rng(m.group(3)): yield p,r
