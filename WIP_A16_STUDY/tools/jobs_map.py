"""Static map of the registry's jobs to their targets. Reads the legacy files as data only
(YAML as text, Python by ast.parse); it imports and runs nothing of the legacy system.
usage: python3 -I -B jobs_map.py LEGACY_ROOT"""
import ast, re, sys
from pathlib import Path
import yaml
R = Path(sys.argv[1])
reg_txt = (R/'config/cron_registry.yaml').read_text(encoding='utf-8')
reg = yaml.safe_load(reg_txt)
# line number of each job key
ln = {}
for i, l in enumerate(reg_txt.splitlines(), 1):
    m = re.match(r'^  ([a-z_0-9]+):\s*$', l)
    if m: ln[m.group(1)] = i
cron = (R/'deploy/cron/trading-system.cron').read_text(encoding='utf-8').splitlines()
# the path constants are read from the generator's own source text (ast), never written here
_c={}
for n in ast.parse((R/'scripts/generate_crontab.py').read_text(encoding='utf-8')).body:
    if isinstance(n,(ast.Assign,ast.AnnAssign)):
        t=n.targets[0] if isinstance(n,ast.Assign) else n.target
        if isinstance(t,ast.Name) and isinstance(n.value,(ast.Constant,ast.JoinedStr,ast.Dict)):
            try: _c[t.id]=eval(compile(ast.Expression(n.value),'x','eval'),{'__builtins__':{}},dict(_c))
            except Exception: pass
PROJ=_c['PROJ']; PRE=_c['_ENV_PREFIX']
M=f'{PROJ}/data_store/cron_marks'
def compose(j):
    s=f"{j['cron_expression']} {PRE[j.get('env_wrapper') or 'none']}{j['command']}"
    if j.get('log_target'): s+=' '+j['log_target']
    if j.get('marker_name'): s+=f'; rc=$?; mkdir -p {M}; echo "$rc $(date -Iseconds)" > {M}/{j["marker_name"]}.done'
    return s
cmdlines=[(i,l) for i,l in enumerate(cron,1) if l and not l.startswith('#') and not l.startswith('SHELL=')]
cset={l:i for i,l in cmdlines}
used=set()
def calls(p):
    out=[]
    t=ast.parse(p.read_text(encoding='utf-8'))
    for n in ast.walk(t):
        if isinstance(n,ast.Call):
            f=n.func; nm=f.id if isinstance(f,ast.Name) else (f.attr if isinstance(f,ast.Attribute) else '')
            if nm in ('record_heartbeat','HeartbeatTimer','skip_if_non_trading_day','is_trading_day'):
                a=[]
                for x in n.args[:1]: a.append(ast.unparse(x))
                for k in n.keywords: a.append(f'{k.arg}={ast.unparse(k.value)}')
                out.append(f'{nm}@{n.lineno}({", ".join(a)[:150]})')
    return out
jobs=reg['jobs']; print('jobs',len(jobs),'enabled',sum(1 for j in jobs.values() if j.get('enabled',True)),'cron command lines',len(cmdlines))
for name,j in jobs.items():
    line=compose(j); at=cset.get(line)
    if at: used.add(at)
    det=j.get('detection_method') or ('heartbeat_db' if j.get('monitored') else 'exit_code_file')
    c=j['command']; tgt=None
    if j['type']=='python':
        tok=c.split()
        tgt = tok[1].replace('.','/')+'.py' if tok[0]=='-m' else tok[0]
    ex = (R/tgt).exists() if tgt else None
    print(f"\n{name} reg:{ln[name]} cron:{at} expr[{j['cron_expression']}] sched[{j['schedule']}] cad={j['cadence']} mdo={j['market_day_only']} crit={j['critical']} mon={j['monitored']} en={j['enabled']} det={det} mark={j.get('marker_name')} env={j['env_wrapper']} log={j.get('log_target')} tgt={tgt} exists={ex}")
    if tgt and ex:
        for x in calls(R/tgt): print('    ',x)
print('\ncron lines not from registry:',[i for i,l in cmdlines if i not in used])
print('final newline in canonical:', (R/'deploy/cron/trading-system.cron').read_bytes()[-1:]==b'\n')
import collections
print('fields', collections.Counter(k for j in jobs.values() for k in j))
for k in ('critical','market_day_only','monitored','enabled','cadence','type','env_wrapper'):
    print(k, collections.Counter(str(j.get(k)) for j in jobs.values()))
print('enabled+', {k: collections.Counter(str(j.get(k)) for j in jobs.values() if j['enabled']) for k in ('critical','market_day_only','monitored','cadence')})
# schedule text vs cron_expression
for n,j in jobs.items():
    m=re.match(r'^\s*(\d{1,2}):(\d{2})',j['schedule']); e=j['cron_expression'].split()
    if m:
        ok = e[0].isdigit() and e[1].isdigit() and (int(e[1]),int(e[0]))==(int(m[1]),int(m[2]))
        if not ok: print('TIME MISMATCH',n,j['schedule'],j['cron_expression'])
    else: print('no due_time',n,j['schedule'],j['cron_expression'])
