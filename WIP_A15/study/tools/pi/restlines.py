# Reading aid: the AUDIT lines that name A15 outside the ledger's records and outside the hand-off rows, for the topics given.
import re,sys
T=sys.argv[1:]; sys.argv=["x"]
import auditother15 as AO, handrows as HR
h={(t,n) for t,n,*_ in HR.rows()}
import os
W=int(os.environ.get("W","100"))
for t,n,k,c,l in AO.run():
    if (t,n) in h or t not in T: continue
    i=AO.P.search(l).start(); print(f"{t} L{n} {k[0]} [{c.strip()[:22]}] {re.sub(chr(92)+'s+',' ',l[max(0,i-W):i+W+20])}")
