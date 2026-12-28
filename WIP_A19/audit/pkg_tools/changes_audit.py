"""changes_audit.py: every changed line of the three AUDIT files, the first version (sent 28-Dec-2026, 11:47 IST) against Revision 1."""
import difflib
O='/mnt/project-files/a19/audit/chatgpt_package/'; N='/home/user/a19pkgA/package/built/'
o=["A19 AUDIT, REVISION 1: EVERY CHANGED LINE AGAINST THE FIRST VERSION (machine-made; '-' the old line, '+' the new line, '@@' the place)",""]
for b in ['A19_AUDIT_2026-12-28.md','A19_AUDIT_INTENT_SOURCES_2026-12-28.md','A19_AUDIT_COVERAGE_LEDGER_2026-12-28.md']:
    x=open(O+b,encoding='utf-8').read(); y=open(N+b,encoding='utf-8').read(); assert x!=y
    o+=['='*100,b,'']+list(difflib.unified_diff(x.split('\n'),y.split('\n'),lineterm='',n=0))[2:]+['']
open('/home/user/a19pkgA/package/A19_AUDIT_REV1_CHANGES_AGAINST_FIRST_VERSION_2026-12-28.txt','w',encoding='utf-8').write('\n'.join(o)+'\nEND\n'); print(len(o),'lines')
