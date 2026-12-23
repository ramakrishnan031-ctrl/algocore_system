"""usage: python3 -I -B build_hb.py LEGACY_ROOT TPL OUT ROWS.py"""
import re,sys
from pathlib import Path
import yaml
R=Path(sys.argv[1]); jobs=yaml.safe_load((R/'config/cron_registry.yaml').read_text(encoding='utf-8'))['jobs']
ns={}; exec(compile(Path(sys.argv[4]).read_text(encoding='utf-8'),'rows','exec'),ns); ROWS=ns['ROWS']
assert set(ROWS)==set(jobs), set(ROWS)^set(jobs)
def key(j):
    e=j['cron_expression'].split(); return (int(e[1]) if e[1].isdigit() else 99, int(e[0]) if e[0].isdigit() else 0)
import re as _r
txt=(R/'config/cron_registry.yaml').read_text(encoding='utf-8').splitlines()
ln={m.group(1):i for i,l in enumerate(txt,1) if (m:=_r.match(r'^  ([a-z_0-9]+):\s*$',l))}
out=[]
for n,(name,j) in enumerate(sorted(jobs.items(),key=lambda x:(key(x[1]),ln[x[0]])),1):
    det=j.get('detection_method') or ('heartbeat' if j['monitored'] else 'marker'); det={'exit_code_file':'marker*','none':'none*'}.get(det,det)
    f=''.join(c if v else '–' for c,v in (('C',j['critical']),('T',j['market_day_only']),('M',j['monitored'])))
    g,h,e=ROWS[name]; out.append(f"| {n} | `{name}` | {f} | {det} | {g} | {h} | {e} |")
hdr='| # | Job | Flags | Detection | Guard in the code | Heartbeat written | Exit code |\n|---|---|---|---|---|---|---|\n'
t=Path(sys.argv[2]).read_text(encoding='utf-8'); assert t.count('{{JOBTABLE}}')==1
o=t.replace('{{JOBTABLE}}',hdr+'\n'.join(out)); assert '{{' not in o and '/home/' not in o
Path(sys.argv[3]).write_text(o,encoding='utf-8'); print('rows',len(out),len(o.encode()))
