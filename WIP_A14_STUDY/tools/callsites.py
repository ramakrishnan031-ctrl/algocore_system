"""List every call in production .py files that hands an alert to A14 code or sends by its own route. Reads files as text (ast only).
Usage: python3 -I -B callsites.py ROOT [tests]"""
import ast, os, sys
root = sys.argv[1]; want_tests = len(sys.argv) > 2
NAMES = {"send_alert_recorded", "alert_job_result", "write_critical_sentinel", "notify_critical", "MisSquareoffNotifier", "TelegramNotifier", "from_env", "from_config",
         "send_alert", "send_critical", "send_info", "send_warning", "send_error", "list_pending_sentinels", "read_sentinel", "mark_delivered", "mark_failed", "run_boot_self_test", "start_polling", "check_and_fire_pre_pass"}
def lit(n, src):
    s = ast.get_source_segment(src, n) or ""
    return " ".join(s.split())[:110]
for dp, dn, fn in os.walk(root):
    dn[:] = sorted(d for d in dn if d not in (".git", "node_modules"))
    rel = os.path.relpath(dp, root)
    if (rel.split(os.sep)[0] == "tests") != want_tests: 
        if rel != ".": continue
    for f in sorted(fn):
        if not f.endswith(".py"): continue
        p = os.path.join(dp, f); src = open(p, encoding="utf-8").read(); r = os.path.relpath(p, root)
        try: tree = ast.parse(src)
        except SyntaxError as e: print("SYNTAX", r, e); continue
        par = {}
        for n in ast.walk(tree):
            for c in ast.iter_child_nodes(n): par[c] = n
        for n in ast.walk(tree):
            if not isinstance(n, ast.Call): continue
            fu = n.func; name = fu.attr if isinstance(fu, ast.Attribute) else fu.id if isinstance(fu, ast.Name) else ""
            recv = lit(fu.value, src) if isinstance(fu, ast.Attribute) else ""
            kw = {k.arg: lit(k.value, src) for k in n.keywords if k.arg}
            hit = name in NAMES or (name == "send" and ("severity" in kw or len(n.args) >= 3 or any(w in recv.lower() for w in ("notif", "telegram", "tg"))))
            if not hit: continue
            q = n; encl = []; guard = "no"
            prev = n
            while q in par:
                pq = par[q]
                if isinstance(pq, ast.Try) and q in pq.body and guard == "no":
                    guard = "try:" + ",".join((lit(h.type, src) if h.type else "bare") for h in pq.handlers) if pq.handlers else guard
                if isinstance(pq, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)): encl.append(getattr(pq, "name", "lambda"))
                q = pq
            print("|".join([r, str(n.lineno), ".".join(reversed(encl)) or "<module>", (recv + "." if recv else "") + name, "sev=" + (kw.get("severity") or kw.get("level") or (lit(n.args[0], src) if n.args else "")), "title=" + (kw.get("title") or (lit(n.args[1], src) if len(n.args) > 1 else "")), guard]))
