import sys; sys.path.insert(0,'/home/user/a12_work/m5/tools')
from m5lib import *
s=oir_section()
t='\n'.join('%d %s'%(n,l[:1500]) for n,l in s)
print(len(t)); print(t[:29000])
