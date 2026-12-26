"""route_use.py: compares the API routes of the dashboard (tools/routes.py) with the addresses that the page texts name. Text only."""
import re, subprocess, os
T = "/home/user/a15/plain/ops_dashboard/frontend"
rt = [l.split("\t") for l in subprocess.run(["python3", "-I", "/home/user/a15/study/tools/routes.py"], capture_output=True, text=True).stdout.splitlines()]
api = {r[4]: r for r in rt if r[4].startswith("/api/")}
use = {}
for d, _, fs in os.walk(T):
    for f in fs:
        if not f.endswith((".html", ".js")) or f.endswith(".min.js"): continue
        s = open(os.path.join(d, f), encoding="utf-8").read()
        for m in re.finditer(r"/api/[A-Za-z0-9_\-/]+", s):
            use.setdefault(m.group(0).rstrip("/"), set()).add((f, s.count("\n", 0, m.start()) + 1))
print("API routes", len(api), "exports", sum(p.startswith("/api/export/") for p in api))
print("== routes named by no page:")
for p in sorted(api):
    if p not in use: print("  ", p, api[p][0], "L" + api[p][1])
print("== addresses in pages without a route:")
for p in sorted(use):
    if p not in api: print("  ", p, sorted(use[p])[:6])
print("== routes and pages:")
for p in sorted(api):
    if p in use: print("  ", p, "<-", ", ".join(sorted({f + " L" + str(n) for f, n in use[p]})))
