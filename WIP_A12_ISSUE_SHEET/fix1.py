p='data.py';s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("The 16:00-hour clean-up job marks","The clean-up job after the close marks")
r("Reading 2: the code\\'s own description promises a second run after any failure, and an uncounted failure breaks that promise, so it is a known defect.","Reading 2: the code\\'s own description promises a second run whenever positions or cancels were left undone, and an uncounted failure breaks that promise, so it is a known defect.")
r("After a crash with an intraday trade open, that day\\'s stored kill stops the restart before the square-off recovery can run.","After a crash with an intraday trade open, a kill stored that day stops the restart before the square-off recovery can run.")
r("What the old system did: it put a new stop at the first level; if the price had already passed that level, it exited at once with a market order.","What the old system did: for a trade with no working stop it put a new stop at the first level, or exited with a market order if the price had already passed that level. For a trade whose stop had disappeared from the broker\\'s list, another check, which runs first, exited at once with a market order.")
open(p,'w',encoding='utf-8').write(s)
