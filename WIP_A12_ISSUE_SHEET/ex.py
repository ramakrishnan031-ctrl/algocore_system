import re,sys
t=open('/home/user/a12_work/audit/assembled_r2/A12_AUDIT_2026-12-21.md',encoding='utf-8').read()
R={}
for m in re.finditer(r'(?ms)^##### ((?:AM|EQ|AR|EJ)-\d\d) — (.*?)\n(.*?)(?=^#{2,5} |\Z)',t):
    f=dict((a.strip(),b.strip()) for a,b in re.findall(r'(?m)^- \*\*(.+?):\*\* (.*)$',m[3]))
    R[m[1]]=(m[2],f)
if __name__=='__main__':
    ids=[i for i in R if i.startswith(sys.argv[1])]
    lo,hi=int(sys.argv[2]),int(sys.argv[3]); n=int(sys.argv[4])
    for i in ids[lo:hi]:
        f=R[i][1]; print('##',i,'| SEV:',f.get('Severity or impact','?')[:n]); print('   ACT:',f.get('Actual behaviour and effective value','?')[:n*2])
