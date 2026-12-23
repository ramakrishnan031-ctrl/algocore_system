"""Static comparison: fixed texts of the renderer's HTML functions (taken from its syntax tree; nothing is imported or run) against the three approved samples."""
import ast, re, sys
L = "/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot/"
src = open(L + "scripts/cron_report_render.py", encoding="utf-8").read(); tree = ast.parse(src)
fn = {n.name: n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
def lits(names):
    out = []
    for f in names:
        docs = {id(n.value) for n in ast.walk(fn[f]) if isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant)}
        for n in ast.walk(fn[f]):
            if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in docs: out.append((f, n.lineno, n.value))
    return out
HELP = ["_pill", "_stat_card", "_html_progress", "_section"]
PAL = [(k, 0, v) for k in ("_SEV", "_STATUS") for n in tree.body if isinstance(n, ast.Assign) and n.targets[0].id == k for v in [c.value for c in ast.walk(n.value) if isinstance(c, ast.Constant)] if isinstance(v, str)]
S = {k: open(L + "docs/approvals/cron_officer/20-Jun-2026/" + f, encoding="utf-8").read() for k, f in
     (("brief", "sample_morning_briefing.html"), ("eod", "sample_clean_eod.html"), ("dry", "dryrun_friday_19jun.html"))}
for k, top in (("brief", "render_briefing_html"), ("eod", "render_eod_html"), ("dry", "render_eod_html")):
    s = S[k]; P = lits([top] + HELP)
    print("=====", k, len(s), "chars; fixed pieces in the code:", len(P))
    for f, l, v in P:
        if len(v.strip()) > 1 and v not in s: print("  not in the sample:", f, "L%d" % l, repr(v)[:170])
    r = s
    for f, l, v in sorted(P, key=lambda x: -len(x[2])):
        if len(v) >= 3: r = r.replace(v, "\x00")
    rest = [x for x in r.split("\x00") if x.strip()]
    print("  left over (values):", len(rest)); print("   ", [x for x in dict.fromkeys(rest)][:400])
