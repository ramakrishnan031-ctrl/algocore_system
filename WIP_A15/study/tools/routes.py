"""routes.py: lists the web routes of the legacy dashboard from the program TEXT (syntax tree of the text only; nothing is imported or run).
For each decorated function: method, path, function, first and last line, the readers and services it names. Prints a table."""
import ast, os, sys
R = "/home/user/a15/plain/ops_dashboard/backend"
rows = []
for d, _, fs in os.walk(R):
    for f in sorted(fs):
        if not f.endswith(".py"): continue
        p = os.path.join(d, f); rel = os.path.relpath(p, R)
        t = ast.parse(open(p, encoding="utf-8").read())
        mods = set()
        for n in ast.walk(t):
            if isinstance(n, ast.ImportFrom):
                for a in n.names: mods.add(a.asname or a.name)
            elif isinstance(n, ast.Import):
                for a in n.names: mods.add((a.asname or a.name).split(".")[0])
        for n in ast.walk(t):
            if not isinstance(n, ast.FunctionDef): continue
            decs = []
            for x in n.decorator_list:
                if isinstance(x, ast.Call) and isinstance(x.func, ast.Attribute) and x.func.attr in ("route", "get", "post"):
                    path = x.args[0].value if x.args else "?"
                    meth = "GET"
                    for k in x.keywords:
                        if k.arg == "methods": meth = "/".join(e.value for e in k.value.elts)
                    decs.append((meth, path))
            if not decs: continue
            login = any(isinstance(x, ast.Name) and x.id == "login_required" for x in n.decorator_list)
            calls = []
            for c in ast.walk(n):
                if isinstance(c, ast.Call):
                    g = c.func
                    if isinstance(g, ast.Attribute) and isinstance(g.value, ast.Name) and g.value.id in mods and g.value.id not in ("request", "session", "jsonify", "io", "os"):
                        calls.append(g.value.id + "." + g.attr)
                    elif isinstance(g, ast.Name) and g.id in mods and g.id not in ("jsonify", "Response", "send_file", "render_template", "redirect", "url_for"):
                        calls.append(g.id)
            for m, pa in decs:
                rows.append((rel, n.lineno, n.end_lineno, m, pa, n.name, "login" if login else "-", ", ".join(dict.fromkeys(calls))))
rows.sort()
for r in rows: print("\t".join(str(x) for x in r))
print("ROUTES", len(rows), file=sys.stderr)
