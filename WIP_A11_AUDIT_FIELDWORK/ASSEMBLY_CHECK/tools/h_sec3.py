"""Recompute the count tables of AUDIT section 3 from the intent-sources file and the drafts and checks.
Usage: python3 -I -B h_sec3.py
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g_check as G  # noqa: E402


def main():
    isrows, mapping, islines = G.parse_is()
    sec = collections.Counter(v["sec"] for v in isrows.values())
    print("by subsection:", dict(sorted(sec.items())), "total", sum(sec.values()))
    kinds = collections.Counter(v["cells"][1] for v in isrows.values())
    print("kinds:", dict(kinds.most_common()))
    labels = collections.Counter(v["cells"][5].split(" (")[0] for v in isrows.values())
    print("labels:", dict(labels))
    defs, _ = G.local_rows()
    per = collections.defaultdict(lambda: [0, 0])
    for r in defs:
        per[r["id"][:3]][1 if r["id"][3] == "C" else 0] += 1
    print("local IDs per part (writer, check):", dict(sorted(per.items())), "totals", sum(v[0] for v in per.values()), sum(v[1] for v in per.values()))
    # section 5 'Added at the checks' -> IS numbers per family
    s5 = next(i for i, l in enumerate(islines) if l.startswith("## 5."))
    for l in islines[s5:]:
        if l.startswith("## 6."):
            break
        if l.startswith("| ") and not l.startswith("|---") and not l.startswith("| Family |"):
            c = G.split_md(l)
            added = c[2]
            ids = set()
            pre = None
            for tok in re.finditer(r"\b(AU[1-7]C?-IS-)(\d{3})|(?<![\w-])-(\d{3})\b|\bto\b", added):
                if tok.group(1):
                    pre = tok.group(1)
                    n = int(tok.group(2))
                elif tok.group(3) and pre:
                    n = int(tok.group(3))
                else:
                    ids.add("TO")
                    continue
                if "TO" in ids and pre:
                    ids.discard("TO")
                    last = max(int(i[-3:]) for i in ids if i.startswith(pre)) if any(i.startswith(pre) for i in ids) else n
                    for x in range(last, n + 1):
                        ids.add("%s%03d" % (pre, x))
                ids.add("%s%03d" % (pre, n))
            ids.discard("TO")
            nums = sorted(set(mapping[i] for i in ids if mapping.get(i, "retired") != "retired"))
            print("FAMILY %-45s added IDs %d -> IS numbers %d" % (c[0][:45], len(ids), len(nums)))


if __name__ == "__main__":
    main()
