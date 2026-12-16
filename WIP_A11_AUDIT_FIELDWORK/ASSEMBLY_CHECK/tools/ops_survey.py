import json, sys, collections, re
ops=[json.loads(l) for l in open('/home/user/a11_audit_fieldwork/ASSEMBLY/ASSEMBLY_OPERATIONS.jsonl',encoding='utf-8')]
print(len(ops))
c=collections.Counter((o['part'],o['kind']) for o in ops)
for k in sorted(c): print(k,c[k])
refs=collections.Counter(re.sub(r'[A-Z]{2}-\d+|\d+','#',o['reference']) for o in ops)
for k,v in refs.most_common(80): print(v,k)
print(set(o.keys()) for o in ops[:1])
