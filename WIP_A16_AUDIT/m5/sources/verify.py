import re,subprocess,hashlib,sys,os
O,F,N=sys.argv[1:]
sh=lambda p: subprocess.run(["git","-C",F,"show",f"{N}:{p}"],capture_output=True,check=True).stdout
R="doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
for f in sorted(os.listdir(O)):
    b=open(os.path.join(O,f),"rb").read()
    if "_AT_89e118a.md" in f:
        n=f.replace("_AT_89e118a",""); p=[x for x in subprocess.run(["git","-C",F,"ls-tree","-r","--name-only",N],capture_output=True,text=True).stdout.split("\n") if x.endswith("/"+n)]
        print("PASS" if len(p)==1 and sh(p[0])==b else "FAIL",f)
    elif "LIST" not in f:
        t=b.decode(); parts=re.findall(r"^=== FILE: (\S+) \((\d+) lines; sha256 (\w+)\) ===\n(.*?)^=== END OF FILE: \1 ===$",t,re.S|re.M)
        ok=all((d:=sh(p).decode())+("" if d.endswith("\n") else "\n")==x and hashlib.sha256(d.encode()).hexdigest()==h and d.count("\n")==int(n) for p,n,h,x in parts)
        print("PASS" if ok and parts else "FAIL",f,len(parts),"parts",[os.path.basename(p)[:3] for p,*_ in parts])
