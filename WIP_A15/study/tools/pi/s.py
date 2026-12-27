"""s.py ID…: prints statements of the evidence files in full. Read-only."""
import sys, re, glob
ST = {}
for f in glob.glob("/home/user/a15/study/ev/*.md"):
    for l in open(f, encoding="utf-8"):
        m = re.match(r"- ([A-Z]{2}-[SUPQ]\d{2,3})\b[:,]? ?(.*)", l)
        if m: ST[m.group(1)] = m.group(2)
for i in sys.argv[1:]:
    m = re.match(r"([A-Z]{2}-[SUPQ])(\d+)-(\d+)$", i)
    for k in ([f"{m.group(1)}{x:0{len(m.group(2))}d}" for x in range(int(m.group(2)), int(m.group(3)) + 1)] if m else [i]):
        if k in ST: print("*", k, ST[k])
