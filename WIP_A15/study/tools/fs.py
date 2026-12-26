"""fs.py REGEX [width]: finds statements in the evidence files by text; prints ID, file and the text around the hit."""
import re, glob, sys
P = re.compile(sys.argv[1], re.I); W = int(sys.argv[2]) if len(sys.argv) > 2 else 110
for f in sorted(glob.glob("/home/user/a15/study/ev/*.md")):
    for n, l in enumerate(open(f, encoding="utf-8").read().split("\n"), 1):
        m = P.search(l)
        if m:
            i = re.match(r"(?:- |\| )([A-Z]{2}-[SUP]\d{3})", l); a = max(0, m.start() - W)
            print(f"{i.group(1) if i else f.split('/')[-1][4:20] + ':' + str(n)} …{l[a:m.end() + W]}…")
