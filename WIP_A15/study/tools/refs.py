"""prints the full statements named in an st file, each once: refs.py <st file prefix> [skip-file]; done IDs are kept in tools/refs.done"""
import re,sys,glob,os
W="/home/user/a15/study/"; ev={}
for f in glob.glob(W+"ev/*.md"):
    for l in open(f,encoding="utf-8"):
        m=re.match(r"(?:- |\| )([A-Z]{2}-[SUP]\d{3})\b",l)
        if m: ev[m.group(1)]=l.strip()
D=W+"tools/refs.done"; done=set(open(D).read().split()) if os.path.exists(D) else set()
ids=[]
for f in sys.argv[1:]:
    t=open(glob.glob(W+"asm/st/"+f+"*")[0],encoding="utf-8").read()
    for m in re.finditer(r"\b([A-Z]{2})-([SUP])(\d{3})((?:(?:,| to| and) (?:\1-)?\2?\d{3}\b|(?:,| to| and) S\d{3})*)",t):
        cur=[int(m.group(3))]; pre=m.group(1)+"-"
        kinds=[m.group(2)]; ids.append(pre+m.group(2)+m.group(3)); last=int(m.group(3))
        for s,k,n in re.findall(r"(,| to| and) (?:[A-Z]{2}-)?([SUP])(\d{3})",m.group(4)):
            if s==" to": ids+= [f"{pre}{k}{x:03d}" for x in range(last+1,int(n)+1)]
            else: ids.append(pre+k+n)
            last=int(n)
seen=[]
for i in ids:
    if i in ev and i not in done and i not in seen: seen.append(i)
out="\n".join(ev[i] for i in seen); print(out); print(len(seen),len(out),file=sys.stderr)
open(D,"a").write(" ".join(seen)+"\n")
