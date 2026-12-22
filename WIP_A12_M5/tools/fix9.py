p='/home/user/a12_work/m5/tools/step9.py'
s=open(p).read()
a=s.index('chk("C4f"'); b=s.index('chk("C4g"')
s=s[:a]+'''chk("C4f", "KNOWN DEFECT given: the four of the AUDIT titles are named in the AFR (KD-0) and in the OIR discussion",
    giv == ["AM-02", "AM-06", "EQ-13", "EQ-21"] and "AM-02, AM-06, EQ-13 and EQ-21" in "\\n".join(l for _, l in afr_section())
    and "AM-02, AM-06, EQ-13 and EQ-21" in "\\n".join(l for _, l in oir_section()), str(giv))
'''+s[b:]
a=s.index('c = expand(doc, "IS-")'); b=s.index('sb = T["STUDY"]')
s=s[:a]+'''isc = set(re.findall(r"(?<!A11's )\\bIS-\\d{3}\\b", doc)) - set(ISR)
icc = set(re.findall(r"\\bIC-\\d\\d\\b", doc)) - set(ICR)
chk("C7b", "every IS and IC number named exists (IS-239: named only as 'not used'; IS-465: A11's own)", isc <= {"IS-239"} and not icc,
    str(isc | icc))
'''+s[b:]
s=s.replace('print("FAILS", fails)','''# C13 line references of the records against the baseline files (read only)
N = {"MIS": "orders/mis_autosquareoff.py", "MST": "core/mis_squareoff_timing.py", "MBL": "core/mis_blocklist.py",
     "EOD": "orders/eod_squareoff.py", "ORC": "orders/order_reconciler.py", "CC": "orders/closure_classifier.py",
     "CS": "core/closure_source.py", "RP": "scripts/reconcile_positions.py", "EC": "scripts/eod_cleanup.py",
     "EVF": "scripts/eod_verify.py", "RPL": "scripts/reconcile_pnl.py", "EBR": "scripts/eod_broker_reconcile.py",
     "BF": "scripts/backfill_closure_source_w8.py", "MAIN": "main.py", "SCH": "core/schema.sql", "KS": "capital/kill_switch.py",
     "OP": "orders/order_placer.py", "ZA": "broker/zerodha_adapter.py", "SS": "core/state_store.py",
     "CFG": "config/system_config.yaml", "GM": "orders/cnc_gtt_monitor.py", "TN": "alerts/telegram_notifier.py",
     "MW": "core/market_windows.py", "DH": "capital/drift_handler.py", "FM": "capital/fund_manager.py"}
LEG = "/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot"
B = "970aabf3c78d777d9d34549e021f7c8e756c7bdb"
ln = {k: subprocess.run(["git", "-C", LEG, "show", f"{B}:{f}"], check=True, capture_output=True).stdout.decode("utf-8", "replace").count("\\n") + 1
      for k, f in N.items()}
tot, bad = 0, []
for k, r in list(R.items()) + [(k, {"f": {"row": (n, " ".join(c))}}) for k, (n, c) in M.items()]:
    for fld, (n, tx) in r["f"].items():
        for m in re.finditer(r"\\b(" + "|".join(N) + r") (L\\d+(?:-\\d+)?(?:, L\\d+(?:-\\d+)?)*)", tx):
            for a, b in re.findall(r"L(\\d+)(?:-(\\d+))?", m[2]):
                tot += 1
                if int(b or a) > ln[m[1]] or int(b or a) < int(a):
                    bad.append((k, m[0]))
chk("C13", "line references of the 151 records lie inside the baseline files", not bad, f"{tot} references; {bad}")
print("FAILS", fails)''')
open(p,'w').write(s)
