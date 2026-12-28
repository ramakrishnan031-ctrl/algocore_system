"""Own second counts for the AUDIT (text and ast only): equal bodies, hand-run lists, real clock on date edges, day arithmetic."""
import ast,os,re,collections
R='tests'; 
from pathlib import Path
B=collections.defaultdict(list); H={}; D=[]
for p in sorted(Path(R).rglob('test_*.py')):
    if 'scenarios' in p.parts: continue
    s=p.read_text(errors='replace'); t=ast.parse(s); names=set(); used=set()
    for n in ast.walk(t):
        if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)):
            names.add(n.name)
            if n.name.startswith('test'):
                b=n.body[1:] if ast.get_docstring(n) else n.body
                B[(str(p),ast.dump(ast.Module(b,[])))].append((n.lineno,n.name))
    for n in t.body:
        if isinstance(n,ast.If) and '__main__' in ast.dump(n.test):
            for x in ast.walk(n):
                if isinstance(x,ast.Name) and x.id.startswith('test_'): used.add(x.id)
                if isinstance(x,ast.Attribute) and x.attr.startswith('test_'): used.add(x.attr)
                if isinstance(x,ast.Constant) and isinstance(x.value,str) and re.fullmatch(r'test_\w+',x.value): used.add(x.value)
        if isinstance(n,ast.Assign) or isinstance(n,ast.FunctionDef) and not n.name.startswith('test'):
            pass
    miss=used-names
    if miss: H[str(p)]=miss
    for i,l in enumerate(s.splitlines(),1):
        if re.search(r'replace\(\s*day\s*=',l) or re.search(r'\.day\s*[-+]\s*1',l): D.append((str(p),i,l.strip()[:110]))
print('same body in one file:',*[(k[0],v) for k,v in B.items() if len(v)>1],sep='\n ')
print('hand lists naming absent tests:',len(H),sum(map(len,H.values())),*H.items(),sep='\n ')
print('day arithmetic by replace:',*D,sep='\n ')
# tests with no way to fail by their own comparison: assert, raise (any), *raises / fail / warns under any alias, call of a name holding "assert"
def ok(n):
    for x in ast.walk(n):
        if isinstance(x,(ast.Assert,ast.Raise)): return True
        if isinstance(x,ast.Call):
            f=x.func; nm=f.attr if isinstance(f,ast.Attribute) else getattr(f,'id','')
            if nm in('raises','fail','warns') or 'assert' in nm.lower(): return True
    return False
tot=0;none=[];ab=collections.defaultdict(set)
for p in sorted(Path(R).rglob('test_*.py')):
    if 'scenarios' in p.parts: continue
    t=ast.parse(p.read_text(errors='replace'))
    defs={n.name:n for n in ast.walk(t) if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))}
    imported={a.asname or a.name for n in ast.walk(t) if isinstance(n,ast.ImportFrom) for a in n.names}
    for x in ast.walk(t):
        if isinstance(x,ast.Name) and x.id.startswith('test_') and x.id not in defs and x.id not in imported and isinstance(x.ctx,ast.Load): ab[str(p)].add(x.id)
    fns=[(None,n) for n in t.body if isinstance(n,ast.FunctionDef) and n.name.startswith('test')]
    fns+=[(c.name,m) for c in t.body if isinstance(c,ast.ClassDef) and (c.name.startswith('Test') or any('TestCase' in ast.dump(b) for b in c.bases)) for m in c.body if isinstance(m,ast.FunctionDef) and m.name.startswith('test')]
    for c,m in fns:
        tot+=1
        if ok(m): continue
        cs={ (y.func.attr if isinstance(y.func,ast.Attribute) else getattr(y.func,'id','')) for y in ast.walk(m) if isinstance(y,ast.Call)}
        if not any(k in defs and not k.startswith('test') and ok(defs[k]) for k in cs): none.append((str(p)[6:],m.lineno,m.name))
print('tests',tot,'no check of any kind',len(none),*none,sep='\n ')
print('absent names used anywhere',len(ab),sum(map(len,ab.values())),*ab.items(),sep='\n ')
