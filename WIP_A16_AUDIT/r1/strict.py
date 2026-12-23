"""Strict static comparison. Each HTML function's f-strings are turned into a pattern (fixed text exact, each value a wildcard), from the
syntax tree of the renderer's text. Nothing is imported or run. The order of the parts is the order written in `body`, `cards`, `table` and the joins."""
import ast, re
L = "/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot/"
src = open(L + "scripts/cron_report_render.py", encoding="utf-8").read(); tree = ast.parse(src)
fn = {n.name: n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
def pat(n, sub=None):            # n: Constant or JoinedStr -> regex; sub: names whose value is another pattern
    if isinstance(n, ast.Constant): return re.escape(n.value)
    if isinstance(n, ast.JoinedStr): return "".join(pat(v, sub) for v in n.values)
    if isinstance(n, ast.FormattedValue):
        if isinstance(n.value, ast.Name) and sub and n.value.id in sub: return sub[n.value.id]
        return "([^<>]*?)"
    if isinstance(n, ast.BinOp): return pat(n.left, sub) + pat(n.right, sub)
    if isinstance(n, ast.Name) and sub and n.id in sub: return sub[n.id]
    if isinstance(n, ast.Call):
        f = n.func.id if isinstance(n.func, ast.Name) else None
        if f == "_stat_card": return ret("_stat_card", {}, [None, n.args[1], n.args[2]])
        if f == "_html_progress": return ret("_html_progress")
        if f == "_pill": return ret("_pill")
        if f == "_section":
            a = n.args; return ret("_section", {"title": pat(a[0], sub), "inner_html": pat(a[1], sub), "accent": pat(a[2], sub) if len(a) > 2 else re.escape("#E0E0E0")})
        if isinstance(n.func, ast.Attribute) and n.func.attr == "join": return "ROWS"
        if f in ("_job_lines", "_list"): return LISTS[f] % re.escape(n.args[1].value)
        if f == "_preflight_banner_html": return "(PREFLIGHT)?"
    if isinstance(n, ast.Subscript): return "([^<>]*?)"
    raise ValueError(ast.dump(n)[:200])
def ret(f, sub=None, args=None):
    r = [x for x in ast.walk(fn[f]) if isinstance(x, ast.Return)][-1].value; sub = dict(sub or {})
    if args:                     # _stat_card: label and accent are fixed in the call
        s = pat(r, {}); parts = s.split("([^<>]*?)"); assert len(parts) == 4   # accent, value, label
        return parts[0] + re.escape(args[2].value) + parts[1] + "([^<>]*?)" + parts[2] + re.escape(args[1].value) + parts[3]
    return pat(r, sub)
def assigns(f): return {x.targets[0].id: x.value for x in fn[f].body if isinstance(x, ast.Assign) and isinstance(x.targets[0], ast.Name)}
def inner(f, name):              # nested function's row pattern(s)
    g = next(x for x in fn[f].body if isinstance(x, ast.FunctionDef) and x.name == name); js = [x for x in ast.walk(g) if isinstance(x, ast.JoinedStr)]
    return g, js
LISTS = {}
S = {k: open(L + "docs/approvals/cron_officer/20-Jun-2026/" + f, encoding="utf-8").read() for k, f in
     (("brief", "sample_morning_briefing.html"), ("eod", "sample_clean_eod.html"), ("dry", "dryrun_friday_19jun.html"))}
V = "([^<>]*?)"
# briefing
A = assigns("render_briefing_html"); g, js = inner("render_briefing_html", "_list"); js.sort(key=lambda x: x.lineno)
LISTS["_list"] = "(?:" + pat(js[0]).replace(re.escape("EMPTY"), "").replace(V, "%s").replace("%s", "%s", 1) + "|(?:" + pat(js[1]).replace("%", "%%") + ")+)"
sub = {}
sub["banner"] = pat(A["banner"]); sub["cards"] = pat(A["cards"]); sub["summary"] = pat(A["summary"], sub); sub["done_sec"] = pat(A["done_sec"]); sub["pend_sec"] = pat(A["pend_sec"])
sub["strat_sec"] = "(STRAT)?"; sub["footer"] = pat(A["footer"]); sub["body"] = pat(A["body"], sub)
R = fn["render_briefing_html"].body[-1].value
p = pat(R, sub); m = re.fullmatch(p, S["brief"].rstrip("\n"))
print("briefing: whole sample matched:", bool(m), "| pre-flight banner present:", bool(m and "PREFLIGHT" in S["brief"]))
# evening
A = assigns("render_eod_html"); g, js = inner("render_eod_html", "_job_lines"); js.sort(key=lambda x: x.lineno)
empty = next(x for x in js if "9E9E9E" in ast.unparse(x)); line = next(x for x in js if "<code>" in ast.unparse(x)); note = next(x for x in js if "757575" in ast.unparse(x))
LISTS["_job_lines"] = "(?:" + pat(empty).replace(V, "%s") + "|(?:" + pat(line, {"note": "(?:" + pat(note) + ")?"}).replace("%", "%%") + ")+)"
sub = {"banner": pat(A["banner"]), "cards": pat(A["cards"])}
sub["summary"] = ret("_section", {"title": "SUMMARY", "inner_html": sub["cards"], "accent": V})
for k in ("failed_sec", "missed_sec", "skipped_sec"): sub[k] = pat(A[k])
sub["chg"] = pat(A["chg"]); sub["changelog_sec"] = pat(A["changelog_sec"], sub)
loop = next(x for x in fn["render_eod_html"].body if isinstance(x, ast.For)); rj = [x for x in ast.walk(loop) if isinstance(x, ast.JoinedStr)]
nt = next(x for x in rj if ast.unparse(x).startswith("f'<div style=\"font-size:11px")); row = next(c.args[0] for c in ast.walk(loop) if isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute) and c.func.attr == "append")
def rowpat(n):
    if isinstance(n, ast.JoinedStr):
        o = ""
        for v in n.values:
            if isinstance(v, ast.FormattedValue) and isinstance(v.value, ast.Name) and v.value.id == "note": o += "(?:" + pat(nt) + ")?"
            elif isinstance(v, ast.FormattedValue) and isinstance(v.value, ast.Call) and getattr(v.value.func, "id", "") == "_pill": o += ret("_pill")
            else: o += pat(v)
        return o
ROW = rowpat(row)
sub["table"] = pat(A["table"]).replace("ROWS", "(?:" + ROW + ")+"); sub["pertask_sec"] = pat(A["pertask_sec"], sub)
iff = [x for x in fn["render_eod_html"].body if isinstance(x, ast.If)]
ex = next(x for x in ast.walk(iff[0]) if isinstance(x, ast.JoinedStr)); sub["exc"] = "(?:" + pat(ex) + ")+"; sub["excluded_sec"] = pat(A["excluded_sec"], sub)
nn = next(x for x in ast.walk(iff[1]) if isinstance(x, ast.JoinedStr)); sub["extra"] = "(?:" + ret("_section", {"title": re.escape("ℹ️ NOTES"), "inner_html": "(?:" + pat(nn) + ")+", "accent": re.escape("#E0E0E0")}) + ")?"
sub["footer"] = pat(A["footer"]); sub["body"] = pat(A["body"], sub)
R = fn["render_eod_html"].body[-1].value; p = pat(R, sub)
for k in ("eod", "dry"):
    print(k, ": whole sample matched:", bool(re.fullmatch(p, S[k].rstrip("\n"))))
# negative tests of the pattern itself
t = S["eod"].rstrip("\n"); print("negative tests (must be False):", bool(re.fullmatch(p, t.replace("MISSED (0)", "MISSING (0)"))), bool(re.fullmatch(p, t.replace("#ECEFF1", "#ECEFF2"))), bool(re.fullmatch(p, t.replace("<th ", "<td ", 1))))
import sys
if "-d" in sys.argv:
    print("--- debug: parts found in eod/dry")
    for k in ("banner", "cards", "summary", "failed_sec", "missed_sec", "skipped_sec", "chg", "changelog_sec", "table", "pertask_sec", "exc", "excluded_sec", "extra", "footer"):
        print(k, bool(re.search(sub[k], S["eod"])), bool(re.search(sub[k], S["dry"])))
    A = assigns("render_briefing_html"); b = {}
    b["banner"] = pat(A["banner"]); b["cards"] = pat(A["cards"]); b["summary"] = pat(A["summary"], b); b["done_sec"] = pat(A["done_sec"]); b["pend_sec"] = pat(A["pend_sec"]); b["footer"] = pat(A["footer"])
    for k in b: print("brief", k, bool(re.search(b[k], S["brief"])))
    print(b["summary"][:700]); print(b["cards"][-700:])
