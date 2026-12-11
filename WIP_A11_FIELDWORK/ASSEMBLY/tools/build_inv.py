"""Build the body of evidence/A11_SOURCE_FILE_INVENTORY_2026-12-12.md (sections 1 to 6) from the assembled
evidence files, the ledger (Revision 3, table L3), the plan (annex 1) and the index. Read-only on the clone
(git ls-tree / git show of 970aabf). Writes only tools/blocks/inv_body.md and tools/blocks/inv_data.txt.
Usage: build_inv.py
"""
import os
import re
import subprocess
import sys
from collections import OrderedDict, defaultdict

A = "/home/user/a11_fieldwork/ASSEMBLY"
EV = A + "/evidence"
CLONE = "/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot"
INDEX = ("/home/user/algocore_system/doc/01_PRE_PHASE/04_MASTER_SYSTEM_INVESTIGATION_INDEX/"
         "MASTER_SYSTEM_INVESTIGATION_INDEX_2026-11-04.md")
LEDGER = "/home/user/a11_fieldwork/inputs/A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt"
PLAN = "/home/user/a11_fieldwork/inputs/A11_OPENING_CHECKPOINT_AND_STUDY_PART_PLAN_REV1_2026-12-11.txt"
BASE = "970aabf"

PARTS = OrderedDict([
    ("P1", "A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md"),
    ("P2", "A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md"),
    ("P3", "A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md"),
    ("P4", "A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md"),
    ("P5", "A11_CNC_GTT_PROTECTION_2026-12-12.md"),
    ("P6", "A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md"),
    ("P7", "A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md"),
])
STUDY_SEC = {"P1": 3, "P2": 4, "P3": 5, "P4": 6, "P5": 7, "P6": 8}
P7MAP = {1: "9.1", 2: "9.2", 3: "9.3", 4: "9.4", 5: "9.5", 6: "9.6", 7: "10", 8: "11", 9: "12", 10: "13",
         11: "9.7", 12: "14", 13: "15", 15: "19"}

COMMON = {"OP": "orders/order_placer.py", "OM": "orders/order_manager.py", "FEE": "orders/full_entry_engine.py",
          "LIM": "orders/order_protocol_limit.py", "CO": "orders/order_protocol_co.py",
          "STM": "orders/smart_tgt_manager.py", "BEM": "orders/breakeven_manager.py",
          "SBM": "orders/sl_breach_monitor.py", "SEM": "orders/structure_exit_manager.py",
          "TRM": "orders/tgt_retry_manager.py", "SR": "orders/slippage_recorder.py", "ST": "orders/shadow_tracker.py",
          "CG": "orders/cnc_gtt.py", "CGM": "orders/cnc_gtt_monitor.py", "ORC": "orders/order_reconciler.py",
          "ZA": "broker/zerodha_adapter.py", "MON": "broker/order_monitor.py", "EV": "core/events.py",
          "SS": "core/state_store.py", "SYS": "config/system_config.yaml", "CL": "core/config_loader.py",
          "PM": "orders/price_math.py", "KS": "capital/kill_switch.py", "LF": "data/live_feed.py",
          "MW": "core/market_windows.py", "SP": "signals/signal_processor.py", "eod": "orders/eod_squareoff.py"}
PART_ABBR = {p: dict(COMMON) for p in PARTS}
PART_ABBR["P4"]["CS"] = "data/candle_store.py"
SENSITIVE = re.compile(r"(^|/)(accounts\.csv|\.env[^/]*|[^/]*\.local\.yaml|[^/]*token[^/]*\.json)$")


def git(*args):
    return subprocess.run(["git", "-C", CLONE] + list(args), capture_output=True, check=True).stdout


tracked = git("ls-tree", "-r", "--name-only", BASE).decode().split("\n")
tracked = [t for t in tracked if t]
tracked_set = set(tracked)
by_base = defaultdict(list)
for t in tracked:
    by_base[os.path.basename(t)].append(t)


def counts(path):
    if SENSITIVE.search(path):
        return None, None
    blob = git("show", "%s:%s" % (BASE, path))
    return blob.count(b"\n"), len(blob)


# ---------------- statements of each evidence file ----------------
SID = re.compile(r"^- (P\d-[SM]\d{2,3})\b")
HEADS = [("SmartTgtManager", "orders/smart_tgt_manager.py"), ("STM", "orders/smart_tgt_manager.py"),
         ("BreakevenManager", "orders/breakeven_manager.py"), ("SlBreachMonitor", "orders/sl_breach_monitor.py"),
         ("TGTRetryManager", "orders/tgt_retry_manager.py"), ("TGT retry manager", "orders/tgt_retry_manager.py"),
         ("StructureExitManager", "orders/structure_exit_manager.py"), ("structure exit manager", "orders/structure_exit_manager.py"),
         ("CncGttPlacer", "orders/cnc_gtt.py"), ("placer", "orders/cnc_gtt.py"),
         ("CncGttMonitor", "orders/cnc_gtt_monitor.py"), ("monitor", "orders/cnc_gtt_monitor.py"),
         ("slippage recorder", "orders/slippage_recorder.py"), ("shadow tracker", "orders/shadow_tracker.py")]


def headfile(h):
    found = [f for (k, f) in HEADS if k in h]
    found = list(dict.fromkeys(found))
    return found[0] if len(found) == 1 else None


def statements(part):
    """Return OrderedDict id -> (final text, ev section) for one evidence file."""
    lines = open(os.path.join(EV, PARTS[part]), encoding="utf-8").read().split("\n")
    out = OrderedDict()
    cur = None
    buf = []
    sec = ""
    stop = False

    def flush():
        if cur:
            out[cur] = (" ".join(buf), cursec, curfile)
    curfile = None

    cursec = ""
    ctx = {}
    curctx = None
    for l in lines:
        m = re.match(r"^(#{2,4}) (\d+(?:\.\d+)*)\.? (.*)$", l)
        if m:
            flush(); cur = None; buf = []
            sec = m.group(2)
            f = headfile(m.group(3))
            if len(m.group(1)) == 2:
                ctx = {"top": f}
                curctx = f
            else:
                curctx = f or ctx.get("top")
            continue
        m = SID.match(l)
        if m:
            flush(); cur = m.group(1); buf = [l]; cursec = sec; stop = False; curfile = curctx
            continue
        if cur is None:
            continue
        s = l.strip()
        if s.startswith(("Check (", "Draft wording", "Check wording", "Resolution (", "> ", "(corrected at",
                         "(added at check", "(binding correction")):
            stop = True
        if l.startswith("- ") and not SID.match(l) and not l.startswith("  "):
            # a non-statement top-level list item ends the statement text
            stop = True
        if not stop:
            buf.append(l)
    flush()
    return out


STMT = {p: statements(p) for p in PARTS}


def study_sec(part, sec):
    top = int(sec.split(".")[0]) if sec else 0
    if part == "P7":
        if top == 14:
            return "17" if sec.startswith("14.1") else "18"
        return P7MAP.get(top, "9")
    rest = sec.split(".")
    return "%d.%s" % (STUDY_SEC[part], rest[0]) if sec else str(STUDY_SEC[part])


# ---------------- cited legacy files ----------------
PATHRE = re.compile(r"(?<![\w/.-])((?:[A-Za-z0-9_][A-Za-z0-9_.-]*/)*[A-Za-z0-9_][A-Za-z0-9_.-]*\."
                    r"(?:py|yaml|yml|sql|sh|js|html|md|txt|csv|json|bat|ps1|service|cron|toml|ini|cfg))(?![\w])")
WORKSPACE = ("P1/", "P2/", "P3/", "P4/", "P5/", "P6/", "P7/", "inputs/", "ASSEMBLY/", "briefs/", "tools/")
cited = defaultdict(set)      # tracked path -> parts
unresolved = defaultdict(set)  # name -> parts
for p in PARTS:
    text = open(os.path.join(EV, PARTS[p]), encoding="utf-8").read()
    text = re.sub(r"/\n\s+(?:> )?", "/", text)
    for ab, path in PART_ABBR[p].items():
        if ab == "eod":
            if re.search(r"\beod L\d", text):
                cited[path].add(p)
            continue
        if re.search(r"(?<![\w-])%s(?= L\d|\b `| `|'s|\))" % re.escape(ab), text):
            cited[path].add(p)
    for m in PATHRE.finditer(text):
        name = m.group(1)
        if name.startswith(WORKSPACE) or name.startswith(("A11_", "A10_", "BRIEF", "MASTER_", "R8_", "doc/")):
            continue
        if re.match(r"^A\d\d_", os.path.basename(name)):
            continue
        if name in tracked_set:
            cited[name].add(p)
        elif "/" not in name and len(by_base.get(name, [])) == 1:
            cited[by_base[name][0]].add(p)
        else:
            cands = [t for t in tracked if t.endswith("/" + name)]
            if len(cands) == 1:
                cited[cands[0]].add(p)
            else:
                unresolved[name].add(p)

# ---------------- index owners ----------------
idx = open(INDEX, encoding="utf-8").read().split("\n")
owner_exact = {}
owner_dir = {}
topic = None
for i, l in enumerate(idx, 1):
    m = re.match(r"^### (A\d\d) ", l)
    if m:
        topic = m.group(1)
    if l.startswith("- **Paths:**") and topic:
        toks = re.findall(r"`([^`]+)`", l)
        lastdir = None
        for t in toks:
            if t.endswith("/"):
                owner_dir.setdefault(t, (topic, i)); lastdir = t
            elif "/" in t:
                owner_exact.setdefault(t, (topic, i))
            elif lastdir and t.endswith(".py"):
                owner_exact.setdefault(lastdir + t, (topic, i))
            elif t in ("main.py", "requirements.txt", "requirements-dev.txt", "run_tests.py", "DEPLOYMENT.md"):
                owner_exact.setdefault(t, (topic, i))
    m = re.match(r"^\| (A\d\d) \| `([^`]+)` \|", l)
    if m:
        owner_exact["scripts/" + m.group(2)] = (m.group(1), i)
# explicit carve-outs stated in the Paths lines
owner_exact.setdefault("config/cron_registry.yaml", ("A16", None))


LEGACY_DOCS = ("README.md", "PATHS.md", "UNPUSHED_LEDGER.md", "AGENTS.md", "GEMINI.md", "tasks/lessons.md")
RULE11 = next(i for i, l in enumerate(idx, 1) if l.startswith("11. The legacy project's own documents"))


def owner(path):
    if path.startswith("docs/") or path in LEGACY_DOCS:
        return ("none: a legacy document, a cross-cutting historical source (index rule 11)", RULE11)
    if path in owner_exact:
        return owner_exact[path]
    best = None
    for d, v in owner_dir.items():
        if path.startswith(d) and (best is None or len(d) > len(best[0])):
            best = (d, v)
    return best[1] if best else None


A11_PATHS = ["orders/smart_tgt_manager.py", "orders/breakeven_manager.py", "orders/sl_breach_monitor.py",
             "orders/structure_exit_manager.py", "orders/tgt_retry_manager.py", "orders/slippage_recorder.py",
             "orders/shadow_tracker.py", "orders/cnc_gtt.py", "orders/cnc_gtt_monitor.py"]
A11_IDX_LINE = next(i for i, l in enumerate(idx, 1) if l.startswith("- **Paths:** `orders/smart_tgt_manager.py`"))

out = []
w = out.append
w("## 1. The nine A11 paths of the index (entry A11)")
w("")
w("- **INV-S01** | FACT | The nine paths named by the Master System Investigation Index, entry A11 (index L%d), all "
  "present at the baseline:" % A11_IDX_LINE)
w("")
w("| Path | Lines | Bytes | Part studying it (plan annex 1) | Parts citing |")
w("|---|---|---|---|---|")
FILEPART = {"orders/smart_tgt_manager.py": "P3", "orders/breakeven_manager.py": "P3",
            "orders/sl_breach_monitor.py": "P3", "orders/structure_exit_manager.py": "P4",
            "orders/tgt_retry_manager.py": "P2", "orders/slippage_recorder.py": "P6",
            "orders/shadow_tracker.py": "P6", "orders/cnc_gtt.py": "P5", "orders/cnc_gtt_monitor.py": "P5"}
tot_l = tot_b = 0
for pth in A11_PATHS:
    n, b = counts(pth)
    tot_l += n; tot_b += b
    w("| `%s` | %d | %d | %s | %s |" % (pth, n, b, FILEPART[pth], ", ".join(sorted(cited.get(pth, [])))))
w("")
w("- **INV-S02** | FACT | Total of the nine A11 paths: %d lines (the plan's annex 1 gives 4,886) and %d bytes." %
  (tot_l, tot_b))
w("")

# ---------------- FH rows ----------------
led = open(LEDGER, encoding="utf-8").read().split("\n")
s4 = next(i for i, l in enumerate(led) if l.startswith("4. TABLE L3"))
s5 = next(i for i, l in enumerate(led) if l.startswith("5. TABLE L4"))
rows = OrderedDict()
cur = None
hdr = next(l for l in led[s4:s5] if l.startswith("Row ") and "A10 source" in l)
c_code = hdr.index("Code"); c_src = hdr.index("A10 source"); c_part = hdr.index("Part")
for l in led[s4:s5]:
    m = re.match(r"^(FH-\d\d)\s{2,}", l)
    if m:
        cur = m.group(1); rows[cur] = [[], [], []]
    elif not l.strip() or l.startswith(("Size", "=")):
        cur = None
        continue
    elif not l.startswith("       "):
        cur = None
        continue
    if cur:
        for k, (a_, b_) in enumerate(((c_code, c_src), (c_src, c_part), (c_part, None))):
            seg = l[a_:b_].strip() if b_ else l[a_:].strip()
            if seg:
                rows[cur][k].append(seg)


def split_row(parts_):
    return " | ".join(" ".join(x) for x in parts_)


w("## 2. The protective and exit code in A10's files (D-52 D1; ledger table L3, Revision 3)")
w("")
w("- **INV-S03** | FACT | Ledger table L3 rows FH-01 to FH-35 are studied by A11 and FH-36 to FH-38 are cited only; the "
  "files stay A10's (FH-36 and FH-38 also name A09's helpers). Each row's code and line ranges are copied from ledger "
  "Revision 3, section 4 (row text, A10 source and part as the ledger gives them; double spaces separate the ledger's "
  "columns):")
w("")
w("| Row | Code (lines), as in the ledger | A10 source | Part |")
w("|---|---|---|---|")
for k, v in rows.items():
    w("| %s | %s |" % (k, " | ".join(" ".join(x).replace("|", "/").replace("clamp_exit_into_ band", "clamp_exit_into_band")
                                     .replace("SmartTgtManager ._modify", "SmartTgtManager._modify") for x in v)))
w("")

# ---------------- other cited files ----------------
others = sorted(p for p in cited if p not in A11_PATHS)
w("## 3. Every other legacy file cited")
w("")
w("- **INV-S04** | FACT | %d further tracked legacy files are cited by the seven evidence files (in full, by unique "
  "bare name or by the part's abbreviation), each with its owner from the Master System Investigation Index (the "
  "topic's Paths line or the Appendix A row, with the index line):" % len(others))
w("")
w("| Path | Lines | Bytes | Owner (index line) | Parts citing |")
w("|---|---|---|---|---|")
noowner = []
for pth in others:
    n, b = counts(pth)
    o = owner(pth)
    if o:
        os_ = "%s (index L%s)" % (o[0], o[1]) if o[1] else "%s (index, A16 Paths line)" % o[0]
        if o[0].startswith("none"):
            noowner.append(pth)
    else:
        os_ = "none named by the index"
        noowner.append(pth)
    if n is None:
        w("| `%s` | not opened (D-07) | not opened (D-07) | %s | %s |" % (pth, os_, ", ".join(sorted(cited[pth]))))
    else:
        w("| `%s` | %d | %d | %s | %s |" % (pth, n, b, os_, ", ".join(sorted(cited[pth]))))
w("")
w("- **INV-S05** | FACT | Total: %d legacy files (9 A11 paths + %d others). Files for which the index names no owning topic "
  "(legacy documents, index rule 11): %s." % (9 + len(others), len(others), ", ".join("`%s`" % x for x in noowner) if noowner else "none"))
w("")
w("- **INV-S06** | FACT | Names in the evidence files that do not resolve to exactly one tracked file at the baseline "
  "(listed as written, with the parts that write them):")
w("")
for name in sorted(unresolved):
    c = [t for t in tracked if t.endswith("/" + name) or t == name]
    full = [t for t in c if t in cited]
    note = {"orders/order_monitor.py": "; written only where EV-P6 records that the draft's abbreviation line is not carried (Round 6 record, section 5)",
            "reports/daily_review.py": "; quoted inside a code comment as a retired file (EV-P6)"}.get(name, "")
    w("  - `%s` (%s): %s%s%s" % (name, ", ".join(sorted(unresolved[name])),
                              ("matches %d tracked files" % len(c)) if c else "no tracked file of that path",
                              ("; the same parts also cite `%s` in full" % full[0]) if len(full) == 1 else "", note))
w("")

# ---------------- coverage matrix A ----------------
plan = open(PLAN, encoding="utf-8").read().split("\n")
a1 = next(i for i, l in enumerate(plan) if l.startswith("ANNEX 1"))
a2 = next(i for i, l in enumerate(plan) if l.startswith("ANNEX 2"))
funcs = []
curfile = None
curpart = None
for l in plan[a1:a2]:
    m = re.match(r"^(orders/\S+\.py) — .* — (P\d)$", l)
    if m:
        curfile, curpart = m.group(1), m.group(2)
        continue
    if curfile and l.startswith("   "):
        for item in l.strip().rstrip(";").split(";"):
            item = item.strip()
            if not item or item.startswith("class "):
                continue
            mm = re.match(r"^([\w.]+) L(\d+)-(\d+)$", item)
            if mm:
                funcs.append((curfile, curpart, mm.group(1), int(mm.group(2)), int(mm.group(3))))
ABBR_OF = {v: k for k, v in COMMON.items() if v.startswith("orders/") and k not in ("eod",)}
names = defaultdict(int)
for f in funcs:
    names[f[2].split(".")[-1]] += 1


def lrefs(text, part, start=None):
    """Yield (file, a, b) line references in a statement text."""
    ab = PART_ABBR[part]
    toks = re.finditer(r"(?<![\w/-])(%s|(?:[a-z_]+/)+[a-z_0-9]+\.py)(?![\w])|L(\d+)(?:-(\d+))?" %
                       "|".join(sorted((re.escape(k) for k in ab if k != "eod"), key=len, reverse=True)), text)
    cur = start
    for m in toks:
        if m.group(1):
            g = m.group(1)
            cur = ab.get(g, g)
        elif cur:
            a = int(m.group(2)); b = int(m.group(3) or m.group(2))
            yield cur, a, b


cover = []
for f in funcs:
    fpath, fpart, qn, a, b = f
    short = qn.split(".")[-1]
    hits = OrderedDict()
    search_parts = [fpart, "P7"] if fpart != "P7" else ["P7"]
    for p in search_parts:
        for sid, (txt, sec, cf) in STMT[p].items():
            ok = False
            if qn in txt:
                ok = True
            elif names[short] == 1 and short not in ("__init__",) and re.search(r"(?<![\w.])`?%s`?(?![\w])" %
                                                                                re.escape(short), txt):
                ok = True
            elif cf == fpath and re.search(r"(?<![\w.])(?:`%s`|%s\()" % (re.escape(short), re.escape(short)), txt):
                ok = True
            else:
                for (fl, x, y) in lrefs(txt, p, cf):
                    if fl == fpath and x <= b and y >= a:
                        ok = True
                        break
            if ok:
                hits[sid] = study_sec(p, sec)
    cover.append((f, hits))

w("## 4. Coverage matrix A: the 140 functions and methods of plan annex 1")
w("")
w("- **INV-S07** | FACT | Each function or method of the nine A11 files (plan annex 1; classes are listed there for "
  "orientation and are not counted), with the part that studies it, the statements of that part and of P7 that "
  "study it (a statement counts if it names the function, or cites a line inside its range in its file), and the "
  "STUDY sections that summarise those statements:")
w("")
w("| # | File | Function or method (lines) | Part | Statements | STUDY sections |")
w("|---|---|---|---|---|---|")
nc = []
for n_, (f, hits) in enumerate(cover, 1):
    fpath, fpart, qn, a, b = f
    if hits:
        sts = ", ".join(hits.keys())
        secs = ", ".join(sorted(set(hits.values()), key=lambda s: [int(x) for x in s.split(".")]))
    else:
        sts = "(NOT COVERED — reported to Claude)"
        secs = "—"
        nc.append("%s %s" % (fpath, qn))
    w("| %d | %s | `%s` (L%d-%d) | %s | %s | %s |" % (n_, ABBR_OF.get(fpath, fpath), qn, a, b, fpart, sts, secs))
w("")
w("- **INV-S08** | FACT | Functions counted: %d. Covered by at least one statement: %d. Not covered: %d%s." %
  (len(cover), len(cover) - len(nc), len(nc), (" (" + "; ".join(nc) + ")") if nc else ""))
w("")

# ---------------- coverage matrix B ----------------
w("## 5. Coverage matrix B: ledger table L3 rows FH-01 to FH-38")
w("")
w("- **INV-S09** | FACT | Each L3 row with its part (ledger Revision 3; plan annex 2), the statements that cite it by "
  "its row ID, and the STUDY sections:")
w("")
w("| Row | Part (ledger Revision 3) | Statements citing the row | STUDY sections |")
w("|---|---|---|---|")
fhnc = []
FHABBR = {"OP": "orders/order_placer.py", "OM": "orders/order_manager.py", "FEE": "orders/full_entry_engine.py",
          "CO": "orders/order_protocol_co.py", "LIM": "orders/order_protocol_limit.py", "PM": "orders/price_math.py"}
for k, v in rows.items():
    code = " ".join(v[0]); partcol = " ".join(v[2])
    rparts = sorted(set(re.findall(r"P\d", partcol))) or list(PARTS)
    fnames = set(re.findall(r"(?:OP|OM|FEE|CO|LIM|PM)\.(\w+)", code))
    fnames |= set(re.findall(r"\b(_?[a-z]+_[a-z_]+) (?:OP|OM|FEE|CO|LIM|PM):", code))
    fnames = set(f for f in fnames if "_" in f.strip("_") or f.startswith("_"))
    rngs = [(FHABBR[a_], int(x), int(y or x)) for a_, x, y in re.findall(r"(OP|OM|FEE|CO|LIM|PM):(\d+)(?:-(\d+))?", code)]
    hits = OrderedDict()
    for p in PARTS:
        for sid, (txt, sec, cf) in STMT[p].items():
            ok = bool(re.search(r"\b%s\b" % k, txt))
            if not ok and p in rparts:
                for fn in fnames:
                    if re.search(r"(?<![\w])%s(?![\w])" % re.escape(fn), txt):
                        ok = True; break
                if not ok and not fnames:
                    for (fl, x, y) in lrefs(txt, p, cf):
                        if any(fl == f2 and x <= b2 and y >= a2 for (f2, a2, b2) in rngs):
                            ok = True; break
            if ok:
                hits[sid] = study_sec(p, sec)
    if hits:
        sts = ", ".join(hits.keys())
        secs = ", ".join(sorted(set(hits.values()), key=lambda s: [int(x) for x in s.split(".")]))
    else:
        sts = "(NOT COVERED — reported to Claude)"; secs = "—"; fhnc.append(k)
    w("| %s | %s | %s | %s |" % (k, partcol.replace("|", "/").replace("SmartTgtManager ._modify", "SmartTgtManager._modify"), sts, secs))
w("")
w("- **INV-S10** | FACT | Rows: %d. Cited by at least one statement: %d. Not cited by ID: %s." %
  (len(rows), len(rows) - len(fhnc), ", ".join(fhnc) if fhnc else "none"))
w("")
open(A + "/tools/blocks/inv_body.md", "w", encoding="utf-8").write("\n".join(out))
with open(A + "/tools/blocks/inv_data.txt", "w", encoding="utf-8") as fh:
    fh.write("others %d\nunresolved %d\nnot covered %s\nfh not cited %s\nnoowner %s\n" %
             (len(others), len(unresolved), nc, fhnc, noowner))
    for p in PARTS:
        fh.write("%s statements parsed %d\n" % (p, len(STMT[p])))
print(open(A + "/tools/blocks/inv_data.txt").read())
