"""rows and units for the D-77 scope (26 files in full, 2 in part). Reuses matrix/m.py and u.py with the wider exclusion of D6."""
import sys; sys.path[:0]=['/home/user/a15/study/matrix','/home/user/a15/study/nav']
import m,u,collections
OUT_SP=m.OUT|set(range(10,24))|set(range(30,36))|set(range(40,49))|{187,200}
OUT_CL={70,71,72}
def kind(st):
    e=[];r=[]
    for p,k,i in st:
        if p in('RP','DB','DP') or (p=='SP' and k=='S' and i in OUT_SP) or (p=='CL' and k=='S' and i in OUT_CL): e.append((p,k,i))
        elif p in('CL','SP','CT'): r.append((p,k,i))
    return e,r
m.kind=kind
def table():
    R=[]
    for r in m.rows():
        if r['k'] in('E','N'): r['u']=None; R.append(r); continue
        us=u.rowunits(r); r['u']=next((x for x in us if x!=10),us[0]); r['us']=sorted(set(us)); R.append(r)
    return R
if __name__=='__main__':
    R=table(); want=sys.argv[1] if len(sys.argv)>1 else None
    if want is None:
        print(collections.Counter((r['k'],r['d']) for r in R)); print(collections.Counter((r['u'],r['d']) for r in R if r['u']))
    else:
        w=int(want); full=len(sys.argv)>2
        for r in R:
            if r['u']==w and (r['d']=='A' or full): print(f"[{r['d']}|{r['k']}] {r['name']} {r['num']} {r['item']} | {r['side']} | {r['stm']}\n")
