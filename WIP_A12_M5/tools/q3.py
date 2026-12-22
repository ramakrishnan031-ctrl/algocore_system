import sys; sys.path.insert(0,'/home/user/a12_work/m5/tools')
from m5lib import *
import re
pat=sys.argv[1]
for k in ("STUDY","EM","RC","SN","INV"):
    for n,l in enumerate(L[k],1):
        if re.search(pat,l): print(k,n,l[:700]); print()
