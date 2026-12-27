"""trades_ids.py : read-only count over the text of the trading program's files (Python's own syntax reader, nothing is run):
log calls that name a trade, signal or order, and whether the record carries one of the three keys that LOG's trades filter looks at."""
import ast,glob,collections,sys,os
os.chdir('/home/user/a15/plain')
LV={'debug','info','warning','error','critical','exception','log'}; IDS={'signal_id','trade_id','order_id'}
NM={'signal_id','trade_id','order_id','tid','sig_id','internal_order_id','internal_id','broker_order_id','broker_id','broker_oid','entry_oid','oid','order_ids','sl_order_id','tgt_order_id'}
def names(x):
    return {n.id if isinstance(n,ast.Name) else n.attr for n in ast.walk(x) if isinstance(n,(ast.Name,ast.Attribute))}|{n.value for n in ast.walk(x) if isinstance(n,ast.Constant) and isinstance(n.value,str) and n.value in NM}
C=collections.Counter(); per=collections.defaultdict(collections.Counter); L=[]
for f in sorted(glob.glob('**/*.py',recursive=True)):
    if f.startswith(('tests/','ops_dashboard/','reports/','scripts/','ops/','deploy/')): continue
    t=ast.parse(open(f,encoding='utf-8').read()); bound=set()
    for n in ast.walk(t):
        if isinstance(n,ast.Assign) and isinstance(n.value,ast.Call) and ast.unparse(n.value.func).endswith('bind_trade'):
            bound|={ast.unparse(x) for x in n.targets}
    for n in ast.walk(t):
        if not(isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr in LV): continue
        b=ast.unparse(n.func.value)
        if 'log' not in b.lower() and b not in bound: continue
        e=next((k.value for k in n.keywords if k.arg=='extra'),None)
        keys={k.value for k in e.keys if isinstance(k,ast.Constant)} if isinstance(e,ast.Dict) else set()
        carried= bool(keys&IDS) or b in bound or 'bind_trade' in b
        txt=set()
        for a in n.args: txt|=names(a)
        for k,v in (zip(e.keys,e.values) if isinstance(e,ast.Dict) else ()): txt|=names(v)|({k.value} if isinstance(k,ast.Constant) else set())
        about=bool((txt|keys)&NM)
        if carried: C['carried']+=1; per[f]['carried']+=1
        elif about: C['named, not carried']+=1; per[f]['not']+=1; L.append((f,n.lineno,n.func.attr,sorted((txt|keys)&NM)))
        else: C['other']+=1
print(dict(C)); print(collections.Counter(x[2] for x in L))
for f,c in sorted(per.items(),key=lambda x:-x[1]['not']): print(f,dict(c))
if len(sys.argv)>1: [print(*x) for x in L]
