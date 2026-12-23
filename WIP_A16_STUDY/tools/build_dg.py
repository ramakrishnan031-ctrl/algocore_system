"""Builds the DG evidence file: dg_tpl.md + the job table read from the registry and the committed crontab as text.
usage: python3 -I -B build_dg.py LEGACY_ROOT TPL OUT   (reads files as data only; runs nothing of the legacy system)"""
import re, sys
from pathlib import Path
import yaml
R=Path(sys.argv[1]); reg_txt=(R/'config/cron_registry.yaml').read_text(encoding='utf-8'); jobs=yaml.safe_load(reg_txt)['jobs']
ln={m.group(1):i for i,l in enumerate(reg_txt.splitlines(),1) if (m:=re.match(r'^  ([a-z_0-9]+):\s*$',l))}
cron=(R/'deploy/cron/trading-system.cron').read_text(encoding='utf-8').splitlines()
cl={}
for i,l in enumerate(cron,1):
    m=re.match(r'^# ([a-z_0-9]+)  \[',l)
    if m: cl[m.group(1)]=i+1
home=re.search(r'(/home/\w+)/',reg_txt).group(1); proj=home+'/systems/trading-system'
OWN={'log_cleanup':'A03 (logs)','db_backup':'A03','analytics_backup':'A03','backup_retention':'A03','evidence_backup':'A03','sentinel_retention':'A14 (sentinel files)','output_retention':'A03','db_retention':'A03','db_retention_vacuum':'A03','token_cleanup':'A04','cron_officer_briefing':'A16','disk_monitor':'A15','auto_refresh_token':'A04','monitoring_canary':'A15','preflight_phase_a':'A20','preflight_phase_b':'A20','preflight_phase_c':'A20','fetch_fno_ban':'A05','gemini_premarket_brief':'A15','refresh_instruments':'A05','capture_metrics':'A15','liveness_probe':'A15','fetch_daily_candles':'A05','reconstruct_excursions':'A15','forward_shadow_record':'A18','sr_detector_backfill':'A08','control_tower':'A15','reconcile_positions':'A12','eod_cleanup':'A12','eod_verify':'A12','eod_broker_reconcile':'A12','wal_checkpoint':'A03','generate_screened_csv':'A15','daily_report':'A15','daily_trade_review':'A15','trade_journal':'A15','compute_strategy_metrics':'A07','metrics_summary':'A15','strategy_registry_officer':'A07','gemini_log_review':'A15','gemini_trade_coach':'A15','gemini_data_integrity_check':'A15','check_cron_drift':'A16','cron_officer_eod':'A16','system_manager_eod':'A15','gemini_weekly_patterns':'A15','backup_restore_drill':'A03'}
def key(j):
    e=j['cron_expression'].split(); h=e[1]; m=e[0]
    return (int(h) if h.isdigit() else 99, int(m) if m.isdigit() else 0)
rows=[]
for n,(name,j) in enumerate(sorted(jobs.items(),key=lambda x:(key(x[1]),ln[x[0]])),1):
    cmd=j['command'].replace(proj,'PROJ').replace('|','\\|')
    cmd=cmd.replace('data_store/session/zerodha_token.json','data_store/session/ (the broker token file)')
    cmd=re.sub(r'(--account )\S+',r'\1ACCT',cmd)
    log=(j.get('log_target') or 'none').replace(proj+'/','').replace(' 2>&1','').replace('>> ','')
    wr={'python':'P','python_nopath':'N','none':'S'}[j['env_wrapper']]
    en='' if j['enabled'] else ' **disabled**'
    rows.append(f"| {n} | `{name}`{en} | L{ln[name]} / {'L%d'%cl[name] if name in cl else '—'} | `{j['cron_expression']}` | `{cmd}` | {wr} | {('`'+log+'`') if log!='none' else 'none'} | {j.get('marker_name') or '—'} | {OWN[name]} |")
assert len(rows)==47 and set(OWN)==set(jobs)
t=Path(sys.argv[2]).read_text(encoding='utf-8'); assert t.count('{{JOBTABLE}}')==1
hdr='| # | Job | REG / CRON line | Cron fields | Command after the prefix | W | Log | Marker | Owner of the work |\n|---|---|---|---|---|---|---|---|---|\n'
out=t.replace('{{JOBTABLE}}',hdr+'\n'.join(rows)); assert '{{' not in out and '/home/' not in out
Path(sys.argv[3]).write_text(out,encoding='utf-8'); print('rows',len(rows),'bytes',len(out.encode()))
