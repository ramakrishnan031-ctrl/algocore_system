"""AUDIT section 13: (1) 13.1 rows against each part's n.5 rows as assembled (joined cells), the grouping by the topics
the first cell names, every n.5 row listed; (2) 13.2 quotations against the drafts' section 11, the checks' section F
subsection and section I (IS mapping applied to the source line before the comparison), the differing lines printed.
Usage: python3 -I -B h_sec13.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g_check as G  # noqa: E402

A = open(G.F + "/ASSEMBLY/A11_AUDIT_2026-12-16.md", encoding="utf-8").read().split("\n")
_, MAPPING, _ = G.parse_is()


def mapline(l):
    return G.IDRX.sub(lambda m: MAPPING.get(m.group(0), m.group(0)) if MAPPING.get(m.group(0)) != "retired" else m.group(0), l)


def n5_rows(n):
    s = next(i for i, l in enumerate(A) if l.startswith("### %d.5 " % n))
    rows = []
    for i in range(s + 1, len(A)):
        if re.match(r"^#{2,3} ", A[i]):
            break
        l = A[i]
        if l.startswith("| ") and not l.startswith("|---"):
            c = G.split_md(l)
            rows.append((i + 1, c[0], " ‖ ".join(c[1:])))
    return rows[1:]  # drop the header row


def part13():
    s = next(i for i, l in enumerate(A) if l.startswith("### 13.1 "))
    e = next(i for i, l in enumerate(A) if l.startswith("### 13.2 "))
    topic = None
    listed = []
    bad = 0
    for i in range(s, e):
        l = A[i]
        m = re.match(r"^#### (?:Owner topic|Other part of this AUDIT:) (\S+)", l)
        if m:
            topic = m.group(1)
            continue
        if l.startswith("| ") and not l.startswith("|---") and not l.startswith("| Owner topic"):
            c = G.split_md(l)
            m2 = re.match(r"^(AU[1-7]), (\d+)\.5$", c[1])
            if not m2:
                print("ROW FORM?", i + 1, c[1])
                bad += 1
                continue
            listed.append((topic, m2.group(1), int(m2.group(2)), c[0], c[2], i + 1))
    cache = {}
    seen = set()
    for topic, part, n, first, joined, ln in listed:
        rows = cache.setdefault(n, n5_rows(n))
        hit = [r for r in rows if r[1] == first and (r[2] == joined or r[2].replace("\\|", "/") == joined)]
        if not hit:
            bad += 1
            print("NO MATCHING n.5 ROW: 13.1 L%d topic %s %s first cell %r" % (ln, topic, part, first[:60]))
            continue
        seen.add((n, hit[0][0]))
        names = set(re.findall(r"\bA(?:0[1-9]|1\d|20)\b", first)) | set(re.findall(r"\bAU[1-7]\b", first))
        if topic not in names:
            bad += 1
            print("TOPIC NOT IN FIRST CELL: 13.1 L%d topic %s first cell %r" % (ln, topic, first[:80]))
    # every n.5 row listed, and under every topic its first cell names
    for n in range(5, 12):
        for ln, first, joined in cache.setdefault(n, n5_rows(n)):
            if (n, ln) not in seen:
                bad += 1
                print("n.5 ROW NOT IN 13.1: AUDIT L%d (%d.5) %r" % (ln, n, first[:60]))
                continue
            names = set(re.findall(r"\bA(?:0[1-9]|1\d|20)\b", first)) | set(re.findall(r"\bAU[1-7]\b", first))
            under = set(t for t, p, nn, f, j, l in listed if nn == n and f == first and (j == joined or j == joined.replace("\\|", "/")))
            if names and names != under:
                print("GROUPING: AUDIT L%d (%d.5) first cell %r names %s, listed under %s" % (ln, n, first[:50], sorted(names), sorted(under)))
            if not names:
                print("NO TOPIC IN FIRST CELL: AUDIT L%d (%d.5) %r listed under %s" % (ln, n, first[:60], sorted(under)))
    print("13.1 rows:", len(listed), "problems:", bad)


def quote_blocks(s, e):
    blocks = []
    intro = None
    i = s
    while i < e:
        l = A[i]
        if l.startswith(">"):
            q = []
            j = i
            while j < e and A[j].startswith(">"):
                q.append(A[j][2:] if A[j].startswith("> ") else "")
                j += 1
            blocks.append((intro, i + 1, q))
            i = j
            continue
        if l.strip():
            intro = l
        i += 1
    return blocks


def compare(q, src, label, start_ln):
    diffs = 0
    for k, ql in enumerate(q):
        sl = mapline(src[k]) if k < len(src) else None
        if sl != ql:
            diffs += 1
            if diffs <= 12:
                print("   %s line %d: AUDIT %r\n   %s source %r" % (label, k + 1, ql[:240], " " * len(label), (sl or "<none>")[:240]))
    if len(src) != len(q):
        print("   %s: quoted lines %d, source lines %d" % (label, len(q), len(src)))
    return diffs


def part132():
    s = next(i for i, l in enumerate(A) if l.startswith("### 13.2 "))
    e = next(i for i, l in enumerate(A) if l.startswith("## 14. "))
    heads = [i for i in range(s, e) if A[i].startswith("#### Part AU")] + [next(i for i in range(s, e) if A[i].startswith("#### RESOLUTION section 10"))]
    total = 0
    for h, nh in zip(heads, heads[1:]):
        part = A[h].split()[-1]
        d = G.read(G.DRAFTS[part]).split("\n")
        c = G.read(G.CHECKS[part]).split("\n")
        for intro, ln, q in quote_blocks(h + 1, nh):
            if intro.startswith("The draft's section 11"):
                a = next(k for k, l in enumerate(d) if re.match(r"^## 11\b", l))
                b = next(k for k in range(a + 1, len(d)) if re.match(r"^## 12\b", d[k]))
                src = d[a:b]
                while src and not src[-1].strip():
                    src.pop()
                lab = "%s draft s11 (draft L%d)" % (part, a + 1)
            elif intro.startswith("The check's section I"):
                a = next(k for k, l in enumerate(c) if l.startswith("## Section I"))
                b = next((k for k in range(a + 1, len(c)) if c[k].startswith("## ")), len(c))
                src = c[a:b]
                while src and not src[-1].strip():
                    src.pop()
                lab = "%s check I (check L%d)" % (part, a + 1)
            else:
                m = re.search(r"\((F\.\d+)\)", intro)
                if m:
                    a = next(k for k, l in enumerate(c) if re.match(r"^#{2,4} %s\b" % re.escape(m.group(1)), l) or l.startswith(m.group(1) + " "))
                    b = next(k for k in range(a + 1, len(c)) if re.match(r"^#{2,4} ", c[k]) or re.match(r"^F\.\d+ ", c[k]))
                    src = c[a:b]
                    while src and not src[-1].strip():
                        src.pop()
                    lab = "%s check %s (check L%d)" % (part, m.group(1), a + 1)
                else:
                    print("   %s block at AUDIT L%d (intro %r): not compared by script" % (part, ln, intro[:60]))
                    for x in q[:6]:
                        print("      >", x[:200])
                    continue
            dd = compare(q, src, lab, ln)
            total += dd
            print("%s: AUDIT L%d, %d lines, differing %d" % (lab, ln, len(q), dd))
    print("13.2 differing lines in all:", total)


if __name__ == "__main__":
    part13()
    part132()
