#!/usr/bin/env python3
"""A11 step 10, drafting helper: cached copies of committed files for reading passages with sed -n
(drafter brief, section 3, last bullet).
Run: python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l01_cache.py
Input: `git -C REPO show 10a51ac602cec8a4e7c77c12e1e47b9972aa4bd1:<path>` for each path of inputs/COMMITTED_PINS.tsv.
Each file's SHA-256 is checked against COMMITTED_PINS.tsv before anything is written.
Before writing, each file is checked in memory against the identifier scanner's patterns (copied from
tools/scan_identifiers.py, step-9 Revision 3, 67acaae5; no allowlist file exists); a file with any match is NOT
cached (its matches are counted by pattern name only; no matched text is printed).
Output: draft/work/cache/<basename> for each clean, verified file; raw/L01_cache.txt (no timestamps).
"""
import hashlib
import os
import re
import subprocess
import sys

REPO = "/home/user/a11_step10_ro/algocore_system"
COMMIT = "10a51ac602cec8a4e7c77c12e1e47b9972aa4bd1"
F = "/home/user/a11_step10_fieldwork"
CACHE = os.path.join(F, "check", "repro", "work", "cache")
OUT = os.path.join(F, "check", "repro", "raw", "L01_cache.txt")

# Patterns copied from tools/scan_identifiers.py (67acaae5), unchanged. The scanner's one e-mail exception is not
# copied (no e-mail address is written in this folder), so every e-mail-like match counts here: stricter than the
# scanner.
PATTERNS = [
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("ipv4", re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")),
    ("client_id", re.compile(r"(?<![A-Za-z0-9_\-./])[A-Z]{2,3}[0-9]{3,4}(?![A-Za-z0-9_\-])")),
    ("legacy_path", re.compile(r"/home/(?:ubuntu)\b|/(?:root)/|/Users/[A-Za-z]")),
    ("windows_path", re.compile(r"\b[A-Za-z]:\\\\?[A-Za-z]")),
    ("fingerprint", re.compile(r"\b(?:[0-9A-Fa-f]{2}:){15,}[0-9A-Fa-f]{2}\b|SHA(?:256):[A-Za-z0-9+/]{20,}")),
    ("secret_assign", re.compile(r"(?i)\b(api[_-]?secret|api[_-]?key|access[_-]?token|totp[_-]?secret|password|passwd)\b\s*[:=]\s*['\"]?[A-Za-z0-9/+_\-]{8,}")),
    ("long_token", re.compile(r"\b[A-Za-z0-9]{32,}\b")),
]
HEX_OK = re.compile(r"^(?:[0-9a-f]{40}|[0-9a-f]{64})$")


def pattern_hits(text):
    counts = {}
    for line in text.splitlines():
        for name, rx in PATTERNS:
            for m in rx.finditer(line):
                v = m.group(0)
                if name == "long_token" and HEX_OK.match(v):
                    continue
                counts[name] = counts.get(name, 0) + 1
    return counts


def main():
    rows = []
    with open(os.path.join(F, "inputs", "COMMITTED_PINS.tsv"), encoding="utf-8") as fh:
        for line in fh:
            if line.strip() and not line.startswith("#"):
                rows.append(line.rstrip("\n").split("\t"))
    os.makedirs(CACHE, exist_ok=True)
    out = ["L01 cache of committed files at %s (git show), SHA-256 checked against inputs/COMMITTED_PINS.tsv" % COMMIT,
           "columns: status | basename | sha256 | bytes | lines | scanner-pattern matches (name=count)", ""]
    names = set()
    n_cached = n_skipped = n_bad = 0
    for r in rows:
        path, exp = r[0], r[1]
        data = subprocess.run(["git", "-C", REPO, "show", "%s:%s" % (COMMIT, path)], check=True,
                              capture_output=True).stdout
        act = hashlib.sha256(data).hexdigest()
        base = os.path.basename(path)
        if base in names:
            raise SystemExit("duplicate basename " + base)
        names.add(base)
        if act != exp:
            n_bad += 1
            out.append("SHA-MISMATCH | %s | %s | %d | - | -" % (base, act, len(data)))
            continue
        text = data.decode("utf-8")
        hits = pattern_hits(text)
        nlines = text.count("\n")
        hit_s = ",".join("%s=%d" % (k, hits[k]) for k in sorted(hits)) or "none"
        if hits:
            n_skipped += 1
            out.append("NOT-CACHED | %s | %s | %d | %d | %s" % (base, act, len(data), nlines, hit_s))
            continue
        dest = os.path.join(CACHE, base)
        with open(dest, "wb") as fh:
            fh.write(data)
        with open(dest, "rb") as fh:
            back = hashlib.sha256(fh.read()).hexdigest()
        st = "CACHED" if back == exp else "CACHE-READBACK-MISMATCH"
        n_cached += 1 if back == exp else 0
        out.append("%s | %s | %s | %d | %d | %s" % (st, base, act, len(data), nlines, hit_s))
    out.append("")
    out.append("files: %d; cached and verified: %d; not cached (pattern matches): %d; SHA mismatch: %d"
               % (len(rows), n_cached, n_skipped, n_bad))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out))
    return 0 if n_bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
