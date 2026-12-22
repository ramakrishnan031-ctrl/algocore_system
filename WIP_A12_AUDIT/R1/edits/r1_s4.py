import sys, re
sys.path.insert(0, "/home/user/a12_work/audit/tools")
from r1lib import Part
S = Part("part_S4.md")

def sec(n):
    m = re.search(r"(?m)^### " + re.escape(n) + r" .*$", S.t); assert m, n
    e = re.search(r"(?m)^### ", S.t[m.end():])
    return m.start(), m.end() + e.start() if e else len(S.t)

def r(n, num, stm=None, rec=None, res=None, item=None):
    """set cells of the row <num> of section <n> (5-column tables: #, item, statements, records, result)"""
    a, b = sec(n); body = S.t[a:b]
    m = [x for x in re.finditer(r"(?m)^\| " + str(num) + r" \|.*\|$", body)]
    assert len(m) == 1, (n, num, len(m))
    c = [x.strip() for x in m[0].group(0).strip("|").split(" | ")]
    c = [x.strip("| ").strip() for x in c]
    assert len(c) == 5, (n, num, len(c), c)
    if item is not None: c[1] = item
    if stm is not None: c[2] = stm
    if rec is not None: c[3] = rec
    if res is not None: c[4] = res
    S.t = S.t[:a + m[0].start()] + "| " + " | ".join(c) + " |" + S.t[a + m[0].end():]
    S.n += 1

# ---- 4.1
S.gsub("- Wording of the result column: \"ISSUE (record)\" — the A12 side is an issue recorded in that record; \"MATCH (record)\" — the A12 side matches its sources; \"no A12-side issue beyond the owner's record\" — the A12 code was examined at the statements listed and adds nothing to the owner topic's finding; \"UNKNOWN\" — runtime not established.",
"- Wording of the result column: \"ISSUE (record)\" — the A12 side is an issue recorded in that record; \"ISSUE, as <owner ID>, inherited\" — the owner's record already states the A12 part; the A12 record named repeats the fact with the owner's ID, and the item is counted with its owner; \"MATCH (record)\" — the A12 side matches its sources; \"no A12-side issue beyond the owner's record\" — the A12 code was examined at the statements, lines or search listed and adds nothing to the owner topic's finding; \"UNKNOWN\" — runtime not established. Where the owner's record carries KNOWN DEFECT (provisional) for the same fact, the row says so; the label stays the owner's (section 4.7).")

# ---- 4.2 six rows
S.gsub("| RC-S050, RC-S064, RC-S067, RC-S071 | EJ-11; AR-07 | ISSUE (EJ-11: the restart route; AR-07) |",
"| RC-S050, RC-S064, RC-S067, RC-S071 | EJ-11; AR-07; AR-20; AR-23; AR-28 | ISSUE (the restart route, EJ-11; the recovery that never runs, AR-23; a filled entry with no managed trade, AR-28; AR-07) |")
S.gsub("| AR-23; AR-17; AR-18 | ISSUE (the flag not reached, AR-23; G5b's gating, AR-17, AR-18) |",
"| AR-23; AR-17; AR-18; AR-08; AR-30; AR-47 | ISSUE (the flag not reached, AR-23; G5b's gating, AR-17, AR-18; the closure value of an emergency fill, AR-08; orders without a row, AR-47); MATCH (stuck EXITING, AR-30) |")
S.gsub("| AR-15; AR-21; EJ-04 | ISSUE (AR-15, AR-21, EJ-04) |",
"| AR-15; AR-19; AR-21; EJ-04 | ISSUE (AR-15, AR-19, AR-21, EJ-04) |")
S.gsub("| AR-30; AR-12; AR-11; AR-07 | MATCH (stuck EXITING, AR-30); ISSUE (AR-12, AR-11, AR-07) |",
"| AR-30; AR-12; AR-11; AR-08; AR-07; EQ-11; EQ-17; EQ-26 | MATCH (stuck EXITING, AR-30); ISSUE (the other records; by item in the next table) |")
S.gsub("| AR-22; AR-17; AR-44 | ISSUE (AR-22, AR-17); MATCH (the start-up CNC check, AR-44) |",
"| AR-22; AR-17; AR-44; AR-51 | ISSUE (AR-22, AR-17; the start-up CNC check, AR-44, with a MATCH part; the adoption pass whose failure is only logged, as A11 GT-51, inherited) |")
S.gsub("| AR-06; EQ-39; EQ-04 | ISSUE (AR-06, EQ-04); MATCH (the write-ahead row, EQ-39) |",
"| AR-06; EQ-39; EQ-04; EQ-16; EQ-03 | ISSUE (AR-06, EQ-04; the publish at step 6, EQ-16; the recovery fire, EQ-03; the fallback for a failed write-ahead, EQ-39, KNOWN DEFECT (provisional) as A03 P-01, inherited); MATCH (the write-ahead row on the normal route, EQ-39) |")

ids = [
 ("1", "FP-06, FP-16, LC-05", "a filled entry that A11 no longer follows, with the reconciler named as backstop", "AR-23; AR-28; EJ-11", "ISSUE: the adoption never runs at the committed wiring (AR-23); CHECK2 leaves the position without a stop (AR-28)"),
 ("1", "FP-10", "the comment \"Mirrors order_reconciler._TERMINAL_ORDER_STATUSES\"", "AR-20", "ISSUE: the reconciler's set (ORC L108-115) leaves REJECTED out, so the sweep rewrites such rows (AR-20); the comment is A11's"),
 ("1", "FP-40", "the reconciler's STATE_UNKNOWN class for a timed-out placement", "AR-15; AR-07", "MATCH with its docstring (ORC L2743-2751, L3111-3148): a timed-out emergency exit is not repeated and is alerted once. Its order has no row, so a fill is later classified as external (AR-07)"),
 ("2", "RQ-14", "EXITING also where no order was sent", "AR-30", "MATCH: after 30 minutes the stuck-EXITING check closes a flat trade or returns a held one to OPEN; no protection until then"),
 ("2", "RQ-21", "the emergency fill stored with leg \"EOD\"", "AR-08", "ISSUE: OWN_EOD covers these rows too"),
 ("2", "RQ-23, RQ-28, RQ-29", "broker orders with no local row; cancels whose failure nobody learns of", "AR-47; AR-17", "ISSUE: no reconciler check looks for such an order; only G5b's live-stop test and CHECK2's protective-stop test read the broker's list for it (AR-47)"),
 ("2", "RQ-24, RQ-25, GT-08, LC-10", "the recovery's `needs_tgt_retry` flag, for a delivery trade too", "AR-23", "not reachable at the committed wiring (lead 5 (a))"),
 ("2", "RQ-27", "the exit-retry queue lost at a restart", "AR-17; AR-37", "G5b then places the stop only (ISSUE as AR-17); no A12 code places the target again (AR-12 states the same after a partial close)"),
 ("2", "RQ-35, RQ-40", "the TGT and exit retry's own guards against a G5b stop", "—", "no A12-side issue: A11's guards read the same `orders` rows that G5b writes (AR-37)"),
 ("3", "SB-08", "CHECK8 as the watcher of a CO stop that drifted", "AR-21", "ISSUE (latent)"),
 ("3", "SB-09", "the reconciler's own terminal markers", "AR-19", "ISSUE (the markers are A04 CS-04's, inherited)"),
 ("3", "SB-13, SB-15", "`eod_cleanup` step 3 and the `smart_tgt_state` rows", "EJ-04", "ISSUE"),
 ("3", "SB-28, SB-30", "CHECK9's guard counts a manager's MARKET 'EOD' row", "AR-15; AR-18", "ISSUE: the guard also holds for a row that is PENDING for ever (AR-15)"),
 ("3", "SB-29", "closure of a trade after a manager's emergency exit", "AR-08; AR-04", "ISSUE: closed by CHECK1 as OWN_EOD at the last fill's price"),
 ("4", "XF-03", "the managers' exits and the square-offs do not read each other", "EQ-26; AR-18", "ISSUE: the residual sweep and the MIS passes test for no other exit that is still working (EQ-26)"),
 ("4", "XF-05", "a None or unusable positions answer read as flat", "AM-16; EQ-29; AR-09", "ISSUE (latent): the same reading in A12's own code"),
 ("4", "XF-08, XF-48", "EOD's exits: tracked before their row; which code closes the trade", "EQ-11; EQ-17; EJ-11", "ISSUE (EQ-11 latent); OIR A11-03 stays OPEN FOR RAMA"),
 ("4", "XF-09, LC-01, RQ-14", "a trade left EXITING", "AR-30; AR-01", "MATCH (AR-30); the symbol key is AR-01"),
 ("4", "XF-18, XF-19, XF-32, XF-61", "the backstop where A11 leaves a trade open or skips the capital release", "AR-04; AR-06; AR-41; AR-42", "a trade still open is closed by CHECK1 (price: AR-04; release: AR-06). A release that A11 skipped is corrected by no A12 check: CHECK7 covers live reservations only (AR-41), and G3 only alerts beyond its tolerance (AR-42): ISSUE as AR-42"),
 ("4", "XF-20, XF-27", "a partly filled exit leg; the remainder after a partial exit fill", "AR-12; AR-10", "ISSUE: while the trade is open, CHECK4 reduces it and cancels both legs (AR-12); after the close the remainder is filed as the operator's (AR-10)"),
 ("4", "XF-24", "a SHORT's charges", "AR-04; EJ-07", "ISSUE, as A04 CG-05, inherited"),
 ("4", "XF-30", "a reversed position left by a fill after the close", "AR-11; AR-10; AR-47", "ISSUE: covered once a day by the over-sell cover, otherwise filed as the operator's"),
 ("4", "XF-31, XF-58, IS-465", "the closure value of a rehydrated flatten row; OWN_KILL; the writer columns of the contract", "AR-08; EJ-11", "ISSUE (minor)"),
 ("4", "XF-60", "re-protection after a raise inside a flatten", "AR-30; AR-17", "MATCH (AR-30: back to OPEN after 30 minutes); the stop that G5b then places is AR-17"),
 ("5", "GT-04, GT-18, GT-32", "a delivery trade without an ACTIVE `gtt_state` row; the start-up check", "AR-22; AR-17; AR-44", "ISSUE: such a trade enters CHECK1, CHECK9 and G5b"),
 ("5", "GT-13, GT-45", "the monitor's external close and its \"mirrors CHECK1\" price", "AR-04", "no A12-side issue beyond AR-04: CHECK1 does not select a trade that the monitor has closed"),
 ("5", "GT-36, GT-48", "the monitor's call sites and cadence in the reconciler", "AR-34", "no A12-side issue: ORC L428-437, L663-690 call it at start and every 15 minutes in hours, as the monitor's text states"),
 ("5", "GT-51", "the adoption pass: result discarded, a failure logged only", "AR-22; AR-51", "ISSUE, as A11 GT-51, inherited: ORC L691-707, L833; CHECK1 then runs without the adopted row (AR-22), and nobody is told (the pattern of AR-51)"),
 ("6", "SH-23", "exit price and reason that differ between the records", "AR-04; AR-05; AR-06", "ISSUE"),
 ("6", "SH-31, SH-34, SH-55", "EOD's row and event as the shadow tracker reads them", "EQ-04; EQ-05; EQ-16", "ISSUE: the row can stay IN_PROGRESS (EQ-04) or be replaced (EQ-05), and the event precedes the last two steps (EQ-16)"),
 ("7", "LC-09, LC-11, LC-25", "CHECK9's guard; CHECK4 and CHECK1 on A11 trades; an EXITING delivery trade", "AR-15; EQ-17; AR-07; AR-12; AR-22", "ISSUE (leads 2 to 4; AR-22 for LC-25). Row 7 of the A11 table is marked R; its items are answered here for completeness"),
]
tbl = "\nThe A11 item IDs that these rows name, each with its A12 side (A11 AUDIT, section 13.1, \"Owner topic A12\"; the seventh A11 row included):\n\n| A11 row | A11 item | A12 side | AUDIT record(s) | A12-side result |\n|---|---|---|---|---|\n" + "\n".join("| " + " | ".join(x) + " |" for x in ids) + "\n"
S.gsub("\n### 4.3 The seven A11 leads", tbl + "\n### 4.3 The seven A11 leads")

# ---- 4.3 leads
S.gsub("| ISSUE; the restart route re-proved on the A12 side (EJ-11) |",
"| ISSUE; the restart route re-proved on the A12 side (EJ-11), with its condition: only an order that is still OPEN at the first poll after the restart closes the trade through the order placer (A04 MO-09) |")
S.gsub("| 4 | Stuck EXITING | AR-30 |\n| 5 | CHECK4 | AR-12 |", "| 4 | Stuck EXITING | AR-30; AR-22 |\n| 5 | CHECK4 | AR-12; AR-47 |")
S.gsub("| 6 | G5b | AR-17; AR-37 |\n| 7 | Duplicate exits | AR-19 |\n| 8 | CHECK9 | AR-15; AR-40 |", "| 6 | G5b | AR-17; AR-18; AR-27; AR-37 |\n| 7 | Duplicate exits | AR-19; AR-27; AR-49; AR-52 |\n| 8 | CHECK9 | AR-15; AR-25; AR-40 |")
S.gsub("(occurrence; the route itself re-proved on the A12 side by static reading, EJ-11)", "(occurrence; the route itself, with its condition, re-proved on the A12 side by static reading, EJ-11)")

# ---- 4.4
A = "4.4"; NB = "no A12-side issue beyond the owner's record"
r(A, 1, "EM-S001, SN-S058, RC-S059", "AM-09; EJ-06; AR-42; AM-29", "ISSUE (stale timing texts, AM-09; EBR's fixed margin window, EJ-06; the reconciler's own 09:00-15:45 window, ORC L117-118: minor, as A01 C11, inherited, AR-42)")
r(A, 2, "RC-S003, EM-S065", "EQ-03; AM-04", "ISSUE (the recovery fire precedes the startup reconcile, EQ-03; a boot inside the MIS window can place MIS exits before the reconcile and the order monitor, AM-04)")
r(A, 7, None, "EQ-34; EQ-13", "MATCH (EOD selects OPEN and PARTIAL intraday trades, EQ-34); a part-filled entry whose trade is still PENDING is neither selected nor cancelled (EQ-13)")
r(A, 8, None, "EQ-34; EQ-07", "MATCH on the A12 side: `fire_now` closes intraday trades only, as intended (EQ-34); the alert \"Closing all positions\" (MAIN L785-788) says more than that, and its text is A13's")
r(A, 9, "EM-S011, EM-S038", "EQ-30; AM-29", "MATCH (holiday skips); the MIS times and EOD's late branch (EOD L1825) do not follow a special session, which the configuration states as a known limitation (CFG L86-89): ISSUE (latent), as A01 C35, inherited (OIR A01-18)")
r(A, 14, "EM-S041, RC-S043", "EQ-16; AR-13", "ISSUE (`EodSquareoffComplete` is published before the P&L reset and the resume, against the event's text: minor, EQ-16; CHECK5 publishes share quantities as a capital event, AR-13)")
r(A, 17, "search of the 13 files", "—", NB + " (no A12 file constructs, raises or catches one of these classes)")
r(A, 29, "MIS L292; EOD L154", "AM-01", "ISSUE (latent), as A02 K-12, inherited: MIS truncates `limit_grace_sec` to a whole number, EOD keeps the fraction; at the file value (120) there is no difference, and MIS does not use the value (AM-01)")
r(A, 39, None, "EQ-39", "ISSUE: after a failed write-ahead the fallback insert never runs, so the day has no row and a restart can fire again (EQ-39); KNOWN DEFECT (provisional) as A03 P-01, inherited. MATCH for the normal route")
r(A, 41, "RC-S067, SN-S021, SN-S030, EM-S018", "AR-20; EJ-04; AM-15; EQ-27; EJ-05", "ISSUE (AR-20, EJ-04; the EOD and MIS cancel reads return EXPIRED legs as resting, which blocks a MIS exit: AM-15, EQ-27)")
r(A, 43, "RC-S011 to RC-S020, EM-S044, RC-S064", "AR-06; EQ-14; AR-23; EJ-12", "ISSUE (CHECK1, AR-06; EOD's cancel between commit and release, EQ-14; the recovery, AR-23; the backfill's receipt, EJ-12)")
r(A, 62, None, "EJ-06", "ISSUE (two separate upserts, EJ-06)")
r(A, 75, "EM-S049, EM-S060, EM-S018, RC-S008", "AR-09; AM-16; EQ-29", "ISSUE (latent): the reconciler (AR-09), the MIS checks (AM-16) and EOD's position filter (EQ-29)")
r(A, 76, None, "AR-42", "MATCH in part (G3 skips 0.0 outside 09:00-15:45; the rest of G3 is AR-42)")
r(A, 79, "RC-S062", "AR-21", "ISSUE (latent), as A04 RD-09, inherited: CHECK8 converts a `trigger_price` that is present but None and is then skipped (AR-21)")
r(A, 80, None, "EQ-08; AR-16; AR-17", "ISSUE (a 0.0 price sends EOD to MARKET, EQ-08, and G5b to its breach branch, AR-17; both without `market_protection`, AR-16)")
r(A, 90, None, "AR-15; EJ-11", "ISSUE (AR-15, EJ-11); the owner's record is KNOWN DEFECT (provisional), inherited")
r(A, 92, "EM-S044, EM-S059, RC-S014, RC-S045", "EQ-13; AR-14; AR-28; AR-19; AM-08", "ISSUE (a part-filled entry whose cancel failed stays PENDING: EOD does not cancel it, EQ-13; CHECK6 does not read it, AR-14; CHECK2 only warns, AR-28; the failed-cancel texts, AR-19, latent; AM-08)")
r(A, 99, None, "AR-04; AR-12; EJ-07", "ISSUE, as A04 CG-05, inherited: CHECK1 and CHECK4 cost the close of a SHORT trade as a BUY and then a SELL (AR-04); the P&L comparison is EJ-07 (OIR A04-34)")
r(A, 117, "search of the 13 files", "—", NB + " (no A12 file reads or clears the two caches)")
r(A, 121, "EOD L349-356", "EQ-16", NB + " (EOD calls the monitor's `clear_all`, logs its count and goes on after an exception)")
r(A, 126, "EM-S049, EM-S051, RC-S055", "EQ-08; AR-17", "ISSUE (latent), as A09 PD-14, inherited: EOD reads a NaN price as no price and sends MARKET (EOD L1140-1142, L1277); G5b tests only for None, so NaN counts as a breached stop for a LONG and a SHORT trade alike (ORC L3266-3320; AR-17)")
r(A, 129, "RC-S064, RC-S045, EM-S044", "EQ-14; AR-14; AR-23", "ISSUE (a fill after EOD's or CHECK6's release ends in the fund manager's hard kill, EQ-14, AR-14; the unwired recovery, AR-23)")
r(A, 133, None, "EQ-14", "ISSUE (an exception between the CANCELLED commit and the release leaves the reservation held, EQ-14)")
r(A, 134, None, "AR-43", "ISSUE (latent), as A09 FL-13, inherited: the whole map is stamped fresh after a partial refresh (AR-43); MATCH for the refresh and the outage route")
r(A, 136, "RC-S063", "AR-43", "ISSUE (latent), as A09 FL-19, inherited: a NaN price passes the refresh's guard (AR-43)")
r(A, 140, "RC-S061", "AR-41", NB + " (CHECK7 publishes one event per drifting reservation in each cycle, as its docstring states)")
r(A, 144, "SN-S053", "EJ-06", "ISSUE (EBR takes the last row's `balance_after` as the capital total, EJ-06, point (v))")
r(A, 146, "RC-S059, RC-S066, RC-S013", "AR-42; AR-22; AR-44", "ISSUE (G3's tolerance, AR-42; CHECK1 as the closer of a carried trade, AR-22; the start-up check, AR-44, with a MATCH part)")
r(A, 148, "interface (`updated_at` in A12's status writes)", "—", "UNKNOWN as recorded; the A12 side is only the time stamp of its status writes")
r(A, 150, "RC-S064", "AR-23", "ISSUE (a trade left PENDING by such an exception is resolved by no A12 code, AR-23)")
r(A, 152, "RC-S014, RC-S039", "AR-47", "ISSUE (the reconciler is no backstop for a failed cancel, AR-47); part (i) of the owner's record is KNOWN DEFECT (provisional), inherited")
r(A, 153, "RC-S064, RC-S071", "AR-23; AR-28; EJ-11", "ISSUE (after a restart nothing adopts a filled entry, AR-23; CHECK2 files or only warns, AR-28; the restart route of exits, EJ-11)")
r(A, 154, None, "AR-28; AR-14", "ISSUE (a FAILED trade whose order fills later is filed as the operator's, AR-28; CHECK6 reads PENDING_FILL only, AR-14)")
r(A, 155, "EM-S044, EM-S045, RC-S045", "EQ-13; AR-14; AR-28", "ISSUE (the trade stays PENDING with a held reservation: not cancelled by EOD, EQ-13; not read by CHECK6, AR-14; CHECK2 only warns, AR-28)")

# ---- 4.5
B = "4.5"
r(B, 7, None, "EJ-04", "ISSUE (EC's `localtime`, EJ-04); KNOWN DEFECT (provisional) as A03 U-07, inherited")
r(B, 11, None, "AR-06", "ISSUE (minor), as A03 P-10, inherited: CHECK1 writes \"already in terminal status\" for every refused claim, also for a trade that is not terminal (AR-06)")
r(B, 12, "EM-S064, RC-S064", "AR-23; EQ-43", "ISSUE (minor), as A03 Q-03, inherited: no code writes the RECOVERY event that the schema comment gives to the reconciler (AR-23); MATCH for EOD_SKIPPED_LATE (EQ-43)")
r(B, 14, None, "EJ-06", "ISSUE (\"VARIANCE\" and the P&L row, EJ-06; OIR A03-37)")
r(B, 16, None, "EQ-15", "ISSUE (latent), as A03 R-12, inherited: `DATE(ts)` gives the UTC date (EQ-15)")
r(B, 20, None, "EJ-36", "ISSUE, as A03 U-09, inherited (the retention value and any `--date` are accepted, EJ-36)")
r(B, 22, None, "EJ-09", "ISSUE (minor), as the owner's record (EJ-09)")
r(B, 23, None, "EJ-09", "ISSUE (minor), as the owner's record (EJ-09)")
r(B, 39, None, "AR-42", "MATCH in part (the rest of G3 is AR-42)")
r(B, 52, "MAIN L1761-1776", "—", NB + " (the reconciler is stopped before the order monitor, as LC-06 states)")

# ---- 4.6
C = "4.6"
r(C, 1, None, "EQ-34; EQ-13", "MATCH (selection of OPEN and PARTIAL trades); ISSUE (a part-filled entry whose trade is still PENDING, EQ-13)")
r(C, 2, None, "EQ-30; AM-29", "MATCH (holiday skips); ISSUE (latent), as A01 C35, inherited: the MIS times do not follow a special session")
r(C, 6, None, "EJ-09", "ISSUE (minor), as the owner's record (EJ-09)")
r(C, 11, None, "EQ-39", "MATCH on the A12 side (the write-ahead row on the normal route)")
r(C, 12, None, "EQ-39", "ISSUE (EQ-39); KNOWN DEFECT (provisional) as A03 P-01, inherited")
r(C, 15, "RC-S045, EM-S044, EM-S062", "EQ-14; AR-14", "ISSUE (EOD's CANCELLED writes, EQ-14; CHECK6's FAILED write, AR-14)")
r(C, 16, "SN-S021, RC-S067, EM-S043", "EQ-33; AR-20; EJ-04", "ISSUE, as A03 R-03, inherited: EOD writes CANCELLED on the legs by order ID only (EQ-33); the sweep (AR-20); the clean-up (EJ-04)")
r(C, 17, "RC-S014, RC-S067, SN-S021, SN-S030, EM-S018", "AR-19; AR-20; AM-15; EQ-27; EJ-04; EJ-05", "ISSUE (the status sets; EXPIRED legs read as resting, AM-15, EQ-27)")
r(C, 27, None, "AR-14; AR-25; EJ-06", "ISSUE (AR-14, AR-25, EJ-06)")
r(C, 28, "EM-S049, EM-S018, RC-S008, RC-S059", "AR-09; AM-16; EQ-29; AR-42", "ISSUE (latent; AR-09, AM-16, EQ-29); MATCH in part (AR-42)")
r(C, 31, None, "AR-04; EJ-07", "ISSUE, as A04 CG-05, inherited (AR-04); the P&L comparison is EJ-07")
r(C, 32, None, None, None)

# 4.4 row 32, helper B (A03 D-09)
r(A, 32, None, "EJ-09", "ISSUE (minor), as the owner's record (EJ-09; OIR A03-10)")
r(A, 120, None, "EQ-46", None)
r(A, 89, None, None, None)

# ---- 4.7
S.gsub("- The 19 Open Issues Register entries that mention A12 only in other fields (HO section 7, second table; D-62) stay as recorded.",
"- KNOWN DEFECT labels of owner topics: five inherited items carry KNOWN DEFECT (provisional) in their owner's AUDIT: A03 P-01 (row 39; EQ-39), A03 E-09 (the blocklist's effect count, R; AM-11), A03 U-07 (the clean-up's time stamp; EJ-04), A04 MO-09 (row 90; EJ-11) and A10 AS-08, part (i) (row 152). The labels stay as recorded and are counted with their owners, not in section 14.\n- Items whose first owner is A12 and which are marked R are named by their ID in the A12 record that covers them: A03 R-03 (EQ-27, EQ-33), R-05 (EQ-11), R-06 (EQ-12), R-07 (AR-14), U-04, U-06 and U-07 (EJ-04), U-08 (EJ-36), U-20 and U-21 (EJ-12), U-23 (EJ-02), E-09 (AM-11), A04 CS-02 (AR-02) and CS-04 (AR-19), A09 FL-13 (AR-43).\n- The 19 Open Issues Register entries that mention A12 only in other fields (HO section 7, second table; D-62) stay as recorded.")
S.save()

# ---- small additions in the part records that section 4 relies on
M = Part("part_AM.md")
M.add("AM-15", "Actual behaviour and effective value", "FACT (inherited; A03 P-06): the query of the resting legs leaves EXPIRED out of its closed states (SS L1201), so an expired leg is returned as resting; its cancel is refused and the exit is blocked in the same way.")
M.save()
Q = Part("part_EQ.md")
Q.add("EQ-27", "Actual behaviour and effective value", "FACT (inherited; A03 P-06): EOD's leg query also returns EXPIRED rows as resting (SS L1165); their cancel is refused and PASS 2 goes on.")
Q.add("EQ-26", "Actual behaviour and effective value", "The same holds for a flatten of A11's managers that is still working, which also marks the trade EXITING (A11 XF-03, inherited).")
Q.tsub("EQ-17", "the vocabulary's \"OWN_EOD written by eod_squareoff\"", "the vocabulary's table, which names `eod_squareoff` as the writer of OWN_EOD")
Q.save()
R = Part("part_AR.md")
R.add("AR-23", "Actual behaviour and effective value", "FACT: no code writes the `system_events` type RECOVERY, which the schema comment describes as \"written when reconciler completes recovery procedure\" (`core/schema.sql` L450; A03 Q-03, inherited).")
R.add("AR-47", "Actual behaviour and effective value", "FACT: no reconciler check looks for a working broker order that has no local `orders` row: CHECK6 and CHECK9 test whether a known order ID is in the broker's list (ORC L2611, L2792), and only CHECK2's protective-stop test (L1992-1999) and G5b's live-stop test (L3435-3441) read the list by symbol, for a stop. INTERPRETATION: an exit leg that A11 placed but could not record (A11 RQ-28, RQ-29, inherited) stays live after the trade is closed.")
R.add("AR-17", "Actual behaviour and effective value", "The same comparison reads a NaN quote as a breached stop, for a LONG and a SHORT trade (L3291-3320; A09 PD-14, inherited).")
R.sub("AR-14", "Cross-reference", "", "") if False else None
R.save()
