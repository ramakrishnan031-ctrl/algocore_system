"""Which records (ISSUE/UNKNOWN blocks and MATCH rows) cite each of the 13 A12 files by short name."""
import re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
D = sys.argv[1]
names = {"MIS": "orders/mis_autosquareoff.py", "MST": "core/mis_squareoff_timing.py", "MBL": "core/mis_blocklist.py",
         "EOD": "orders/eod_squareoff.py", "ORC": "orders/order_reconciler.py", "CC": "orders/closure_classifier.py",
         "CS": "core/closure_source.py", "BF": "scripts/backfill_closure_source_w8.py",
         "EBR": "scripts/eod_broker_reconcile.py", "EC": "scripts/eod_cleanup.py", "EVF": "scripts/eod_verify.py",
         "RPL": "scripts/reconcile_pnl.py", "RP": "scripts/reconcile_positions.py"}
recs = {}
for f in ["part_AM.md", "part_EQ.md", "part_AR.md", "part_EJ.md"]:
    cur = None; sec = None
    for line in open(os.path.join(D, f), encoding="utf-8"):
        m = re.match(r"^##### ([A-Z]{2}-\d\d) — ", line)
        if m: cur = m.group(1); recs[cur] = line; continue
        if line.startswith("### "): sec = line[4:8]; cur = None
        if cur: recs[cur] += line
        if sec and sec.endswith(".4 ") and re.match(r"^\| [A-Z]{2}-\d\d \|", line):
            recs[line.split("|")[1].strip()] = line
for k, v in names.items():
    hits = sorted(r for r, t in recs.items() if re.search(r"(?<![A-Za-z_])" + k + r" L\d", t) or v in t)
    print(f"{k:4} {len(hits):3}  {', '.join(hits)}")
