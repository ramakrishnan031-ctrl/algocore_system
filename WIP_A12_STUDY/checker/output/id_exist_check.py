"""Helper B scratch: check that every statement ID cited in the given files is defined.

Usage: python3 -I -B id_exist_check.py <evidence_dir> <file> [<file> ...]
Defined IDs: lines starting "- <ID> " in the evidence files (EM/RC/SN/INV/HO S, U, P items).
Prints, per file, the cited IDs that are not defined (with line numbers). Writes nothing.
"""
import os
import re
import sys

ID = r"(?:EM|RC|SN|INV|HO)-(?:S\d{3}|U\d\d|P\d\d)"


def main(argv):
    ev = argv[1]
    defined = set()
    for f in sorted(os.listdir(ev)):
        with open(os.path.join(ev, f), encoding="utf-8") as fh:
            for l in fh:
                m = re.match(r"^- (%s)\b" % ID, l)
                if m:
                    defined.add(m.group(1))
    print("defined IDs:", len(defined))
    for path in argv[2:]:
        with open(path, encoding="utf-8") as fh:
            for n, l in enumerate(fh, 1):
                for cid in re.findall(r"\b(%s)\b" % ID, l):
                    if cid not in defined:
                        print("%s:%d undefined %s" % (os.path.basename(path), n, cid))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
