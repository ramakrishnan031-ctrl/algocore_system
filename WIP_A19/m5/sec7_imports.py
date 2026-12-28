"""sec7_imports.py : the "Imported by" lists of the technical record 02 that name an A19 file, against the imports of the baseline (plain copy, set-aside files are not in it and are left out)."""
import ast, re, os, sys, glob, importlib.util
sys.path.insert(0, "/home/user/a19m5")
src = open("/home/user/a19/WIP_A19/study/tools/inventory.py").read()
i = src.index("SET_ASIDE = {"); ns = {}; exec(src[i:src.index("\nassert len(SET_ASIDE)")], ns); SA = set(ns["SET_ASIDE"]); assert len(SA) == 34
P = "/home/user/a19plain/"
A19 = [p for p in glob.glob(P + "tests/**/*.py", recursive=True)] + [P + "scripts/%s.py" % x for x in ("load_test_signals", "replay_signals", "t2_cnc_gtt_realtest", "test_webhook")] + [P + "run_tests.py"]
A19 = {p[len(P):] for p in A19}; assert not A19 & SA, A19 & SA
mod = lambda p: (p[:-3].replace("/", ".")).removesuffix(".__init__")
exist = {mod(p[len(P):]) for p in glob.glob(P + "**/*.py", recursive=True)}
def imps(p):
    out = set(); t = ast.parse(open(P + p, encoding="utf-8").read())
    for n in ast.walk(t):
        if isinstance(n, ast.Import):
            for a in n.names: out.add(a.name)
        elif isinstance(n, ast.ImportFrom) and n.module and not n.level:
            out.add(n.module); out |= {n.module + "." + a.name for a in n.names}
        elif isinstance(n, ast.ImportFrom) and n.level:
            b = mod(p).split(".")[:-n.level]; m = ".".join(b + ([n.module] if n.module else [])); out.add(m); out |= {m + "." + a.name for a in n.names}
    return out
IM = {mod(p): imps(p) for p in A19}
def hit(importer, m):       # imports m itself, or something under the package m
    return any(x == m or x.startswith(m + ".") for x in IM[importer])
L = open(glob.glob("/home/user/algocore_system/doc/02*/00*/02_*")[0]).read().split("\n")
cur = None; ok = bad = notin = sa = 0; B = []; miss = []
for n, l in enumerate(L, 1):
    if m := re.match(r"#### `([\w.]+)`", l): cur = m[1]
    if m := re.match(r"- \*\*Imported by \((\d+)\):\*\* (.*)$", l):
        names = re.findall(r"`([\w.]+)`", m[2]); more = re.search(r"\(\+(\d+)\)", m[2])
        for x in names:
            if not x.startswith("tests") and x not in IM: continue
            p = x.replace(".", "/") + ".py"
            if p in SA: sa += 1; continue
            if x not in IM: notin += 1; B.append((n, cur, x, "NO SUCH FILE at the baseline")); continue
            if any(y == cur or y.startswith(cur + ".") for y in IM[x]): ok += 1
            else: bad += 1; B.append((n, cur, x, "does not import it"))
        if not more:   # complete list: is an A19 file missing?
            for x in IM:
                if any(y == cur for y in IM[x]) and x not in names: miss.append((n, cur, x))
print("named A19 importers: ok", ok, "not", bad, "no such file", notin, "set aside (not checked)", sa); print(*B, sep="\n"); print("MISSING in complete lists", len(miss)); print(*miss, sep="\n")
print("importers among A19 files at the baseline, set-aside files not counted:")
for m in ("main", "signals.signal_processor", "capital.position_sizer", "capital.risk_engine", "orders.order_reconciler"):
    print(m, sum(m in IM[x] for x in IM if x.startswith("tests")), "not tests:", [x for x in IM if m in IM[x] and not x.startswith("tests")])
