#!/usr/bin/env python3
"""S1 inventory program (synthesis item S1 of the Master System Investigation Index).

It lists the tracked paths of the legacy baseline from Git's tree listing, gives each path one class by the approved index, and
checks the result against the index's Appendix A, the approved source inventories of the topics and the old file map (SRC-41).
It opens NO file of the legacy repository: its only legacy commands are `git rev-parse`, `git cat-file -t` and `git ls-tree`, so of each
file it knows the path, the mode and the object id, nothing else. It imports, runs and writes nothing of the legacy system.

Output: the map as S1_COMPLETE_FILE_MAP.csv (one row for each tracked path), s1_data.json (working data), and the checks on the screen.

Usage: python3 -I s1_map.py <clone of trading-system-prod-snapshot> <tree of algocore_system> <output folder>
"""
import csv, hashlib, json, re, subprocess, sys
from collections import Counter, OrderedDict
from pathlib import Path

BASE = "970aabf3c78d777d9d34549e021f7c8e756c7bdb"
OLD = "e7bf477"
EMPTY = "e69de29bb2d1d6434b8b29ae775ad8c2e48c5391"   # Git's object id of an empty file
LEG, ALG, OUT = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
TOP = ALG / "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION"
IDX = ALG / "doc/01_PRE_PHASE/04_MASTER_SYSTEM_INVESTIGATION_INDEX/MASTER_SYSTEM_INVESTIGATION_INDEX_2026-11-04.md"
SRC41 = ALG / "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/02_REPOSITORY_AND_FILE_MAP.md"

def git(*a):
    r = subprocess.run(["git", "-C", LEG, *a], capture_output=True)
    return r.returncode, r.stdout.decode()

def names(folder, text, ext=".py"):
    return [f"{folder}/{n}{ext}" for n in text.split()]

# ------------------------------------------------------------------ 1. the rules, as the approved index states them
# Files that an index entry names (rule N). Appendix A (rule A) is read from the index itself.
NAMED = OrderedDict([
 ("A01", ["main.py"] + names("utils", "startup_checks instance_lock holiday_guard __init__") +
         names("core", "time_authority market_windows events ids exceptions constants account_registry __init__")),
 ("A02", names("core", "config_loader config_validator config_auditor config_snapshotter") + names("strategies", "schema loader") + [".env.example"]),
 ("A03", names("core", "state_store db_connect migrations") + ["core/schema.sql", "core/analytics_schema.sql"]),
 ("A04", names("broker", "zerodha_adapter rate_limiter order_monitor order_state_machine token_monitor auth_recovery product_resolver "
                         "cost_calculator slippage_engine clock_skew_probe position_helpers angelone_adapter") +
         ["deploy/token_watcher.sh", "deploy/zerodha_morning.bat", "deploy/zerodha_morning.ps1"]),
 ("A05", names("data", "live_feed candle_store") + names("core", "instrument_cache candle_math")),
 ("A06", names("signals", "webhook_receiver signal_processor entry_throttle")),
 ("A07", names("strategies", "control taxonomy __init__") + names("screening", "secondary_screener hard_gate quality_scorer entry_gate step_executor __init__") +
         ["core/strategy_direction.py"]),
 ("A08", ["screening/retest_monitor.py"]),
 ("A09", names("capital", "position_sizer risk_engine fund_manager invariant drift_handler strategy_governor performance_allocator shadow_engine") +
         ["orders/price_math.py"]),
 ("A10", names("orders", "order_placer order_manager order_protocol_co order_protocol_limit entry_engine full_entry_engine")),
 ("A11", names("orders", "smart_tgt_manager breakeven_manager sl_breach_monitor structure_exit_manager tgt_retry_manager slippage_recorder "
                         "shadow_tracker cnc_gtt cnc_gtt_monitor")),
 ("A12", names("orders", "eod_squareoff mis_autosquareoff order_reconciler closure_classifier") + names("core", "mis_squareoff_timing mis_blocklist closure_source")),
 ("A13", ["capital/kill_switch.py", "deploy/resume.sh"]),
 ("A14", names("alerts", "telegram_notifier critical delivery cron_alerts mis_squareoff_notifier") + ["deploy/systemd/alert-watcher.service"]),
 ("A15", names("core", "logger evidence_contract effect_telemetry daily_stats") + ["core/evidence_artefact_manifest.txt", "deploy/systemd/trading-watchman.service"]),
 ("A16", ["config/cron_registry.yaml", "core/cron_registry.py", "deploy/cron/trading-system.cron", "utils/cron_heartbeat.py"]),
 ("A17", ["requirements.txt", "requirements-dev.txt", "DEPLOYMENT.md"]),
 ("A19", ["run_tests.py"]),
])
# Folders that an index entry gives as a whole (rule F); a file named elsewhere stays with the topic that names it (index rule 1).
FOLDER = [("config/", "A02"), ("sr_detector/", "A08"), ("reports/", "A15"), ("ops/", "A15"), ("ops_dashboard/", "A15"), ("deploy/", "A17"),
          ("regime/", "A18"), ("v3_chain/", "A18"), ("allocation/", "A18"), ("tests/", "A19")]
# Listed in S1 only (rule S; index, section 4, S1).
S1ONLY = ["scripts/__init__.py", "capital/__init__.py", "data/__init__.py", "orders/__init__.py"]
# The legacy project's own documents (rule H; index rule 11).
HIST_FILES = ["tasks/lessons.md", "README.md", "PATHS.md", "UNPUSHED_LEDGER.md", "AGENTS.md", "GEMINI.md", ".gitignore", ".gitattributes"]
HIST_FOLDER = "docs/"
TOPICS = [f"A{i:02d}" for i in range(1, 21)]

# D-07: the paths that the project never opens or searches.
D07 = re.compile(r"(^|/)accounts\.csv$|(^|/)\.env[^/]*$|\.local\.yaml$|(^|/)[^/]*token[^/]*\.json$|^docs/web_claude/05_deployment/step2_cleanup_env_files\.txt$")

checks, fails = [], 0
def check(cid, text, ok, detail=""):
    global fails
    fails += not ok
    checks.append((cid, "PASS" if ok else "FAIL", text + (f" [{detail}]" if detail else "")))

# ------------------------------------------------------------------ 2. the tree of the baseline
rc, h = git("rev-parse", BASE + "^{commit}")
check("K01", "the baseline commit is in the clone", rc == 0 and h.strip() == BASE)
rc, _ = git("cat-file", "-t", OLD)
check("K02", f"the old map's commit {OLD} is not in the clone", rc != 0)
_, raw = git("ls-tree", "-r", "-z", "--full-tree", BASE)
tree = OrderedDict()
for rec in raw.split("\0"):
    if rec:
        meta, p = rec.split("\t", 1); mode, typ, oid = meta.split()
        assert p not in tree; tree[p] = (mode, typ, oid)
check("K03", "every entry is an ordinary file (no symbolic link, no submodule)", {v[0] for v in tree.values()} <= {"100644", "100755"} and {v[1] for v in tree.values()} == {"blob"},
      str(dict(Counter(v[0] for v in tree.values()))))
_, nm = git("ls-tree", "-r", "--name-only", "--full-tree", BASE)
listing_sha = hashlib.sha256(nm.encode()).hexdigest()
check("K04", "1,438 tracked paths, as in the Source Inventory (SRC-10)", len(tree) == 1438 and len(nm.splitlines()) == 1438, str(len(tree)))

# ------------------------------------------------------------------ 3. Appendix A
idx = IDX.read_text(encoding="utf-8")
app = idx[idx.index("## Appendix A"):]
rows = re.findall(r"^\| (A\d\d|S1 only) \| `([^`]+)` \| (.*?) \| ([DHN]) \| (.*?) \|$", app, re.M)
appA = OrderedDict(("scripts/" + f, (t, fn, s, inv)) for t, f, fn, s, inv in rows)
scr = [p for p in tree if p.startswith("scripts/")]
check("K05", "Appendix A has 88 rows, each file once", len(rows) == 88 and len(appA) == 88, f"{len(rows)} rows")
check("K06", "Appendix A and the baseline hold the same files under scripts/", set(appA) == set(scr), f"{len(scr)} files")
line = re.search(r"^Files per topic: (.*?)\. Total 88\.", app, re.M).group(1)
stated = {t: int(n) for t, n in re.findall(r"(A\d\d) (\d+)", line)}
appcount = Counter(v[0] for v in appA.values())
check("K07", "the 'Files per topic' line of Appendix A agrees with its rows",
      all(stated.get(t, 0) == appcount.get(t, 0) for t in TOPICS) and appcount["S1 only"] == 1)
# the count of scripts in each topic entry of the index
sect = {t: idx[idx.index(f"### {t} — "):] for t in TOPICS}
sect = {t: s[:re.search(r"\n#{2,3} ", s[4:]).start() + 4] for t, s in sect.items()}
ent = {t: re.search(r"`scripts/`: (\d+) files? \(Appendix A\)", s) for t, s in sect.items()}
bad = [t for t in TOPICS if ent[t] and int(ent[t].group(1)) != appcount[t]]
check("K08", "the number of scripts in each topic entry agrees with Appendix A (A20 gives 20 files and one)", not bad and appcount["A20"] == 21, str(bad or ""))

# ------------------------------------------------------------------ 4. one class for each path
owner = OrderedDict()
def give(p, cls, rule):
    owner.setdefault(p, []).append((cls, rule))
for p in tree:
    named = [t for t, fs in NAMED.items() if p in fs]
    for t in named: give(p, t, "N")
    if p in S1ONLY: give(p, "S1 ONLY", "S")
    elif p in appA: give(p, appA[p][0], "A")
    if p in HIST_FILES or p.startswith(HIST_FOLDER): give(p, "HISTORICAL", "H")
    if p not in owner:
        for f, t in FOLDER:
            if p.startswith(f): give(p, t, "F")
    if p not in owner: give(p, "OWNER NOT ESTABLISHED", "U")
multi = [p for p, v in owner.items() if len(v) != 1]
check("K09", "every path has exactly one class", not multi and len(owner) == len(tree), str(multi or ""))
cls = {p: v[0] for p, v in owner.items()}
allnamed = [f for fs in NAMED.values() for f in fs] + S1ONLY + HIST_FILES
check("K10", "every file named in the rules exists at the baseline and is named once", all(f in tree for f in allnamed) and len(allnamed) == len(set(allnamed)), f"{len(allnamed)} files")
# the rules say nothing that the index entry does not say: the file name (or its path) stands in the text of its entry
plines = {t: re.search(r"^- \*\*Paths:\*\* (.*)$", sect[t], re.M).group(1) for t in TOPICS}
def says(t, f):
    s = plines[t]; b = f.rsplit("/", 1)[-1]
    return f"`{f}`" in s or f"`{b}`" in s
miss = [(t, f) for t, fs in NAMED.items() for f in fs if not says(t, f)]
check("K11", "every file named in the rules stands in the Paths line of its index entry", not miss, str(miss or ""))
missf = [(f, t) for f, t in FOLDER if f"`{f}`" not in plines[t]]
check("K12", "every whole folder in the rules stands in the Paths line of its index entry", not missf, str(missf or ""))
# the other way round: every existing file that the "Paths" line of an entry names is owned by that topic, or the entry says otherwise
other = []
for t in TOPICS:
    for tok in re.findall(r"`([^`]+)`", plines[t]):
        if tok in tree and cls[tok][0] != t: other.append((t, tok, cls[tok][0]))
index_cites = other

# ------------------------------------------------------------------ 5. against the approved source inventories
inv, invsrc = {}, {}
def first_table(text):
    """file names of the first table whose first or second column is a path of the baseline, with any object ids in the row"""
    got, started = OrderedDict(), False
    for ln in text.split("\n"):
        if ln.startswith("## ") and started: break
        cells = [c.strip() for c in ln.strip().strip("|").split("|")] if ln.startswith("|") else []
        for c in cells[:2]:
            m = re.match(r"^`([^`]+)`", c)
            if m and m.group(1) in tree:
                started = True; got[m.group(1)] = (re.findall(r"`([0-9a-f]{40})`", ln) + re.findall(r"`([0-9a-f]{8})`", ln), c); break
    return got
depth = {}
for t in TOPICS:
    if t == "A18": continue
    d = next(TOP.glob(t + "_*"))
    if t == "A15":
        f = next(d.glob("evidence/A15_AUDIT_COVERAGE_LEDGER*")); s = f.read_text(encoding="utf-8"); s = s[s.index("## 2. Files"):s.index("## 3. ")]
        got, part = OrderedDict(), None
        for ln in s.split("\n"):
            if ln.startswith("### "): part = ln
            m = re.match(r"^\| \d+ \| `([^`]+)` \| [\d,]+ \|(?: (in full|in part) \|)?", ln)
            if m and m.group(1) in tree:
                got[m.group(1)] = ([], ""); depth[m.group(1)] = {"in full": "AUDIT in full", "in part": "AUDIT in part"}.get(m.group(2), "AUDIT set aside")
    elif t == "A19":
        f = next(d.glob("evidence/A19_AUDIT_COVERAGE_LEDGER*")); s = f.read_text(encoding="utf-8"); s = s[s.index("### 2.1"):]
        got, pre = OrderedDict(), ""
        for ln in s.split("\n"):
            if ln.startswith("### 2.2") or ln.startswith("## 3"): break
            m = re.match(r"^#### Group (\d)", ln)
            if m: pre = {"3": ["tests/crash_test/"], "4": ["tests/crash_test/scenarios/"], "5": ["tests/integration/"], "6": ["tests/unit/"],
                         "7": ["tests/core/", ""], "8": ["tests/fixtures/", "tests/data/", ""]}.get(m.group(1), [""])
            m = re.match(r"^\| `([^`]+)` \| [\d,]+ \| ([^|]+) \|", ln)
            if m:
                c = [q + m.group(1) for q in pre if q + m.group(1) in tree] or [q for q in tree if q.startswith("tests/") and q.endswith("/" + m.group(1))]
                if len(c) != 1: other.append(("A19?", m.group(1), str(c))); continue
                w = m.group(2).strip(); got[c[0]] = ([], "")
                depth[c[0]] = ("STUDY in full" if w.startswith("full") else "STUDY in part" if " of " in w else "STUDY at places" if w == "places"
                               else "listed only" if w == "listed" else "set aside" if w == "names only" else "?" + w)
    else:
        f = next(d.glob("evidence/*SOURCE_FILE_INVENTORY*")); got = first_table(f.read_text(encoding="utf-8"))
        got = OrderedDict((k, v) for k, v in got.items() if "call sites" not in v[1])
    inv[t], invsrc[t] = got, f.name
bad_oid, n_oid = [], 0
for t, g in inv.items():
    for p, (oids, _) in g.items():
        if oids:
            n_oid += 1
            if not any(tree[p][2].startswith(o) for o in oids): bad_oid.append((t, p))
check("K13", "the object ids in the approved source inventories are those of the baseline", not bad_oid, f"{n_oid} files compared" + (str(bad_oid) if bad_oid else ""))
diffs = []
for t in TOPICS:
    if t == "A18": continue
    mine = {p for p in tree if cls[p][0] == t}
    for p in sorted(mine - set(inv[t])): diffs.append((t, p, "owned by the index, not in the topic's inventory"))
    for p in sorted(set(inv[t]) - mine): diffs.append((t, p, f"in the topic's inventory; class here: {cls[p][0]}"))
known = {("A06", "signals/__init__.py"), ("A14", "alerts/__init__.py"), ("A19", "requirements-dev.txt")}
check("K14", "the classes agree with the approved source inventories of the 19 closed topics, except for three known files", {(t, p) for t, p, _ in diffs} == known, str(sorted((t, p) for t, p, _ in diffs)))
check("K15", "the two coverage ledgers give a depth for every file of A15 and A19", all(p in depth for p in tree if cls[p][0] in ("A15", "A19")) and not [d for d in depth.values() if d.startswith("?")],
      str(dict(Counter((cls[p][0], depth[p]) for p in tree if cls[p][0] in ("A15", "A19")))))
a18 = [p for p in tree if cls[p][0] == "A18"]
check("K16", "A18 has 21 files, as in D-79", len(a18) == 21, str(len(a18)))

# ------------------------------------------------------------------ 6. against the old map (SRC-41), as text only
old = SRC41.read_text(encoding="utf-8")
mapped = re.findall(r"^#### `[^`]+` - `([^`]+\.py)`$", old, re.M)
i6 = old.index("## 2.6"); i7 = old.index("## 2.7"); listed = []
for m in re.finditer(r"^\*\*`(\w+)` \((\d+)\):\*\* (.*)$", old[i6:i7], re.M):
    mods = re.findall(r"`([^`]+)`", m.group(3)); assert len(mods) == int(m.group(2)); listed += mods
oldset, mod2path = set(mapped), {}
for p in tree:
    if p.endswith(".py"): mod2path[p[:-3].replace("/", ".").removesuffix(".__init__")] = p
only_old_listed = [m for m in listed if m not in mod2path]
oldset |= {mod2path[m] for m in listed if m in mod2path}
only_old = sorted([p for p in mapped if p not in tree]) + sorted(only_old_listed)
nowpy = {p for p in tree if p.endswith(".py")}
only_new = sorted(nowpy - oldset)
check("K17", "the old map names 757 Python modules: 200 mapped and 557 listed", len(mapped) == 200 and len(set(mapped)) == 200 and len(listed) == 557, f"{len(mapped)} + {len(listed)}")
check("K18", "every Python file of the baseline is named in the old map", not only_new, f"{len(nowpy)} files at the baseline; old map only: {len(only_old)}")

# line counts: the old map's own figure against the figure in the approved topic inventories (no file is opened for this)
newl = {}
for t in TOPICS:
    if t == "A18": continue
    d = next(TOP.glob(t + "_*"))
    f = next(d.glob("evidence/A15_AUDIT_COVERAGE_LEDGER*")) if t == "A15" else next(d.glob("evidence/" + invsrc[t]))
    for ln in f.read_text(encoding="utf-8").split("\n"):
        cells = [c.strip() for c in ln.strip().strip("|").split("|")] if ln.startswith("|") else []
        for i, c in enumerate(cells[:2]):
            m = re.match(r"^`([^`]+)`$", c)
            if m and m.group(1) in inv[t] and i + 1 < len(cells) and re.fullmatch(r"[\d,]+", cells[i + 1]):
                newl.setdefault(m.group(1), int(cells[i + 1].replace(",", "")))
oldl = {m.group(1): int(m.group(2).replace(",", "")) for m in re.finditer(r"^#### `[^`]+` - `([^`]+\.py)`\n\n\*\*Role:\*\*[^\n]*?\*\*Lines:\*\* ([\d,]+)", old, re.M)}
same = sorted(p for p in oldl if p in newl and newl[p] == oldl[p]); differ = sorted((p, oldl[p], newl[p]) for p in oldl if p in newl and newl[p] != oldl[p])
nocomp = sorted(p for p in oldl if p not in newl)

# folder counts against the Source Inventory, section 2.2; runtime folders that the index names
si = (ALG / "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/SOURCE_INVENTORY_2026-11-04.md").read_text(encoding="utf-8")
fold = Counter(p.split("/")[0] + "/" for p in tree if "/" in p); siF = {a: int(b) for a, b in re.findall(r"^\| SRC-\d+ \| `(\w+/)` \((\d+)", si, re.M)}
check("K19", "the files in each top-level folder are as many as the Source Inventory gives (SRC-11 to SRC-33)", siF == dict(fold), f"{len(siF)} folders, {sum(siF.values())} files, and {len(tree) - sum(siF.values())} at the root")
check("K20", "the runtime folders data_store/ and logs/ (index, entry A03) hold no tracked file", not [p for p in tree if p.startswith(("data_store/", "logs/"))])

MARK = {"scripts/__init__.py": False, "capital/__init__.py": True, "data/__init__.py": True, "orders/__init__.py": True, "core/__init__.py": False,
        "utils/__init__.py": False, "strategies/__init__.py": False, "screening/__init__.py": False}
check("K21", "the package markers are as the index says: capital/, data/ and orders/ empty, core/, utils/, strategies/ and screening/ not empty (scripts/ is not empty either)",
      all((tree[p][2] == EMPTY) == e for p, e in MARK.items()))
sec22 = old[old.index("## 2.2"):old.index("## 2.3")]
oldF = {a: int(b) for a, b in re.findall(r"^\| `([^`]+)` \| ([\d,]+) \|", sec22, re.M)}
newF = Counter(p.split("/")[0] if "/" in p else "(root)" for p in tree if p.endswith(".py"))
onlyF = Counter(re.split(r"[/.]", x)[0] for x in only_old)
check("K22", "for every folder: Python files in the old map, less those only in the old map, are the Python files of the baseline",
      sum(oldF.values()) == 757 and all(oldF.get(k, 0) - onlyF.get(k, 0) == newF.get(k, 0) for k in set(oldF) | set(newF)), f"757 - {sum(onlyF.values())} = {sum(newF.values())}")

# ------------------------------------------------------------------ 7. results
d07 = [p for p in tree if D07.search(p)]
tot = Counter(c for c, _ in cls.values())
check("K23", "the classes add up to the tracked paths", sum(tot.values()) == len(tree), " + ".join(f"{k} {v}" for k, v in sorted(tot.items())))
TYPES = {".py": "Python source", ".md": "Markdown text", ".txt": "plain text", ".yaml": "YAML", ".html": "HTML", ".png": "PNG image", ".webp": "WebP image", ".csv": "CSV table",
         ".sh": "shell script", ".service": "systemd service unit", ".timer": "systemd timer unit", ".json": "JSON", ".bat": "Windows batch file", ".ps1": "PowerShell script",
         ".docx": "Word document", ".js": "JavaScript", ".css": "CSS", ".sql": "SQL", ".cron": "cron table"}
def ftype(p):
    b = p.rsplit("/", 1)[-1]; e = "." + b.rsplit(".", 1)[-1] if "." in b[1:] else ""
    return TYPES.get(e, "Git settings file" if b in (".gitignore", ".gitattributes") else "folder placeholder" if b == ".gitkeep" else "not told by the name")
CLASS = {"S1 ONLY": "S1 only", "HISTORICAL": "HISTORICAL source (no topic owner)", "OWNER NOT ESTABLISHED": "UNKNOWN / NOT ESTABLISHED"}
BASIS = {"N": "file named in the entry", "F": "folder given in the entry", "A": "Appendix A", "S": "index section 4, S1", "H": "index rule 11", "U": "no entry names it"}
def exam(p):
    c = cls[p][0]
    if p in d07: return "NOT OPENED for S1 (D-07)"
    if c == "A18": return "SKIPPED / NOT EXAMINED (D-79)"
    if c == "A15": return {"AUDIT in full": "closed topic: in the STUDY; audited in full", "AUDIT in part": "closed topic: in the STUDY; audited in part",
                           "AUDIT set aside": "closed topic: in the STUDY; set aside from the AUDIT (D-77)"}[depth[p]]
    if c == "A19": return {"STUDY in full": "closed topic: read in full", "STUDY in part": "closed topic: read in part", "STUDY at places": "closed topic: read at places",
                           "listed only": "closed topic: listed, not read (D-80)", "set aside": "closed topic: set aside, not opened (D-77, D-79, D-80)"}[depth[p]]
    if c == "HISTORICAL": return "not examined as a whole; cited where a topic needed it"
    if c in ("S1 ONLY", "OWNER NOT ESTABLISHED"): return "listed in S1 only" if c == "S1 ONLY" else "owner open; see the S1 document, section 8"
    return "closed topic: depth in its record"
OUT.mkdir(parents=True, exist_ok=True)
rowsout = [("no", "path", "git_mode", "git_object_id", "file_type", "class", "basis", "examination", "note")]
for i, p in enumerate(tree, 1):
    c, r = cls[p]; n = []
    if tree[p][2] == EMPTY: n.append("empty file")
    if p in MARK: n.append("package marker" + ("; provisional owner (index)" if c in TOPICS else ""))
    if p == "requirements-dev.txt": n.append("also in A19's scope and studied there")
    if p in ("alerts/__init__.py", "broker/__init__.py", "signals/__init__.py"): n.append("package marker; OPEN FOR RAMA")
    rowsout.append((i, p, tree[p][0], "withheld (D-07)" if p in d07 else tree[p][2], ftype(p), CLASS.get(c, c), BASIS[r], exam(p), "; ".join(n)))
with open(OUT / "S1_COMPLETE_FILE_MAP.csv", "w", encoding="utf-8", newline="") as fh: csv.writer(fh, lineterminator="\n").writerows(rowsout)
examc = Counter((r[5], r[7]) for r in rowsout[1:])
back = list(csv.reader(open(OUT / "S1_COMPLETE_FILE_MAP.csv", encoding="utf-8", newline="")))[1:]
check("K24", "the map, read back from the CSV file, gives the same list of paths as Git (same SHA-256), each once", len({r[1] for r in back}) == len(tree) and
      hashlib.sha256("".join(r[1] + "\n" for r in back).encode()).hexdigest() == listing_sha)
data = dict(oldF=oldF, newF=dict(newF), onlyF=dict(onlyF), examc=[[*k, v] for k, v in sorted(examc.items())], types=dict(Counter(r[4] for r in rowsout[1:])),
            base=BASE, listing_sha=listing_sha, tree={p: list(v) for p, v in tree.items()}, cls=cls, depth=depth, appA=appA, d07=d07, diffs=diffs,
            index_cites=index_cites, only_old=only_old, only_new=only_new, mapped=mapped, listed=listed, invsrc=invsrc, checks=checks,
            fold=dict(fold), same=same, differ=differ, nocomp=nocomp, empty=[p for p, v in tree.items() if v[2] == EMPTY], inv={t: list(g) for t, g in inv.items()})
(OUT / "s1_data.json").write_text(json.dumps(data, indent=0), encoding="utf-8")
for c in checks: print(*c)
print("tracked", len(tree), "sha256 of the path listing", listing_sha)
print("totals", dict(sorted(tot.items())))
print("D-07 paths", d07)
print("index 'Paths' lines that name another topic's file:"); [print("  ", *x) for x in index_cites]
print("only in the old map:", only_old)
print("examination, by class:"); [print("  ", *k, v) for k, v in sorted(examc.items())]
print("file types:", dict(Counter(r[4] for r in rowsout[1:])))
print(f"line counts of the {len(oldl)} mapped modules, old map against the topic inventories: {len(same)} equal; different (old map, baseline): {differ}; no figure to compare: {len(nocomp)}")
print("result:", "ALL CHECKS PASS" if not fails else f"{fails} FAILED")
sys.exit(1 if fails else 0)
