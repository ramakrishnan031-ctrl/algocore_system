"""List the non-defining table rows whose first cell is a local ID (the rows the IS file carries as "check notes"),
and for given local IDs, whether the IS row carries a check note.
Usage: python3 -I -B g_notes.py [LOCAL-ID ...]
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g_check as G  # noqa: E402


def main():
    defs, others = G.local_rows()
    for o in others:
        print("OTHER %s at %s L%d: %s" % (o["id"], o["rel"].split("/")[0], o["line"], (o["src"] + " | " + o["quote"])[:110]))
    isrows, mapping, _ = G.parse_is()
    for lid in sys.argv[1:]:
        isn = mapping.get(lid)
        row = isrows.get(isn)
        if not row:
            print(lid, isn, "no row")
            continue
        cit = row["cells"][6] if len(row["cells"]) > 6 else ""
        n = len(re.findall(re.escape(lid) + r" check note at", cit))
        print("%s -> %s: check notes carried: %d" % (lid, isn, n))


if __name__ == "__main__":
    main()
