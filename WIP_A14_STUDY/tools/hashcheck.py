"""Checks every commit-like hex word in backticks of the evidence files and the STUDY against the legacy clone and the algocore clone (read-only git)."""
import re,glob,subprocess,sys
A="/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot"; B="/home/user/algocore_system"
S="/home/user/a14/study/"
def ok(c,h): return subprocess.run(["git","-C",c,"rev-parse","--verify","--quiet",h],capture_output=True,text=True).stdout.strip()
seen={}
for f in sorted(glob.glob(S+"ev/*.md")+glob.glob(S+"root"+"/*.md")+sys.argv[1:]):
    for n,l in enumerate(open(f,encoding="utf-8"),1):
        for h in re.findall(r"(?<![0-9a-zA-Z/_.-])([0-9a-f]{7,40})(?![0-9a-zA-Z_-])",l):
            if h.isdigit() and len(h)==8: continue
            if len(h)==16: continue  # shortened SHA-256 values of the inventory
            seen.setdefault(h,[]).append((f.split("/")[-1][:24],n))
for h,w in sorted(seen.items()):
    a,b=ok(A,h),ok(B,h)
    print(h,"LEGACY" if a else ("ALGO" if b else "** NOT FOUND"),w[:4])
