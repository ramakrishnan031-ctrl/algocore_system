EDITS = [
# ---------- 7.1 ----------
("""FACT: the scripts are separate processes with no caller among them; their order comes from the A16 declarations only (SN-S001, SN-S003, SN-S006). The data flow is in SN-S100. INTERPRETATION: EBR uses RP's rows and EVF's status, while EVF reads a P&L row that only EBR writes three minutes later, so EVF is PENDING by construction and EBR's mismatch flag is set on every scheduled run (SN-S035, SN-S059 to SN-S061, SN-S101); EC cancels only earlier-day orders, so today's leftovers reach EVF only with status 'PENDING' (SN-S102); after the close only RP notifies above INFO (SN-S103).""",
 """FACT: the scripts are separate processes and none runs another (EBR only imports RP's credential function, SN-S052); their order comes from the A16 declarations only (SN-S001, SN-S003, SN-S006). The data flow is in SN-S100. INTERPRETATION: EBR uses RP's rows and EVF's status, while EVF reads a P&L row that, among scheduled jobs, only EBR writes three minutes later. So, with no manual RPL run before EVF, a scheduled EVF row is PENDING or ISSUES_FOUND, never VERIFIED, and EBR's shadow `mismatch` is 1 when EBR's overall verdict is VERIFIED and 0 when it is ISSUES or UNVERIFIED; it is None when no truthy EVF status value is available (for example, no row or a failed status read). If a manual RPL run has written a usable row first, EVF can reach VERIFIED and `mismatch` is then 1 exactly when the two verdicts differ (SN-S035, SN-S059, SN-S060, SN-S101). EBR's orders dimension compares every open broker order of the account with the local count of pending intraday entries, so it is ISSUES only when the two counts differ (SN-S061). EC cancels only earlier-day orders, so today's leftovers reach EVF only with status 'PENDING' (SN-S102). After the close a position difference is notified above INFO only by RP (ERROR from its notifier; CRITICAL from the cron wrapper), and failed RP and EC runs raise job alerts (SN-S103)."""),
# ---------- 8 ----------
("""it is cleared at the next day's boot (SN-S083, SN-S110, SN-S111). Ownership as section 1.2 (SN-S084).""",
 """it is cleared at the next day's boot (SN-S083, SN-S110, SN-S111). HISTORICAL: the paper-mode crash-test reports expect "Kill switch inactive at EOD (auto_resume)", which differs from this reading (SN-S085). Ownership as section 1.2 (SN-S084)."""),
# ---------- 9.1 ----------
("""- Pending order: EVF counts only status 'PENDING' (SN-S030); earlier-day orders are cancelled locally by EC and the boot sweep (SN-S117).""",
 """- Pending order: EVF counts only status 'PENDING' (SN-S030); EC cancels locally the earlier-day active orders of finished or absent trades, and the stale-order sweep (at boot and in each EOD fire) the non-terminal orders of finished trades of any date; active orders of OPEN or PARTIAL trades stay as they are (SN-S117)."""),
("""- EXITING trade: stuck EXITING (RC-S028); the self-exit's fallback count leaves it out (SN-S113).""",
 """- EXITING trade: stuck EXITING while the service runs (RC-S028); it does not hold the self-exit, which counts no EXITING trade (SN-S113)."""),
# ---------- 9.2 ----------
("""FACT: lost at a restart: the force-close date, the MIS flags, the CHECK9 block list; kept:""",
 """FACT: lost at a restart: the force-close date, the MIS flags, the CHECK9 block list and the reconciler's other in-memory counters and sets (CHECK6's cycle count, the UNKNOWN_IN_FLIGHT poll counts, the authentication-error count, the alert backoff, the human and oversell sets); kept:"""),
("""reset by A12: the daily P&L at each EOD fire, SmartTgt state of non-open trades, earlier-day orders (SN-S117);""",
 """reset by A12: the daily P&L at each EOD fire, SmartTgt state of non-open trades, and the local orders of finished or absent trades (earlier-day ones by EC, any date by the stale-order sweep) (SN-S117);"""),
# ---------- 9.5 ----------
("""an IN_PROGRESS log row, local trades whose broker position is gone, earlier-day live orders, a same-day kill (SN-S111, SN-S116).""",
 """an IN_PROGRESS log row, local trades whose broker position is gone, active orders of OPEN or PARTIAL trades (which neither EC nor the sweep touches, SN-S117), a same-day kill (SN-S111, SN-S116)."""),
# ---------- 10.1 ----------
("""| none | emits to the critical sink | EM sections 2, 3 |""",
 """| none | critical sink; a direct notifier call that fails (EM-S033) | EM sections 2, 3 |"""),
("""| `position_reconciliation` | ERROR notice | SN section 2 |""",
 """| `position_reconciliation` | ERROR notice; under cron a CRITICAL job alert on exit 1 or 2 and an INFO job alert on success | SN section 2 |"""),
("""| EC | `eod_cleanup` | none | signals, orders, SmartTgt, fingerprints | heartbeat | SN section 3 |""",
 """| EC | `signals`, `orders`, `trades`, `smart_tgt_state`; `eod_cleanup` | none | signals, orders, SmartTgt, five analytics child tables | heartbeat; an ERROR job alert on a failed run | SN section 3 |"""),
# ---------- 10.2 ----------
("""the EOD recovery fire in one branch has no `try` (EM-S064).""",
 """the EOD recovery fire in one branch has no `try` and an exception there ends the start-up (EM-S064, EM-S065); the kill-switch calls and the pass-start reads of `_fire` are unguarded (EM-S077); `fire_now` has no re-entry guard, and the daily-loss callback that calls it runs inside the fund manager's lock on the thread that released the capital (EM-S039)."""),
# ---------- 10.3 ----------
("""no from-status predicate: CHECK6's FAILED (RC-S044); in memory only: MIS flags (EM-S016), the force-close date (SN-S081);""",
 """no from-status predicate: CHECK6's FAILED (RC-S044), EOD's entry cancel (EM-S044); in memory only: MIS flags (EM-S016), the force-close date (SN-S081), the reconciler's counters and sets (SN-S115);"""),
# ---------- 10.4 ----------
("""LIMIT price rounded to 2 decimals (EM-S055);""",
 """LIMIT price rounded to 2 decimals by EOD, then to the tick by the adapter (EM-S055);"""),
# ---------- 12.1 ----------
("""156 owner-row entries (count step C3; R 70, A 79, C 7),""",
 """156 owner-row entries (count step C3; R 70, A 80, C 6 after Revision 1, count step C3d),"""),
("""(51 records and 2 section-level lines; C4; R 17, A 33, C 3)""",
 """(51 records and 2 section-level lines; C4; R 18, A 33, C 2 after Revision 1, count step C4b)"""),
# ---------- 12.2 ----------
("""| re-proved within one process; the restart route goes to the AUDIT (HO-P02) | RC-S071; HO-S010 |""",
 """| re-proved within one process; the restart route goes to the AUDIT (HO-P02) | RC-S071, RC-S074; HO-S010 |"""),
("""| 3 | LC-11: CHECK4 leaves an SL only | re-proved | RC-S038 to RC-S040 |""",
 """| 3 | LC-11: CHECK4 leaves the trade with at most an SL (G5b can re-place it in the same cycle) | re-proved | RC-S038 to RC-S040, RC-S053 |"""),
("""| 4 | LC-09: CHECK9's guard counts MARKET 'EOD' rows only | re-proved | RC-S048, RC-S049 |""",
 """| 4 | LC-09: CHECK9's guard counts MARKET 'EOD' rows only | re-proved | RC-S048, RC-S049, RC-S074 |"""),
("""| 7 | A11-U-05 | unresolved: UNKNOWN / NOT ESTABLISHED | HO-U01 |""",
 """| 7 | A11-U-05 | unresolved: UNKNOWN / NOT ESTABLISHED | HO-U01; INV-S015, SN-S085 |"""),
# ---------- 13 ----------
("""the approved A01 to A11 records (HO) and the broker pages read on 21-Dec-2026 (EM-S006, SN-S091, SN-S094).""",
 """the approved A01 to A11 records (HO), the paper-mode crash-test reports in `reports/crash_test/` (HISTORICAL; SN-S085) and the broker pages read on 21-Dec-2026 (EM-S006, SN-S091, SN-S094)."""),
# ---------- 15 ----------
("""- From the in-process close: EM-P01 to EM-P20 (EM section 9).""",
 """- From the in-process close: EM-P01 to EM-P26 (EM section 9)."""),
("""- From the reconciler and closure classification: RC-P01 to RC-P21 (RC section 15).""",
 """- From the reconciler and closure classification: RC-P01 to RC-P25 (RC section 15)."""),
("""- From the scripts, the force close and the next session: SN-P01 to SN-P14 (SN section 14).""",
 """- From the scripts, the force close and the next session: SN-P01 to SN-P17 (SN section 14)."""),
("""- Carried, not resolved here: OIR A11-03 (OPEN FOR RAMA) and A11-02 (OPEN FOR RAMA) as recorded (HO-S011).""",
 """- Carried, not resolved here: OIR A11-03 (OPEN FOR RAMA; HO section 2, lead 6; HO-P04) and A11-02 (OPEN FOR RAMA; HO-S011), as recorded."""),
("""- OPEN FOR RAMA (records): HO-P01, the D-61 count of mention entries (section 12.3).""",
 """- OPEN FOR RAMA (records): HO-P01, the D-61 count of mention entries (section 12.3).
- For the STUDY commit (records): the independent check was run by two helpers split by file, Rama's choice of 21-Dec-2026, 19:56 IST, in place of D-61 M2's one checker; to be recorded with Rama's agreement (section 1.4)."""),
# ---------- 16 ----------
("""| EM-S001 to EM-S074; EM-U01 to EM-U05; EM-P01 to EM-P20 |""",
 """| EM-S001 to EM-S077; EM-U01 to EM-U09; EM-P01 to EM-P26 |"""),
("""| RC-S001 to RC-S071; RC-U01 to RC-U05; RC-P01 to RC-P21 |""",
 """| RC-S001 to RC-S074; RC-U01 to RC-U08; RC-P01 to RC-P25 |"""),
("""| the six scripts; the force close; broker rules; the report chain; the next session; the boundary table | SN-S001 to SN-S118; SN-U01 to SN-U05; SN-P01 to SN-P14 |""",
 """| the six scripts; the force close and the crash-test reports (HISTORICAL); broker rules; the report chain; the next session; the boundary table | SN-S001 to SN-S118; SN-U01 to SN-U06; SN-P01 to SN-P17 |"""),
]
