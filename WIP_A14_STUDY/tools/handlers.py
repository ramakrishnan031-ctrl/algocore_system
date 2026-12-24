"""For every alert call outside A14's files: what the nearest enclosing handler does, and whether the result is used. Static reading with ast only.
Usage: python3 -I -B handlers.py ROOT"""
import ast, os, sys
root=sys.argv[1]
NAMES={"send_alert_recorded","alert_job_result","write_critical_sentinel","notify_critical","send_alert","send_critical","send_info","send_warning"}
OWN=("alerts/","scripts/alert_watcher.py","tests/")
def seg(n,src): return " ".join((ast.get_source_segment(src,n) or "").split())
for dp,dn,fn in os.walk(root):
    dn[:]=sorted(d for d in dn if d not in (".git","node_modules"))
    for f in sorted(fn):
        if not f.endswith(".py"): continue
        p=os.path.join(dp,f); r=os.path.relpath(p,root)
        if r.startswith(OWN): continue
        src=open(p,encoding="utf-8").read()
        try: tree=ast.parse(src)
        except SyntaxError: print("SYNTAX",r); continue
        par={c:n for n in ast.walk(tree) for c in ast.iter_child_nodes(n)}
        for n in ast.walk(tree):
            if not isinstance(n,ast.Call): continue
            fu=n.func; name=fu.attr if isinstance(fu,ast.Attribute) else fu.id if isinstance(fu,ast.Name) else ""
            recv=seg(fu.value,src) if isinstance(fu,ast.Attribute) else ""
            kw={k.arg for k in n.keywords}
            if not (name in NAMES or (name=="send" and ("severity" in kw or any(w in recv.lower() for w in ("notif","telegram"))))): continue
            used="used" if not isinstance(par[n],ast.Expr) else "-"
            q=n; act="NOT CAUGHT HERE"; fnm=""
            while q in par:
                pq=par[q]
                if isinstance(pq,ast.Try) and q in pq.body and act=="NOT CAUGHT HERE":
                    out=[]
                    for h in pq.handlers:
                        calls=[seg(c.func,src).split(".")[-1] for c in ast.walk(h) if isinstance(c,ast.Call) and isinstance(c.func,ast.Attribute) and seg(c.func,src).split(".")[-1] in ("debug","info","warning","error","critical","exception")]
                        out.append((seg(h.type,src) if h.type else "bare")+":"+(",".join(calls) or "silent"))
                    act="; ".join(out)
                if isinstance(pq,(ast.FunctionDef,ast.AsyncFunctionDef)) and not fnm: fnm=pq.name
                q=pq
            print("|".join([r,str(n.lineno),fnm or "<module>",name,used,act]))
