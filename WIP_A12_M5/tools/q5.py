import sys; sys.path.insert(0,'/home/user/a12_work/m5/tools')
from m5lib import *
s=afr_section()
for n,l in s:
    if not re.match(r'^\| (AM|EQ|AR|EJ)-\d\d',l): print(n,l[:3000])
