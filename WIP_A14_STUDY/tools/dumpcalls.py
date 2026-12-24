"""Print full text of alert calls with their enclosing function, and check the arguments against the A14 signatures. Text/ast only.
Usage: python3 -I -B dumpcalls.py ROOT file:line [file:line ...]  |  ROOT --check"""
import ast, os, sys
root = sys.argv[1]
SIG = {"send": (["severity", "title", "body", "source_module"], ["context", "write_sentinel"]),
       "send_alert_recorded": (["notifier", "log", "severity", "title", "body", "source_module"], ["context", "write_sentinel"]),
       "write_critical_sentinel": (["title", "body", "source_module"], ["context", "sentinel_dir", "subject", "content_type", "plain_fallback", "html_body"]),
       "send_alert": (["message"], ["level"]), "send_critical": (["message"], []), "send_info": (["message"], []),
       "alert_job_result": (["job_name", "status"], ["duration_sec", "started", "ended", "message", "critical", "config_dir"])}
def nm(n):
    fu = n.func; return fu.attr if isinstance(fu, ast.Attribute) else fu.id if isinstance(fu, ast.Name) else ""
if sys.argv[2] == "--check":
    rows = [l.split("|") for l in open("notes_callsites.txt", encoding="utf-8")]
    want = {}
    for r in rows: want.setdefault(r[0], set()).add(int(r[1]))
    for f, lines in sorted(want.items()):
        src = open(os.path.join(root, f), encoding="utf-8").read()
        for n in ast.walk(ast.parse(src)):
            if isinstance(n, ast.Call) and n.lineno in lines and nm(n) in SIG:
                req, opt = SIG[nm(n)]; kw = [k.arg for k in n.keywords]; pos = len(n.args)
                have = set(req[:pos]) | {k for k in kw if k}; miss = [x for x in req if x not in have]; unk = [k for k in kw if k and k not in req + opt]
                star = any(k.arg is None for k in n.keywords) or any(isinstance(a, ast.Starred) for a in n.args)
                if miss or unk or star: print(f, n.lineno, nm(n), "missing", miss, "unknown", unk, "star" if star else "")
else:
    for a in sys.argv[2:]:
        f, ln = a.rsplit(":", 1); src = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); ln = int(ln)
        for i in range(max(1, ln - 30), min(len(src), ln + 40) + 1): print(f"{i:5d} {src[i-1]}")
        print("=" * 30, a)
