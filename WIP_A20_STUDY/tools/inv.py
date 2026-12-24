"""Counts for the 21 files: lines, bytes, functions with methods, classes, project imports. Reads text only."""
import ast,os,glob,sys
R="/home/user/a20/plain/"
F=[p for p in sorted(glob.glob(R+"scripts/preflight/*.py")+glob.glob(R+"scripts/preflight/checks/*.py"))]+[R+"scripts/premarket_healthcheck.py"]
T=[0]*5; mods={}
for p in F:
    s=open(p,encoding="utf-8").read(); t=ast.parse(s)
    d=sum(isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) for n in ast.walk(t)); c=sum(isinstance(n,ast.ClassDef) for n in ast.walk(t))
    im=set()
    for n in ast.walk(t):
        if isinstance(n,ast.ImportFrom) and n.module: im.add(n.module)
        if isinstance(n,ast.Import): im|={a.name for a in n.names}
    im={i for i in im if i.split(".")[0] in ("core","utils","broker","alerts","strategies","scripts","signals")}
    for i in im: mods.setdefault(i,set()).add(os.path.basename(p) if "checks" not in p else "checks/"+os.path.basename(p))
    v=(s.count("\n"),len(s.encode()),d,c); 
    for i,x in enumerate(v): T[i]+=x
    print(p[len(R):],*v)
print("TOTAL",len(F),*T)
for m in sorted(mods):
    if not m.startswith("scripts.preflight"): print(m,sorted(mods[m]))
