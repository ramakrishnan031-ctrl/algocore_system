"""Build section 12 (Audit Findings Register proposal) and section 14 (totals) from the record blocks and MATCH rows."""
import re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from records import parse
D, OUT = sys.argv[1], sys.argv[2]
files = ["part_AM.md", "part_EQ.md", "part_AR.md", "part_EJ.md"]
recs = parse([os.path.join(D, f) for f in files])
comp = {}
for i in range(1, 17): comp[f"AM-{i:02d}"] = "`orders/mis_autosquareoff.py`"
comp["AM-09"] = "`core/mis_squareoff_timing.py`"; comp["AM-10"] = "`core/mis_squareoff_timing.py`"; comp["AM-11"] = "`core/mis_blocklist.py`"
for i in range(1, 30): comp[f"EQ-{i:02d}"] = "`orders/eod_squareoff.py`"
for i in list(range(1, 30)) + [42, 44] + list(range(46, 52)): comp[f"AR-{i:02d}"] = "`orders/order_reconciler.py`"
comp["AR-07"] = "`orders/closure_classifier.py`"; comp["AR-08"] = "`core/closure_source.py`"
ej = {1: "`scripts/reconcile_pnl.py`", 2: "`scripts/reconcile_positions.py`", 3: "`scripts/reconcile_positions.py`, `scripts/eod_broker_reconcile.py`",
      4: "`scripts/eod_cleanup.py`", 5: "`scripts/eod_verify.py`", 6: "`scripts/eod_broker_reconcile.py`",
      7: "`scripts/reconcile_pnl.py`, `scripts/eod_verify.py`, `scripts/eod_broker_reconcile.py`", 8: "`orders/eod_squareoff.py`",
      9: "`scripts/eod_verify.py`, `scripts/eod_broker_reconcile.py`", 10: "`main.py` (A12's side)", 11: "`orders/order_reconciler.py`, `orders/eod_squareoff.py`",
      12: "`scripts/backfill_closure_source_w8.py`", 13: "the six scripts",
      14: "`scripts/eod_verify.py`, `scripts/eod_broker_reconcile.py`, `scripts/reconcile_positions.py`", 15: "`scripts/eod_verify.py`"}
for k, v in ej.items(): comp[f"EJ-{k:02d}"] = v
rows = []
tot = {}
for r in recs:
    t = r["title"]
    m = re.search(r" \(((?:ISSUE|UNKNOWN)[^()]*(?:\([^()]*\)[^()]*)*)\)$", t)
    if not m: print("NO RESULT PARENTHESIS", r["id"]); continue
    finding, res = t[:m.start()], m.group(1)
    cat = r["fields"]["Issue category"].split(" (examined")[0].rstrip(".")
    owner = r["fields"]["Owner"].rstrip(".")
    rama = r["fields"]["Rama"].rstrip(".")
    rows.append(f"| {r['id']} | {comp[r['id']]} | {finding} | {res} | {cat} | {owner} | {rama} |")
    p = r["id"][:2]; d = tot.setdefault(p, {k: 0 for k in ["ISSUE", "UNKNOWN", "KDg", "KDx", "KDc", "KDn", "minor", "latent", "OFR"]})
    rc = r["fields"]["Result and classification"]
    if rc.startswith("ISSUE"):
        d["ISSUE"] += 1
        head = rc.split(".")[0]
        if re.search(r"KNOWN DEFECT \(provisional\)", res) and "inherited" not in res: d["KDg"] += 1; print("given", r["id"])
        elif "KNOWN DEFECT contested" in res: d["KDx"] += 1; print("contested", r["id"])
        elif "KNOWN DEFECT not considered" in rc: d["KDn"] += 1
        elif re.search(r"KNOWN DEFECT (considered|test)", rc): d["KDc"] += 1
        else: print("KD?", r["id"], rc[:200])
        if "minor" in res: d["minor"] += 1
        if "latent" in res: d["latent"] += 1
    else:
        d["UNKNOWN"] += 1
    if "OPEN FOR RAMA" in t or "OPEN FOR RAMA" in rc: d["OFR"] += 1; print("OFR", r["id"], "title" if "OPEN FOR RAMA" in t else "res", "rama:", r["fields"]["Rama"][:90])
match = {}
for f in files:
    sec = None
    for line in open(os.path.join(D, f), encoding="utf-8"):
        if line.startswith("### "): sec = line.split()[1]
        if sec and sec.endswith(".4") and re.match(r"^\| [A-Z]{2}-\d\d \|", line):
            match[line.split("|")[1].strip()[:2]] = match.get(line.split("|")[1].strip()[:2], 0) + 1
with open(OUT, "w", encoding="utf-8") as o:
    o.write("| Finding ID | Component | Finding (the record's title) | Result | Issue category (Document 04, section 5.3) | Owner | Rama |\n|---|---|---|---|---|---|---|\n")
    o.write("\n".join(rows) + "\n")
print("rows", len(rows))
print("| Part | ISSUE | UNKNOWN | MATCH | Records | KD given | KD contested | KD considered, not given | KD not considered | minor | latent | OPEN FOR RAMA |")
S = {k: 0 for k in ["ISSUE", "UNKNOWN", "M", "KDg", "KDx", "KDc", "KDn", "minor", "latent", "OFR"]}
for p in ["AM", "EQ", "AR", "EJ"]:
    d = tot[p]; m = match[p]
    print(f"| {p} | {d['ISSUE']} | {d['UNKNOWN']} | {m} | {d['ISSUE']+d['UNKNOWN']+m} | {d['KDg']} | {d['KDx']} | {d['KDc']} | {d['KDn']} | {d['minor']} | {d['latent']} | {d['OFR']} |")
    for k in ["ISSUE", "UNKNOWN", "KDg", "KDx", "KDc", "KDn", "minor", "latent", "OFR"]: S[k] += d[k]
    S["M"] += m
print(f"| Total | {S['ISSUE']} | {S['UNKNOWN']} | {S['M']} | {S['ISSUE']+S['UNKNOWN']+S['M']} | {S['KDg']} | {S['KDx']} | {S['KDc']} | {S['KDn']} | {S['minor']} | {S['latent']} | {S['OFR']} |")
