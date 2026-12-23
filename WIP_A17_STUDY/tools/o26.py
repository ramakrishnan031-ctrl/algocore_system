exec(open("/home/user/a17/study/tools/items17.py").read().split('if __name__=="__main__"')[0])
W="A01 C14,A02 F-06,A02 F-26,A02 K-15,A03 H-18,A03 N-08,A03 N-13,A03 E-15,A03 E-16,A03 G-03,A03 G-16,A03 G-28,A03 G-29,A03 Z-25,A04 CL-02,A04 TT-01,A04 TT-12,A04 TT-13,A04 TT-14,A05 IN-12,A05 IR-14,A05 XC-09,A06 WI-24,A08 FC-03,A12 EJ-04,A01 S-54,A06 XA-05".split(",")
for w in W:
    t,x=w.split(); a=AFR.get((t,x)); 
    if a: c=a[1]; print("#",w,"|",c[3][:420],"|",c[10][:80],"|",c[14][:60])
    else:
        b=blocks(t).get(x); print("#",w,"NO AFR",b and " ".join(b[1])[:700])
