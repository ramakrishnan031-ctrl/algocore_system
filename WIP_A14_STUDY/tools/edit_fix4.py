"""Additions found while writing the STUDY (24-Dec-2026): NS-S005 (the word legacy), NS-S019 (no acknowledgement), CS-S005 (calls by owner)."""
import glob
EV="/home/user/a14/study/ev/"
f=lambda k: glob.glob(EV+"A14_"+k+"*.md")[0]
NS,CS=f("SEND_PATH"),f("ALERT_CALL")
E=[
(NS,"Every other value is the constructor's default, and there is no e-mail route. It reads","Every other value is the constructor's default, and there is no e-mail route. It gives the target as a direct identifier, the form that TN itself calls \"legacy\" (L217, L294, L634-641). It reads"),
(NS,"one caller uses the first of these names (CS file).\n","one caller uses the first of these names (CS file).\n- NS-S019 FACT, by a word search and by reading: no A14 file asks for, waits for or stores a person's acknowledgement, and none repeats or raises an alert because nobody has reacted. The step from one channel to the next follows the result of a send only. The word \"escalate\" in CRA (L13, L41-42) means the higher tier for a job alert.\n"),
(CS,"because that function raises nothing (DEL).\n","because that function raises nothing (DEL).\n- CS-S005 FACT, the 118 calls of the first six rows of CS-S002 by the owner of the place, counted by a script over the tables of section 2; they stand in 53 Python files:\n\n| A01 | A03 | A04 | A05 | A06 | A07 | A09 | A10 | A11 | A12 | A13 | A15 | A16 | A17 | A18 | A20 |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n| 14 | 2 | 2 | 5 | 2 | 3 | 1 | 11 | 6 | 25 | 10 | 22 | 7 | 5 | 1 | 2 |\n\n  A01's 14 include the `send` inside MSN's wiring (MAIN L3348). With the 118 come MSN itself and MAIN's own request (A01) and the inline program of `deploy/token_watcher.sh` (A04). A02 and A08 hold no call; the tests (A19) were left out.\n"),
]
if __name__=="__main__":
    for p,a,b in E:
        t=open(p,encoding="utf-8").read(); assert t.count(a)==1,(p[-40:],t.count(a),a[:70]); open(p,"w",encoding="utf-8").write(t.replace(a,b))
    print("done",len(E))
