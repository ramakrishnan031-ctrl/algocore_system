"""Section G check of the intent-sources file against the local source rows (read-only on project files).
Usage: python3 -I -B g_check.py <outdir>
Reads: the pinned intent-sources file, the seven drafts and seven checks. Writes into <outdir> (inside ASSEMBLY_CHECK):
  g_auto.tsv  one row per IS number with the automated tests and flags
  g_local.tsv one row per local definition row (ID, file, line, source, quote, cited)
Prints a compact summary.
"""
import os
import re
import sys

F = "/home/user/a11_audit_fieldwork"
ISF = F + "/ASSEMBLY/evidence/A11_AUDIT_INTENT_SOURCES_2026-12-16.md"
DRAFTS = {
    "AU1": "AU1/A11_AU1_FIRST_PROTECTION_AUDIT_DRAFT.md",
    "AU2": "AU2/A11_AU2_PROTECTION_FAILURE_RETRIES_EMERGENCY_EXIT_AUDIT_DRAFT.md",
    "AU3": "AU3/A11_AU3_SMART_TARGET_BREAKEVEN_SL_BREACH_AUDIT_DRAFT.md",
    "AU4": "AU4/A11_AU4_STRUCTURE_EXITS_EXIT_FILLS_POSITION_CLOSE_AUDIT_DRAFT.md",
    "AU5": "AU5/A11_AU5_CNC_GTT_PROTECTION_AUDIT_DRAFT.md",
    "AU6": "AU6/A11_AU6_SLIPPAGE_AND_SHADOW_RECORDS_AUDIT_DRAFT.md",
    "AU7": "AU7/A11_AU7_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_AUDIT_DRAFT.md",
}
CHECKS = {p: "%s_CHECK/A11_%s_AUDIT_CHECK.md" % (p, p) for p in DRAFTS}
IDRX = re.compile(r"\bAU[1-7]C?-IS-\d{3}\b")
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
SPEC = "docs/web_claude/01_module_instructions/module_39_shadow_tracker_full_spec.txt"


def read(rel):
    with open(os.path.join(F, rel), encoding="utf-8") as f:
        return f.read()


def split_md(line):
    """Split a markdown table row on '|' that is not escaped by a backslash (GFM rule)."""
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    out, cur, i = [], [], 0
    while i < len(s):
        ch = s[i]
        if ch == "\\" and i + 1 < len(s) and s[i + 1] == "|":
            cur.append("\\|")
            i += 2
            continue
        if ch == "|":
            out.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
        i += 1
    out.append("".join(cur).strip())
    return out


def section_span(txt, start_rx, end_rx):
    lines = txt.split("\n")
    s = e = None
    for n, ln in enumerate(lines):
        if s is None and re.match(start_rx, ln):
            s = n
        elif s is not None and re.match(end_rx, ln):
            e = n
            break
    return s, (e if e is not None else len(lines))


def local_rows():
    """Definition rows: writer IDs in their draft's section 9; checker IDs in their check's section D."""
    defs, others = [], []
    for p in sorted(DRAFTS):
        for origin, rel in (("draft", DRAFTS[p]), ("check", CHECKS[p])):
            txt = read(rel)
            lines = txt.split("\n")
            if origin == "draft":
                s, e = section_span(txt, r"^## 9", r"^## 10")
            else:
                s, e = section_span(txt, r"^## Section D", r"^## Section E")
            for n, ln in enumerate(lines):
                m = re.match(r"^\| *(AU[1-7]C?-IS-\d{3}) *\|", ln)
                if not m:
                    continue
                lid = m.group(1)
                c = split_md(ln)
                row = {"id": lid, "part": p, "origin": origin, "rel": rel, "line": n + 1,
                       "src": c[1] if len(c) > 1 else "", "quote": c[2] if len(c) > 2 else "",
                       "cited": " | ".join(c[3:]) if len(c) > 3 else "", "ncells": len(c), "raw": ln}
                own = (lid[:3] == p) and ((lid[3] == "C") == (origin == "check"))
                if own and s is not None and s <= n < e:
                    defs.append(row)
                else:
                    others.append(row)
    return defs, others


def parse_is():
    txt = read("ASSEMBLY/evidence/A11_AUDIT_INTENT_SOURCES_2026-12-16.md")
    lines = txt.split("\n")
    rows, mapping, sec = {}, {}, None
    for n, ln in enumerate(lines):
        m = re.match(r"^### (2\.\d) ", ln)
        if m:
            sec = m.group(1)
        if ln.startswith("## 3."):
            sec = None
        m = re.match(r"^\| (IS-\d{3}) \|", ln)
        if m and sec:
            c = split_md(ln)
            rows[m.group(1)] = {"line": n + 1, "sec": sec, "cells": c, "raw": ln}
        m = re.match(r"^\| (AU[1-7]C?-IS-\d{3}) \| (IS-\d{3}|retired) \|$", ln)
        if m:
            if m.group(1) in mapping:
                mapping[m.group(1)] += "," + m.group(2)
            else:
                mapping[m.group(1)] = m.group(2)
    return rows, mapping, lines


def unexpand(cell):
    s = cell
    for a, path in ABBR.items():
        s = s.replace("%s (%s)" % (path, a), a)
    s = s.replace(SPEC + " (\"spec\")", "spec")
    return s


PATHRX = re.compile(r"(?<![\w/])((?:[\w.-]+/)*[\w.-]+\.(?:py|yaml|yml|md|sql|txt|json|toml|sh|cfg|ini|tsv))")


def passage(src):
    """Own normalised passage: sorted set of files and the sorted list of line tokens."""
    s = src.replace("`", "")
    files = set(PATHRX.findall(s))
    for m in re.finditer(r"(?<![\w/.-])([A-Z][A-Z0-9]{1,4})(?=[ ,]+L\d)", s):
        if m.group(1) in ABBR:
            files.add(ABBR[m.group(1)])
    if re.match(r"^spec\b", s):
        files.add(SPEC)
    lns = re.findall(r"\bL\d+(?:-L?\d+)?", s)
    lns = [x.replace("-L", "-") for x in lns]
    return ";".join(sorted(files)) + "@" + ",".join(lns)


def main():
    outdir = sys.argv[1]
    defs, others = local_rows()
    isrows, mapping, islines = parse_is()
    byid = {}
    for r in defs:
        byid.setdefault(r["id"], []).append(r)
    oth = {}
    for r in others:
        oth.setdefault(r["id"], []).append(r)
    # every local ID found in any draft or check
    found = set()
    texts = {}
    for p in DRAFTS:
        texts[p] = read(DRAFTS[p]) + "\n" + read(CHECKS[p])
        found |= set(IDRX.findall(texts[p]))
    print("definition rows:", len(defs), "distinct defined:", len(byid), "other rows naming an ID first:", len(others))
    print("IDs defined twice:", sorted(k for k, v in byid.items() if len(v) > 1))
    print("IDs found:", len(found), "mapping rows:", len(mapping), "IS rows:", len(isrows))
    print("found not mapped:", sorted(found - set(mapping)), "mapped not found:", sorted(set(mapping) - found))
    print("mapped twice:", sorted(k for k, v in mapping.items() if "," in v))
    print("found not defined:", sorted(found - set(byid)))
    nums = sorted(isrows)
    gaps = [i for i in range(1, 505) if "IS-%03d" % i not in isrows]
    print("IS numbers:", len(nums), "gaps:", gaps)
    inv = {}
    for lid, isn in mapping.items():
        inv.setdefault(isn, []).append(lid)
    with open(os.path.join(outdir, "g_local.tsv"), "w", encoding="utf-8") as f:
        f.write("id\tpart\torigin\tline\tncells\tpassage\tsrc\tquote\tcited\n")
        for r in defs:
            f.write("\t".join(str(x).replace("\t", " ") for x in (r["id"], r["part"], r["origin"], r["line"], r["ncells"],
                                                                   passage(r["src"]), r["src"], r["quote"], r["cited"])) + "\n")
    out = []
    pkeys = {}
    for isn in nums:
        row = isrows[isn]
        c = row["cells"]
        flags = []
        if len(c) != 7:
            flags.append("CELLS=%d" % len(c))
        kind, src, date, quote, label, citing = (c + [""] * 7)[1:7]
        ids = sorted(inv.get(isn, []), key=lambda x: (int(x[2]), x[3] == "C", int(x[-3:])))
        named = [x for x in IDRX.findall(citing)]
        named_first = []
        for x in named:
            if x not in named_first:
                named_first.append(x)
        if set(ids) != set(re.findall(r"\b(AU[1-7]C?-IS-\d{3}) \(AU", citing)):
            flags.append("IDS_MAP=%s/NAMED=%s" % (",".join(ids), ",".join(sorted(set(re.findall(r"\b(AU[1-7]C?-IS-\d{3}) \(AU", citing))))))
        if not ids:
            flags.append("NO_LOCAL_ID")
            out.append([isn, row["line"], row["sec"], "", " ".join(flags), kind, date, label])
            continue
        r0 = byid.get(ids[0], [None])[0]
        if r0 is None:
            flags.append("NO_DEF_" + ids[0])
            out.append([isn, row["line"], row["sec"], ",".join(ids), " ".join(flags), kind, date, label])
            continue
        if unexpand(src) != r0["src"]:
            flags.append("SRC_DIFF")
        if quote != r0["quote"]:
            flags.append("QUOTE_DIFF")
        for lid in ids:
            rr = byid.get(lid, [None])[0]
            if rr is None:
                flags.append("NO_DEF_" + lid)
                continue
            cited = rr["cited"].strip() or "-"
            if cited not in citing and cited.replace("|", "\\|") not in citing:
                flags.append("CITED_MISSING_" + lid)
            if cited == "-":
                flags.append("NO_RECORDS_" + lid)
            if passage(rr["src"]) != passage(r0["src"]):
                flags.append("PASSAGE_DIFF_%s" % lid)
            for o in oth.get(lid, []):
                note = (o["src"] + " " + o["quote"]).strip()
                if len(note) > 400:
                    flags.append("NOTE_CUT_%s@%s:%d(%d>400)" % (lid, o["part"] + ("C" if o["origin"] == "check" else "D"), o["line"], len(note)))
        # parts
        m = re.match(r"parts: ([A-Z0-9, ]+)\.", citing)
        parts_cell = set(m.group(1).replace(" ", "").split(",")) if m else set()
        exp = set(i[:3] for i in ids) | set(p for p in DRAFTS if any(re.search(r"\b%s\b" % re.escape(i), texts[p]) for i in ids))
        if parts_cell != exp:
            flags.append("PARTS=%s/EXP=%s" % (",".join(sorted(parts_cell)), ",".join(sorted(exp))))
        exp_sec = "2.1" if len(exp) > 1 else ("2.%d" % (int(ids[0][2]) + 1) if any(i[3] != "C" for i in ids) else "2.9")
        if row["sec"] != exp_sec:
            flags.append("SEC=%s/EXP=%s" % (row["sec"], exp_sec))
        pk = passage(r0["src"])
        pkeys.setdefault(pk, []).append(isn)
        out.append([isn, row["line"], row["sec"], ",".join(ids), " ".join(flags) or "OK", kind, date, label, pk])
    dups = {k: v for k, v in pkeys.items() if len(v) > 1}
    with open(os.path.join(outdir, "g_auto.tsv"), "w", encoding="utf-8") as f:
        f.write("is\tline\tsec\tids\tflags\tkind\tdate\tlabel\tpassage\n")
        for r in out:
            f.write("\t".join(str(x) for x in r) + "\n")
    print("IS rows with flags other than OK:", sum(1 for r in out if r[4] != "OK"))
    agg = {}
    for r in out:
        for fl in r[4].split():
            k = re.sub(r"[_=].*", "", fl) if not fl.startswith("NO_RECORDS") else "NO_RECORDS"
            k = fl.split("_")[0] + ("_" + fl.split("_")[1] if fl.startswith(("NOTE_CUT", "NO_RECORDS", "CITED_MISSING", "PASSAGE_DIFF", "SRC_DIFF", "QUOTE_DIFF", "NO_DEF")) else "")
            agg[k] = agg.get(k, 0) + 1
    print("flag counts:", agg)
    print("same own passage key in two or more IS rows:", len(dups))
    for k, v in dups.items():
        print("  DUPKEY", ",".join(v), k[:150])


if __name__ == "__main__":
    main()
