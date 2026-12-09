import sys, re, hashlib
sys.path.insert(0, "/home/claude/a10_fieldwork/ASSEMBLY/work")
from parse import parse, DRAFTS
from checks import verdicts, missed, CHECKS
from corr import CORR, SUPERSEDED
OUT = "/home/claude/a10_fieldwork/ASSEMBLY/evidence/"
V = verdicts(); M = missed()
CONFLICT = {}   # id -> note (none at statement level in parts P1-P3, P5 sections 1-5, 7-9)
INSERT = {  # missed id -> heading prefix of the section it belongs to (inserted at the end of that section)
 "P1-M01": "### 1.1", "P1-M05": "### 1.1", "P1-M06": "### 1.4", "P1-M07": "### 1.4", "P1-M04": "### 3.2",
 "P1-M02": "### 4.11", "P1-M03": "### 4.17",
 "P2-M02": "## 5.", "P2-M03": "## 5.", "P2-M04": "## 5.", "P2-M01": "## 6.", "P2-M05": "## 6.", "P2-M07": "## 6.",
 "P2-M06": "## 7.",
 "P3-M05": "### 2.1", "P3-M01": "### 3.2", "P3-M02": "## 6.", "P3-M06": "## 6.", "P3-M03": "## 9.", "P3-M04": "## 13.",
 "P3A-M01": "## 2.",
 "P5-M04": "## 3.", "P5-M05": "## 3.", "P5-M06": "## 3.", "P5-M01": "### 4.2", "P5-M07": "### 4.2",
 "P5-M02": "### 5.2", "P5-M03": "### 5.2",
}
CHECKNAME = {"P1": "A10_P1_CHECK.md", "P2": "A10_P2_CHECK.md", "P3": "A10_P3_CHECK.md", "P5": "A10_P5_CHECK.md"}
def sha(f): return hashlib.sha256(open(f, "rb").read()).hexdigest()

def carry(part, sid, blk, stats):
    listfmt = part != "P2"
    ind = "  " if listfmt else ""
    cp, verdict, note = V[sid]
    vsec = "A2" if part == "P3A" else ("A1" if part == "P3" else "A")
    vline = f"{ind}Check ({cp} CHECK {vsec}): {verdict}" + (f" — {note}" if note else "")
    orig = "\n".join(blk)
    out = []
    if sid in CORR:
        c = CORR[sid]
        if "full" in c:
            new = c["full"]
        else:
            new = orig
            for o, n in c["reps"]:
                assert new.count(o) == 1, (sid, o[:60]); new = new.replace(o, n)
        out.append(new)
        out.append(f"{ind}(corrected at check: {c['ref']})")
        out.append(vline)
        if c.get("table"):
            changed = [l for l in blk if l not in new.split("\n")]
            out.append(f"{ind}Draft wording (the lines changed at check; every other line as above):")
            out += [f"{ind}> {l.strip()}" for l in changed]
        else:
            out.append(f"{ind}Draft wording:")
            out += [f"{ind}> {l.strip()}" for l in blk]
        stats["corrected"].append(sid)
    elif sid in SUPERSEDED:
        out.append(orig); out.append(f"{ind}(superseded by D-49) ({SUPERSEDED[sid]})"); out.append(vline)
        stats["superseded"].append(sid)
    elif sid in CONFLICT:
        out.append(orig); out.append(f"{ind}(CONFLICT — reported to Claude) {CONFLICT[sid]}"); out.append(vline)
        stats["conflict"].append(sid)
    else:
        out.append(orig); out.append(vline); stats["asis"].append(sid)
    return out

def missed_block(mid, listfmt):
    cp, blk = M[mid]
    ind = "  " if listfmt else ""
    lines = list(blk)
    if listfmt and not lines[0].startswith("- "): lines[0] = "- " + lines[0]
    if not listfmt and lines[0].startswith("- "): lines[0] = lines[0][2:]
    lines = [lines[0]] + [(ind + l.strip()) for l in lines[1:]]
    lines.append(f"{ind}(added at check: {cp} CHECK section B)")
    return lines

def body(part, sections=None, stats=None, heading_shift=None):
    """Return body lines for a part. sections: set of top-level section numbers to include (None = all)."""
    items = parse(part)
    listfmt = part != "P2"
    # drop preamble before first '## '
    first = next(i for i, it in enumerate(items) if it[0] == "text" and it[1].startswith("## "))
    items = items[first:]
    out = []; cur_top = None; include = True
    pending = []  # missed ids for the current deepest section
    sec_stack = []
    def flush(upto_level):
        nonlocal out
        while sec_stack and sec_stack[-1][0] >= upto_level:
            lvl, head = sec_stack.pop()
            mids = [m for m in INSERT if m.split("-M")[0] == part and (head.startswith(INSERT[m] + " ") or head == INSERT[m])]
            if mids and include:
                while out and out[-1].strip() == "": out.pop()
                if not listfmt: out.append("")
                for m in sorted(mids):
                    out += missed_block(m, listfmt); stats["added"].append(m)
                    if not listfmt: out.append("")
                out.append("")
    sec_top = [None]
    for it in items:
        if it[0] == "text":
            l = it[1]
            hm = re.match(r'^(#+) ', l)
            if hm:
                lvl = len(hm.group(1)); flush(lvl)
                if lvl == 2:
                    n = re.match(r'^## (\d+)\.', l); sec_top[0] = int(n.group(1)) if n else None
                    include = sections is None or sec_top[0] in sections
                sec_stack.append((lvl, l))
                if include:
                    out.append(("#" * (lvl + (heading_shift or 0))) + l[lvl:] if heading_shift else l)
                continue
            if not include: continue
            if l.startswith("STATUS:") or l.startswith("Draft status:") or l.startswith("Writer draft STATUS"): continue
            out.append(l)
        else:
            if not include: continue
            out += carry(part, it[1], it[2], stats)
    flush(0)
    # collapse runs of blank lines
    res = []
    for l in out:
        if l.strip() == "" and res and res[-1].strip() == "": continue
        res.append(l)
    return res

def newstats(): return {"asis": [], "corrected": [], "superseded": [], "conflict": [], "added": []}

SRC = ("trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written "
       "`970aabf`), read on 09-Dec-2026 from the local read-only clone with Read, grep, `git grep` and sed; every repository-wide "
       "search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json`, none of which was opened. "
       "Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint "
       "was contacted. Project records: algocore_system `main` at `ac941714a5b32bc8b991731e3c9097c69e6ce814` (written `ac94171`), "
       "read only.")
REL = ("the A10 STUDY (`A10_STUDY_2026-12-09.md`); the Decision Register, D-21 (baseline), D-25 (topic document names), D-28 "
       "(topic folder names), D-44 P4 (A09/A10 boundary), D-48 (A10 opening decisions: the inherited handoff list, boundaries B1 "
       "and B2, the working method) and D-49 (proposed: Q1 (b), the post-fill carve-out, the eleven inherited exit-code items, "
       "the STUDY assembly method); the Master System Investigation Index, entries A10, A11 and A12; the Topic Completion "
       "Register, entry A10; Documents 04, 06 (section 4.2), 07 and 08; the approved A01 to A09 RECONCILED TOPIC RECORDS and "
       "AUDITs (cited by ID); the other A10 evidence files (listed in the STUDY, section 13).")

def header(title, purpose, part_desc, stats, extra_rev=""):
    n_asis, n_cor, n_sup, n_con, n_add = (len(stats[k]) for k in ("asis", "corrected", "superseded", "conflict", "added"))
    carried = n_asis + n_cor + n_sup + n_con
    def short(ids):
        return ", ".join(ids)
    rev = (f"First version, 2026-12-09: assembled from {part_desc} of the A10 fieldwork (D-48 helper-pair method; assembly "
           f"under D-49, proposed). The part was written by one read-only helper and checked statement by statement against "
           f"the baseline by a second read-only helper; where the check corrects or adds, the check governs (D-49 assembly "
           f"rule 1). {carried} draft statements are carried with their original IDs and labels, in part order, each followed "
           f"by the check's verdict and note: {n_asis} as written")
    if n_cor: rev += f"; {n_cor} in corrected form, marked \"(corrected at check: <check reference>)\", with the draft wording kept below as \"Draft wording:\" ({short(stats['corrected'])})"
    if n_sup: rev += f"; {n_sup} marked \"(superseded by D-49)\" ({short(stats['superseded'])})"
    if n_con: rev += f"; {n_con} carried unchanged and marked \"(CONFLICT — reported to Claude)\" ({short(stats['conflict'])})"
    rev += "."
    if n_add: rev += f" {n_add} items that the check found missing are carried as statements under their own IDs in the section they belong to, marked \"(added at check)\" ({short(sorted(stats['added']))})."
    rev += f" Total: {carried + n_add} statements. Nothing dropped, merged or renumbered." + extra_rev
    h = [f"# {title}", "",
         "**Status:** DRAFT — evidence for the A10 STUDY, for ChatGPT's review",
         "**Date:** 2026-12-09",
         f"**Revision history:** {rev}",
         f"**Purpose and scope:** {purpose}",
         f"**Source:** {SRC}",
         f"**Related documents:** {REL}", ""]
    return h

def conventions(scope, abbrev, drafts):
    c = ["## 0. Conventions", "",
         "- **Legacy baseline:** `trading-system-prod-snapshot` at commit 970aabf3c78d777d9d34549e021f7c8e756c7bdb (local read-only",
         "  clone). DEAD / REFERENCE ONLY: static reading only; nothing run, imported, tested or installed.",
         "- **Governing:** Decision Register D-48 (handoff list, B1, B2, working method) and D-49 (proposed: Q1 (b), the post-fill",
         "  carve-out of plan section 3a, the eleven items of plan section 3b, the assembly method); D-44 P4; Master System",
         "  Investigation Index entries A10, A11 and A12; the A10 investigation direction, Revision 1; the A10 STUDY part plan,",
         "  Revision 2 (sections 3, 3a and 3b); the approved A01 to A09 RECONCILED TOPIC RECORDS; Document 08 (method).",
         f"- **Scope of this file:** {scope}",
         "- **Boundaries:** A10 = the entry order up to the accepted, working or filled entry order and its handoff. All protective",
         "  stop-loss and target placement, including the first protective orders after an entry fill, is A11's (Q1 (b)); A10",
         "  records the handoff point only, plus the caller-side facts at the seven clamp_exit_into_band / fill-time calc_tgt_price",
         "  calls (plan section 3a). B1: broker/order_monitor.py and its mechanics are A04's; A10 records the entry-side consequences",
         "  of cancelling an unfilled entry. B2: exit work in orders/order_placer.py is A11's, square-off and reconciliation A12's",
         "  (pointers only). A09 owns prices, sizing, risk and capital formulas; A04 the adapter; A03 the database; A01 main.py; A06",
         "  signals/signal_processor.py; A02 configuration definitions (call sites, keys read and code defaults only).",
         "- **Labels:** FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION.",
         "  Line references are file:line at the baseline. Committed value, code-effective value and production-effective value are",
         "  kept apart; production-effective values and runtime behaviour without surviving evidence are UNKNOWN / NOT ESTABLISHED",
         "  (Document 06, section 4.2). Comments, docstrings and names are intent sources, not proof of behaviour.",
         f"- **Abbreviations:** {abbrev}",
         "- **No classification:** statements describe facts; points for the AUDIT are listed separately and carry no ISSUE / MATCH /",
         "  KNOWN DEFECT classification.",
         "- **How the check is shown:** every draft statement is followed by a line \"Check (<part> CHECK <section>): <verdict> — <note>\"",
         "  copied from the checker's verdict table. A corrected statement shows the corrected text, the marker \"(corrected at check:",
         "  <reference>)\", the verdict line and \"Draft wording:\" with the writer's text (for tables and lists, only the changed lines).",
         "  An item the check found missing carries its check ID (Pn-Mnn) and \"(added at check: ...)\".",
         "- **Security:** no credential value, account identifier, personal name other than Rama's, IP address, e-mail address, key",
         "  fingerprint or absolute legacy machine path is written; credential variables by name only (D-07).",
         f"- **Working sources (not kept, D-17):** {drafts}", ""]
    return c

def write(fname, lines):
    txt = "\n".join(lines).rstrip("\n") + "\n"
    open(OUT + fname, "w").write(txt)
    return txt.count("\n")
