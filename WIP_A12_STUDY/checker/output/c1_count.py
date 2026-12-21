"""Helper B scratch: re-derive count C1 (read-only).

Usage: python3 -I -B c1_count.py <repo_root> <relpath> [<relpath> ...]
Per file: newline count, byte count, lines whose stripped text starts with
'def ' or 'async def ', lines starting with 'class ' (column 0) and, for
comparison, lines whose stripped text starts with 'class '.
Opens each file read-only in binary mode; writes nothing.
"""
import os
import sys


def count(path):
    with open(path, "rb") as fh:
        data = fh.read()
    text = data.decode("utf-8")
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines = lines[:-1]
    defs = sum(1 for ln in lines
               if ln.strip().startswith("def ") or ln.strip().startswith("async def "))
    classes_col0 = sum(1 for ln in lines if ln.startswith("class "))
    classes_any = sum(1 for ln in lines if ln.strip().startswith("class "))
    return data.count(b"\n"), len(data), defs, classes_col0, classes_any


def main(argv):
    root = argv[1]
    tot = [0, 0, 0, 0, 0]
    print("file\tlines\tbytes\tdefs\tclass_col0\tclass_any")
    for rel in argv[2:]:
        vals = count(os.path.join(root, rel))
        tot = [a + b for a, b in zip(tot, vals)]
        print(rel + "\t" + "\t".join(str(v) for v in vals))
    print("TOTAL(%d files)\t%s" % (len(argv) - 2, "\t".join(str(v) for v in tot)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
