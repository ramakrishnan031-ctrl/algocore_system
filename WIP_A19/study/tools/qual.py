"""qual.py: step 1 of the ISSUE selection (D-80, A2): ISSUE rows of the Audit Findings Register that no approved record labels KNOWN DEFECT (given or contested)
and whose own classification and impact cells do not mark them minor, latent or documents-only."""
import re, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from afr import rows
GIVEN = "A01 C1 C2 C3 C9 C10g M-33 S-11 S-39;A02 T-01 F-20;A03 P-01 R-04 U-03 U-07 U-12 U-13 U-14 E-09 J-06 J-12 Z-02;A04 RD-01 RL-03 MO-03 MO-09;A06 PQ-07;A07 SX-10;A08 FC-06 FC-07 SC-01;A10 AS-08;A12 AM-02 AM-06 EQ-13 EQ-21;A14 SV-01 DV-01 WT-01 NC-01;A15 MD-01 XR-01 SM-01 TW-01"
CONT = "A08 RT-01 VO-08 XW-02;A09 PD-06 PD-11 PD-14 RE-02 RE-03 RE-04 RE-15 RE-28 FL-01 FL-03 FL-13 FL-15 LR-06 LR-17 GA-01;A10 AE-16;A11 RQ-06 RQ-26 XF-22 GT-13 GT-18;A12 AM-08 EQ-02 EQ-19 EQ-09 AR-28 AR-29 AR-44 EQ-28 AR-46;A13 KE-04 KE-09 RV-10;A14 DV-02 WT-05;A15 TW-04;A16 SD-07 JR-07 CW-01 CW-14 CW-17 CW-20 JR-02 JR-08 JR-15 JR-18 CW-21;A17 UN-06 DH-05 SE-01 SE-03 SE-12;A20 TR-01"
def S(s): return {(p.split()[0], i) for p in s.split(";") for i in p.split()[1:]}
GIVEN, CONT = S(GIVEN), S(CONT)
def word(r):
    t = r["cls"] + " ;; " + r["sev"]
    t = re.sub(r"(?i)\b(not|no|never|neither|nor)\s+(\"|“)?(minor|latent)\b[^;.]{0,20}", " ", t)
    t = re.sub(r"(?i)(minor|latent)\W+(is |are )?not\b", " ", t)
    return re.search(r"(?i)\b(minor|latent|documentation only|documents only|records only|wording only)\b", t)
def main():
    R = rows(); ks = {(r["topic"], r["id"]) for r in R}
    assert GIVEN <= ks and CONT <= ks, (GIVEN - ks, CONT - ks)
    return [r for r in R if r["cls"].lstrip("* ").startswith("ISSUE") and (r["topic"], r["id"]) not in GIVEN | CONT and not word(r)], R
if __name__ == "__main__":
    import collections
    Q, R = main(); I = [r for r in R if r["cls"].lstrip("* ").startswith("ISSUE")]
    print("rows", len(R), "ISSUE", len(I), "given", len(GIVEN), "contested", len(CONT), "marked minor or latent", sum(bool(word(r)) for r in I if (r["topic"], r["id"]) not in GIVEN | CONT), "left", len(Q))
    print(collections.Counter(r["topic"] for r in Q))
