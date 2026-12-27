#!/usr/bin/env python3
"""weak.py: program search over every test file of A19 for assertions that cannot fail or say little (static, by pattern).
Kinds: 'or True'; assert of a constant; len(..) >= 0; tests whose only checks are hasattr/callable; tests that return early without a check."""
import ast,glob,collections
P='/home/user/a19plain/'
def asserts(f): return [n for n in ast.walk(f) if isinstance(n,ast.Assert)]
def true_or(t): return isinstance(t,ast.BoolOp) and isinstance(t.op,ast.Or) and any(isinstance(v,ast.Constant) and v.value for v in t.values)
def ge0(t): return isinstance(t,ast.Compare) and len(t.ops)==1 and isinstance(t.ops[0],ast.GtE) and isinstance(t.comparators[0],ast.Constant) and t.comparators[0].value==0
def has(t): return isinstance(t,ast.Call) and getattr(t.func,'id','') in ('hasattr','callable')
res=collections.defaultdict(list)
for p in sorted(glob.glob(P+'tests/**/*.py',recursive=True)):
    if '/crash_test/' in p: continue
    t=ast.parse(open(p,encoding='utf-8',errors='replace').read()); q=p[len(P):]
    for f in ast.walk(t):
        if not(isinstance(f,ast.FunctionDef) and f.name.startswith('test')): continue
        a=asserts(f)
        for x in a:
            if true_or(x.test): res['or True'].append((q,x.lineno,f.name))
            if isinstance(x.test,ast.Constant) and x.test.value: res['constant true'].append((q,x.lineno,f.name))
            if ge0(x.test): res['>= 0'].append((q,x.lineno,f.name,ast.unparse(x.test)[:60]))
        raises=any(isinstance(n,ast.Attribute) and n.attr in('raises','assert_called_once','assert_called_once_with','assert_not_called','fail') for n in ast.walk(f))
        if a and not raises and all(has(x.test) for x in a): res['only hasattr/callable'].append((q,f.lineno,f.name))
        for n in ast.walk(f):
            if isinstance(n,ast.If) and any(isinstance(b,ast.Return) and b.value is None for b in n.body):
                if a and n.lineno<max(x.lineno for x in a) and not any(isinstance(g,ast.FunctionDef) and g is not f and g.lineno<=n.lineno<=g.end_lineno for g in ast.walk(f)):
                    res['early return without check'].append((q,n.lineno,f.name))
        if a:
            tr=[n for n in ast.walk(f) if isinstance(n,ast.Try)]
            for n in tr:
                for h in n.handlers:
                    nm=ast.unparse(h.type) if h.type else 'bare'
                    if nm in('Exception','AssertionError','BaseException','bare') and all(isinstance(b,(ast.Pass,ast.Return)) or (isinstance(b,ast.Expr) and isinstance(b.value,ast.Call) and getattr(b.value.func,'id','')=='print') for b in h.body) and any(isinstance(z,ast.Assert) for b in n.body for z in ast.walk(b)):
                        res['assert inside a swallowed try'].append((q,h.lineno,f.name))
for k,v in res.items():
    print(f'## {k}: {len(v)}')
    for x in v: print('  ',*x)
