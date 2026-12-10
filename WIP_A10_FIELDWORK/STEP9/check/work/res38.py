import sys, re
sys.path.insert(0, '/home/claude/a10_fieldwork/STEP9/check/work'); import lib
A = lib.lines('AUDIT'); B = lib.blocks(); O = lib.src('OIR')
h11 = {}
for i in range(2222, 2308):
    m = re.match(r'- \*\*((?:AE|AS|AL|AX)-\d+)\*\* — (.*?) — (.*)$', A[i])
    if m: h11[m.group(1)] = m.group(2)
same=0; diff=[]
for rid,h in h11.items():
    s,e,t = B[rid]
    rf = [l for l in t if l.startswith('- **Result and classification')]
    if not rf: diff.append((rid,'no field')); continue
    body = re.sub(r'^- \*\*Result and classification[^*]*:\*\* ', '', rf[0])
    hh = re.sub(r' \((POINT FOR CLAUDE|CONFLICT)[^)]*\)', '', h).rstrip('.').strip()
    if body.startswith(hh): same+=1
    else: diff.append((rid, hh[:60], body[:60]))
print('same', same); 
for d in diff: print(d)
# OIR resolution point (1) phrase
ph = "the finding's result, classification, severity words and latent labels as in the AUDIT"
print('phrase count in OIR:', O.count(ph))
