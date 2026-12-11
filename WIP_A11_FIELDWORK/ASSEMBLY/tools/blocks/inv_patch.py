EDITS = [
("""    cursec = ""
    for l in lines:
        m = re.match(r"^(#{2,4}) (\\d+(?:\\.\\d+)*)\\.? ", l)
        if m:
            flush(); cur = None; buf = []
            sec = m.group(2)
            continue""",
"""    cursec = ""
    ctx = {}
    curctx = None
    for l in lines:
        m = re.match(r"^(#{2,4}) (\\d+(?:\\.\\d+)*)\\.? (.*)$", l)
        if m:
            flush(); cur = None; buf = []
            sec = m.group(2)
            f = headfile(m.group(3))
            if len(m.group(1)) == 2:
                ctx = {"top": f}
                curctx = f
            else:
                curctx = f or ctx.get("top")
            continue"""),
("""        if m:
            flush(); cur = m.group(1); buf = [l]; cursec = sec; stop = False
            continue""",
"""        if m:
            flush(); cur = m.group(1); buf = [l]; cursec = sec; stop = False; curfile = curctx
            continue"""),
("""    def flush():
        if cur:
            out[cur] = (" ".join(buf), cursec)
""",
"""    def flush():
        if cur:
            out[cur] = (" ".join(buf), cursec, curfile)
    curfile = None
"""),
("""SID = re.compile(r"^- (P\\d-[SM]\\d{2,3})\\b")
""",
"""SID = re.compile(r"^- (P\\d-[SM]\\d{2,3})\\b")
HEADS = [("SmartTgtManager", "orders/smart_tgt_manager.py"), ("STM", "orders/smart_tgt_manager.py"),
         ("BreakevenManager", "orders/breakeven_manager.py"), ("SlBreachMonitor", "orders/sl_breach_monitor.py"),
         ("TGTRetryManager", "orders/tgt_retry_manager.py"), ("TGT retry manager", "orders/tgt_retry_manager.py"),
         ("StructureExitManager", "orders/structure_exit_manager.py"), ("structure exit manager", "orders/structure_exit_manager.py"),
         ("CncGttPlacer", "orders/cnc_gtt.py"), ("placer", "orders/cnc_gtt.py"),
         ("CncGttMonitor", "orders/cnc_gtt_monitor.py"), ("monitor", "orders/cnc_gtt_monitor.py"),
         ("slippage recorder", "orders/slippage_recorder.py"), ("shadow tracker", "orders/shadow_tracker.py")]


def headfile(h):
    found = [f for (k, f) in HEADS if k in h]
    found = list(dict.fromkeys(found))
    return found[0] if len(found) == 1 else None
"""),
("""    cur = None
    for m in toks:""", """    cur = start
    for m in toks:"""),
("""def lrefs(text, part):""", """def lrefs(text, part, start=None):"""),
("""        for sid, (txt, sec) in STMT[p].items():
            ok = False
            if qn in txt:
                ok = True
            elif names[short] == 1 and short not in ("__init__",) and re.search(r"(?<![\\w.])`?%s`?(?![\\w])" %
                                                                                re.escape(short), txt):
                ok = True
            else:
                for (fl, x, y) in lrefs(txt, p):""",
"""        for sid, (txt, sec, cf) in STMT[p].items():
            ok = False
            if qn in txt:
                ok = True
            elif names[short] == 1 and short not in ("__init__",) and re.search(r"(?<![\\w.])`?%s`?(?![\\w])" %
                                                                                re.escape(short), txt):
                ok = True
            elif cf == fpath and re.search(r"(?<![\\w.])(?:`%s`|%s\\()" % (re.escape(short), re.escape(short)), txt):
                ok = True
            else:
                for (fl, x, y) in lrefs(txt, p, cf):"""),
("""        for sid, (txt, sec) in STMT[p].items():
            if re.search(r"\\b%s\\b" % k, txt):""",
"""        for sid, (txt, sec, cf) in STMT[p].items():
            if re.search(r"\\b%s\\b" % k, txt):"""),
]
