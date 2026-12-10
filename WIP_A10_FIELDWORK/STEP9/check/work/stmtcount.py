# Checker's statement count: table data rows + sentences in prose lines (headings excluded), per numbered section.
import sys,re,collections;sys.path.insert(0,'.')
import lib
L=lib.rec(); sec='header'; cnt=collections.Counter(); rows=collections.Counter(); sents=collections.Counter()
for l in L:
    m=re.match(r'## (\d+)\. ',l)
    if m: sec=int(m.group(1)); continue
    if l.startswith('#') or not l.strip(): continue
    if l.startswith('|'):
        if re.match(r'\|\s*-',l) or re.match(r'\|[-| :]+\|$',l): continue
        rows[sec]+=1; continue
    t=re.sub(r'`[^`]*`','X',l)
    t=re.sub(r'"[^"]*"','Q',t)
    n=len([s for s in re.split(r'(?<=[.!?])\s+(?=[A-Z*(\[])',t) if s.strip()])
    sents[sec]+=n
hdr=[k for k in rows if k=='header']+[k for k in sents if k=='header']
tot=0
for k in ['header']+list(range(1,25)):
    r=rows.get(k,0); s=sents.get(k,0); tot+=r+s
    print(k, 'table rows',r,'sentences',s)
print('sections', 24, '+ header; statements', tot, '(table header rows excluded:', sum(1 for l in L if l.startswith('|') and not re.match(r'\|[-| :]+\|$',l))-sum(rows.values()),')')
