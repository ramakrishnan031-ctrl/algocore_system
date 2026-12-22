exec(open("/home/user/a13_work/s2/tools/pop90.py").read().split('if __name__=="__main__"')[0])
want=set(sys.argv[2:])
for t,(n,ids,c) in pop.items():
    if want and t not in want: continue
    al=open(aud(t),encoding="utf-8").read().split("\n")
    for i in ids:
        r=rows[t].get(i)
        title=r[1][3] if r else ""
        cls=r[1][10] if r else "(not in register)"
        # handoff rows
        hs=[]
        for k,l in enumerate(al,1):
            if l.startswith("|"):
                cc=cells(l)
                if len(cc)>=3 and len(cc)<=5 and re.search(r"(?<![\w-])"+re.escape(i)+r"(?![\w-])",cc[0]) and "A13" in " ".join(cc[1:3]): hs.append((k,cc))
        print(f"### {t} {i} [AFR L{r[0] if r else '-'}] {cls[:90]} || {title[:260]}")
        for k,cc in hs[:3]: print(f"   H{k}: "+" | ".join(x[:420] for x in cc[1:]))
        if not r:
            for k,l in enumerate(al,1):
                if re.match(r"#+ .*"+re.escape(i)+r"\b",l) or re.match(r"\| *\*{0,2}"+re.escape(i)+r"\*{0,2} *\|",l): print(f"   A{k}: {l[:420]}"); break
