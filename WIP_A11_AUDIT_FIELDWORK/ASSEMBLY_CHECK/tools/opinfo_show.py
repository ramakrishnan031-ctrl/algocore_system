import json
d=json.load(open('/home/user/a11_audit_fieldwork/ASSEMBLY_CHECK/tools/out/opinfo.json'))
ops={json.loads(l)['op_id']:json.loads(l) for l in open('/home/user/a11_audit_fieldwork/ASSEMBLY/ASSEMBLY_OPERATIONS.jsonl',encoding='utf-8')}
for k,v in d.items():
    if v['count_all']!=1 or v['count_region']!=1 or not v['inside'] or v.get('overlap'):
        print(k,v,ops[k]['kind'],repr(ops[k]['old'][:120]))
