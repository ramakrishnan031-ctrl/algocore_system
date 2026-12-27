"""rec.py A01 C14 [A03 E-05 ...] : print the AUDIT record(s) of closed topics (heading block or table row)."""
import sys,re,glob
B='/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/'
a=sys.argv[1:]; lim=2600
if a and a[0].startswith('-n'): lim=int(a.pop(0)[2:])
for t,i in zip(a[::2],a[1::2]):
    fs=sorted(glob.glob(B+t+'_*/'+t+'_AUDIT*.md')+glob.glob(B+t+'_*/audit*/*.md')+glob.glob(B+t+'_*/evidence/*AUDIT*.md')); done=False
    for f in fs:
        L=open(f,encoding='utf-8').read().split('\n')
        for n,l in enumerate(L):
            if re.match(r'#+ \**'+re.escape(i)+r'\b',l):
                k=n+1
                while k<len(L) and not re.match(r'#{1,6} ',L[k]): k+=1
                print(f'== {t} {i} [{f.split("/")[-1]}:{n+1}]'); print('\n'.join(L[n:k])[:lim]); done=True; break
            if re.match(r'\| *\**'+re.escape(i)+r'\** *\|',l) and not done:
                print(f'== {t} {i} row [{f.split("/")[-1]}:{n+1}]'); print(l[:lim]); done=True; break
        if done: break
    if not done: print('== NOT FOUND',t,i)
