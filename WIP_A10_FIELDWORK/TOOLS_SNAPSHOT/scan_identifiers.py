#!/usr/bin/env python3
"""A10 identifier scanner (fail-closed). Usage: python3 -I scan_identifiers.py <dir-or-file> [...]
Exit 0 = clean; exit 1 = a finding (nothing may be pushed); exit 2 = scanner error.
Flags: e-mail addresses (except the project's GitHub noreply address), IPv4 addresses, broker-style client IDs
(2-3 capitals + 3-4 digits, standalone), absolute legacy machine paths, Windows drive paths, key fingerprints,
secret-looking assignments and long hex/base64 tokens. Reviewed false positives go in allowlist.txt (one exact
string per line, with a reason after ' # '); the allowlist never holds a real identifier.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
NOREPLY = "262713732+ramakrishnan031-ctrl@users.noreply.github.com"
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
# Hex strings of git object length (40) or SHA-256 (64) are commit/blob IDs and checksums, allowed.
HEX_OK = re.compile(r"^(?:[0-9a-f]{40}|[0-9a-f]{64})$")

def load_allow():
    p = os.path.join(HERE, "allowlist.txt")
    out = set()
    if os.path.exists(p):
        for line in open(p, encoding="utf-8"):
            s = line.split(" # ")[0].strip()
            if s and not s.startswith("#"):
                out.add(s)
    return out

def scan_file(path, allow):
    hits = []
    try:
        text = open(path, encoding="utf-8").read()
    except UnicodeDecodeError:
        return [(path, 0, "binary", "non-UTF-8 file (not allowed in WIP)")]
    for n, line in enumerate(text.splitlines(), 1):
        for name, rx in PATTERNS:
            for m in rx.finditer(line):
                v = m.group(0)
                if name == "email" and v == NOREPLY:
                    continue
                if name == "long_token" and HEX_OK.match(v):
                    continue
                if v in allow:
                    continue
                hits.append((path, n, name, v))
    return hits

def main(argv):
    if len(argv) < 2:
        print("usage: scan_identifiers.py <path> [...]", file=sys.stderr); return 2
    allow = load_allow(); hits = []; files = 0
    for root in argv[1:]:
        if os.path.isfile(root):
            paths = [root]
        else:
            paths = [os.path.join(d, f) for d, _, fs in os.walk(root) if "/.git" not in d for f in fs]
        for p in paths:
            files += 1; hits += scan_file(p, allow)
    for p, n, name, v in hits:
        print(f"FINDING {name}: {p}:{n}: {v}")
    print(f"SCANNED {files} files; FINDINGS {len(hits)}")
    return 1 if hits else 0

if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except Exception as e:  # fail closed
        print(f"SCANNER ERROR: {e}", file=sys.stderr); sys.exit(2)
