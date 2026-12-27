#!/usr/bin/env python3
"""inventory.py CLONE OUTDIR : the A19 program inventory at the baseline 970aabf3 (D-80, A1).

Reads the committed files of A19 (448) as text through `git show` and parses the Python ones with Python's own syntax-tree module (ast).
It imports, runs and installs nothing of the legacy system. To check whether a name that a test imports or patches still exists, it parses
the named production file in the same way, except the files of A18 (D-79), ops_dashboard/ (D-77) and those of D-07, which it never opens.
Output: inventory.json (one record per file and per test function) and summary.txt. See LIMITS at the end of summary.txt."""
import ast, collections, json, re, subprocess, sys
CLONE, OUT = sys.argv[1:3]
B = "970aabf3c78d777d9d34549e021f7c8e756c7bdb"
git = lambda *a: subprocess.run(["git", "-C", CLONE, *a], capture_output=True, check=True).stdout
ALL = [p for p in git("ls-tree", "-r", "--name-only", B).decode().split("\n") if p]
ALLSET = set(ALL)
S4 = [f"scripts/{x}.py" for x in ("load_test_signals", "replay_signals", "t2_cnc_gtt_realtest", "test_webhook")]
F = [f for f in ALL if f.startswith("tests/") or f in ("run_tests.py", "requirements-dev.txt") or f in S4]
D07 = re.compile(r"(^|/)\.env[^/]*$|\.local\.yaml$|token[^/]*\.json$|^config/accounts\.csv$|step2_cleanup_env_files\.txt$")
A18 = re.compile(r"^(regime|v3_chain|allocation)/|^scripts/(forward_shadow_record|v3_hardgate_parity_recompute|v3_shadow_soak_report)\.py$")
D77 = re.compile(r"^(ops_dashboard|reports)/|^scripts/(generate_screened_stocks_csv|trade_journal|gemini_premarket_brief|gemini_trade_coach|gemini_weekly_patterns|agy_runner|gemini_watchman|gemini_log_review)\.py$")
TOP = {p.split("/")[0] for p in ALL if p.endswith(".py") and "/" in p} | {"main", "run_tests"}
TEXT = {f: git("show", f"{B}:{f}").decode("utf-8") for f in F}

def grp(f):
    if f in ("run_tests.py", "requirements-dev.txt", "tests/conftest.py", "tests/integration/conftest.py", "tests/integration/sim_kite.py"): return 1
    if f.startswith("scripts/"): return 2
    if f.startswith("tests/crash_test/"): return 4 if f.endswith(".yaml") else 3
    if f.startswith("tests/integration/"): return 5
    if f.startswith("tests/unit/"): return 6
    if f.startswith("tests/core/"): return 7
    if f.startswith("tests/fixtures/"): return 8
    raise SystemExit("no group: " + f)

# ---------- modules and names of the production side ----------
def mod_path(m):
    p = m.replace(".", "/")
    for c in (p + ".py", p + "/__init__.py"):
        if c in ALLSET: return c
    if any(x.startswith(p + "/") for x in ALL): return p + "/"      # a folder without __init__.py (namespace package)
    return None
_names = {}; _trees = {}
def tree(path):
    if path not in _trees: _trees[path] = ast.parse(git("show", f"{B}:{path}").decode("utf-8"))
    return _trees[path]
def names_of(path):
    """names bound at the top level of a production file; None = not opened (A18, GUI, D-07) or cannot be told (star import, __getattr__)"""
    if path in _names: return _names[path]
    if A18.search(path) or path.startswith("ops_dashboard/") or D07.search(path) or not path.endswith(".py"): _names[path] = None; return None
    t = tree(path); s = {"__file__", "__name__", "__doc__", "__spec__", "__path__", "__all__"}; bad = False
    def walk(body):
        nonlocal bad
        for n in body:
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                s.add(n.name); bad |= n.name == "__getattr__"
            elif isinstance(n, (ast.Import, ast.ImportFrom)):
                for a in n.names:
                    if a.name == "*": bad = True
                    s.add((a.asname or a.name).split(".")[0])
            for tgt in ([n.target] if isinstance(n, (ast.AnnAssign, ast.AugAssign, ast.For)) else n.targets if isinstance(n, ast.Assign) else []):
                for x in ast.walk(tgt):
                    if isinstance(x, ast.Name): s.add(x.id)
            if isinstance(n, (ast.If, ast.Try, ast.With, ast.For, ast.While)):
                for part in ("body", "orelse", "finalbody"): walk(getattr(n, part, []) or [])
                for h in getattr(n, "handlers", []): walk(h.body)
                if isinstance(n, ast.With):
                    for i in n.items:
                        if i.optional_vars is not None: s.update({x.id for x in ast.walk(i.optional_vars) if isinstance(x, ast.Name)})
    walk(t.body)
    for n in ast.walk(t):
        if isinstance(n, ast.Global): s |= set(n.names)
    _names[path] = None if bad else s
    return _names[path]
_members = {}
def members_of(path, cls):
    """methods and class-level names of a class with no base class outside object; self.x assignments included; None = cannot be told"""
    k = (path, cls)
    if k in _members: return _members[k]
    r = None
    if names_of(path) is not None:
        for n in tree(path).body:
            if isinstance(n, ast.ClassDef) and n.name == cls and not n.bases and not n.decorator_list:
                r = {x.name for x in ast.walk(n) if isinstance(x, (ast.FunctionDef, ast.AsyncFunctionDef))}
                r |= {x.attr for x in ast.walk(n) if isinstance(x, ast.Attribute) and isinstance(x.value, ast.Name) and x.value.id == "self"}
                r |= {y.id for x in n.body for y in ast.walk(x) if isinstance(y, ast.Name) and isinstance(y.ctx, ast.Store)}
    _members[k] = r; return r
def check_dotted(s):
    """a dotted text such as 'orders.order_placer.OrderPlacer.place' -> (module path or None, problem or None)"""
    parts = s.split(".")
    for i in range(len(parts), 0, -1):
        p = mod_path(".".join(parts[:i]))
        if p:
            rest = parts[i:]
            if p.endswith("/"): return p, (f"no module {'.'.join(parts[:i+1])}" if rest else None)
            if rest:
                ns = names_of(p)
                if ns is not None and rest[0] not in ns: return p, f"{p} has no top-level name {rest[0]}"
                if len(rest) > 1 and ns is not None:
                    ms = members_of(p, rest[0])
                    if ms is not None and rest[1] not in ms and not rest[1].startswith("__"): return p, f"{p}: class {rest[0]} has no member {rest[1]}"
            return p, None
    return None, f"no module {parts[0]}.{parts[1] if len(parts) > 1 else ''}"

# ---------- one Python file ----------
def dn(n):
    if isinstance(n, ast.Call): n = n.func
    o = []
    while isinstance(n, ast.Attribute): o.append(n.attr); n = n.value
    if isinstance(n, ast.Name): o.append(n.id)
    elif o: o.append("?")
    return ".".join(reversed(o))
MOCKASSERT = re.compile(r"\.assert_(called|not_called|called_once|called_with|called_once_with|any_call|has_calls|awaited\w*|not_awaited|any_await|has_awaits)$")
FAKE = re.compile(r"^_?(Fake|Mock|Stub|Dummy|Spy|Recording|Sim|Fail|Boom|Null|InMemory)", re.I)
NET = {"requests", "httpx", "urllib", "socket", "aiohttp", "smtplib", "kiteconnect", "paramiko", "websocket", "http", "flask", "SmartApi", "telegram"}
BUILTIN_FIX = {"tmp_path", "tmp_path_factory", "tmpdir", "tmpdir_factory", "monkeypatch", "capsys", "capfd", "caplog", "request", "recwarn", "record_property", "pytestconfig", "cache", "doctest_namespace", "capsysbinary", "capfdbinary", "testdir", "pytester", "subtests"}
def has_check(node):
    """kinds of checks written directly in this node"""
    k = collections.Counter()
    for n in ast.walk(node):
        if isinstance(n, ast.Assert):
            k["assert"] += 1
            if isinstance(n.test, ast.Constant): k["constant_assert"] += 1; k["assert_" + repr(n.test.value)] += 1
            if isinstance(n.test, ast.Tuple): k["tuple_assert"] += 1
        elif isinstance(n, ast.Call):
            d = dn(n)
            if d in ("pytest.raises", "pytest.warns", "raises"): k["raises"] += 1
            elif d in ("pytest.fail",): k["fail"] += 1
            elif MOCKASSERT.search("." + d): k["mock_assert"] += 1
            elif re.search(r"(^|\.)self\.assert[A-Z]", d): k["unittest_assert"] += 1
    return k
def analyse(f, src):
    r = dict(path=f, lines=src.count("\n"), group=grp(f)); t = ast.parse(src); r["doc"] = (ast.get_docstring(t) or "").strip().split("\n")[0][:160]
    par = {c: p for p in ast.walk(t) for c in ast.iter_child_nodes(p)}
    # imports and dotted texts
    mods, problems, imported, strings = set(), [], collections.Counter(), []
    guard_lines = set()   # imports inside try/except ImportError are not a problem by themselves
    for n in ast.walk(t):
        if isinstance(n, ast.Try):
            for x in ast.walk(n):
                if hasattr(x, "lineno"): guard_lines.add(x.lineno)
        if isinstance(n, ast.Import):
            for a in n.names:
                top = a.name.split(".")[0]; imported[top] += 1
                if top in TOP:
                    p, e = check_dotted(a.name); mods.add(p or a.name + " (absent)")
                    if e: problems.append([n.lineno, "import " + a.name, e])
        elif isinstance(n, ast.ImportFrom) and n.level == 0 and n.module:
            top = n.module.split(".")[0]; imported[top] += 1
            if top in TOP:
                for a in n.names:
                    p, e = check_dotted(n.module + "." + a.name) if a.name != "*" else check_dotted(n.module)
                    mods.add(p or n.module + " (absent)")
                    if e: problems.append([n.lineno, f"from {n.module} import {a.name}", e])
        elif isinstance(n, ast.Constant) and isinstance(n.value, str): strings.append((n.lineno, n.value, n))
    # names patched on an imported module or class: monkeypatch.setattr(mod, "name", ...) and patch.object(mod, "name")
    alias = {}
    for n in ast.walk(t):
        if isinstance(n, ast.Import):
            for a in n.names:
                if a.name.split(".")[0] in TOP and (a.asname or "." not in a.name): alias.setdefault(a.asname or a.name, set()).add(a.name)
        elif isinstance(n, ast.ImportFrom) and n.level == 0 and n.module and n.module.split(".")[0] in TOP:
            for a in n.names: alias.setdefault(a.asname or a.name, set()).add(n.module + "." + a.name)
    stored = {x.id for x in ast.walk(t) if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Store)} | {a.arg for a in ast.walk(t) if isinstance(a, ast.arg)}
    objpatch = 0
    for n in ast.walk(t):
        if isinstance(n, ast.Call) and re.search(r"(^|\.)(monkeypatch|mp|patch)\.(setattr|object|delattr)$", dn(n)) and len(n.args) >= 2 and isinstance(n.args[1], ast.Constant) and isinstance(n.args[1].value, str):
            base = dn(n.args[0]) if isinstance(n.args[0], (ast.Name, ast.Attribute)) else ""
            head, _, rest = base.partition(".")
            if head in alias and len(alias[head]) == 1 and head not in stored:
                q = next(iter(alias[head])) + ("." + rest if rest else "") + "." + n.args[1].value; objpatch += 1
                p, e = check_dotted(q)
                if e and not any(k.arg in ("raising", "create") for k in n.keywords): problems.append([n.lineno, f"{dn(n)}({base}, {n.args[1].value!r})", e])
    r["checked_object_patches"] = objpatch
    docs = {id(x.body[0].value) for x in ast.walk(t) if isinstance(x, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and x.body and isinstance(x.body[0], ast.Expr) and isinstance(x.body[0].value, ast.Constant)}
    textfiles = set()
    for ln, s, n in strings:
        if id(n) in docs: continue
        if re.fullmatch(r"[a-z_0-9]+(\.[A-Za-z_0-9]+)+", s) and s.split(".")[0] in TOP and not s.endswith((".py", ".md", ".db", ".yaml", ".json", ".log", ".csv", ".txt", ".sh", ".sql", ".xlsx", ".html")):
            c = par.get(n); d = dn(c) if isinstance(c, ast.Call) else ""
            if re.search(r"(^|\.)(patch|setattr|delattr|import_module|reload|patch\.object|run_module|importorskip|__import__)$", d):
                p, e = check_dotted(s); mods.add(p or s + " (absent)")
                if e: problems.append([ln, f"{d}({s!r})", e])
            else:
                p, e = check_dotted(s)
                if p and not p.endswith("/"): mods.add(p)
        m = re.fullmatch(r"(?:\./)?((?:[\w-]+/)*[\w.-]+\.(?:py|sh|sql|yaml|service|timer|md|conf|bat))", s.strip())
        if m:
            q = m.group(1); hit = q if q in ALLSET else None
            if hit is None and "/" not in q:
                c = [x for x in ALL if x.endswith("/" + q) and not x.startswith(("tests/", "docs/", "ops_dashboard/"))]
                hit = c[0] if len(c) == 1 else None
            if hit and hit not in F: textfiles.add(hit)
    r["modules"] = sorted(mods); r["name_problems"] = [p + [p[0] in guard_lines] for p in problems]; r["named_files"] = sorted(textfiles)
    # functions
    funcs = {}
    for n in t.body:
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)): funcs.setdefault(n.name, n)
    methods = {}
    for c in t.body:
        if isinstance(c, ast.ClassDef):
            for n in c.body:
                if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)): methods.setdefault((c.name, n.name), n)
    def helper_checks(node, cls, seen):
        k = collections.Counter()
        for n in ast.walk(node):
            if isinstance(n, ast.Call):
                h = None; key = None
                if isinstance(n.func, ast.Name) and n.func.id in funcs: key = n.func.id; h = funcs[key]
                elif isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name) and n.func.value.id in ("self", "cls") and (cls, n.func.attr) in methods: key = (cls, n.func.attr); h = methods[key]
                if h is not None and key not in seen:
                    seen.add(key); k += has_check(h); k += helper_checks(h, cls, seen)
        return k
    def marks(node):
        o = []
        for d in getattr(node, "decorator_list", []):
            x = dn(d)
            if "mark." in x or x.startswith(("unittest.skip", "skip")): o.append((x.split("mark.")[-1], ast.unparse(d)[:200], d))
        return o
    modmarks = []
    for n in t.body:
        if isinstance(n, ast.Assign) and any(isinstance(x, ast.Name) and x.id == "pytestmark" for x in n.targets): modmarks.append(ast.unparse(n.value)[:200])
    r["module_marks"] = modmarks
    tests = []; seen_names = {}; dup = []; notcollected = []
    collectable = f.startswith("tests/") and re.search(r"(^|/)test_[^/]*\.py$|_test\.py$", f) is not None
    def one(n, cls, clsmarks, clsnode):
        q = (cls + "." if cls else "") + n.name
        k = has_check(n); hk = helper_checks(n, cls, set()); mk = marks(n) + clsmarks
        cases = 1; unknown = False
        for x, s, d in mk:
            if x == "parametrize" and isinstance(d, ast.Call) and len(d.args) > 1:
                v = d.args[1]
                if isinstance(v, (ast.List, ast.Tuple, ast.Set)) and not any(isinstance(e, ast.Starred) for e in v.elts): cases *= len(v.elts)
                else: unknown = True
        skips = [ast.unparse(x)[:160] for x in ast.walk(n) if isinstance(x, ast.Call) and dn(x) in ("pytest.skip", "pytest.importorskip", "pytest.xfail", "self.skipTest")]
        calls = {dn(x) for x in ast.walk(n) if isinstance(x, ast.Call)}
        body = [x for x in n.body if not (isinstance(x, ast.Expr) and isinstance(x.value, ast.Constant))]
        rec = dict(name=q, line=n.lineno, end=n.end_lineno, checks=dict(k), helper_checks=dict(hk), marks=[(x, s) for x, s, d in mk if x != "parametrize"], cases=cases, cases_unknown=unknown,
                   skips=skips, is_async=isinstance(n, ast.AsyncFunctionDef), empty=all(isinstance(x, ast.Pass) for x in body), fixtures=[a.arg for a in n.args.args if a.arg not in ("self", "cls")],
                   source_text=bool({"inspect.getsource", "ast.parse"} & calls), body_hash=hash_body(n))
        tests.append(rec)
        key = (cls, n.name)
        if key in seen_names: dup.append([q, seen_names[key], n.lineno])
        seen_names[key] = n.lineno
    def hash_body(n):
        import hashlib
        return hashlib.sha256("\n".join(ast.dump(x) for x in n.body if not (isinstance(x, ast.Expr) and isinstance(x.value, ast.Constant))).encode()).hexdigest()[:16]
    classes_seen = {}
    def scan(body, cls=None, clsmarks=(), node=None):
        for n in body:
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                if n.name.startswith("test"): one(n, cls, list(clsmarks), node)
            elif isinstance(n, ast.ClassDef):
                isut = any("TestCase" in dn(b) for b in n.bases)
                if n.name.startswith("Test") or isut:
                    if n.name in classes_seen: dup.append(["class " + n.name, classes_seen[n.name], n.lineno])
                    classes_seen[n.name] = n.lineno
                    if any(isinstance(x, ast.FunctionDef) and x.name == "__init__" for x in n.body): notcollected.append([n.lineno, f"class {n.name} has __init__: pytest does not collect it"])
                    scan(n.body, (cls + "." if cls else "") + n.name, list(clsmarks) + marks(n), n)
                else:
                    for x in n.body:
                        if isinstance(x, (ast.FunctionDef, ast.AsyncFunctionDef)) and x.name.startswith("test_"): notcollected.append([x.lineno, f"{n.name}.{x.name}: class name does not start with Test"])
            elif isinstance(n, (ast.If, ast.Try, ast.With)):
                for part in ("body", "orelse", "finalbody"): scan(getattr(n, part, []) or [], cls, clsmarks, node)
    scan(t.body)
    for n in ast.walk(t):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith("test_") and isinstance(par.get(n), (ast.FunctionDef, ast.AsyncFunctionDef)): notcollected.append([n.lineno, f"{n.name}: defined inside a function"])
    r["collectable_name"] = collectable; r["tests"] = tests; r["duplicates"] = dup; r["not_collected"] = notcollected
    ks = collections.Counter(); 
    for x in tests: ks.update(x["checks"])
    r["checks"] = dict(ks)
    C = collections.Counter(); ex = collections.defaultdict(list)
    for n in ast.walk(t):
        if isinstance(n, ast.Call):
            d = dn(n); last = d.split(".")[-1]
            if last in ("MagicMock", "Mock", "AsyncMock", "PropertyMock", "create_autospec", "mock_open"):
                C["mock_objects"] += 1
                if any(k.arg in ("spec", "spec_set", "autospec") for k in n.keywords) or last == "create_autospec": C["mock_with_spec"] += 1
            if last == "patch" or d.endswith(("patch.object", "patch.dict", "patch.multiple")): C["patch"] += 1
            if d.endswith(("monkeypatch.setattr", "mp.setattr")): C["mp_setattr"] += 1
            if d.endswith(("monkeypatch.setenv", "monkeypatch.delenv", "monkeypatch.setitem", "monkeypatch.chdir", "monkeypatch.delattr", "monkeypatch.syspath_prepend")): C["mp_other"] += 1
            if last == "SimpleNamespace": C["simplenamespace"] += 1
            if d.endswith(("time.sleep", "_time.sleep")): C["sleep"] += 1
            if re.search(r"(datetime|dt|date|_dt)\.(now|today|utcnow)$|^time\.(time|monotonic)$|^now_ist$|\.now_ist$", d): C["reads_clock"] += 1
            if d.endswith("sqlite3.connect"): C["sqlite_connect"] += 1
            if last in ("StateStore", "build_real_schema_db"): C["real_store"] += 1
            if d.startswith("subprocess.") or d.endswith("os.system"): C["subprocess"] += 1; ex["subprocess"].append(n.lineno)
            if d.endswith(("inspect.getsource", "ast.parse")): C["source_text"] += 1
            if last == "read_text": C["read_text"] += 1
            if d.endswith("threading.Thread"): C["threads"] += 1
            if d in ("pytest.skip", "pytest.importorskip", "pytest.xfail") : C["skip_call"] += 1; ex["skip_call"].append([n.lineno, ast.unparse(n)[:160]])
        elif isinstance(n, ast.ClassDef) and FAKE.match(n.name) and not n.name.startswith("Test"): C["fake_classes"] += 1
        elif isinstance(n, ast.ExceptHandler) and len(n.body) == 1 and isinstance(n.body[0], ast.Pass) and (n.type is None or dn(n.type) in ("Exception", "BaseException")): C["except_pass"] += 1; ex["except_pass"].append(n.lineno)
    r["uses"] = dict(C); r["places"] = {k: v[:30] for k, v in ex.items()}
    r["clock_tools"] = sorted(x for x in ("freezegun", "time_machine") if imported[x]); r["net_imports"] = sorted(x for x in imported if x in NET); r["third"] = sorted(imported)
    r["autouse"] = []; r["fixtures_defined"] = []
    for n in ast.walk(t):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
            for d in n.decorator_list:
                if dn(d).endswith("fixture"):
                    r["fixtures_defined"].append(n.name)
                    if isinstance(d, ast.Call) and any(k.arg == "autouse" and isinstance(k.value, ast.Constant) and k.value.value for k in d.keywords): r["autouse"].append(n.name)
    r["a18_modules"] = [m for m in r["modules"] + r["named_files"] if A18.search(m)]; r["d77_modules"] = [m for m in r["modules"] + r["named_files"] if D77.search(m)]
    r["main_guard"] = bool(re.search(r"^if __name__ == ['\"]__main__['\"]", src, re.M))
    return r
INV = []
for f in F:
    if f.endswith(".py"): INV.append(analyse(f, TEXT[f]))
    else: INV.append(dict(path=f, lines=TEXT[f].count("\n"), group=grp(f), tests=[], modules=[], other=True))
json.dump(INV, open(OUT + "/inventory.json", "w"), indent=0, sort_keys=True)
T = [(r, t) for r in INV for t in r["tests"]]; coll = [(r, t) for r, t in T if r.get("collectable_name")]
o = []; w = o.append
w(f"files {len(INV)}, lines {sum(r['lines'] for r in INV)}, python {sum(r['path'].endswith('.py') for r in INV)}")
for g in range(1, 9):
    G = [r for r in INV if r["group"] == g]; TT = [t for r in G for t in r["tests"]]
    w(f"group {g}: files {len(G)}, lines {sum(r['lines'] for r in G)}, files with tests {sum(bool(r['tests']) for r in G)}, test functions {len(TT)}, literal cases {sum(t['cases'] for t in TT)}, with an uncounted parameter list {sum(t['cases_unknown'] for t in TT)}")
w(f"test functions in files that pytest collects by name: {len(coll)}")
def nochk(t): return not t["checks"] 
w("tests without a check in their own body: " + str(sum(nochk(t) for r, t in coll)) + "; of these with a check in a helper of the same file: " + str(sum(nochk(t) and bool(sum(t['helper_checks'].values())) for r, t in coll)))
for key in ("duplicates", "not_collected", "name_problems", "module_marks", "autouse"):
    w(f"\n## {key}")
    for r in INV:
        for x in r.get(key, []): w(f"{r['path']}: {x}")
w("\n## marks"); 
for r, t in T:
    for m in t["marks"]: w(f"{r['path']}:{t['line']} {t['name']} {m}")
w("\n## skip calls")
for r in INV:
    for x in r.get("places", {}).get("skip_call", []): w(f"{r['path']}:{x[0]} {x[1]}")
w("\n## async"); [w(f"{r['path']}:{t['line']} {t['name']}") for r, t in T if t["is_async"]]
w("\n## empty"); [w(f"{r['path']}:{t['line']} {t['name']}") for r, t in T if t["empty"]]
w("\n## constant or tuple asserts"); [w(f"{r['path']}:{t['line']} {t['name']} {t['checks']}") for r, t in T if t["checks"].get("constant_assert") or t["checks"].get("tuple_assert")]
w("\n## no check at all (own body and helpers of the same file)"); [w(f"{r['path']}:{t['line']} {t['name']}") for r, t in coll if nochk(t) and not sum(t["helper_checks"].values())]
w("\n## same body in more than one test (4+ lines)")
H = collections.defaultdict(list); [H[t["body_hash"]].append(f"{r['path']}:{t['line']} {t['name']}") for r, t in T if t["end"] - t["line"] >= 4]
for h, v in H.items():
    if len(v) > 1: w(" == ".join(v))
w("\n## same file name in more than one folder")
N = collections.defaultdict(list); [N[p.split("/")[-1]].append(p) for p in ALL if p.endswith(".py") and re.match(r"(tests|ops_dashboard/tests)/", p) and p.split("/")[-1].startswith("test_")]
for k, v in N.items():
    if len(v) > 1: w(f"{k}: {v}")
w("\n## A18 files named"); [w(f"{r['path']}: {r['a18_modules']} tests={len(r['tests'])}") for r in INV if r.get("a18_modules")]
w("\n## D-77 files named"); [w(f"{r['path']}: {r['d77_modules']} tests={len(r['tests'])}") for r in INV if r.get("d77_modules")]
w("\n## python files that name no production file"); [w(f"{r['path']} tests={len(r['tests'])}") for r in INV if r["path"].endswith(".py") and not r["modules"] and not r["named_files"]]
tot = collections.Counter(); fl = collections.Counter()
for r in INV:
    if r["group"] in (3, 5, 6, 7):
        for k, v in r.get("uses", {}).items(): tot[k] += v; fl[k] += 1
w("\n## production Python files named by no test file of A19 (imports, patches, named paths)")
named = collections.defaultdict(set)
for r in INV:
    if r["group"] in (3, 5, 6, 7):
        for m in r.get("modules", []) + r.get("named_files", []): named[m].add(r["path"])
PROD = [p for p in ALL if p.endswith(".py") and not p.startswith(("tests/", "ops_dashboard/", "docs/")) and p not in F]
for p in PROD:
    if p not in named: w(p)
json.dump({p: sorted(named.get(p, [])) for p in PROD}, open(OUT + "/by_production_file.json", "w"), indent=0)
w(f"production Python files compared: {len(PROD)}; object patches checked: {sum(r.get('checked_object_patches', 0) for r in INV)}; dotted imports and patches checked: see modules")
w("\n## uses (groups 3, 5, 6, 7): total / files"); [w(f"{k}: {tot[k]} / {fl[k]}") for k in sorted(tot)]
open(OUT + "/summary.txt", "w").write("\n".join(o) + "\n"); print("\n".join(o[:14]))
