import sys,re,glob; sys.path.insert(0,'/home/user/a14/open/tools'); sys.argv=['x','/home/user/algocore_system','A14']
import owners
for f in sorted(glob.glob(owners.TW+"*/A*_AUDIT_20*.md")):
    o=owners.owners(f); have={a for v in o.values() for a,b,c in v}
    for n,l in enumerate(open(f,encoding='utf-8'),1):
        if 'A14' in l and n not in have:
            m=re.search(r".{0,110}\bA14\b.{0,90}",l.strip()); print(f.split('/')[-1][:3],n,m.group(0) if m else '')
