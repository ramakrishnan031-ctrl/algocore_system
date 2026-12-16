"""Section I: every line of the AUDIT and the intent-sources file that names P7-S129, P7-S130 or P7-S132; counts the
lines that carry "OPEN FOR RAMA" on the same line and prints the others (short context) for reading; also prints any
line that pairs one of the three IDs with a status word other than OPEN FOR RAMA ("answered", "allocation note",
"CLOSED", "resolved", "owner topic").
Usage: python3 -I -B i_open.py [ctx]
"""
import re, sys

F = "/home/user/a11_audit_fieldwork/ASSEMBLY/"
FILES = ["A11_AUDIT_2026-12-16.md", "evidence/A11_AUDIT_INTENT_SOURCES_2026-12-16.md"]
ID = re.compile(r"P7-S1(?:29|30|32)\b")
BAD = re.compile(r"P7-S1(?:29|30|32)\b[^.;|]{0,40}\b(?:is|are|was|stays?) (?:answered|an allocation note|closed|resolved)|"
                 r"P7-S1(?:29|30|32)\b[^.;|]{0,30}\banswered by|owner topic (?:of|for) P7-S1(?:29|30|32)", re.I)


def main():
    ctx = int(sys.argv[1]) if len(sys.argv) > 1 else 120
    for f in FILES:
        lines = open(F + f, encoding="utf-8").read().split("\n")
        n = w = 0
        sec = ""
        for i, l in enumerate(lines):
            m = re.match(r"^(#{2,4}) (\d+(?:\.\d+)*)", l)
            if m:
                sec = m.group(2)
            if not ID.search(l):
                continue
            n += 1
            if BAD.search(l):
                print("STATUS-WORD %s L%d [%s]: %s" % (f[:10], i + 1, sec, l[:ctx * 2]))
            if "OPEN FOR RAMA" in l:
                w += 1
            else:
                mm = ID.search(l)
                a = max(0, mm.start() - ctx)
                print("NO-MARK %s L%d [%s]: ...%s..." % (f[:10], i + 1, sec, l[a:mm.end() + ctx]))
        print("== %s: %d lines name P7-S129/S130/S132; %d carry OPEN FOR RAMA on the line" % (f, n, w))


if __name__ == "__main__":
    main()
