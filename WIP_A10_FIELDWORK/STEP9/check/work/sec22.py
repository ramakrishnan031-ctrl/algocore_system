import sys,re;sys.path.insert(0,'.')
from lib import lines,src,oir_entries
A=lines('AUDIT'); S=lines('STUDY'); F=lines('AFR'); T=lines('TCR')
E=oir_entries()
def inl(L,n,q): return q in L[n-1]
def inr(L,a,b,q): return [i+1 for i in range(a-1,b) if q in L[i]]
chk=[
('A',882,'(latent; with MATCH parts; KNOWN DEFECT contested, not given)'),
('A',890,'ISSUE (latent), with MATCH parts.'),
('A',898,'(latent; proposed ISSUE)'),
('A',904,'Result and classification (proposed at check)'),
('A',904,'ISSUE (latent).'),
('A',961,'proposed ISSUE (latent)'),
('A',2383,'a delay is not a kind that the definition of "latent" lists (section 1.6); both records carry no severity word, their occurrence UNKNOWN / NOT ESTABLISHED'),
('A',2383,'"latent" 23 to 21'),
('A',892,'no severity word (Claude\'s independent check, CD-11: a delay is not a kind that the section 1.6 definition of "latent" lists)'),
('A',905,'no severity word (Claude\'s independent check, CD-11)'),
('A',2353,'AE-16 and AE-36 carry no severity word since Claude\'s independent check, CD-11'),
('A',962,'AE-16 and AE-36 (added at check: AE-M01) carry no severity word (Claude\'s independent check, CD-11)'),
('A',1961,'(3) `trigger_pct` and `step_pct` read without fallback:'),
('A',3,"for ChatGPT's review"),
('S',3,"submitted for ChatGPT's step-5 re-review"),
]
for k,n,q in chk:
    L={'A':A,'S':S}[k]; print(k,n,inl(L,n,q),q[:70])
print('2357',A[2356][:200])
print('2244',A[2243][:300]); print('2245',A[2244][:300])
print('1961 end', repr(A[1960][-120:]))
print('905/904 start', A[903][:120])
# 5.6 still says proposed for AE-36?
print('961',A[960][:400])
# AFR quotes
for q in ['the difference','for the RECONCILED TOPIC RECORD (ChatGPT\'s step-8 review of 10-Dec-2026)','their result fields, and AE-16\'s title, say "latent"']:
    print('AFR',inr(F,1767,1900,q),q)
print(F[1772][:3000])
