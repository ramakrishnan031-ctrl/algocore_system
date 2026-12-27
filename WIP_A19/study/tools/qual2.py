"""qual2.py: step 2: of the rows left by qual.py, those whose finding, actual-behaviour or impact cell names an order, position, protection, limit, kill or money record with an adverse outcome word."""
import re, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import qual
OBJ = r"\b(order|orders|position|positions|stop|SL|TGT|GTT|exit|exits|entry|entries|trade|trades|capital|loss|P&L|pnl|limit|cap|kill|HARD_KILL|SOFT_KILL|quantity|qty|fill|fills|reserv\w*|flatten|square-?off|sizing|margin|protection|signal|signals)\b"
BAD = r"(?i)\b(naked|unprotected|without (a |its |any )?(protect\w*|stop|SL|check|limit|cancel\w*|alert)|no (stop|protect\w*|exit|order|alert|check|cancel)|never|not (cancelled|canceled|placed|counted|recorded|closed|checked|seen|read|sent|blocked|stopped|tested|reset|released|updated|verified|applied)|twice|second|duplicate\w*|double\w*|again|repeat\w*|lost|missed|missing|miss|skip\w*|bypass\w*|pass(es)? by|fails? open|wrong\w*|differ\w*|oversell|over-sell|overs\w*|stale|left (open|working|resting)|orphan\w*|remains|stays|ignored?|exceed\w*|overwrit\w*|silent\w*|unguarded|race\w*|zero|0\.0|swallow\w*|only logged|cleared|clears)\b"
def main():
    Q, R = qual.main(); o = []
    for r in Q:
        t = r["finding"] + " ;; " + r["sev"]; 
        if re.search(OBJ, t) and re.search(BAD, t): o.append(r)
    return o, Q
if __name__ == "__main__":
    import collections
    o, Q = main(); print(len(Q), "->", len(o), collections.Counter(r["topic"] for r in o))
    T = sys.argv[1].split(",") if len(sys.argv) > 1 else []
    for r in o:
        if r["topic"] in T:
            s = re.sub(r"\(AUDIT line \d+\)|\(…\)|\*\*", "", r["sev"]).strip(); s = "" if re.match(r"(?i)not established\.?$", s) else s
            print(r["topic"][1:] + " " + r["id"] + " | " + r["finding"][:260] + (" | " + s[:200] if s else ""))
