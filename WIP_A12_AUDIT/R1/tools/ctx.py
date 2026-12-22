"""ctx.py <regex> <files...>: print context of matches with the record they are in."""
import re,sys
rx=re.compile(sys.argv[1])
for f in sys.argv[2:]:
    rec="";
    for i,l in enumerate(open(f,encoding="utf-8"),1):
        m=re.match(r"##### (\S+)",l) or re.match(r"\| ((?:AM|EQ|AR|EJ)-\d+) \|",l) or re.match(r"(### \S+)",l)
        if m: rec=m.group(1)
        for k,x in enumerate(rx.finditer(l)):
            if k>1: break
            print(f"{f}:{i} [{rec}] ...{l[max(0,x.start()-170):x.end()+200].strip()}")
