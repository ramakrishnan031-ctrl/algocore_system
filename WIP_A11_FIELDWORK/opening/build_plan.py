import json, textwrap, sys
W = 118

def wrap_items(items, width, indent=""):
    lines, cur = [], indent
    for k, it in enumerate(items):
        piece = it + (";" if k < len(items) - 1 else "")
        add = (" " if cur.strip() else "") + piece
        if len(cur) + len(add) > width and cur.strip():
            lines.append(cur); cur = indent + piece
        else:
            cur += add
    if cur.strip(): lines.append(cur)
    return lines
inv = json.load(open("/home/user/a11_fieldwork/opening/inventory.json"))
part_of = {"smart_tgt_manager":"P3","breakeven_manager":"P3","sl_breach_monitor":"P3","structure_exit_manager":"P4",
           "tgt_retry_manager":"P2","slippage_recorder":"P6","shadow_tracker":"P6","cnc_gtt":"P5","cnc_gtt_monitor":"P5"}
bar = "=" * W
a1 = [bar, "ANNEX 1 — THE FUNCTIONS OF THE NINE A11 FILES AT 970aabf (line ranges; each file goes wholly to the part named)", bar]
tf = 0
for f, d in inv.items():
    funcs = [i for i in d["items"] if not i[0].split(".")[-1].startswith("class ")]
    tf += len(funcs)
    head = f"orders/{f}.py — {d['lines']} lines, {len(funcs)} functions and methods — {part_of[f]}"
    a1.append(head)
    a1 += wrap_items([f"{n} L{a}-{b}" for n, a, b in d["items"]], W, "   ")
a1.append(f"Total: {sum(d['lines'] for d in inv.values()):,} lines; {tf} functions and methods (classes listed for orientation).")
assert tf == 140
a2 = [bar, "ANNEX 2 — LEDGER TABLE L3 ROWS TO PARTS (rows and line ranges as in the ledger, section 4)", bar]
a2 += textwrap.wrap(
 "FH-01 P1. FH-02 P4. FH-03 P4 (exit-leg branches only). FH-04 P4 (exit legs only). FH-05 P1 (the registration calls), "
 "P3 (the managers' side). FH-06, FH-07 P1. FH-08 P1, except its DELIVERY branch FEE L150 to L175: P5. FH-09, FH-10 P1. "
 "FH-11 P1 (ExitLegsResult), P2 (TgtOnlyResult). FH-12 P1 (caller LIM L319), P2 (caller LIM L557). FH-13 P1. "
 "FH-14 P1 (callers OP L3120, L3322), P2 (caller OP L3763). FH-15, FH-16 P1. FH-17 P1 (calls OP L2608, L3038, L3267), "
 "P2 (calls OP L2753, L2776, L3698, L3856); its entry-side call OP L4442 stays A10's. FH-18 to FH-29 P2. "
 "FH-30 to FH-33 P4. FH-34 P5. FH-35 where used (P1, P2, P4). FH-36 cited only: P1 (LIM L324, L346; OP L2872, L3166), "
 "P2 (LIM L560; OP L3565, L2715); A09's formulas are not re-audited and A10's caller-side facts are cited, not repeated. "
 "FH-37 P7 (cited for exit-leg restart only).", W)
m1 = [
 ("R-01","A02 T-07","P7"),("R-02","A03 H-03","P6"),("R-03","A03 H-09","P7"),("R-04","A03 Q-22","P6"),
 ("R-05","A03 R-01","P7"),("R-06","A03 R-09","P7"),("R-07","A03 R-14","P3 (P4)"),("R-08","A04 CL-17","P7"),
 ("R-09","A04 OA-16","P2 (P3, P4)"),("R-10","A04 RD-05","P4 (P5)"),("R-11","A04 RD-07","P7"),("R-12","A04 MO-25","P7"),
 ("R-13","A05 CA-14","P3"),("R-14","A05 IN-09","P7"),("R-15","A09 PD-04","P3 (P4, P1)"),("R-16","A10 AL-10","P4 (P7)"),
 ("R-17","A01 S-28","P7"),("R-18","A01 S-29","P7"),("R-19","A02 K-42","P5"),("R-20","A02 K-47","P7"),
 ("R-21","A02 K-59","P2"),("R-22","A02 K-60","P6"),("R-23","A02 K-66","P4"),("R-24","A02 K-67","P3"),
 ("R-25","A02 K-69","P6"),("R-26","A03 H-28","P7"),("R-27","A03 H-47","P5"),("R-28","A03 P-36","P2"),
 ("R-29","A03 P-37","P2"),("R-30","A03 Q-32","P3"),("R-31","A03 Q-33","P5"),("R-32","A03 Q-34","P5"),
 ("R-33","A03 Q-35","P5"),("R-34","A03 Q-44","P6"),("R-35","A03 R-25","P7"),("R-36","A03 R-42","P7"),
 ("R-37","A04 RD-29","P5"),("R-38","A04 RD-34","P6 (P2)"),("R-39","A04 CS-18","P7"),("R-40","A04 CS-28","P3"),
 ("R-41","A04 CG-23","P5 (P4)"),("R-42","A04 CG-27","P3"),("R-43","A05 CA-25","P3 (P4)"),("R-44","A07 XS-19","P3"),
 ("R-45","A08 FC-24","P4"),("R-46","A08 XW-12","P4"),("R-47","A08 XW-15","P4"),("R-48","A08 XW-22","P4"),
 ("R-49","A09 PD-19","P5 (P1, P2 cite the carve-out calls)"),("R-50","A09 XC-10","P5"),("R-51","A10 AS-28","P4"),
 ("R-52","A10 AX-04","P3 (P1)"),("R-53","A10 AX-07","P3 (P1)"),("R-54","A10 AX-10","P7")]
assert len(m1) == 54 and len({r for r,_,_ in m1}) == 54
from collections import Counter
cnt = Counter(p.split()[0] for _,_,p in m1)
a3 = [bar, "ANNEX 3 — PROPOSED PART FOR EACH M1 RECORD (used only if Rama chooses D3 (a), or (c) for R-01 to R-16)", bar,
      "R-numbers as in the ledger, section 7; primary part first. R-01 to R-16 are the ISSUE or UNKNOWN records; R-17 to R-54",
      "the MATCH records."]
a3 += wrap_items([f"{r} {i} {p}" for r, i, p in m1], W)
a3.append("Primary counts: " + ", ".join(f"{k} {cnt[k]}" for k in sorted(cnt)) + f" = {sum(cnt.values())}.")
a3 += textwrap.wrap(
 "Notes: R-11 — no A11 caller of get_open_orders was found at the opening in the nine files or the L3 rows; P7 confirms "
 "or corrects that. R-14 and R-16 are UNKNOWN records: each part records only its own handling, and the UNKNOWN stays "
 "with its topic unless A11 evidence establishes something within A11's scope. "
 "M2 pointers (all options; no extra fieldwork unless the named part is silent): A04 CL-10 P5; A04 OA-07 P2; "
 "A05 CA-10 P7; A05 HA-03 P3, P4; A08 FC-16 P4; A09 PD-03 P7.", W)
txt = open("/home/user/a11_fieldwork/opening/plan_body.txt").read()
txt = txt.replace("{TIME}", sys.argv[1]).replace("{ANNEX1}", "\n".join(a1)).replace("{ANNEX2}", "\n".join(a2)).replace("{ANNEX3}", "\n".join(a3))
out = "/home/user/a11_fieldwork/opening/A11_OPENING_CHECKPOINT_AND_STUDY_PART_PLAN_2026-12-11.txt"
open(out, "w").write(txt)
long = [i+1 for i, l in enumerate(txt.splitlines()) if len(l) > W]
print("written", out, len(txt), "chars", txt.count("\n"), "lines; lines over width:", long[:20], "M1 counts", dict(cnt))
