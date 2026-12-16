"""List the operations whose "old" lies inside a draft's section 9 (the local source rows), with the local IDs touched.
Usage: python3 -I -B g_ops9.py
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g_check as G  # noqa: E402


def main():
    spans = {}
    for p, rel in G.DRAFTS.items():
        txt = G.read(rel)
        a = txt.find("\n## 9")
        b = txt.find("\n## 10")
        spans[p] = (txt, a, b)
    for l in open(G.F + "/ASSEMBLY/ASSEMBLY_OPERATIONS.jsonl", encoding="utf-8"):
        o = json.loads(l)
        txt, a, b = spans[o["part"]]
        i = txt.find(o["old"])
        if i < 0:
            continue
        if a <= i < b:
            ids = sorted(set(G.IDRX.findall(o["old"])))
            line = txt.count("\n", 0, i) + 1
            print("%s\t%s\tdraft L%d\t%s\t%s\t%s" % (o["op_id"], o["kind"], line, o["target"][:60], ",".join(ids)[:80],
                                                   o["reference"][:90]))


if __name__ == "__main__":
    main()
