"""Which functions of the audited files are cited by line in a record of the units (text only)."""
import ast,re,glob,collections,sys
R='/home/user/a15/plain/'
SN={'LOG':'core/logger.py','EVC':'core/evidence_contract.py','ETL':'core/effect_telemetry.py','DST':'core/daily_stats.py','MAN':'core/evidence_artefact_manifest.txt',
'GDI':'scripts/gemini_data_integrity_check.py','HCS':'scripts/healthcheck_server.py','LVP':'scripts/liveness_probe.py','CAN':'scripts/monitoring_canary.py','CVS':'scripts/check_vm_state.py',
'CMB':'scripts/capture_metrics_baseline.py','DSK':'scripts/disk_monitor.py','RXC':'scripts/reconstruct_excursions.py','SYM':'scripts/system_manager.py','MAIN':'main.py','REG':'config/cron_registry.yaml'}
for k,v in dict(TWN='runner',TWA='aggregator',TWF='freshness',TWR='reporter',TWD='db',TWZ='size_logger',TWK='disk',TWV='severity',TWH='health',TWT='status',TWM='model',TWC='cli',TWI='__init__').items(): SN[k]='ops/control_tower/%s.py'%v
SN['OPS']='ops/__init__.py'
def cites(t):
    """short name -> list of (a,b)"""
    o=collections.defaultdict(list); cur=None
    for m in re.finditer(r'\b([A-Z]{3,4})\b(?= L\d| \()|`([^`]+\.(?:py|sh|yaml|sql|service|txt))`|\bL(\d+)(?:-L?(\d+))?|(;)',t):
        if m.group(1): cur=SN.get(m.group(1))
        elif m.group(2): cur=m.group(2)
        elif m.group(3) and cur: o[cur].append((int(m.group(3)),int(m.group(4) or m.group(3))))
    return o
C=collections.defaultdict(list)
for f in glob.glob('u/U*.txt'):
    for l in open(f,encoding='utf-8'):
        if l.startswith(('path:','actual:','@@MATCH','@@INH')):
            for k,v in cites(l).items(): C[k]+=v
if __name__=='__main__':
    T=U=0
    for k,p in SN.items():
        if not p.endswith('.py') or k in('MAIN',): continue
        t=ast.parse(open(R+p,encoding='utf-8').read()); fs=[]
        for n in ast.walk(t):
            if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)): fs.append((n.lineno,n.end_lineno,n.name))
        miss=[x for x in sorted(fs) if not any(a<=x[1] and b>=x[0] for a,b in C[p])]
        T+=len(fs); U+=len(miss)
        print(k,p,len(fs),'not cited:',', '.join('%s L%d-%d'%(n,a,b) for a,b,n in miss))
    print('functions',T,'not cited',U)
