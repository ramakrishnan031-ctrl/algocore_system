"""Write the 7-character commit IDs 970aabf and 0d819dc as 8 characters (lesson L-08). Usage: python3 -I -B ids8.py <file>..."""
import sys, re
for p in sys.argv[1:]:
    t = open(p, encoding="utf-8").read()
    t2, n1 = re.subn(r"970aabf(?![0-9a-f])", "970aabf3", t)
    t2, n2 = re.subn(r"0d819dc(?![0-9a-f])", "0d819dce", t2)
    if n1 or n2:
        open(p, "w", encoding="utf-8").write(t2)
    print(f"{p.rsplit('/',1)[-1]}: 970aabf->970aabf3 {n1}; 0d819dc->0d819dce {n2}")
