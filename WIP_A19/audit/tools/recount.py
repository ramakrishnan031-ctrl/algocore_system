"""Own counts for the A19 AUDIT, written apart from the STUDY's inventory program. Reads text only (ast), runs nothing.
Works on the plain copy, which lacks the D-07 files and the 34 set-aside tests."""
import ast, os, re, sys, collections
R='/home/user/a19plain'
C=collections.Counter(); F=collections.defaultdict(set)
noassert=[]; swallow=[]; clock=collections.Counter()
dirs=collections.Counter(); names=0
def is_test_file(f): return (f.startswith('test_') or f.endswith('_test.py')) and f.endswith('.py')
def chk(n):
    for x in ast.walk(n):
        if isinstance(x, ast.Assert): return True
        if isinstance(x, ast.Raise): return True
        if isinstance(x, ast.Call):
            f=x.func
            nm=f.attr if isinstance(f,ast.Attribute) else getattr(f,'id','')
            if nm in('raises','fail','warns') or nm.startswith('assert'): return True
    return False
def calls(n):
    s=set()
    for x in ast.walk(n):
        if isinstance(x,ast.Call):
            f=x.func; s.add(f.attr if isinstance(f,ast.Attribute) else getattr(f,'id',''))
    return s
guarded={'connect'}
for d,ds,fs in os.walk(R+'/tests'):
    for f in fs:
        if not f.endswith('.py'): continue
        p=os.path.join(d,f); rel=p[len(R)+1:]
        t=ast.parse(open(p,encoding='utf-8',errors='replace').read())
        if not is_test_file(f): continue
        fns=[]
        helpers={}
        for n in t.body:
            if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)):
                (fns.append((None,n)) if n.name.startswith('test') else helpers.__setitem__(n.name,n))
            if isinstance(n,ast.ClassDef):
                unitt=any('TestCase' in ast.dump(b) for b in n.bases)
                for m in n.body:
                    if isinstance(m,(ast.FunctionDef,ast.AsyncFunctionDef)):
                        if m.name.startswith('test') and (n.name.startswith('Test') or unitt): fns.append((n.name,m))
                        else: helpers[m.name]=m
        for c,m in fns:
            C['tests']+=1; dirs[rel.split('/')[1]]+=1
            if not chk(m):
                C['nocheck_own']+=1
                h=[k for k in calls(m) if k in helpers and chk(helpers[k])]
                fx=[a.arg for a in m.args.args if a.arg in helpers and chk(helpers[a.arg])]
                if not h: noassert.append((rel,m.lineno,c,m.name))
            # test whose every assert stands in a try with a handler that swallows everything
            asserts=[x for x in ast.walk(m) if isinstance(x,ast.Assert)]
            for x in ast.walk(m):
                if isinstance(x,ast.Try):
                    ina=[a for b in x.body for a in ast.walk(b) if isinstance(a,ast.Assert)]
                    for h in x.handlers:
                        ty=ast.dump(h.type) if h.type else 'bare'
                        if ina and (h.type is None or "'Exception'" in ty or "'AssertionError'" in ty or "'BaseException'" in ty) and not any(isinstance(y,(ast.Raise,ast.Assert)) for y in ast.walk(h)):
                            swallow.append((rel,m.lineno,m.name,len(ina),len(asserts)))
            # assertions only under an if
            par={}
            for x in ast.walk(m):
                for y in ast.iter_child_nodes(x): par[y]=x
            if asserts:
                def cond(a):
                    q=a
                    while q in par:
                        q=par[q]
                        if isinstance(q,(ast.If,)): return True
                    return False
                if all(cond(a) for a in asserts): C['only_under_if']+=1; F['only_under_if'].add((rel,m.lineno,m.name))
                if any(isinstance(a.test,ast.Constant) and a.test.value for a in asserts) and len(asserts)==1: F['assert_true'].add((rel,m.lineno,m.name))
                # or True
                for a in asserts:
                    if isinstance(a.test,ast.BoolOp) and isinstance(a.test.op,ast.Or) and any(isinstance(v,ast.Constant) and v.value for v in a.test.values): F['or_true'].add((rel,a.lineno))
print(dict(C)); print(dict(dirs)); print('no check at all',len(noassert))
print('swallowed asserts',*swallow,sep='\n '); 
for k in F: print(k,len(F[k]),*sorted(F[k]),sep='\n ')
if len(sys.argv)>1: print(*noassert,sep='\n')
