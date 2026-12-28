import sys,re,hashlib,subprocess
for f in sys.argv[1:]:
    t=open(f,encoding="utf-8").read(); n=0
    for m in re.finditer(r"^=== FILE: (\S+) \((\d+) lines; sha256 (\w+)\) ===\n",t,re.M):
        b=t[m.end():t.index("=== END OF FILE: "+m[1],m.end())]; g=subprocess.run(["git","-C","full","show","HEAD:"+m[1]],capture_output=True,check=True).stdout
        assert hashlib.sha256(g).hexdigest()==m[3] and (b.encode()==g or b.encode()==g+b"\n"),m[1]; n+=1
    print(f,n,"parts identical")
