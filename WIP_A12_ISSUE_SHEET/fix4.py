p='data.py';s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("failed reads and failed late exits are not counted as failures (points 1 and 3 of the record only).","a failed read of the order list, or of the positions in the last sweep, is not counted as a failure (points 1 and 3 of the record only).")
open(p,'w',encoding='utf-8').write(s)
p='build.py';s=open(p,encoding='utf-8').read()
r("one entry for each question you leave OPEN and each finding or group you leave T3.","one entry for each question or reading you leave OPEN and each finding or group you leave T3.")
open(p,'w',encoding='utf-8').write(s)
