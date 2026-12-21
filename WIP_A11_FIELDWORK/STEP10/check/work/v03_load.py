#!/usr/bin/env python3
"""V03 helper: put every pinned committed file in work/cache/ (git show 10a51ac6:<path>, SHA-256 and size checked
against inputs/COMMITTED_PINS.tsv by lib.load_bytes). Prints one line per file; writes nothing else."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402


def main():
    nm = lib.name_map()
    for key in sorted(nm):
        b = lib.load_bytes(key)
        print("%-12s %s %8d %s" % (key[:12], lib.sha256(b)[:8], len(b), os.path.basename(nm[key])))
    print("files: %d" % len(nm))


if __name__ == "__main__":
    main()
