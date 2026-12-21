#!/usr/bin/env python3
"""V09 (check R9): security and the identifier scan of the drafting helper's files, and the common brief's rule on
commit IDs and SHA-256 values (written in full, 40 or 64 lower-case hex, or as their first 8 characters).

Own code (patterns written from the common brief, section 5; the tools' scanner is not run or copied). Inputs: every
file under draft/ (read only), REPO (git rev-parse, read only), the pin lists. Output: check/raw/V09_security.txt.
A. identifier patterns in every draft/ file (work/cache/ reported apart: copies of committed files);
B. every commit ID or SHA-256 value in the record, draft/START_LOG.md and draft/DRAFTER_SELF_CHECK_2026-12-20.txt
   written with a length other than 8, 40 or 64: file, line, token, kind, and whether it stands inside text quoted
   from a committed file (a quotation found in a committed file, or a table cell under a header that says "as
   written").
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402
import v04_citations as V4  # noqa: E402

OUT = []


def out(s=""):
    OUT.append(lib.safe(s))


PATS = [
    ("e-mail", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("IPv4", re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")),
    ("account-like ID", re.compile(r"(?<![A-Za-z0-9_\-./])[A-Z]{2,3}[0-9]{3,4}(?![A-Za-z0-9_\-])")),
    # the literal forms are assembled from parts, so that this file itself holds none of them
    ("key fingerprint", re.compile(r"\b(?:[0-9a-fA-F]{2}:){7,}[0-9a-fA-F]{2}\b|" + "S" + "HA" + "256" +
                                   r"[:][A-Za-z0-9+/]{20,}")),
    ("absolute machine path", re.compile("/" + "home/(?!user/a11_step10)[a-z][a-z0-9_-]*/|/" + "ro" + "ot/|/" +
                                         "Us" + "ers/[A-Za-z]|" + r"\b[A-Za-z][:][\\]")),
    ("secret assignment", re.compile(r"\b[A-Z0-9_]*(?:KEY|SECRET|TOKEN|PASSWORD|PASSWD)[A-Z0-9_]*\s*[=:]\s*['\"]?"
                                     r"[A-Za-z0-9/+_\-]{8,}")),
    ("long token", re.compile(r"\b[A-Za-z0-9]{32,}\b")),
]
HEXOK = re.compile(r"^(?:[0-9a-f]{40}|[0-9a-f]{64})$")


def main():
    out("V09 SECURITY AND THE IDENTIFIER RULES - check R9 (step10-checker, own scripts)")
    out("")
    out("A. IDENTIFIER PATTERNS IN EVERY FILE UNDER draft/ (pattern, file, line, token cut to 8 characters)")
    n_files = 0
    finds = []
    cache_finds = 0
    for root, dirs, files in os.walk(lib.DRAFT):
        dirs.sort()
        for fn in sorted(files):
            p = os.path.join(root, fn)
            rel = os.path.relpath(p, lib.DRAFT)
            n_files += 1
            try:
                with open(p, encoding="utf-8") as f:
                    lines_ = f.read().split("\n")
            except UnicodeDecodeError:
                finds.append(("binary", rel, 0, "-"))
                continue
            for i, x in enumerate(lines_, 1):
                for name, rx in PATS:
                    for m in rx.finditer(x):
                        tok = m.group(0)
                        if name == "long token" and HEXOK.match(tok):
                            continue
                        if rel.startswith("work/cache/"):
                            cache_finds += 1
                            continue
                        finds.append((name, rel, i, tok[:8]))
    out("A files read: %d; findings outside work/cache/: %d; findings inside work/cache/ (copies of committed files, "
        "not the drafting helper's text): %d" % (n_files, len(finds), cache_finds))
    for f in finds:
        out("A-\t%s\t%s\t%d\t%s" % f)
    out("")
    # B ---------------------------------------------------------------------------------------------------------
    out("B. COMMIT IDs AND SHA-256 VALUES WRITTEN WITH A LENGTH OTHER THAN 8, 40 OR 64")
    shas = {}
    for p, (sha, _, _) in lib.pins().items():
        shas[sha] = os.path.basename(p)
    for rel in ("PROVENANCE_PINS.tsv", os.path.join("checker", "DRAFTER_OUTPUT_PINS.tsv")):
        with open(os.path.join(lib.ROOT, "inputs", rel), encoding="utf-8") as f:
            for x in f:
                for h in re.findall(r"\b[0-9a-f]{64}\b", x):
                    shas.setdefault(h, x.split("\t")[0][:60])
    commit_cache = {}

    def kind(tok):
        if tok in commit_cache:
            return commit_cache[tok]
        k = None
        if len(tok) >= 7 and len(tok) <= 40:
            try:
                full = lib.git("rev-parse", "--verify", "--quiet", tok + "^{commit}").decode().strip()
            except RuntimeError:
                full = ""
            if full:
                k = "commit"
        if k is None and "970aabf3c78d777d9d34549e021f7c8e756c7bdb".startswith(tok):
            k = "commit (the legacy baseline, not in REPO)"
        if k is None and any(h.startswith(tok) for h in shas):
            k = "SHA-256 prefix"
        commit_cache[tok] = k
        return k

    committed = sorted(lib.name_map().keys())
    files = [("record", lib.RECORD), ("draft/START_LOG.md", os.path.join(lib.DRAFT, "START_LOG.md")),
             ("draft/DRAFTER_SELF_CHECK_2026-12-20.txt", os.path.join(lib.DRAFT, "DRAFTER_SELF_CHECK_2026-12-20.txt"))]
    summary = {}
    for label, path in files:
        with open(path, encoding="utf-8") as f:
            L = f.read().split("\n")
        tabs = lib.tables(L)
        cellhdr = {}
        for t in tabs:
            for ln, c in t["rows"]:
                cellhdr[ln] = (t["header"], c)
        places = []
        for i, x in enumerate(L, 1):
            for m in re.finditer(r"(?<![0-9A-Za-z])([0-9a-f]{7,63})(?![0-9A-Za-z])", x):
                tok = m.group(1)
                if len(tok) in (8, 40, 64):
                    continue
                mixed = re.search(r"[a-f]", tok) and re.search(r"[0-9]", tok)
                if not mixed:
                    # an all-digit or all-letter token counts only as a commit written next to its full form or
                    # the word "commit"
                    if not (re.search(r"\b" + tok + r"[0-9a-f]{33}\b", x) or re.search(r"\bcommit", x, re.I)):
                        continue
                    if kind(tok) != "commit":
                        continue
                k = kind(tok)
                if not k:
                    continue
                # inside a quotation on the line?
                quoted = "no"
                qpos = [j for j, ch in enumerate(x) if ch == '"']
                for a, b in zip(qpos[0::2], qpos[1::2]):
                    if a < m.start() < b:
                        q = x[a + 1:b]
                        hit = [s for s in committed if V4.where_in(s, q)]
                        quoted = "inside a quotation found in %s" % ", ".join(lib.SHORT.get(h, h) for h in hit[:3]) \
                            if hit else "inside a quotation not found in a committed file"
                        break
                if quoted == "no" and i in cellhdr:
                    hdr, c = cellhdr[i]
                    # which cell holds the token?
                    pos = 0
                    for ci, cell in enumerate(c):
                        if tok in cell:
                            h = hdr[ci] if ci < len(hdr) else ""
                            if "as written" in h:
                                q = re.sub(r"\s*\(\u2026\)\s*$", "", cell)
                                hit = [s for s in committed if V4.where_in(s, q)]
                                if hit:
                                    quoted = "in a cell headed %r, its text found in %s" % (
                                        h[:50], ", ".join(lib.SHORT.get(z, z) for z in hit[:3]))
                                elif "working material" in h:
                                    quoted = "in a cell headed %r: working material, not a committed file" % h[:50]
                                else:
                                    quoted = "in a cell headed %r, its text not found in a committed file" % h[:50]
                            break
                places.append((i, tok, len(tok), k, quoted))
        summary[label] = places
        toks = {}
        for p in places:
            toks[p[1]] = toks.get(p[1], 0) + 1
        nq = sum(1 for p in places if p[4] != "no")
        out("B %s: %d places (%d distinct tokens: %s); inside quoted or 'as written' text: %d; in the file's own words: "
            "%d" % (label, len(places), len(toks), ", ".join("%s x%d" % kv for kv in sorted(toks.items(),
                                                                                         key=lambda kv: -kv[1])),
                    nq, len(places) - nq))
        for p in places:
            out("B-\t%s\t%d\t%s\t%d characters\t%s\t%s" % (label, p[0], p[1], p[2], p[3], p[4]))
    h = lib.write_raw("V09_security.txt", OUT)
    print("V09: written; SHA-256 %s" % h)


if __name__ == "__main__":
    main()
