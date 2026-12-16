"""Test AUDIT 4.1 and 4.2 entries against the assembled part rows of n.2.3 (cells joined by " ‖ ").
Usage: python3 -I -B h_sec4.py
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g_check as G  # noqa: E402

A = open(G.F + "/ASSEMBLY/A11_AUDIT_2026-12-16.md", encoding="utf-8").read().split("\n")


def part_rows(n):
    s = next(i for i, l in enumerate(A) if l.startswith("#### %d.2.3 " % n))
    rows = []
    for l in A[s + 1:]:
        if re.match(r"^#{2,4} ", l):
            break
        if l.startswith("| ") and not l.startswith("|---"):
            rows.append((l, G.split_md(l)))
    return rows


def main():
    s41 = next(i for i, l in enumerate(A) if l.startswith("### 4.1 "))
    s43 = next(i for i, l in enumerate(A) if l.startswith("### 4.3 "))
    entries = []
    for i in range(s41, s43):
        m = re.match(r"^- ([BC]-[\w-]+) \((AU[1-7](?:, AU[1-7])*), (\d+)\.2\.3\): (.*)$", A[i])
        if m:
            entries.append((i + 1, m.group(1), m.group(2), int(m.group(3)), m.group(4)))
    keys = collections.Counter(e[1] for e in entries)
    print("entries:", len(entries), "distinct keys:", len(keys), "B keys:", sum(1 for k in keys if k.startswith("B-")),
          "C keys:", sum(1 for k in keys if k.startswith("C-")))
    cache = {}
    bad = 0
    for ln, key, parts, n, text in entries:
        rows = cache.setdefault(n, part_rows(n))
        alt = "L1-" + key[2:] if key.startswith("B-") else key
        cand = [c for l, c in rows if c and (re.match(r"^%s\b" % re.escape(key), c[0]) or re.match(r"^%s\b" % re.escape(alt), c[0]))]
        allj = set(" ‖ ".join(c) for l, c in rows) | set(" ‖ ".join(c).replace("\\|", "/") for l, c in rows)
        if text in allj:
            continue
        if not cand:
            bad += 1
            print("NO ROW", key, "L%d" % ln, "section %d.2.3" % n)
            continue
        joined = [" ‖ ".join(c) for c in cand]
        t = text
        ok = any(t == j or t == j.replace("\\|", "/") for j in joined)
        if not ok:
            j = joined[0]
            k = 0
            while k < min(len(t), len(j)) and t[k] == j[k]:
                k += 1
            bad += 1
            print("DIFF", key, "L%d" % ln, "at %d (entry %d, row %d): entry '...%s' row '...%s'" % (k, len(t), len(j), t[max(0, k - 30):k + 40], j[max(0, k - 30):k + 40]))
    print("entries differing from their part rows:", bad)


if __name__ == "__main__":
    main()
