"""Part A of the record: label of each clause against the first label of the statements it cites."""
import sys; sys.path.insert(0, '/home/user/a16_work/m5/tools')
from m5lib import *
ST = statements(); S = open(sys.argv[1], encoding='utf-8').read(); A = S[S.index("## 3. A16 in brief"):S.index("## 6. Refinements")]; n = 0
for l in A.split("\n"):
    if l.startswith("|") or not l.strip(): continue
    l2 = re.sub(r"\[refined:.*?\.\]", "", l)
    parts = re.split(r"\b(FACT|INTERPRETATION|HISTORICAL)\b(?=[ :(])", l2)
    if len(parts) == 1 and re.search(r"-S\d\d\d", l2): print("no label:", l2[:120])
    for a, b in zip(parts[1::2], parts[2::2]):
        for k in sorted(expand(b, r"(?:DG|HB|OF|SI)-S")):
            m = re.search(r"%s (FACT|INTERPRETATION|HISTORICAL|OPEN QUESTION|UNKNOWN)" % k, L[ST[k][0]][ST[k][1] - 1]); n += 1
            if not m or m[1] != a: print(a, "cites", k, m and m[1], "|", b[:90])
print("citations compared", n)
