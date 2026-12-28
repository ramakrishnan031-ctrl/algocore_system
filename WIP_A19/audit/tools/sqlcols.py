"""Own check (static): which tables named after FROM/INTO/UPDATE/JOIN in tests/crash_test exist in core/schema.sql."""
import re,sys,pathlib
s=open('core/schema.sql').read(); T=set(re.findall(r'CREATE TABLE IF NOT EXISTS (\w+)',s))
for m in re.findall(r"CREATE TABLE IF NOT EXISTS (\w+)|sqlite_master",' '.join(open(p,errors='replace').read() for p in pathlib.Path('core').rglob('*.py'))): T.add(m)
for p in sorted(pathlib.Path('tests/crash_test').rglob('*')):
    if p.suffix not in('.py','.yaml','.sh'): continue
    for i,l in enumerate(open(p,errors='replace'),1):
        for m in re.finditer(r'\b(?:FROM|INTO|UPDATE|JOIN)\s+([a-z_]+)',l):
            if m.group(1) not in T: print(p,i,m.group(1),l.strip()[:120])
