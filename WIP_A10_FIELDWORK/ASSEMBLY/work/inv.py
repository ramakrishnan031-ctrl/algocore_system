import re, subprocess, collections, json
LEG = "/home/claude/ramakrishnan031-ctrl/trading-system-prod-snapshot"
F = "/home/claude/a10_fieldwork/"
SRCS = {"P1": [F+"P1/A10_P1_ENTRY_HANDOFF_AND_CONSTRUCTION_DRAFT.md", F+"P1/A10_P1_CHECK.md"],
        "P2": [F+"P2/A10_P2_ENTRY_PROTOCOLS_AND_SUBMISSION_DRAFT.md", F+"P2/A10_P2_CHECK.md"],
        "P3": [F+"P3/A10_P3_FILL_AND_ENTRY_LIFECYCLE_DRAFT.md", F+"P3/A10_P3_CHECK.md"],
        "P3A": [F+"P3/A10_P3_CARVEOUT_ADDENDUM.md"],
        "P5": [F+"P5/A10_P5_BOUNDARY_CONFIG_CONCURRENCY_INHERITED_DRAFT.md", F+"P5/A10_P5_CHECK.md"]}
EXCL = re.compile(r'(^|/)(\.env[^/]*|[^/]*\.local\.yaml|[^/]*token[^/]*\.json)$|^config/accounts\.csv$')
files = subprocess.run(["git", "-C", LEG, "ls-tree", "-r", "--name-only", "HEAD"], capture_output=True, text=True).stdout.split("\n")
files = [f for f in files if f and not EXCL.search(f)]
fs = set(files)
byname = collections.defaultdict(list)
for f in files: byname[f.split("/")[-1]].append(f)
ABBR = {"OP": "orders/order_placer.py", "SP": "signals/signal_processor.py", "OM": "orders/order_manager.py", "MON": "broker/order_monitor.py",
        "EV": "core/events.py", "SS": "core/state_store.py", "OSM": "broker/order_state_machine.py", "FM": "capital/fund_manager.py",
        "OPL": "orders/order_protocol_limit.py", "FEE": "orders/full_entry_engine.py", "CO": "orders/order_protocol_co.py",
        "LIM": "orders/order_protocol_limit.py", "OR": "orders/order_reconciler.py", "CL": "core/config_loader.py",
        "BL": "config/broker_limits.yaml"}
TOK = re.compile(r'(?<![\w/.-])([A-Za-z0-9_.][A-Za-z0-9_./-]*\.(?:py|yaml|yml|sql|md|txt|json|toml|ini|sh|service|cfg))\b')
cites = collections.defaultdict(set); unresolved = collections.defaultdict(set)
for part, srcs in SRCS.items():
    for s in srcs:
        t = open(s).read()
        for m in TOK.finditer(t):
            p = m.group(1).lstrip("./")
            if p in fs: cites[p].add(part)
            elif "/" not in p and len(byname.get(p, [])) == 1: cites[byname[p][0]].add(part)
            elif "/" in p and len(byname.get(p.split("/")[-1], [])) == 1 and byname[p.split("/")[-1]][0].endswith(p): cites[byname[p.split('/')[-1]][0]].add(part)
            else: unresolved[p].add(part)
        for a, f in ABBR.items():
            if re.search(r'(?<![\w])' + a + r':\d', t): cites[f].add(part)
        if re.search(r'(?<![\w/])yaml:\d', t): cites["config/system_config.yaml"].add(part)
res = {}
for p in sorted(cites):
    out = subprocess.run(["git", "-C", LEG, "show", "HEAD:" + p], capture_output=True).stdout
    res[p] = (out.count(b"\n") + (0 if out.endswith(b"\n") or not out else 1), len(out), sorted(cites[p]))
json.dump({"files": res, "unresolved": {k: sorted(v) for k, v in unresolved.items()}}, open(F + "ASSEMBLY/work/inv.json", "w"), indent=1)
print(len(res), "files;", len(unresolved), "unresolved tokens")
