# Checker's ID check: every identifier in the record must occur in a committed source; A10 record IDs must be AUDIT blocks.
import sys,re,subprocess;sys.path.insert(0,'.')
import lib
target=sys.argv[1] if len(sys.argv)>1 else lib.REC
R=open(target,encoding='utf-8').read()
S={k:lib.src(k) for k in lib.P}
ALL='\n'.join(S.values())
B=lib.blocks(); E=lib.oir_entries()
pat=r'\b(?:A10-(?:AP|U|Q)-\d+|A\d\d-\d+|(?:AE|AS|AL|AX)-(?:M)?\d+|CD-\d+|IC-\d+|IS-\d+|RS-\d+|D-\d+|P\d[A]?-[SM]\d+|INV-S\d+|OI-\d+|M-\d+|K-\d+|R\d+|C\d+|T[123]|LR-\d+|DC-\d+|R-\d+|MO-\d+|OA-\d+|RT-\d+|CS-\d+|CL-\d+|CG-\d+|RE-\d+|P-\d+|K-\d+|B-\d+)\b'
ids=sorted(set(re.findall(pat,R)))
missing=[]
for x in ids:
    if re.fullmatch(r'(?:R|C)\d+|T[123]|K-\d+|M-\d+',x): continue
    if x not in ALL: missing.append(x)
print('distinct IDs',len(ids)); print('not in A10 sources/registers:',missing)
rid=sorted(set(re.findall(r'\b(?:AE|AS|AL|AX)-\d+\b',R)))
print('record IDs',len(rid),'not AUDIT blocks:',[x for x in rid if x not in B])
oid=sorted(set(re.findall(r'\bA10-\d\d\b',R))); print('A10-nn',len(oid),[x for x in oid if x not in E])
dids=sorted(set(re.findall(r'\bD-\d+\b',R)),key=lambda s:int(s[2:]))
DR=S['DR']; print('D-ids',dids,[d for d in dids if not re.search(r'^## '+d+r' ',DR,re.M)])
