import sys,re
sys.path.insert(0,'/home/user/a14/open/tools'); sys.argv=['x','/home/user/algocore_system','A14']
import owntext, rows as R
R.root='/home/user/algocore_system'
def handed():
    O=R.own('A14'); h={}
    for t,v in O.items():
        for ln,c in v:
            txt=' '.join(c[1:]) if t not in('A12','A13','A16','A17') else c[-1] if len(c[-1])>3 else c[-2]
            h.setdefault(t,set()).update(re.findall(r'[A-Z]{1,3}-?\d+[a-z]?',txt))
    h['A11']=set('FP-13 RQ-22 RQ-48 SB-16 SB-01 SB-27 SB-45 XF-10 XF-32 XF-51 XF-60 XF-61 GT-40 GT-50 GT-13 GT-16 GT-21 GT-24 SH-15 LC-08'.split())
    return h
if __name__=='__main__':
    h=handed(); tot=0
    for t,r in owntext.run().items():
        k=[x for x in r if x not in h.get(t,set()) and x!='Q23']; tot+=len(k)
        print(t,len(h.get(t,())),len(k),k)
    print(tot)
