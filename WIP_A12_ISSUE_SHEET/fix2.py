p='data.py';s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('The sources ask for four different reactions, from "stop new trades and alert" to "leave it".','The sources ask for different reactions, from "stop new trades and alert" to "leave it".')
r('the reconciler and the 15:17 square-off left them alone. Two legacy notes, both attributed to you, say opposite things: "the system manages only system trades", and "the account is system-only, any other position is an anomaly".','the reconciler left them alone, and so did the 15:17 square-off unless the system had traded the same symbol that day. Two legacy notes, both attributed to you, point in opposite directions: "the system manages only system trades", and "any position in the Zerodha book the system did not open is an anomaly, not a manual trade".')
r('What the old system did: a market order without a protection band in both cases, which the broker\\\'s published rule from 1-Apr-2026 says is rejected.','What the old system did: the 15:17 square-off sent a market order without a protection band in both cases. The reconciler sent such market orders directly in its emergency exits, except under a hard kill when it had a price (then a limit order). The broker\\\'s published rule from 1-Apr-2026 says that market orders without a protection band are rejected.')
open(p,'w',encoding='utf-8').write(s)
