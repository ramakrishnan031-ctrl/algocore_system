"""Inventory of local intent-source IDs in the seven drafts and seven checks (read-only).
Usage: python3 -I -B is_collect.py [report]
Writes ASSEMBLY/tools/is_inventory.tsv: one row per definition row (ID | part | origin | file:line | source cell |
quote cell | cited cell | passage key), and prints IDs used but not defined, and short forms ("AU1C-IS-001, -002").
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

ABBR = {
    "OP": "orders/order_placer.py", "LIM": "orders/order_protocol_limit.py", "CO": "orders/order_protocol_co.py",
    "FEE": "orders/full_entry_engine.py", "OM": "orders/order_manager.py", "TRM": "orders/tgt_retry_manager.py",
    "SS": "core/state_store.py", "KS": "capital/kill_switch.py", "ZA": "broker/zerodha_adapter.py",
    "PH": "broker/position_helpers.py", "PM": "orders/price_math.py", "MW": "core/market_windows.py",
    "CL": "core/config_loader.py", "SYS": "config/system_config.yaml", "ORC": "orders/order_reconciler.py",
    "SEM": "orders/structure_exit_manager.py", "STM": "orders/smart_tgt_manager.py",
    "BEM": "orders/breakeven_manager.py", "SBM": "orders/sl_breach_monitor.py", "SCH": "core/schema.sql",
    "RL": "broker/rate_limiter.py", "CS": "data/candle_store.py", "EM": "config/expected_managers.yaml",
    "EC": "scripts/eod_cleanup.py", "MON": "broker/order_monitor.py", "EV": "core/events.py",
    "CG": "orders/cnc_gtt.py", "CGM": "orders/cnc_gtt_monitor.py", "SR": "orders/slippage_recorder.py",
    "ST": "orders/shadow_tracker.py", "LF": "data/live_feed.py", "OPL3": "orders/order_protocol_limit.py",
}
IDRX = re.compile(r"\bAU[1-7]C?-IS-\d{3}\b")
DEFRX = re.compile(r"^\| (AU[1-7]C?-IS-\d{3}) \|(.*)$")
PATHRX = re.compile(r"(?<![\w/])((?:[\w.-]+/)*[\w.-]+\.(?:py|yaml|yml|md|sql|txt|json|toml|sh|cfg|ini|tsv))")


def cells(rest):
    out, cur, tick = [], [], False
    for ch in rest:
        if ch == "`":
            tick = not tick
        if ch == "|" and not tick:
            out.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
    if "".join(cur).strip():
        out.append("".join(cur).strip())
    return out


def passage_key(src, part):
    s = src.replace("`", "")
    paths = []
    for m in PATHRX.finditer(s):
        paths.append(m.group(1))
    for m in re.finditer(r"\b([A-Z][A-Z0-9]{1,4})\b(?=[ ,]+L\d)", s):
        if m.group(1) in ABBR:
            paths.append(ABBR[m.group(1)])
    lines = re.findall(r"L\d+(?:-\d+)?", s)
    if paths and lines:
        first = None
        # order paths by first appearance in the cell
        pos = {}
        for p in set(paths):
            idx = s.find(p) if p in s else min([s.find(k + " L") for k, v in ABBR.items() if v == p and (k + " L") in s] or [10 ** 6])
            pos[p] = idx
        ordered = sorted(set(paths), key=lambda p: pos[p])
        return "|".join(ordered) + "@" + ",".join(lines)
    return "TEXT:" + re.sub(r"\s+", " ", s.lower()).strip()


def main():
    rows, used, short = [], {}, []
    for part in sorted(C.DRAFTS):
        for origin, rel, txt in (("writer", C.DRAFTS[part], C.draft_text(part)),
                                 ("check", C.CHECKS[part], C.check_text(part))):
            for n, ln in enumerate(txt.split("\n"), 1):
                for x in IDRX.findall(ln):
                    used.setdefault(x, set()).add("%s:%d" % (rel.split("/")[0], n))
                for m in re.finditer(r"\b(AU[1-7]C?-IS-)\d{3}\b((?:\s*(?:,|/|and|to|or|&)\s*-\d{3})+)", ln):
                    short.append("%s:%d: %s" % (rel.split("/")[0], n, m.group(0)))
                m = DEFRX.match(ln)
                if m:
                    c = cells(m.group(2))
                    src = c[0] if c else ""
                    quote = c[1] if len(c) > 1 else ""
                    cited = " | ".join(c[2:]) if len(c) > 2 else ""
                    rows.append([m.group(1), part, origin, "%s:%d" % (rel, n), src, quote, cited,
                                 passage_key(src, part)])
    with open(os.path.join(C.TOOLS, "is_inventory.tsv"), "w", encoding="utf-8") as f:
        f.write("local_id\tpart\torigin\tdef_at\tsource\tquote\tcited\tkey\n")
        for r in rows:
            f.write("\t".join(x.replace("\t", " ") for x in r) + "\n")
    defined = {}
    for r in rows:
        defined.setdefault(r[0], []).append(r[3])
    print("definition rows:", len(rows), "distinct defined IDs:", len(defined))
    dup = {k: v for k, v in defined.items() if len(v) > 1}
    print("IDs defined more than once:", len(dup))
    for k, v in sorted(dup.items()):
        print("  DUP", k, v)
    und = sorted(x for x in used if x not in defined)
    print("IDs used but not defined:", len(und))
    for x in und:
        print("  UNDEF", x, sorted(used[x])[:4])
    print("short forms:", len(short))
    if len(sys.argv) > 1:
        for s in short:
            print("  SHORT", s)


if __name__ == "__main__":
    main()
