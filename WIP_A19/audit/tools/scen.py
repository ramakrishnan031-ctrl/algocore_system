"""Own count over the 31 scenario files (text only, nothing carried out)."""
import yaml,pathlib,collections
T=collections.Counter();A=0;P=collections.Counter();n=0;S=0
for p in sorted(pathlib.Path('tests/crash_test/scenarios').rglob('*.yaml')):
    d=yaml.safe_load(open(p)); n+=1
    steps=d.get('test_steps') or []; S+=len(steps)
    a=d.get('assertions') or []; A+=len(a)
    pc=d.get('post_cleanup') or []
    print('##',p.name,'|',d.get('scenario_id') or d.get('id'),'|',d.get('priority') or d.get('severity'),'|',d.get('environment'))
    for s in steps:
        act=s.get('action') if isinstance(s,dict) else str(s); T[act]+=1
        print('   -',{k:(str(v)[:230]) for k,v in s.items()} if isinstance(s,dict) else s)
    for x in a: print('   A',str(x)[:160])
    for x in pc:
        x=str(x); k='cleanup.py' if 'cleanup.py' in x else ('run_command' if 'run_command' in x else 'other'); P[k]+=1; print('   P',k,x[:200])
print(n,'files',S,'steps',A,'assertions',T,P)
