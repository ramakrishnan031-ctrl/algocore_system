#!/usr/bin/env python3
"""Part B (step9-checker): reproduction of the drafting helper's scripts.

Mode "copy": copies every file of draft/work/ into check/repro/work/, changing only the folder constant that makes a
script write into draft/raw/ (draft/work/lib.py: RAW, used by lib.Out for every raw file), so that the copies write
into check/repro/raw/; reads from draft/ and inputs/ stay as they are. Writes the exact changes (file, line, before,
after) and the SHA-256 of every source and copy to raw/V80_repro_changes.txt.
Mode "compare": compares every file of check/repro/raw/ with draft/raw/ byte for byte and writes
raw/V80_repro_compare.txt (file, both SHA-256, EQUAL or DIFFERENT or MISSING; for a difference, the first differing
lines). Arguments after "compare" of the form name=exitcode record how each copy ran (from the shell, in the drafting
helper's order).
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

FIELD = "/home/user/a11_step9_fieldwork"
SRC = FIELD + "/draft/work"
DST = FIELD + "/check/repro/work"
DRAFT_RAW = FIELD + "/draft/raw"
REPRO_RAW = FIELD + "/check/repro/raw"
BEFORE = 'RAW = FIELD + "/draft/raw"'
AFTER = 'RAW = FIELD + "/check/repro/raw"'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def safe(s, n=220):
    """A raw-file line shortened for printing; long tokens other than 40/64 lower-case hex shown by their first 8."""
    s = s[:n]

    def fix(m):
        t = m.group(0)
        if re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", t):
            return t
        return t[:8] + "..."
    return re.sub(r"\b[A-Za-z0-9]{32,}\b", fix, s)


def copy():
    out = ["V80 — part B: copies of draft/work/ in check/repro/work/ (step9-checker)", ""]
    os.makedirs(DST, exist_ok=True)
    changes = []
    names = sorted(os.listdir(SRC))
    out.append("files in draft/work/: %d" % len(names))
    for name in names:
        p = os.path.join(SRC, name)
        if not os.path.isfile(p) or os.path.islink(p):
            out.append("  %s: not a regular file, not copied" % name)
            continue
        with open(p, "rb") as f:
            b = f.read()
        nb = b
        if name == "lib.py":
            text = b.decode("utf-8")
            lines = text.split("\n")
            hits = [i for i, l in enumerate(lines) if l == BEFORE]
            if len(hits) != 1:
                raise SystemExit("expected exactly one line %r in lib.py, found %d" % (BEFORE, len(hits)))
            lines[hits[0]] = AFTER
            changes.append((name, hits[0] + 1, BEFORE, AFTER))
            nb = "\n".join(lines).encode("utf-8")
        q = os.path.join(DST, name)
        with open(q, "wb") as f:
            f.write(nb)
        out.append("  %s | source %s | copy %s | %s" % (name, sha(b), sha(nb), "EQUAL" if b == nb else "CHANGED"))
    out.append("")
    out.append("CHANGES (file | line | before | after): %d" % len(changes))
    for c in changes:
        out.append("  %s | %d | %s | %s" % c)
    out.append("")
    out.append("Other references to draft/ in the sources, kept unchanged (reads, comments):")
    for name in names:
        p = os.path.join(SRC, name)
        with open(p, encoding="utf-8") as f:
            for i, l in enumerate(f, 1):
                if re.search(r"draft|RAWD|lib\.RAW", l) and not (name == "lib.py" and l.rstrip("\n") == BEFORE):
                    if re.search(r"draft/raw|RAWD|lib\.RAW|\"draft\"|/draft", l):
                        out.append("  %s line %d: %s" % (name, i, safe(l.strip(), 160)))
    lib.write_raw("V80_repro_changes.txt", out)


def compare(args):
    out = ["V80 — part B: check/repro/raw/ against draft/raw/, byte for byte (step9-checker)", ""]
    if args:
        out.append("How each copy ran (exit code, from the shell, in the drafting helper's order):")
        for a in args:
            out.append("  " + a)
        out.append("")
    dn = set(os.listdir(DRAFT_RAW))
    rn = set(os.listdir(REPRO_RAW)) if os.path.isdir(REPRO_RAW) else set()
    n_eq = n_diff = n_miss = 0
    for name in sorted(dn | rn):
        pd, pr = os.path.join(DRAFT_RAW, name), os.path.join(REPRO_RAW, name)
        bd = open(pd, "rb").read() if name in dn else None
        br = open(pr, "rb").read() if name in rn else None
        if bd is None or br is None:
            n_miss += 1
            out.append("%s | draft %s | repro %s | MISSING" % (name, sha(bd) if bd is not None else "-",
                                                            sha(br) if br is not None else "-"))
            continue
        if bd == br:
            n_eq += 1
            out.append("%s | %s | %s | EQUAL" % (name, sha(bd), sha(br)))
            continue
        n_diff += 1
        out.append("%s | %s | %s | DIFFERENT" % (name, sha(bd), sha(br)))
        ld = bd.decode("utf-8", "replace").split("\n")
        lr = br.decode("utf-8", "replace").split("\n")
        diffs = [i for i in range(max(len(ld), len(lr))) if (ld[i] if i < len(ld) else None) !=
                 (lr[i] if i < len(lr) else None)]
        out.append("    lines (newline-ended, as wc -l counts): draft %d, repro %d; differing line positions: %d"
                   % (bd.count(b"\n"), br.count(b"\n"), len(diffs)))
        for i in diffs[:6]:
            out.append("    line %d draft: %s" % (i + 1, safe(ld[i]) if i < len(ld) else "(none)"))
            out.append("    line %d repro: %s" % (i + 1, safe(lr[i]) if i < len(lr) else "(none)"))
    out.append("")
    out.append("files: %d; EQUAL %d; DIFFERENT %d; MISSING %d" % (len(dn | rn), n_eq, n_diff, n_miss))
    lib.write_raw("V80_repro_compare.txt", out)


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "copy":
        copy()
    elif len(sys.argv) >= 2 and sys.argv[1] == "compare":
        compare(sys.argv[2:])
    else:
        raise SystemExit("usage: v80_repro.py copy | compare [name=exitcode ...]")
