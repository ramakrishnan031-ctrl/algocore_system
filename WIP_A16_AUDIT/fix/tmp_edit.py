p='fix/e_r1.txt'; t=open(p).read()
b=t.split('\n===\n'); n=len(b)
b=[x for x in b if not x.startswith('is_rows/f6.txt')]
b=[x.replace('tpl/audit_tpl.md ||| SI-S011','tpl/values.txt ||| SI-S011') if 'HT-S021 state' in x else x for x in b]
open(p,'w').write('\n===\n'.join(b)); print(n,len(b))
