"""Print windows of text around a regex within a line range of a project file (read-only).
Usage: python3 -I -B g_ctx.py <file> <first line> <last line> <regex> [before] [after]
"""
import re
import sys

ALLOWED = ("/home/user/a11_audit_fieldwork/", "/home/user/algocore_system/")


def main():
    f, a, b, rx = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    before = int(sys.argv[5]) if len(sys.argv) > 5 else 200
    after = int(sys.argv[6]) if len(sys.argv) > 6 else 200
    if not f.startswith(ALLOWED):
        sys.exit("project files only")
    lines = open(f, encoding="utf-8").read().split("\n")
    for n in range(a - 1, min(b, len(lines))):
        for m in re.finditer(rx, lines[n], re.I):
            s = lines[n][max(0, m.start() - before):m.end() + after]
            print("L%d: %s" % (n + 1, s))


if __name__ == "__main__":
    main()
