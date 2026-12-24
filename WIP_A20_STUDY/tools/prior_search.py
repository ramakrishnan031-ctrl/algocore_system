"""prior_search.py: looks in the approved AUDITs, records and registers for the new points of A20. Read-only."""
import re, glob
root = "/home/user/algocore_system"
exec(open("/mnt/project-files/a20/opening/tools/make_handoffs.py").read().split("L = []")[0].replace("root, out, hm = sys.argv[1:4]", "pass"))
n = [k for k, c in afr.items() if re.search(r"scripts/preflight/|preflight/(checks|autofix|sentinel|orchestr|deliver|report|startup)|premarket_healthcheck|startup_hook\.py", " ".join(c))]
print("AFR rows that name an A20 file:", len(n), " ".join(f"{a} {b}" for a, b in n))
pat = {"last_known_ip": "last_known_ip", "address sentence": "check the VM's public IP|unknown — check", "setup_logging": "setup_logging",
       "SKIPPED counts": "SKIPPED[^|]{0,60}(?:READY|as ready)", "AUTOFIXED": "AUTOFIXED", "consolidated": "consolidated report", "probe": "probe built once|BrokerProbe",
       "LONG": "long_strategies|LONG strateg", "fund": "fund_manager_balance|capital_deployment|FundManagerBalance", "open positions": "open_positions_at_start|OpenPositionsAtStart",
       "log rotation": "LogRotationCheck|log_rotation check", "crash": "check raised|NEVER crash the whole", "floor": "kite_funds_available|MIN_BROKER_CASH"}
rx = {k: re.compile(v) for k, v in pat.items()}
hits = {k: [] for k in pat}
for f in sorted(glob.glob(TW + "*/A*_AUDIT_20*.md") + glob.glob(TW + "*/A*_RECON*.md")):
    for i, l in enumerate(open(f, encoding="utf-8"), 1):
        for k, r in rx.items():
            m = r.search(l)
            if m and (k not in ("setup_logging", "SKIPPED counts", "consolidated", "LONG") or re.search("pre-?flight", l)):
                hits[k].append(f"{f.split('/')[-1][:12]} L{i}: " + re.sub(r"\s+", " ", l[max(0, m.start() - 110):m.end() + 110]))
for k, v in hits.items():
    print("==", k, len(v))
    for x in v[:9]: print("   ", x)
