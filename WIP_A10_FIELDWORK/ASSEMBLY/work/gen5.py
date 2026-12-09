import sys, re; sys.path.insert(0, "/home/claude/a10_fieldwork/ASSEMBLY/work")
import build as B
from parse import parse
items = parse("P5")
blocks = {it[1]: it[2] for it in items if it[0] == "stmt"}
s054 = blocks["P5-S054"]
head, rows = s054[0], s054[1:]
rowmap = {}
order = []
for l in rows:
    m = re.match(r'^  \| (\d+) \| ', l)
    if m: rowmap[int(m.group(1))] = l; order.append(int(m.group(1)))
    else: order.append(l)
assert len(rowmap) == 140, len(rowmap)
def cells(l):
    c = [x.strip() for x in l.strip().strip("|").split(" | ")]
    assert len(c) == 6, (l[:60], len(c)); return c
def mk(c): return "  | " + " | ".join(c) + " |"
SENT = "The code is exit work that D-48 B2 and Q1 (D-49) give to A11; A11 records its substance."
A04 = "A04_AUDIT_2026-11-13.md"; A05 = "A05_AUDIT_2026-11-15.md"; A09 = "A09_AUDIT_2026-12-06.md"
HO_EMERG = ("A10 handoff point: P5-S001 (the protective-placement calls from the three entry-fill handlers to _place_limit_triple_exits / "
            "_place_co_tgt_exit, OP:1882/1890, 2072/2080, 2157/2165); _emergency_market_exit is reached only inside those A11 methods "
            "(OP:2940, 3622, 3643) (P5 CHECK D point 8).")
HO_FILL = ("A10 handoff point: P5-S006 (the dispatcher _on_order_filled sends non-ENTRY legs to _handle_exit_fill, OP:1785-1786) "
           "(P5 CHECK D point 8).")
HO_IN07 = ("A10 handoff point: P5-S001 (_add_to_exit_retry is called inside _place_limit_triple_exits, OP:2911-2912, and "
           "_on_ltp_tick_for_retry is the LiveFeed callback it registers, OP:3407-3409) (P5 CHECK D point 8).")
D49 = {  # row -> (owner text verbatim, source, handoff)
 43: ("A13 (the kill switch's builder) and A10, A11, A12 for their builders' tick sources (boundary); A02 for the buffer key (K-07); A04 for the snap rule (OA-12, OA-36).", A04+" L3143", HO_EMERG),
 59: ("A04 (the helper's symbol-net contract); A13 (the kill switch's flatten and retry decisions; boundary); A10 (the emergency exit; boundary).", A04+" L4483", HO_EMERG),
 60: ("A04 (the helpers; the adapter's unlogged failure classes are parts RD and RL); A13 and A10 (the callers' logs; boundary).", A04+" L4497", HO_EMERG),
 61: ("A04 (the calculator's contract); A10 (the normal exit path's 0.0 default and the gross P&L against it).", A04+" L4752", HO_FILL),
 62: ("A04 (the round-trip contract); A10 and A12 (callers that pass SHORT trades without a direction).", A04+" L4794", HO_FILL),
 63: ("A10 (the normal path's derivation and default); A12 (the reconciler's pass-through); A11 (the GTT literal); A04 side: one calculator with three input contracts.", A04+" L4808", HO_FILL),
 64: ("A04 (the wrapper and its contract); A10 (the normal path's branch); A09 (the NET contract's readers).", A04+" L4822", HO_FILL),
 71: ("A10 (the consumer's code and its classification); A05 (the cache's contract, which the record finds kept).", A05+" L1910", HO_IN07),
 103: ("A09 (the helpers); A10, A11 and A12 (the callers' handling of the result; handoff); A04 (the adapter's refusal of a price of 0 or less, interface).", A09+" L971", HO_EMERG),
 129: ("A09 (`release_used`, `_committed_release_margin`); A03 (the store method; Q-18 unchanged); A10 (the placer's 0.0 default and its exit quantity), A11 (the GTT gate; Q-06 unchanged) and A12 (CHECK1, CHECK4), handed off; part LR (the invariant's treatment of non-finite values).", A09+" L2423", HO_FILL),
 135: (None, A09+" L2625", HO_FILL),
}
P3MAP = {  # row -> P3 statements from P3-S108 (P3 section 11.2, confirmed at P3 CHECK C)
 1: "P3-S051, P3-S052, P3-S100", 15: "P3-S051, P3-S052, P3-S100", 12: "P3-S029, P3-S052, P3-S100(d)", 96: "P3-S029, P3-S052, P3-S100(d)",
 4: "P3-S008, P3-S022, P3-S059, P3-S070, P3-S104", 19: "P3-S017, P3-S033, P3-S034, P3-S073", 20: "P3-S079",
 23: "P3-S071 to P3-S085", 24: "P3-S071, P3-S074, P3-S075, P3-S103", 25: "P3-S107", 26: "P3-S079", 42: "P3-S013, P3-S014, P3-S098",
 49: "P3-S106", 50: "P3-S035, P3-S105", 51: "P3-S011, P3-S103", 52: "P3-S017, P3-S019, P3-S107", 53: "P3-S062, P3-S064",
 54: "P3-S065, P3-S066, P3-S067", 55: "P3-S062 (failed-cancel consequences P3-S065 to P3-S067)", 56: "P3-S104", 69: "P3-S051",
 99: "P3-S036, P3-S063, P3-S077", 107: "P3-S053", 126: "P3-S041", 127: "P3-S043, P3-S044, P3-S045", 128: "P3-S026, P3-S044",
 136: "P3-S044, P3-S057, P3-S077",
}
SUGG1 = {4, 53, 54, 56}   # P3 CHECK C suggestion (1): also P3-S070 (as corrected) and P3-M02
P3GAP = {3: "M-07", 61: "CG-02", 123: "RE-28", 130: "FL-10", 132: "FL-16", 139: "GA-02"}  # rows naming P3 with no P3-S108 mapping
ADDENDUM = {104: "P3A-S013 to P3A-S019", 105: "P3A-S013 to P3A-S019", 107: "P3A-S004 to P3A-S012"}
CONFLICT_ROWS = {
 94: ("P5 CHECK A (P5-S054) and C3: the row marks RP-16 for the P3 carve-out addendum, but the addendum's section 7 does not list RP-16; "
      "the check leaves to Claude whether to add RP-16 to the addendum's section 7 or to mark it as a pointer (no reclassification either way)."),
 102: ("P5 CHECK A (P5-S054) and C3: the addendum's section 7 does not list PD-02 (same open choice as row 94); the check also states that "
       "PD-02's A10 side is \"the calls that pass no tick or the constant\" (A09 AUDIT L929): the clamp calls pass no tick (LIM:324-327, 346-349, "
       "560-563), calc_sl_limit_price passes no tick (LIM:375-379, A11), and \"the emergency-exit constant\" should read DEFAULT_TICK fallback "
       "in OP._tick_for (OP:4026-4034, used OP:3902; A11). Row carried unchanged under D-49 assembly rule 2 because part of the check is left "
       "to Claude."),
}
changed = {}
for n in range(1, 141):
    c = cells(rowmap[n]); orig = list(c); notes = []
    # ---- check corrections (P5 CHECK A, P5-S054; D point 8)
    if n == 5:
        c[5] = c[5].rstrip(".") + "; the empty result is replaced by \"MIS\" with a WARNING (OP:2329-2337) and intent comes from _PRODUCT_TO_INTENT (OP:2338) (corrected at check: P5 CHECK A, P5-S054 row 5)."
    if n == 6:
        c[5] = c[5].replace("OP:420-423 comment", "OP:421-424 comment (\"lockstep\" at OP:424)").replace("(OP:424-427)", "(OP:425-428)") + " (corrected at check: P5 CHECK A, P5-S054 row 6)"
    if n == 59:
        c[3] = "P5 (A11 pointer)"; notes.append("(part column corrected at check: P5 CHECK D point 8)")
    if n == 62:
        c[5] = ("The cost call in _handle_exit_fill is `self._cost_calculator.round_trip_breakdown(qty, entry_price, exit_price, product)` "
                "(OP:2347-2352) and passes no direction (signature broker/cost_calculator.py:272-280 has no direction parameter); direction "
                "(OP:2324) is used only for the gross P&L (OP:2362-2366) (A11 pointer); no cost call on the entry route (corrected at check: "
                "P5 CHECK A, P5-S054 row 62).")
    if n == 63:
        c[5] = c[5].replace("(OP:2328; A11 pointer).", "(OP:2328; A11 pointer); the empty result is replaced by \"MIS\" with a WARNING (OP:2329-2337) and intent comes from _PRODUCT_TO_INTENT (OP:2338) (corrected at check: P5 CHECK A, P5-S054 row 63).")
        assert c[5] != orig[5]
    if n == 93:
        c[3] = "P1; P3 carve-out addendum (post-fill side)"; c[4] = c[4] + "; P3A-S013 to P3A-S016 (post-fill side; addendum section 7) (corrected at check: P5 CHECK A, P5-S054 row 93; C3)"
    # ---- P3 statements added from P3-S108 (P5 CHECK C5; P3 CHECK C)
    if n in P3MAP:
        if "P3" not in c[3]: c[3] = c[3] + "; P3"
        c[4] = c[4] + f"; {P3MAP[n]} (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5)"
    if n in SUGG1:
        c[4] = c[4] + "; also P3-S070 (as corrected at check) and P3-M02 (P3 CHECK C suggestion 1)"
    if n == 12:
        c[4] = c[4] + "; also P3-S050 (P3 CHECK C suggestion 2)"
    if n in ADDENDUM:
        c[4] = c[4] + f"; {ADDENDUM[n]} (the addendum's section 7; added at assembly, P5 CHECK C3 and P5-S060 verdict)"
    if n in P3GAP:
        notes.append(f"(CONFLICT — reported to Claude: the row names P3 for {P3GAP[n]}, but P3-S108 gives no mapping for it and P3-S109 lists it "
                     f"outside P3 scope; P5 CHECK C5 directs taking P3's own mapping, which does not exist for this item; no P3 statement "
                     f"chosen by the assembler)")
    if n in D49:
        own, src, ho = D49[n]
        if own:
            ot = f"Owner (verbatim, {src}): \"{own}\""
        else:
            ot = (f"Owner: FL-27 is a MATCH row whose owner is A09 (\"owner A09\", {src}); its A10 link is the A09 RECONCILED TOPIC "
                  f"RECORD's A10 handoff list (and A04 CG-07's \"A10 (the normal path's branch)\") (P5 CHECK A, P5-S056).")
        c[5] = c[5] + f" D-49 item (plan section 3b): {ot} {ho} {SENT}"
    if n in CONFLICT_ROWS:
        c = orig; notes = [f"(CONFLICT — reported to Claude: {CONFLICT_ROWS[n]})"]
    new = mk(c) + ((" " + " ".join(notes)) if notes else "")
    if new != rowmap[n]: changed[n] = rowmap[n]
    rowmap[n] = new
out = [head]
for x in order:
    out.append(rowmap[x] if isinstance(x, int) else x)
S054_TEXT = out
S054_CHANGED = changed
