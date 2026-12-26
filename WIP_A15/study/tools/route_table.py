"""route_table.py: makes the table of the dashboard's API addresses for the evidence file (text only; uses routes.py and the page texts)."""
import re, subprocess, os
T = "/home/user/a15/plain/ops_dashboard/frontend"
COMMENT_ONLY = {"/api/orders", "/api/positions"}   # named by pages in comments only (checked by hand, 27-Dec-2026)
def table():
    rt = [l.split("\t") for l in subprocess.run(["python3", "-I", "/home/user/a15/study/tools/routes.py"], capture_output=True, text=True).stdout.splitlines()]
    use = {}
    for d, _, fs in os.walk(T):
        for f in sorted(fs):
            if not f.endswith(".html"): continue
            s = open(os.path.join(d, f), encoding="utf-8").read()
            for m in re.finditer(r"/api/[A-Za-z0-9_\-/]+", s):
                if f == "components.html": continue
                use.setdefault(m.group(0).rstrip("/"), set()).add(f[:-5])
    rows = []
    for f, a, b, meth, path, fn, login, calls in rt:
        if not path.startswith("/api/"): continue
        c = [x for x in calls.split(", ") if x and not x.startswith(("freshness.ist", "_xlsx", "Workbook", "send_from"))]
        c = [x.replace("db_reader.", "").replace("config_reader.", "").replace("_svc", "") for x in c]
        pages = "none" if path in COMMENT_ONLY or path not in use else ", ".join(sorted(use[path]))
        rows.append((path, meth, f"{f[4:-3]} L{a}-{b}", ", ".join(c) or "files of the report folder", pages, login))
    return rows
if __name__ == "__main__":
    r = table()
    for x in r: print("| `" + x[0] + "` |", x[1], "|", x[2], "|", x[3], "|", x[4], "|")
    print(len(r), "addresses;", sum(x[4] == "none" for x in r), "asked for by no page; all with login:", all(x[5] == "login" for x in r))
