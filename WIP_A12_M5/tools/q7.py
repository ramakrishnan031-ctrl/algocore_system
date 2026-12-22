import sys; sys.path.insert(0,'/home/user/a12_work/m5/tools')
from m5lib import *
r=records()
import statistics as st
for f in ["Severity or impact","Result and classification","Issue category"]:
    ls=[len(v['f'][f][1]) for v in r.values()]
    print(f, sum(ls), max(ls), st.mean(ls))
print(sum(len(v['title']) for v in r.values()))
for i in ['AM-01','AM-03','AM-08','EQ-01','EQ-18','EQ-28','AR-02','AR-29','EJ-06','EJ-07','EJ-10']:
    print(i, r[i]['f']["Severity or impact"][1]); print('   R:', r[i]['f']["Result and classification"][1][:300])
isr,ic=is_rows()
for k,(n,c) in ic.items(): print(k,len(c),' | '.join(x[:260] for x in c))
i=[n for n,l in enumerate(L['IS']) if l.startswith('| IC-01')][0]
print(L['IS'][i-2][:300])
