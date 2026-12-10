# Drafter's self-check (read-only): quotations verbatim, IDs exist, counts consistent, forbidden content.
# Reads committed files at 0899107 by `git show`; writes only work/selfcheck_out.txt.
import sys, re, json, collections, subprocess
sys.path.insert(0, "/home/claude/a10_fieldwork/STEP9/draft/work")
from lib import *

D = "/home/claude/a10_fieldwork/STEP9/draft/"
TARGETS = {"RECORD": D + "A10_RECONCILED_TOPIC_RECORD_2026-12-10.md",
           "STEP9": D + "A10_STEP9_RECONCILIATION_RESULTS_2026-12-10.txt"}
OUT = D + "work/selfcheck_out.txt"
out = []
def p(*a):
    out.append(" ".join(str(x) for x in a))

# ---------- source corpus ----------
FND = "doc/00_PROJECT_CONTROL/01_PROJECT_FOUNDATION/"
allfiles = subprocess.run(["git", "-C", REPO, "ls-tree", "-r", "--name-only", COMMIT], capture_output=True, check=True).stdout.decode().split("\n")
SRC = {k: load(k) for k in PATHS}
for f in allfiles:
    m = re.match(re.escape(FND) + r"(\d\d)_", f)
    if m: SRC["DOC" + m.group(1)] = show(f)
SRC["A09REC"] = show("doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION/A09_RECONCILED_TOPIC_RECORD_2026-12-08.md")
other = []
for f in allfiles:
    if f.startswith("doc/") and f.endswith((".md", ".txt")) and f not in PATHS.values() and not f.startswith(FND) and "A09_RECONCILED" not in f:
        other.append(show(f))
SRC["OTHER"] = "\n".join(other)
# working inputs (not committed): allowed only for the step-9 file, which cites them
import glob
SRC["BRIEF"] = "\n".join(open(f).read() for f in sorted(glob.glob("/home/claude/a10_fieldwork/STEP9/BRIEF_RTR_*.md")))
SRC["INPUTS"] = "\n".join(open(f).read() for f in sorted(glob.glob("/home/claude/a10_fieldwork/STEP9/inputs/*")))
SRC["TCR@62d3e5e"] = show(PATHS["TCR"], "62d3e5e")
STEP9_ONLY = {"BRIEF", "INPUTS", "TCR@62d3e5e"}

def norm1(s): return re.sub(r"\s+", " ", s)
def norm2(s):
    s = s.replace("\\|", "|").replace("\\*", "*").replace("**", "").replace("`", "")
    s = s.replace("’", "'").replace("‘", "'")
    return re.sub(r"\s+", " ", s)
NS = {k: (v, norm1(v), norm2(v)) for k, v in SRC.items()}

def found_in(frag, key):
    v, n1, n2 = NS[key]
    if frag in v: return 0
    if norm1(frag) in n1: return 1
    if norm2(frag).strip() and norm2(frag) in n2: return 2
    return None

ELL = re.compile(r"\s*(?:\(…\)|\[…\]|\(\.\.\.\)|\[\.\.\.\]|\.\.\.|…)\s*")
def frag_ok(q, key):
    frags = [f for f in ELL.split(q) if f.strip()]
    if not frags: return 0
    lv = 0
    v, n1, n2 = NS[key]
    pos = 0
    for f in frags:
        r = found_in(f, key)
        if r is None: return None
        lv = max(lv, r)
    return lv

CITE = [(r"\bAUDIT\b|\b(?:AE|AS|AL|AX)-M?\d+|\bCD-\d+|\bA10-AP-\d+|\bA10-U-\d+", "AUDIT"),
        (r"\bSTUDY\b", "STUDY"),
        (r"intent[- ]sources|\bIS-\d+|\bIC-\d+|\bRS-\d+", "IS"),
        (r"\bP1\b|\bP1-[SM]\d+", "P1"), (r"\bP2\b|\bP2-[SM]\d+", "P2"),
        (r"\bP3A?\b|\bP3A?-[SM]\d+", "P3"), (r"\bP5\b|\bP5-[SM]\d+", "P5"),
        (r"PRIOR|prior-topic|handoffs? file|140-item", "PRIOR"), (r"\bINV\b|inventory", "INV"),
        (r"(?i:audit findings register)|\bAFR\b|batch(?:es)? \d", "AFR"),
        (r"(?i:open issues register)|\bOIR\b|\bA10-\d\d\b", "OIR"),
        (r"(?i:topic completion register)|\bTCR\b", "TCR"),
        (r"(?i:decision register)|\bDR\b|\bD-\d+", "DR"),
        (r"\b[Bb]rief", "BRIEF"), (r"STEP9/inputs|(?i:method review)|ChatGPT's instruction", "INPUTS"),
        (r"62d3e5e", "TCR@62d3e5e"),
        (r"A09(?:'s)? (?:RECONCILED|record)|A09 record|approved A09", "A09REC")]
def cited_keys(line):
    ks = set()
    for rx, k in CITE:
        if re.search(rx, line): ks.add(k)
    for m in re.finditer(r"Document (\d\d)", line): ks.add("DOC" + m.group(1))
    return ks

SENT = "\x00"
NOTATION = {"[refined: ...]", "STUDY 3.4", "AUDIT 5.3, AE-01", "A10-AP-nn", "A10-U-nn", "P1-Snnn", "P2-Snnn", "P3-Snnn",
            "P3A-Snnn", "P5-Snnn", "Pn-Mnn", "INV-Snn", "IS-", "IC-", "RS-", "CD-n", "A10-nn", "batch n", "##### XX-nn", "(AUDIT line N)", "(Lnnn)"}
def any_found(q, keys):
    return {k: r for k in keys for r in [frag_ok(q, k)] if r is not None}
KEYS = {"STEP9": list(NS), "RECORD": [k for k in NS if k not in STEP9_ONLY]}
def quotes_in_unit(text, ck, allkeys):
    masked = re.sub(r"`[^`]*`", lambda m: m.group(0).replace('"', SENT), text)
    pos = [i for i, c in enumerate(masked) if c == '"']
    res = []; k = 0
    odd = len(pos) % 2 == 1
    def span(a, b): return masked[pos[a] + 1:pos[b]].replace(SENT, '"')
    while k + 1 < len(pos):
        cands = [m for m in range(k + 1, min(k + 8, len(pos)), 2)]
        best = None
        if any_found(span(k, k + 1), ck) or span(k, k + 1) in NOTATION: best = k + 1
        if best is None:
            for m in reversed(cands[1:]):
                if any_found(span(k, m), ck): best = m; break
        if best is None and any_found(span(k, k + 1), allkeys): best = k + 1
        if best is None:
            for m in reversed(cands[1:]):
                if any_found(span(k, m), allkeys): best = m; break
        if best is None: best = k + 1
        res.append(span(k, best)); k = best + 1
    return res, odd

def units(tname, L):
    """Yield (first line number, text, context) units: record lines; step-9 wrapped lines joined."""
    heads = []; prev_para = ""; last_nontable = ""; parent_bullet = ""
    if tname == "RECORD":
        in_code = False
        for i, line in enumerate(L, 1):
            if line.startswith("```"): in_code = not in_code; continue
            if in_code: continue
            if line.startswith("#"): heads = [h for h in heads if h[0] < line.count("#", 0, line.find(" "))] + [(line.count("#", 0, line.find(" ")), line)]
            ctx = " ".join(h[1] for h in heads)
            if line.startswith("|"): ctx += " " + last_nontable
            elif line.startswith("  - "): ctx += " " + prev_para + " " + parent_bullet
            elif line.startswith("- "): ctx += " " + prev_para
            if line.strip() and not line.startswith("|"): last_nontable = line
            if line.startswith("- "): parent_bullet = line
            elif line.strip() and not line.startswith(("|", "  - ")): prev_para = line
            yield i, line, ctx
    else:
        cur = None; start = 0; head = ""
        for i, line in enumerate(L + [""], 1):
            new = (not line.strip()) or line.startswith("- ") or re.match(r"^(C\d+\.|[DR]\d+\.|STATUS:|[A-Z][A-Z' ]+$|P\d\.)", line)
            if new and cur is not None:
                yield start, cur, head
                cur = None
            if not line.strip(): continue
            if re.match(r"^(C\d+\.|[DR]\d+\.|P\d\.)", line): head = line
            if cur is None: cur = line.strip(); start = i
            else: cur += " " + line.strip()

summary = {}
for tname, tpath in TARGETS.items():
    L = open(tpath).read().split("\n")
    cnt = collections.Counter(); fails = []; uncited = []; oddlines = []; notation = []
    for i, text, ctx in units(tname, L):
        ck = cited_keys(text + " " + ctx)
        ck = ck if tname == "STEP9" else ck - STEP9_ONLY
        qs, odd = quotes_in_unit(text, ck, KEYS[tname])
        if odd: oddlines.append(i)
        for q in qs:
            if not q.strip(): continue
            if q in NOTATION: notation.append((i, q)); cnt["notation explained (not a quotation)"] += 1; continue
            hits = any_found(q, KEYS[tname])
            if not hits:
                fails.append((i, q)); cnt["FAIL"] += 1; continue
            inc = [k for k in hits if k in ck]
            if inc:
                cnt["OK in cited source (level %d)" % min(hits[k] for k in inc)] += 1
            else:
                uncited.append((i, q, sorted(hits), sorted(ck))); cnt["found, but not in a source cited in its context"] += 1
    summary[tname] = (cnt, fails, uncited, oddlines)
    p("=" * 70); p("QUOTATIONS:", tname, tpath)
    for k, v in sorted(cnt.items()): p("  ", k, ":", v)
    p("  total quoted spans:", sum(cnt.values()))
    p("  units with an odd number of double quotes:", oddlines)
    for i, q in fails: p("  FAIL line %d: %r" % (i, q[:300]))
    for i, q, h, ck in uncited: p("  UNCITED line %d: %r found in %s; cited in context: %s" % (i, q[:160], h, ck))

# ---------- IDs ----------
A = SRC["AUDIT"]; AL_ = A.split("\n")
recs = audit_records(AL_)
audit_defined = set(recs)
for l in AL_:
    m = re.match(r"^\| ((?:AE|AS|AL|AX)-\d+)[ (]", l)
    if m: audit_defined.add(m.group(1))
oir_entries = json.load(open(D + "work/oir_entries.json"))
def tok_in(t, text): return re.search(r"(?<![A-Za-z0-9-])" + re.escape(t) + r"(?![0-9])", text) is not None
IDRX = re.compile(r"(?<![A-Za-z0-9-])(A10-AP-\d+|A10-U-\d+|A\d\d-\d+|CD-\d+|IC-\d+|IS-\d+|RS-\d+|D-\d+|(?:AE|AS|AL|AX)-M?\d+|P\dA?-[SM]\d+|INV-S\d+)(?![0-9])")
def id_ok(t):
    if re.match(r"^(AE|AS|AL|AX)-\d+$", t): return t in audit_defined, "AUDIT record or table row"
    if re.match(r"^(AE|AS|AL|AX)-M\d+$", t) or t.startswith(("CD-", "A10-AP-", "A10-U-")): return tok_in(t, A), "AUDIT"
    if re.match(r"^A10-\d+$", t): return t in oir_entries, "OIR A10 entry"
    if re.match(r"^A\d\d-\d+$", t): return tok_in(t, SRC["OIR"]) or tok_in(t, SRC["AFR"]), "OIR/AFR"
    if t.startswith(("IC-", "IS-", "RS-")): return tok_in(t, SRC["IS"]), "intent sources"
    if t.startswith("D-"): return re.search(r"^## " + re.escape(t) + r" —", SRC["DR"], re.M) is not None, "Decision Register heading"
    if t.startswith("INV-"): return tok_in(t, SRC["INV"]), "INV"
    m = re.match(r"^P(\d)(A?)-", t)
    if m:
        k = {"1": "P1", "2": "P2", "3": "P3", "5": "P5"}.get(m.group(1))
        if k and tok_in(t, SRC[k]): return True, k
        return tok_in(t, SRC["PRIOR"]), "PRIOR (P5-S054 to P5-S057)"
    return False, "?"
for tname, tpath in TARGETS.items():
    T = open(tpath).read()
    ids = collections.Counter(IDRX.findall(T))
    unused_ok = re.search(r"AE-17 to AE-20 (?:are )?(?:not used|unused)", A) is not None
    bad = [(t, why) for t in sorted(ids) for ok, why in [id_ok(t)] if not ok and not (unused_ok and t in {"AE-17", "AE-18", "AE-19", "AE-20"})]
    named_unused = [t for t in sorted(ids) if t in {"AE-17", "AE-18", "AE-19", "AE-20"}]
    if named_unused: p("  named only as unused (the AUDIT states AE-17 to AE-20 unused: %s):" % unused_ok, named_unused)
    p("=" * 70); p("IDS:", tname, "distinct IDs:", len(ids), "occurrences:", sum(ids.values()), "not found:", len(bad))
    for t, why in bad: p("  NOT FOUND:", t, "(looked in", why + ")")

# ---------- counts ----------
p("=" * 70); p("COUNTS (computed from the committed files)")
res = collections.Counter(); sev = collections.Counter()
for rid, r in recs.items():
    rf = r["fields"].get("Result and classification"); rt = rf[1] if rf else ""
    if rt.startswith("ISSUE"):
        res[("ISSUE", rid[:2])] += 1
        m = re.match(r"ISSUE \((minor|latent)", rt)
        if m: sev[m.group(1)] += 1
    elif rt.startswith("UNKNOWN"): res[("UNKNOWN", rid[:2])] += 1
    else: res[("other", rid[:2])] += 1
match = collections.Counter()
for part, sec in [("AE", "### 5.4"), ("AS", "### 6.4"), ("AL", "### 7.4"), ("AX", "### 8.4")]:
    s, e = section_range(AL_, sec)
    for ln, c in table_rows(AL_, s, e):
        if re.match(r"^(AE|AS|AL|AX)-\d+$", c[0]): match[part] += 1
iss = sum(v for (k, _), v in res.items() if k == "ISSUE"); unk = sum(v for (k, _), v in res.items() if k == "UNKNOWN")
oth = sum(v for (k, _), v in res.items() if k == "other"); mat = sum(match.values())
p("  ISSUE:", iss, dict((pt, v) for (k, pt), v in res.items() if k == "ISSUE"))
p("  UNKNOWN / NOT ESTABLISHED:", unk, "; other record blocks (not counted):", oth)
p("  MATCH rows:", mat, dict(match))
ptr = [c[0] for ln, c in table_rows(AL_, 1, len(AL_)) if re.match(r"^(AE|AS|AL|AX)-\d+ \(a pointer", c[0])]
p("  pointer rows in the match tables (not counted):", len(ptr), ptr)
p("  IDs:", iss + unk + oth + mat + len(ptr), "(ISSUE + UNKNOWN + records observation + MATCH + pointer)")
mi = [rid for rid, r in recs.items() if r["fields"].get("Result and classification", (0, ""))[1].startswith("ISSUE") and re.search(r"\bminor\b", r["fields"]["Result and classification"][1])]
la = [rid for rid, r in recs.items() if r["fields"].get("Result and classification", (0, ""))[1].startswith("ISSUE") and re.search(r"\blatent\b", r["fields"]["Result and classification"][1])]
p("  ISSUE result fields using 'minor':", len(mi), "; using 'latent':", len(la), la)
afr_map = json.load(open(D + "work/afr_map.json")); cons = json.load(open(D + "work/considerations.json"))
a10_oir = sorted(k for k in oir_entries if re.match(r"^A10-\d+$", k))
p("  AFR A10 finding entries:", len(afr_map), "; OIR A10 entries:", len(a10_oir), a10_oir[0], "to", a10_oir[-1], "; considerations:", len(cons))
s14 = SRC["AUDIT"][SRC["AUDIT"].find("\n## 14."):]
s14 = s14[:s14.find("\n## 15.")]
for n in ["204", "94", "40", "47", "24", "14", "21"]:
    p("  AUDIT section 14 contains %s: %s" % (n, re.search(r"\b" + n + r"\b", s14) is not None))
p("  PRIOR contains 140:", re.search(r"\b140\b", SRC["PRIOR"]) is not None)
R = open(TARGETS["RECORD"]).read()
pats = {r"\b(\d+) ISSUE": {"40", "16", "13", "9", "2"}, r"\b(\d+) UNKNOWN": {"5"}, r"\b(\d+) MATCH": {"47", "15", "10", "7"},
        r"\b(\d+) (?:accepted )?considerations": {"41"}, r"\b(\d+) IDs": {"94"}, r"\b(\d+) items\b": None,
        r"\b(\d+) (?:are |carry |with )?(?:\"?minor\"?)": {"14"}, r"\b(\d+) (?:are |carry |with )?(?:\"?latent\"?)": {"21"},
        r"\b(\d+) entries": None, r"\b(\d+) KNOWN DEFECT": None, r"\b(\d+) findings": None}
for rx, allowed in pats.items():
    c = collections.Counter(re.findall(rx, R))
    flag = "" if allowed is None else ("  CHECK: " + str(sorted(set(c) - allowed)) if set(c) - allowed else "  consistent")
    p("  record %-60s %s%s" % (rx, dict(c), flag))
# tables in the record
RL = R.split("\n")
a14 = [l for l in s14.split("\n") if l.startswith("| ")]
sevrows = [l for l in RL if l.startswith("| Part | \"minor\"") or re.match(r"^\| (AE|AS|AL|AX|All) \| (\d+: |0 \||14 \|)", l)]
p("  record severity table rows identical to AUDIT 14 rows:", sum(1 for l in sevrows if l in a14), "of", len(sevrows))
def bullets_in(head_prefix, rx):
    s_, e_ = section_range(RL, head_prefix)
    return [RL[i] for i in range(s_ - 1, e_) if re.match(rx, RL[i])]
p("  record section 18.3 consideration bullets:", len(bullets_in("### 18.3", r"^- \*\*A10-\d+")))
p("  record section 12 lines naming the five UNKNOWN IDs:", sorted(set(re.findall(r"\b(AE-15|AS-13|AS-14|AL-10|AX-03)\b", "\n".join(RL[slice(*[x - (1 if j == 0 else 0) for j, x in enumerate(section_range(RL, "## 12."))])])))))
p("  record section 21 lines naming the five UNKNOWN IDs:", sorted(set(re.findall(r"\b(AE-15|AS-13|AS-14|AL-10|AX-03)\b", "\n".join(RL[slice(*[x - (1 if j == 0 else 0) for j, x in enumerate(section_range(RL, "## 21."))])])))))
def rows_in(head_prefix, idrx):
    s, e = section_range(RL, head_prefix)
    return [c[0] for ln, c in table_rows(RL, s, e) if re.match(idrx, c[0].strip("`*"))]
p("  record section 10 KNOWN DEFECT table rows:", len(rows_in("## 10.", r"^(AE|AS|AL|AX)-\d+")))
p("  record section 18.3 table rows:", len(rows_in("### 18.3", r"^(\d+|(AE|AS|AL|AX)-\d+|A10-\d+)")))
p("  record section 20 table rows:", len(rows_in("## 20.", r"^(A10-\d+|(AE|AS|AL|AX)-\d+)")))
p("  record section 12 table rows:", len(rows_in("## 12.", r"^(AE|AS|AL|AX)-\d+")))
p("  record section 21 table rows:", len(rows_in("## 21.", r"^(AE|AS|AL|AX)-\d+")))
p("  record section 19 table rows:", len(rows_in("## 19.", r"^A10-\d+")))
s20, e20 = section_range(RL, "## 20."); r20 = [c for ln, c in table_rows(RL, s20, e20) if re.match(r"^(A10-\d+|(AE|AS|AL|AX)-\d+)", c[0])]
p("  record section 20 rows naming T3:", sum(1 for c in r20 if "T3" in " ".join(c)), "of", len(r20), "; rows naming T1 or T2:", sum(1 for c in r20 if re.search(r"\bT[12]\b", " ".join(c))))
s19, e19 = section_range(RL, "## 19."); r19 = [c for ln, c in table_rows(RL, s19, e19) if re.match(r"^A10-\d+", c[0])]
p("  record section 19 rows whose status cell says OPEN:", sum(1 for c in r19 if "OPEN" in c[2]), "of", len(r19))

# ---------- forbidden content and rules ----------
p("=" * 70); p("FORBIDDEN CONTENT AND RULES")
for tname, tpath in TARGETS.items():
    T = open(tpath).read()
    chk = {
        "AGREED in part": len(re.findall(r"AGREED in part", T)),
        "STATUS: IN PROGRESS": len(re.findall(r"STATUS: IN PROGRESS", T)),
        "e-mail address": len(re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", T)),
        "IPv4 address": len(re.findall(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", T)),
        "absolute machine path": len(re.findall(r"(?<![\w.])/(?:home|Users|root|opt|srv|var|mnt|etc|usr)/|[A-Za-z]:\\\\", T)),
        "key fingerprint": len(re.findall(r"(?i)\bsha-?256:[A-Za-z0-9+/]{20,}|\b(?:[0-9a-f]{2}:){7,}[0-9a-f]{2}\b", T)),
        "secret-like assignment": len(re.findall(r"(?i)\b(?:api[_-]?key|secret|password|access[_-]?token)\s*[=:]\s*\S{6,}", T)),
        "treatment T1 or T2": len(re.findall(r"\bT[12]\b", T)),
        "emoji": len(re.findall("[\U0001F300-\U0001FAFF☀-➿]", T)),
    }
    p("  " + tname + ": " + "; ".join("%s %d" % kv for kv in chk.items()))
    for m in re.finditer(r"(?<![\w.])/(?:home|Users|root|opt|srv|var|mnt|etc|usr)/\S*", T): p("    path:", m.group(0)[:80])
    for m in re.finditer(r"\bT[12]\b", T): p("    T1/T2 context:", T[max(0, m.start() - 80):m.end() + 40].replace("\n", " "))
# capitalised words found in no source (possible personal names)
corpus_words = set(re.findall(r"[A-Za-z][A-Za-z'-]+", "\n".join(SRC.values())))
for tname, tpath in TARGETS.items():
    T = re.sub(r"`[^`]*`", " ", open(tpath).read())
    caps = sorted(set(w for w in re.findall(r"\b[A-Z][a-z]{2,}\b", T) if w not in corpus_words))
    p("  " + tname + " capitalised words found in no committed source:", caps)
    longticks = sorted(set(m for m in re.findall(r"`([^`]+)`", open(tpath).read()) if len(m.split()) >= 4 and "/" not in m))
    p("  " + tname + " backtick spans of four or more words:", len(longticks))
    for m in longticks: p("    `" + m[:120] + "`")
R = open(TARGETS["RECORD"]).read()
p("  record: 'CARRIED FORWARD — NOT APPROVED; Phase 2 consideration only' occurrences:", R.count("CARRIED FORWARD — NOT APPROVED; Phase 2 consideration only"))
p("  record: 'provisional' near AS-08 (i):", len(re.findall(r"AS-08 \(i\)[^\n]{0,200}provisional|provisional[^\n]{0,200}AS-08 \(i\)", R)))
p("  record: lines naming AE-16 and 'contested':", len(re.findall(r"^[^\n]*AE-16[^\n]*contested[^\n]*$", R, re.M)))
open(OUT, "w").write("\n".join(out) + "\n")
print("\n".join(out))
