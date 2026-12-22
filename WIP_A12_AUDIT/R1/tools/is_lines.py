"""Check that every file named in the IS rows exists and that its line ranges fit; print rows with quotes not found."""
import re, os, sys
R="/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot/"
N={"MIS":"orders/mis_autosquareoff.py","MST":"core/mis_squareoff_timing.py","MBL":"core/mis_blocklist.py","EOD":"orders/eod_squareoff.py","ORC":"orders/order_reconciler.py","CC":"orders/closure_classifier.py","CS":"core/closure_source.py","RP":"scripts/reconcile_positions.py","EC":"scripts/eod_cleanup.py","EVF":"scripts/eod_verify.py","RPL":"scripts/reconcile_pnl.py","EBR":"scripts/eod_broker_reconcile.py","BF":"scripts/backfill_closure_source_w8.py","MAIN":"main.py","SCH":"core/schema.sql","KS":"capital/kill_switch.py","OM":"orders/order_manager.py","OP":"orders/order_placer.py","ZA":"broker/zerodha_adapter.py","SS":"core/state_store.py","CFG":"config/system_config.yaml","CRG":"config/cron_registry.yaml","M22":"docs/web_claude/01_module_instructions/module_22_eod_squareoff.txt","M25":"docs/web_claude/01_module_instructions/module_25_order_reconciler.txt","LD":"docs/locked_decisions.yaml"}
t=open(sys.argv[1],encoding="utf-8").read(); bad=0; last=None; nrow=0
def norm(s): return re.sub(r'[\s"\'`*#|+()]+',' ',s).lower()
for sec in re.split(r"(?m)^### ",t):
    for m in re.finditer(r"(?m)^\| IS-(\d{3}) \| (.*?) \| (.*) \|$",sec):
        n=int(m[1]); cell=m[2]; rest=m[3]; nrow+=1
        if n in range(90,101): cell="LD "+cell
        if cell.startswith("same,"): cell=last+cell[5:]
        texts=[]; 
        for part in cell.split(";"):
            part=part.strip(); f=re.match(r"`([^`]+)`",part); k=re.match(r"([A-Z][A-Z0-9]+)\b",part)
            if f and "/" in f[1]: fn=f[1]; last="`"+fn+"`"
            elif k and k[1] in N: fn=N[k[1]]
            else: continue
            p=R+fn
            if not os.path.exists(p): print("NOFILE",n,fn); bad+=1; continue
            L=open(p,encoding="utf-8",errors="replace").read().split("\n")
            for a,b in re.findall(r"L(\d+)(?:-(\d+))?",part):
                a=int(a); b=int(b or a)
                if b>len(L) or a>b: print("RANGE",n,fn,a,b,len(L)); bad+=1
                texts.append("\n".join(L[a-1:b]))
        subj=rest.rsplit(" | ",1)[0]; T=norm(" ".join(texts))
        for q in re.findall(r'"([^"]{8,})"',subj):
            for piece in [x for x in q.split("...") if len(x.strip())>5]:
                if norm(piece).strip() not in T: print("QUOTE?",n,piece)
print("rows",nrow,"bad",bad)
