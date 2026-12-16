"""Group the primary definitions of local intent-source IDs by passage key (read-only report).
Usage: python3 -I -B is_groups.py
Primary definition: a writer ID's row in its own draft's section 9; a checker ID's row in its own check. Prints every key
shared by two or more IDs.
"""
import csv
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402


def primary_rows():
    rows = []
    with open(os.path.join(C.TOOLS, "is_inventory.tsv"), encoding="utf-8") as f:
        rd = csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
        for r in rd:
            lid = r["local_id"]
            own_part = lid[:3]
            is_check_id = lid[3] == "C"
            if r["part"] != own_part:
                continue
            if is_check_id and r["origin"] != "check":
                continue
            if not is_check_id and r["origin"] != "writer":
                continue
            rows.append(r)
    seen, out = set(), []
    for r in rows:
        if r["local_id"] in seen:
            continue
        seen.add(r["local_id"])
        out.append(r)
    return out


def main():
    rows = primary_rows()
    print("primary definitions:", len(rows))
    groups = {}
    for r in rows:
        groups.setdefault(r["key"], []).append(r)
    n = 0
    for k, g in groups.items():
        if len(g) > 1:
            n += 1
            print("KEY", k)
            for r in g:
                print("   ", r["local_id"], "|", r["source"][:110], "|", r["quote"][:80])
    print("shared keys:", n)


if __name__ == "__main__":
    main()
