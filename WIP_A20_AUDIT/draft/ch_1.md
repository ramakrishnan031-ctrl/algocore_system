##### CH-01 — The four questions to the broker are skipped when the session could not be made, also on a morning on which the token is good; after a repaired token no row asks the broker with the new one (ISSUE)
- **Area and flow:** rows 20 to 23 (profile, margins, funds, orders) and the one broker session of a run.
- **Issue category:** flow and state; weakness (examined: intended against actual).
- **Intended behaviour and source:** "PAPER mode or a missing/invalid token => probe is None => those checks SKIP (never crash; the token checks already flag a missing/stale token)" (IS-078); one session for the run, "None in paper / when no valid token" (IS-027); the token has "+auto-refresh fix" (IS-079). HISTORICAL.
- **Actual code path:** ORC L189-191; BRK L69-73, L141-162, L198-205, L310-414; CIN L27-31, L59-63; CKI L42-57.
- **Actual behaviour and effective value:** FACT: the session is made once, before the first row. It is also "none" when the file holds no token text, when the broker key's name, built from the account label, has no value in the environment, when the library is missing and on any error; the text is then the same, "no broker session (token missing/invalid)". So the premise that another row reports the cause holds for a missing or an older file alone: rows 15 and 16 look at the presence and the date of the file (A04 TT-11), and row 25 asks for three other names. With a file of today that holds no token text, or with a good token and no value under that name, nothing in Phase A fails. At the committed files the name agrees with the accounts file (A02 F-16), so this part is latent. The trading program needs the same value to start (A01 C12); where it is missing for both, the program is not up for Phase B either. FACT: when row 16 has repaired the token, the session is not made again. If the file was missing before, as after the declared clean-up of 05:00 (FX-02), rows 20 to 23 stay SKIPPED; if it was of an earlier day, they ask with that older token. Phase B repeats the token row, not these four. On such a day no check of the pre-flight asks whether the broker takes the new token (row 54 looks at the file too) or whether the account holds the floor of 2,000 rupees.
- **Evidence:** RC-S009 to RC-S011, RC-S017, RC-S035.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (d) fails, SKIPPED for a missing session is what the texts want. Not given.
- **Severity or impact:** not minor: the only checks that show that the broker accepts the account, and that money is there, can be absent for the whole day. After a repaired token the phase is critical all the same, but for another reason, through row 15 (FX-02); in the latent part nothing shows it but four rows SKIPPED (TR-02).
- **Owner:** A20; A04 (the token and the names of the credentials).
- **Cross-reference:** RC-P02; TR-02 (SKIPPED leaves no trace); FX-02; A01 C12, A02 F-12, F-13 and F-16, A04 AU-05, CL-01, CL-12 and TT-11 (all kept); CH-10.
- **Rama:** not needed.

##### CH-02 — When the public address cannot be found out, the function answers with a sentence, and the check takes the sentence for an address: it reports a change, or stores the sentence as the known address (ISSUE)
- **Area and flow:** row 18 and its repetition in Phase B (row 60), `vm_ip_unchanged`.
- **Issue category:** failure handling; consistency across components.
- **Intended behaviour and source:** no address found is a warning, "could not determine public IP" (BRK L262-263; test `test_vm_ip_unknown_warns`, in which the reader is replaced by one that gives None, IS-243); a change is critical, because the broker then refuses orders (IS-080). HISTORICAL.
- **Actual code path:** BRK L113-123, L260-283; ARV L67-79.
- **Actual behaviour and effective value:** FACT: when both address services fail, ARV gives the text "unknown — check the VM's public IP manually", which is not empty. The branch for the warning is therefore not reached; it needs an error of the import or of the call, and the function "never raises". With a stored address the row is FAIL with weight CRITICAL and tells the operator to change the broker's list to that sentence. Without a stored address the sentence is stored and the row passes; the next real address is then a change.
- **Evidence:** RC-S012; the function's text and its other callers (A04 AU-30).
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (a) and (b) hold, and (d) holds against the text and the test; (c) is not established, because no source shows that both services failed on a morning. Not given.
- **Severity or impact:** not minor: a false critical message with a wrong instruction. Once the sentence is stored, every later run that finds an address is critical (CH-03).
- **Owner:** A20; A04 (the function, which is a MATCH for its own text).
- **Cross-reference:** RC-P01; A04 AU-30 (kept); CH-03; NT-01.
- **Rama:** not needed.

##### CH-03 — After a real change of the public address the check fails on every later run, because the new address is never stored and no text says how the alarm ends (ISSUE)
- **Area and flow:** the stored address `data_store/preflight/last_known_ip.txt`.
- **Issue category:** flow and state; weakness (examined: intended against actual).
- **Intended behaviour and source:** "Public IP vs the last value pre-flight recorded. A change => Kite's order IP-allowlist will 403 until Rama updates the dev console"; "pre-flight just records the baseline + alerts on change"; "no baseline yet -> record it" (IS-080, IS-081). HISTORICAL.
- **Actual code path:** BRK L264-283.
- **Actual behaviour and effective value:** FACT: a value is written only when none is stored. After a change the row answers FAIL, weight CRITICAL, in Phase A and in Phase B, by the declared times twice on a trading day, also after the broker's list has been put right, until the old address is back or the file is changed or removed by hand. The message names the step at the broker and not the file; a note of 25-Jul-2026 lists the file as a "preflight state file" (`docs/audit/trade_review_txt_retirement_STOP_25jul2026.md` L15), and no text tells the operator to change it. "the last value pre-flight recorded" is thus the first one.
- **Evidence:** RC-S013; a search for the file's name.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (d) fails, no source says when the alarm ends. Not given.
- **Severity or impact:** not minor: every run of Phases A and B is critical for a cause that may be gone, and a second, real change cannot be told from the first by the status. Whether the address ever changed in the period is not established (CH-10).
- **Owner:** A20.
- **Cross-reference:** RC-P01; CH-02; TR-01.
- **Rama:** not needed.

##### CH-04 — A delivery position carried overnight, which the system trades by design, makes every run of Phase A critical and can make the cash check of Phase B critical (ISSUE)
- **Area and flow:** row 41 (`open_positions_at_start`) and row 56 (`fund_manager_balance`).
- **Issue category:** intended against actual; consistency across components.
- **Intended behaviour and source:** row 41: "MIS should be flat overnight" (IS-095); its text says "investigate (MIS flat overnight)". Row 56: "NaN / None / <= 0 => CRITICAL" for the cash that is free (IS-114). Against both, on carried positions: such a position "is money the broker has ALREADY converted into a holding and removed from that cash" (IS-118, IS-183); a test of cash against the margin in use is refuted, "so it would false-alarm every morning a position is held" (IS-134). HISTORICAL (IC-05).
- **Actual code path:** STA L25, L84-100; ENG L92-102, L160-190; SYC L142, L198, L283; `orders/eod_squareoff.py` L23, L34.
- **Actual behaviour and effective value:** FACT: row 41 counts every trade OPEN or PARTIAL and asks for no product. At the committed settings delivery is switched on, up to three such positions may be open, and the end of the day leaves them open. One of them is enough for FAIL with weight CRITICAL, for Phase A `CRITICAL_FAILURE` and for a message, on every run until it is sold. FACT: row 56 takes the margin of all open trades from the opening cash and fails at 0 or below. INTERPRETATION: at the committed split a carried position alone does not bring it there; it does when the cash of the morning is not larger than the money already in the holding. HISTORICAL: on 10-Aug-2026 row 41 was critical (IS-185, IS-233), and by the amounts named for that day row 56 would have been too; row 57 beside it was changed that day for this very reason; row 56 was not, and its text still says "MEANING UNCHANGED", a note of 25-Jul-2026 (ENG L144).
- **Evidence:** RC-S023, RC-S033; PD-S033; IS-245 (the test knows one trade with the status OPEN and no product).
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (a) and (b) hold for row 41; (c) fails, no text says that the row treats delivery positions, it speaks of intraday ones. Not given.
- **Severity or impact:** not minor: a critical message on a normal morning. The legacy list of the alarms of a healthy day does not name it, and by its rule "An unlisted alarm is an incident until proven otherwise" (IS-282). In the project's own words the harm of such messages is "alert fatigue and a corrupted oracle" (IS-225). It stops no trade.
- **Owner:** A20; A09 (the split and the margin); A12 (what the evening leaves open).
- **Cross-reference:** RC-P03; IC-05; A03 U-05 and A04 MO-25 (the sets of states, kept). Rows 42 and 61 count order rows; the protection of a delivery position leaves none there (`orders/order_placer.py` L2530-2537), so RC-S024 is narrowed in section 10.
- **Rama:** Q-03 (section 12.1).

##### CH-05 — The check named `log_rotation` asks for the log of the calendar day before, so on a Monday it looks for Sunday's and never for Friday's; about rotation it says nothing (ISSUE, minor)
- **Area and flow:** row 52.
- **Issue category:** logic and calculation; weakness.
- **Intended behaviour and source:** "did yesterday's system log get written? SKIP (not WARN) when absent, since a non-trading day legitimately has no prior log" (IS-100; test IS-247). HISTORICAL.
- **Actual code path:** REC L111-126.
- **Actual behaviour and effective value:** FACT: the day before is the date less one day, without the calendar. After a weekend or a holiday the last trading day is not asked for. FACT: a missing log is SKIPPED in every case, so a log that is missing for a trading day looks like one of a day off. Size, age and rotation are not looked at.
- **Evidence:** RC-S030.
- **Result and classification:** ISSUE (minor). FACT; HISTORICAL. KNOWN DEFECT considered: (d) fails, the text and the test want the SKIPPED. Not given.
- **Severity or impact:** minor: the row has the weight INFO and can only pass or be skipped; it changes no status and no alert.
- **Owner:** A20; A15 (the program's log); A17 (the rotation).
- **Cross-reference:** RC-P05; A17 UN-06 (the rotation file, kept).
- **Rama:** not needed.
