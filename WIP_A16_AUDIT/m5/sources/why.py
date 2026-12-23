import re,subprocess,hashlib
F="/home/user/algocore_system"; N="89e118ae1e7b0e48ab4c8abb11dd86562b12cc9a"
sh=lambda p: subprocess.run(["git","-C",F,"show",f"{N}:{p}"],capture_output=True,check=True).stdout
t=open("/home/user/a16_work/m5/sources/src/A01_TO_A13_AND_A16_RECONCILED_TOPIC_RECORDS_COMBINED_2026-12-23_APPROVED.md","rb").read().decode()
for p,n,h,x in re.findall(r"^=== FILE: (\S+) \((\d+) lines; sha256 (\w+)\) ===\n(.*?)^=== END OF FILE: \1 ===$",t,re.S|re.M):
    b=sh(p); d=b.decode()
    print(p.rsplit("/")[-1][:3], "blob sha ok",hashlib.sha256(b).hexdigest()==h,"text equal",d==x,"CR",b.count(b"\r"),"ends nl",b.endswith(b"\n"),"extra",repr(x[len(d):]) if x.startswith(d) else "differs")
