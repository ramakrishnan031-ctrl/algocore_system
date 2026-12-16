"""Compare the IS rows' kind, label and date with an independent classification of the source cell.
Usage: python3 -I -B g_kind.py [dates|kinds|labels|all]
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g_check as G  # noqa: E402

MON = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)"


def own_kind(src):
    s = G.unexpand(src)
    low = s.lower()
    if re.search(r"decision register|\bD-\d{2}\b", s):
        return "decision"
    if re.search(r"open issues register|\bOIR\b|_AUDIT_|AUDIT L\d|\bRTR\b|RECONCILED|A\d\d [A-Z]{2}-\d|A\d\d AUDIT|algocore_system", s):
        return "record"
    files = G.PATHRX.findall(s.replace("`", ""))
    first = files[0] if files else ""
    if re.match(r"^spec\b", s):
        first = G.SPEC
    if not first:
        m = re.match(r"^\W*([A-Z][A-Z0-9]{1,4})\b", s)
        if m and m.group(1) in G.ABBR:
            first = G.ABBR[m.group(1)]
    if first.startswith("tests/") or "/test_" in first:
        return "test"
    if first.startswith("docs/") or first.endswith((".md", ".txt")):
        return "document"
    if first.endswith((".yaml", ".yml")):
        return "configuration"
    if first.endswith((".py", ".sql")):
        return "code"
    return "unknown:" + low[:30]


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    isrows, mapping, _ = G.parse_is()
    inv = {}
    for k, v in mapping.items():
        inv.setdefault(v, []).append(k)
    tally = {}
    for isn in sorted(isrows):
        c = isrows[isn]["cells"]
        kind, src, date, quote, label = c[1], c[2], c[3], c[4], c[5]
        ok = own_kind(src)
        key = (kind, ok, label)
        tally[key] = tally.get(key, 0) + 1
        ids = ",".join(sorted(inv.get(isn, [])))
        if mode == "list":
            want = {("configuration", "code"), ("configuration", "document"), ("document", "code"), ("test (stated expectation)", "code"),
                    ("document", "record"), ("test (stated expectation)", "document"), ("code text (comment, docstring or name)", "record")}
            if (kind, ok) in want or ok.startswith("unknown") and kind != "earlier project record":
                print("KIND\t%s\t%s\tkind=%s\town=%s\t%s\t||\t%s" % (isn, ids, kind, ok, G.unexpand(src)[:110], quote[:90]))
        if mode in ("dates", "all") and date != "not stated":
            # where does the date token occur?
            where = "src" if date in src else ("quote" if date in quote else "NOWHERE")
            i = (src if where == "src" else quote).find(date)
            ctx = (src if where == "src" else quote)[max(0, i - 50):i + len(date) + 30] if i >= 0 else ""
            print("DATE\t%s\t%s\t%s\t%s\t%s" % (isn, ids, date, where, ctx.replace("\t", " ")))
        if mode in ("dates", "all") and date == "not stated":
            m = re.search(r"\b\d{1,2}[- ]?%s|%s[- ]?\d{4}|\b20\d\d-\d\d(?:-\d\d)?\b|\b\d{1,2}%s\d{4}\b" % (MON, MON, MON.lower()), src + " " + quote)
            if m:
                print("NODATE\t%s\t%s\t%s\t%s" % (isn, ids, m.group(0), (src + " " + quote)[max(0, m.start() - 50):m.end() + 30].replace("\t", " ")))
    if mode in ("kinds", "labels", "all"):
        for k, v in sorted(tally.items(), key=lambda x: -x[1]):
            print("TALLY\t%d\tkind=%s\town=%s\tlabel=%s" % (v, k[0], k[1], k[2]))


if __name__ == "__main__":
    main()
