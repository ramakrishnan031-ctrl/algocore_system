"""For each function that holds an alert call (handlers.py output on stdin): where production code calls a function of that name. Static, name-based (ast)."""
import ast, os, sys, collections
root=sys.argv[1]; want=collections.OrderedDict()
for l in sys.stdin:
    f,ln,fn,name,used,h=l.rstrip("\n").split("|"); want.setdefault((f,fn),[]).append(ln)
calls=collections.defaultdict(list); names={k[1] for k in want}
for dp,dn,fn in os.walk(root):
    dn[:]=sorted(d for d in dn if d not in (".git","node_modules","tests"))
    for f in sorted(fn):
        if not f.endswith(".py"): continue
        p=os.path.join(dp,f); r=os.path.relpath(p,root); src=open(p,encoding="utf-8").read()
        for n in ast.walk(ast.parse(src)):
            if isinstance(n,ast.Call):
                fu=n.func; nm=fu.attr if isinstance(fu,ast.Attribute) else fu.id if isinstance(fu,ast.Name) else ""
                if nm in names: calls[nm].append((r,n.lineno))
            elif isinstance(n,ast.Attribute) and n.attr in names: calls["ref:"+n.attr].append((r,n.lineno))
for (f,fn),lns in want.items():
    same=[l for r,l in calls[fn] if r==f]; oth=[f"{r}:{l}" for r,l in calls[fn] if r!=f]
    refs=[f"{r}:{l}" for r,l in calls["ref:"+fn] if (r,l) not in calls[fn]]
    print(f"{f}|{fn}|sites {','.join(lns)}|calls here {same}|elsewhere {oth[:6]}|refs {refs[:4]}")
