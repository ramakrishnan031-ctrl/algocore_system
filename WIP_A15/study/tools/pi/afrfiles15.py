"""afrfiles15.py: rows of the Audit Findings Register that name a file of A15 (path or name) and stand in no group of the ledger; and rows that speak of A15's subjects by word. Read-only."""
import sys, re, os
sys.argv = ["x"]
import lists15 as L
PATHS = [l.strip() for l in open("/home/user/a15/study/tools/a15_paths_from_index.txt") if l.strip()]
SKIP = {"__init__.py", ".gitkeep", ".gitignore", "README.md", "requirements.txt", "conftest.py", "models.py", "db.py", "model.py", "app.py", "auth.py"}
names = {}
for p in PATHS:
    b = os.path.basename(p)
    names[p] = p
    if b not in SKIP and len(b) > 7: names[b] = p
AMB = {"runner.py", "status.py", "strategies.py", "health.py", "audit.py"}   # names that also stand for files of other topics: only with a path of A15
TOK = re.compile(r"[\w./-]*[\w-]+\.(?:py|html|js|css|md|yaml|service|txt)\b")
class FP:
    """a token counts when it is the end of a path of A15; an ambiguous bare name does not"""
    @staticmethod
    def finditer(s):
        for m in TOK.finditer(s):
            t = m.group(0).lstrip("./")
            if "/" not in t and (t in SKIP or t in AMB): continue
            if any(p == t or p.endswith("/" + t) for p in PATHS): yield m
    @staticmethod
    def findall(s):
        return [next(p for p in PATHS if p == m.group(0).lstrip("./") or p.endswith("/" + m.group(0).lstrip("./"))) for m in FP.finditer(s)]
for p in PATHS: names[p] = p
known = set(L.OWNER) | set(L.A11) | set(L.TEXT) | set(L.AFR)
def rows():
    out = []
    for k, c in L.A.items():
        s = " | ".join(c); m = sorted({names[x] for x in FP.findall(s)})
        if m: out.append((k, k in known, m, c))
    return out
WP = re.compile(r"\bdashboard|\breports?\b(?! that| the| its| a )|Control Tower|control tower|[Ww]atchman|canary|liveness|[Hh]ealth (?:server|endpoint|page)|/health|/metrics|telemetry|evidence (?:recorder|record|file)|\blog (?:file|line|lines|level|record)|\blogger\b|heartbeat reader")
def words(done):
    out = []
    for k, c in L.A.items():
        if k in known or k in done: continue
        m = sorted({x.lower() for x in WP.findall(" | ".join(c[i] for i in (1, 2, 3, 8)))})
        if m: out.append((k, m, c))
    return out
if __name__ == "__main__":
    r = rows(); print("rows naming a file of A15", len(r), "in the ledger", sum(x[1] for x in r))
    for k, kn, m, c in r:
        if not kn: print(k[0], k[1], "|", c[10][:10], "|", ", ".join(os.path.basename(x) for x in m)[:90], "|", c[3][:170])
    w = words({x[0] for x in r}); print("rows by word", len(w), "of", len(L.A))
    per = {}
    for k, m, c in w: per.setdefault(k[0], []).append(k[1])
    for t, v in per.items(): print(t, len(v), " ".join(v))
