"""Print snippets of a draft record (read-only helper).
Usage: python3 -I -B snip.py AU<k> <scope> [literal ...] [--w N]
scope as in opsbuild (record ID, sec:n.m, lines:a-b, all). Without literals prints the scope with collapsed
whitespace; with literals prints each whitespace-flexible match with N characters of context (default 160).
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import opsbuild as O  # noqa: E402


def main():
    args = sys.argv[1:]
    w = 160
    if "--w" in args:
        i = args.index("--w")
        w = int(args[i + 1])
        del args[i:i + 2]
    part, scope, lits = args[0], args[1], args[2:]
    text = C.draft_text(part)
    reg = C.region(text)
    s, e = O.scope_span(text, reg, scope)
    if not lits:
        print(text[s:e])
        return
    for lit in lits:
        hits = list(re.finditer(O.flex(lit), text[s:e]))
        print("== %r: %d hit(s) in scope" % (lit, len(hits)))
        for h in hits:
            a, b = s + h.start(), s + h.end()
            print("   ..." + O.collapse(text[max(s, a - w):a]) + " [[" + O.collapse(text[a:b]) + "]] " +
                  O.collapse(text[b:min(e, b + w)]) + "...")


if __name__ == "__main__":
    main()
