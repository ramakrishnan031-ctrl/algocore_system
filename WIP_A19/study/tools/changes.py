"""changes.py V1DIR OUT: every changed line of the nine STUDY files, the first version (old package) against Revision 1"""
import difflib,glob,os,sys
o=["A19 STUDY, REVISION 1: EVERY CHANGED LINE AGAINST THE FIRST VERSION (machine-made; '-' the old line, '+' the new line, '@@' the place)",""]
for p in ['pub/A19_STUDY_2026-12-27.md']+sorted(glob.glob('pub/evidence/*')):
    b=os.path.basename(p); x=open(f'{sys.argv[1]}/{b}',encoding='utf-8').read(); y=open(p,encoding='utf-8').read()
    o+=['='*100,b,'UNCHANGED (word for word)' if x==y else '']
    o+=[l for l in list(difflib.unified_diff(x.split('\n'),y.split('\n'),lineterm='',n=0))[2:]]+['']
open(sys.argv[2],'w',encoding='utf-8').write('\n'.join(o)+'\nEND\n'); print(len(o))
