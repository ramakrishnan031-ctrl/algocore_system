import sys,re
sys.argv=[sys.argv[0]]+sys.argv[1:]
exec(open("/home/user/a16_work/study/tools/items.py").read().split('if __name__=="__main__"')[0])
want=sys.argv[1:]; B={}
for t,x in POP:
    if want and t not in want: continue
    B.setdefault(t,blocks(t)); a=AFR.get((t,x)); b=B[t].get(x)
    print(f"\n## {t} {x}",("| "+a[1][3][:260]+" | CL "+a[1][10][:60]+" | ST "+a[1][14]) if a else "NO AFR")
    if a: print(" FACT:",a[1][7][:420] if len(a[1])>7 else "")
    if b:
        tx=" ".join(s.strip() for s in b[1])
        if not a: print(" TEXT:",tx[:800])
        for m in re.finditer(r"[^;|]*\bA16\b[^;|]*",tx): print("  A16>",m.group(0).strip()[-300:])
