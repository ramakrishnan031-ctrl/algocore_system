"""utf_facts.py FROM TO: for each UT-F row the remark and, from the syntax tree, the production names imported, the names constructed and the stand-ins, for the check of the column 'real or replaced'"""
import re,ast,sys,collections
R='/home/user/a19plain/tests/unit/'
for l in open('out/ut.md'):
    m=re.match(r'\| UT-F(\d+) \|',l)
    if not m or not int(sys.argv[1])<=int(m[1])<=int(sys.argv[2]): continue
    print('\n##',l.strip()[:900])
    f=re.search(r'(test_\w+\.py)',l)[1]
    T=ast.parse(open(R+f).read()); imp=set(); cons=collections.Counter(); cls=[]
    for n in ast.walk(T):
        if isinstance(n,ast.ImportFrom) and n.module and re.match(r'(core|orders|capital|broker|strategies|signals|scripts|monitoring|reconcil|kill|main|screening|entry|sr_|sectors|alerts|ops|utils|tests|market|risk|webhook|notif|analytics|config|run_|adapters|brokers|reports|jobs|screener|sizing|execution)',n.module): imp|={a.asname or a.name for a in n.names}
        if isinstance(n,ast.ClassDef) and not n.name.startswith('Test'): cls.append(n.name)
        if isinstance(n,ast.Call):
            c=n.func; k=c.id if isinstance(c,ast.Name) else c.attr if isinstance(c,ast.Attribute) else ''
            if k[:1].isupper() or k in('patch','object'): cons[k]+=1
    print('  real built:',', '.join(f'{k}x{v}' for k,v in cons.most_common() if k in imp)[:330])
    print('  mocks:',{k:cons[k] for k in('MagicMock','Mock','SimpleNamespace','patch','object') if cons[k]},'classes:',', '.join(cls)[:260])
