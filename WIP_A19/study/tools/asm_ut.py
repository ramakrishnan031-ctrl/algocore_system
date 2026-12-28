import re,subprocess
o=subprocess.run(['python3','tools/build_tf.py'],capture_output=True,text=True,check=True).stdout
m=re.match(r'(\d+) (\d+) (\d+) (\{.*?\}) (\{.*\})',o); w=eval(m.group(4)); kd=eval(m.group(5)); FI,TE,AL=m.group(1),m.group(2),int(m.group(3)); h=open('asm/ut_head.md').read()
for k,v in w.items(): h=h.replace('@@W_%s@@'%k,str(v))
g=lambda c,p: sum(v for k,v in kd.items() if k[0]==c and k[2]==p)
for k,v in {'NOTP':AL-w['P'],'ALL':AL,'FILES':FI,'TESTS':format(int(TE),','),'REST':354-int(FI),'KDN':g('KNOWN DEFECT',False),'KDP':g('KNOWN DEFECT',True),'KD':g('KNOWN DEFECT',False)+g('KNOWN DEFECT',True),'ISN':g('ISSUE',False),'ISP':g('ISSUE',True),'IS':g('ISSUE',False)+g('ISSUE',True)}.items(): h=h.replace('@@%s@@'%k,str(v))
t=open('out/tf_table.md').read()
tail="""
## 4. What was not compared, and what changed after the manifest

- UT-S020 FACT, a deviation from D-80 (D3), which has the tests of the parts set aside by D-77 listed and not read: the manifest had taken `test_fix133_trade_journal.py` (5 tests) and `test_gemini_premarket_brief.py` (25) for the findings A03 U-12 and U-14, and both files were read. They test two of the scripts that D-77 (D3) sets aside. When this was noticed, on 27-Dec-2026 before this file was finished, both were taken out: they count as names only, nothing here rests on them, and A03 U-12 and U-14 are not compared. A03 U-13 is not compared either: its function belongs to the old dashboard. The manifest is kept as it was fixed (96 files, 1,192 test functions).
- UT-S021 FACT: two tests were added after the manifest: `test_order_reconciler.py` 1069 and 1100, because no selected test reaches the reconciler's check 6 (A03 R-07). They are not in the counts.
- UT-S022: also not compared: the 30 KNOWN DEFECT findings outside the twelve areas and the ISSUE findings that qualified but were left out by the limit of five an area; both lists stand in the manifest. The inherited items that name A19 are in `A19_INHERITED_ITEMS_2026-12-27.md`.
"""
open('out/ut.md','w').write(h+t+tail); print(o,len(h+t+tail))
