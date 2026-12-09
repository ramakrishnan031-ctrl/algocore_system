import sys, json, subprocess; sys.path.insert(0, "/home/claude/a10_fieldwork/ASSEMBLY/work")
import build as B
LEG = "/home/claude/ramakrishnan031-ctrl/trading-system-prod-snapshot"
d = json.load(open("/home/claude/a10_fieldwork/ASSEMBLY/work/inv.json"))
A10 = ["orders/order_placer.py", "orders/order_manager.py", "orders/order_protocol_co.py", "orders/order_protocol_limit.py",
       "orders/entry_engine.py", "orders/full_entry_engine.py"]
rows = []
for p, (_, nbytes, parts) in d["files"].items():
    out = subprocess.run(["git", "-C", LEG, "show", "HEAD:" + p], capture_output=True).stdout
    wc = out.count(b"\n")
    rows.append((p, wc, len(out), parts))
fname = "A10_SOURCE_FILE_INVENTORY_2026-12-09.md"
st = {"asis": [], "corrected": [], "superseded": [], "conflict": [], "added": []}
h = ["# A10 evidence: the legacy source files cited by the A10 STUDY fieldwork", "",
 "**Status:** DRAFT — evidence for the A10 STUDY, for ChatGPT's review",
 "**Date:** 2026-12-09",
 "**Revision history:** First version, 2026-12-09: built at assembly (D-49, proposed) from the file references in the four checked parts "
 "and their checks (P1, P2, P3 with the carve-out addendum, P5): every legacy path cited, resolved against `git ls-tree -r HEAD` of the "
 "baseline clone (a bare file name was resolved only where exactly one tracked file has that name; abbreviations such as OP, SP, OM, "
 "MON, LIM were resolved to the file each part defines), with its line count at the baseline (`git show 970aabf:<path> | wc -l`) and "
 "its size in bytes. No statement of the parts is carried here (this file holds INV entries only).",
 "**Purpose and scope:** Identifies the legacy files the A10 STUDY cites, which A10 parts cite each, and which are the A10 paths of the "
 "Master System Investigation Index (entry A10). Files cited only as intent sources (docs/, config/expected_managers.yaml, AGENTS.md) "
 "are legacy documents, not instructions. Project records of algocore_system cited by the parts are not legacy files and are not listed.",
 f"**Source:** {B.SRC}",
 f"**Related documents:** {B.REL}", "",
 "## 0. Conventions", "",
 "- Line counts are `wc -l` of the file content at commit 970aabf (newline count); bytes are the blob size. Parts: P1, P2, P3, P3A (the",
 "  carve-out addendum, evidence file 3 section 14), P5 (evidence files 4 and 5); a part counts as citing a file if its draft or its check",
 "  names the file (in full, by unique bare name, or by the part's own abbreviation).",
 "- Every repository-wide listing excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json`; none was opened.",
 "- Labels: every INV entry is FACT (static listing); nothing was run, imported or tested.", "",
 "## 1. The A10 paths of the index (entry A10)", "",
 f"- **INV-S01** | FACT | The six A10 paths named by the Master System Investigation Index, entry A10, all present at the baseline:", "",
 "| Path | Lines | Bytes | Parts citing |", "|---|---|---|---|"]
for p in A10:
    r = next(x for x in rows if x[0] == p); h.append(f"| `{p}` | {r[1]} | {r[2]} | {', '.join(r[3])} |")
h += ["", "## 2. Every other legacy file cited", "",
      f"- **INV-S02** | FACT | {len(rows) - len(A10)} further legacy files are cited by the parts (call sites, interfaces, configuration, "
      "schema, tests read as evidence, and intent sources):", "", "| Path | Lines | Bytes | Parts citing |", "|---|---|---|---|"]
for p, wc, nb, parts in rows:
    if p in A10: continue
    h.append(f"| `{p}` | {wc} | {nb} | {', '.join(parts)} |")
h += ["", f"- **INV-S03** | FACT | Total: {len(rows)} legacy files ({len(A10)} A10 paths + {len(rows) - len(A10)} others).",
      "- **INV-S04** | FACT | References not resolved to one tracked file: the bare name `locked_decisions.yaml` (P2, P5) matches two tracked "
      "files, `docs/locked_decisions.yaml` and `docs/web_claude/00_source_documents/locked_decisions.yaml`; the parts' line-cited references "
      "name `docs/locked_decisions.yaml` (listed above). `data_store/mis_blocklist.json` (P1) is not a tracked file at the baseline (a "
      "runtime data path named in the code; nothing to count). The glob `config/strategies/*.yaml` (P1, P2: 16 files) is cited as a set; "
      "only the strategy files named individually are listed.", ""]
n = B.write(fname, h); print(fname, n, len(rows))
