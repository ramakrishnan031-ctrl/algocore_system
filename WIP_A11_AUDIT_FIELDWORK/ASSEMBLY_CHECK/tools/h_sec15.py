"""AUDIT 15.1: the quoted drafts' section 12 and the checks' section F entries against their sources (IS mapping applied;
plain-word differences printed), the record IDs listed per part against the draft's section 12, and the RESOLUTION
items listed against the RESOLUTION sections 2 to 9 that name one of those IDs.
Usage: python3 -I -B h_sec15.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g_check as G  # noqa: E402
import h_sec13 as H  # noqa: E402

A = H.A
RES = open(G.F + "/inputs/assembly/A11_AUDIT_CONSOLIDATED_RESOLUTION_AU1_TO_AU7_REV1_2026-12-16.txt", encoding="utf-8").read().split("\n")
RID = r"\b(?:FP|RQ|SB|XF|GT|SH|LC)-\d\d\b"


def res_items():
    """RESOLUTION sections 2 to 9: item number -> text (section 4 table rows keyed '4 (<ID>)')."""
    items = {}
    cur = None
    sec = None
    for l in RES:
        m = re.match(r"^(\d+)\. [A-Z]", l)
        if m:
            sec = int(m.group(1))
            cur = None
            continue
        if sec is None or not 2 <= sec <= 9:
            continue
        m = re.match(r"^(\d\.\d+) ", l)
        if m:
            cur = m.group(1)
            items[cur] = l
            continue
        m = re.match(r"^\| ((?:FP|RQ|SB|XF|GT|SH|LC)-\d\d) \(AU\d\) \|", l)
        if m and sec == 4:
            cur = "4 (%s)" % m.group(1)
            items[cur] = l
            continue
        if sec == 6:
            m = re.match(r"^(AU[1-7]) \(", l)
            if m:
                cur = "6 (%s)" % m.group(1)
                items[cur] = l
                continue
        if cur and l.startswith("    "):
            items[cur] += " " + l.strip()
    return items


def main():
    s = next(i for i, l in enumerate(A) if l.startswith("### 15.1 "))
    e = next(i for i, l in enumerate(A) if l.startswith("### 15.2 "))
    heads = [i for i in range(s, e) if A[i].startswith("#### Part AU")] + [e]
    items = res_items()
    total = 0
    for h, nh in zip(heads, heads[1:]):
        part = A[h].split()[-1]
        d = G.read(G.DRAFTS[part]).split("\n")
        c = G.read(G.CHECKS[part]).split("\n")
        a12 = next(k for k, l in enumerate(d) if re.match(r"^## 12\b", l))
        for intro, ln, q in H.quote_blocks(h + 1, nh):
            if intro.startswith("The draft's section 12"):
                src = d[a12:]
                while src and not src[-1].strip():
                    src.pop()
                lab = "%s draft s12 (draft L%d)" % (part, a12 + 1)
            else:
                m = re.search(r"\((F\.\d+)\)", intro)
                if not m:
                    print("   %s block at AUDIT L%d (intro %r): not compared" % (part, ln, intro[:60]))
                    continue
                a = next(k for k, l in enumerate(c) if re.match(r"^#{2,4} %s\b" % re.escape(m.group(1)), l) or l.startswith(m.group(1) + " "))
                b = next(k for k in range(a + 1, len(c)) if re.match(r"^#{2,4} ", c[k]) or re.match(r"^F\.\d+ ", c[k]))
                src = c[a:b]
                while src and not src[-1].strip():
                    src.pop()
                lab = "%s check %s (check L%d)" % (part, m.group(1), a + 1)
            dd = H.compare(q, src, lab, ln)
            total += dd
            print("%s: AUDIT L%d, %d lines, differing %d" % (lab, ln, len(q), dd))
        # status line: IDs and RESOLUTION items
        st = next(l for l in A[h:nh] if l.startswith("Status: open"))
        ids_listed = re.findall(RID, st.split("RESOLUTION items")[0])
        ids_draft = []
        for x in re.findall(RID, "\n".join(d[a12:])):
            if x not in ids_draft:
                ids_draft.append(x)
        print("   %s IDs listed equal the draft's section 12 IDs (in order): %s" % (part, ids_listed == ids_draft))
        listed_items = [x.strip() for x in st.split("RESOLUTION items naming one of them:")[1].strip().rstrip(".").split(", ")]
        own = [k for k, t in items.items() if any(re.search(r"\b%s\b" % i, t) for i in ids_draft)]
        print("   %s RESOLUTION items listed: %s" % (part, ", ".join(listed_items)))
        print("   %s own (sections 2-9 naming one of the IDs): %s" % (part, ", ".join(own)))
    print("15.1 differing lines in all:", total)


if __name__ == "__main__":
    main()
