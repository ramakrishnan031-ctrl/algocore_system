# A09 P03 — THE RISK ENGINE AND THE PROCESSOR'S CAP AND DIRECTION RULES — CHECK (checker helper output, working material)

- **Status:** temporary fieldwork check for Phase 1 topic A09, part P03 (D-44 working method). Not a project record;
  kept on the temporary branch `wip/a09-fieldwork` only. Written by the P03 CHECK helper; this file begun 01-Dec-2026
  14:01 IST. No project decision is made here; ownership and classification are left to Claude (the lead).
- **Checked:** `P03/A09_P03_RISK_ENGINE_AND_CAPS_DRAFT.md`, statements P03-S001 to P03-S148 (148 unique IDs, counted
  with grep; the draft was not edited).
- **Legacy baseline:** `trading-system-prod-snapshot` at commit 970aabf3c78d777d9d34549e021f7c8e756c7bdb (local
  read-only clone; `git rev-parse HEAD` gives that commit, `git rev-parse --is-shallow-repository` gives `true`, one
  commit). Project records: `algocore_system`, branch `main`, read only (D-44; the A01 to A08 AUDITs; the Open Issues
  Register; the P02 draft and CHECK as context).
- **Method:** every statement was checked against the cited baseline lines with Read, grep, sed, awk and `git grep`
  (with the mandatory exclusions). No legacy file was run, imported, tested or installed; no endpoint was contacted.
  Worked numbers were re-derived from the code by plain arithmetic. Statements were also screened for any reliance on
  executing legacy code (none found; see the closing notes, point (e)).
- **Verdicts:** CONFIRMED (the statement and its evidence hold; a "Note" may add precision without changing the
  verdict); CORRECTED (part of the statement is wrong or incomplete: the correct fact and the baseline lines are
  given); NOT SUPPORTED (the cited evidence does not support the statement).
- **Shorthand:** "RE" = `capital/risk_engine.py`; "SP" = `signals/signal_processor.py`; "SS" = `core/state_store.py`;
  "FM" = `capital/fund_manager.py`; "YAML" = `config/system_config.yaml`; "CL" = `core/config_loader.py`. Line numbers
  are at the baseline.

---

## Block 1 — P03-S001 to P03-S025

**P03-S001** — CONFIRMED. RE has 839 lines (`wc -l`); the purpose text is L5 to L7 verbatim; RE1 to RE12 (L10 to
L33), RE14 (L34), RE16 to RE18 (L37 to L48); RE13 and RE15 absent from the list. RE13 labels YAML L261 (`risk:  #
RE13 — ...`) and the CL `RiskConfig` field comments (L749 to L787); RE15 labels SS L614 ("Risk engine query helpers
(RE15)"). The five "does NOT do" bullets are L51 to L55.

**P03-S002** — CONFIRMED. Imports L59 to L70 as stated; `grep -n datetime` in RE gives only L61. RE14 quote L34 to
L36 exact. Note: L57 also holds `from __future__ import annotations`, not listed.

**P03-S003** — CONFIRMED. `_LOSS_THRESHOLD = -1e-6` at L76 with the comment L74 to L75; read only at L813 (grep).
The interpretation (loss when `pnl < -1e-6`; 0 or anything from -0.000001 upward breaks the streak) follows from
L813 to L816.

**P03-S004** — CONFIRMED. L83 to L105: `@dataclass(frozen=True)`, five fields in that order, no defaults.

**P03-S005** — CONFIRMED. L85 to L100; quotes match (the docstring writes the empty string as `""`, the draft as
`''`).

**P03-S006** — CONFIRMED. `grep -c "return reject("` gives 12 (L519, L524, L537, L566, L611, L654, L665, L678, L727,
L747, L782, L791); the single approval return is L797 to L803; `reject` copies `checks_run` (L511) and passes the one
`snapshot` dict (L512). The interpretation holds: a CONTRARY_POSITION rejection with a kill switch also carries nine
names, so "Shorter than 9 on rejection" fails in more than the DUPLICATE_SYMBOL case.

**P03-S007** — CONFIRMED. The only non-test callers of `.approve(` are SP L1315, L2145 and L2481 (`git grep`, tests
excluded; the RE L140 hit is the docstring example); each reads only `approved`, `failed_check` and `reason` (L1324
to L1325, L2154 to L2155, L2488 to L2489). Other non-test `checks_run` hits are unrelated (control tower, security
monitor, `core/schema.sql` L1423 `control_tower_runs`) or documents.

**P03-S008** — CONFIRMED. L113 to L143; the quotes, the example values, the BUG A comment (L136) and the
"NO defaults" note (L125 to L126) are exact.

**P03-S009** — CONFIRMED. Seventeen parameters after `self` (L147 to L190); every row of the table matches the
parameter line, default and storing line (L192 to L208).

**P03-S010** — CORRECTED (minor, interpretation). The FACT holds: RE3 (L14 to L17) lists ten parameters. The
interpretation "the seven later ones ... are described only by their own comments" is not exact: RE18 (L41 to L48)
describes the gating on `delivery_daily_loss_limit_pct` and `delivery_max_sector_exposure_pct`, and the class
docstring's usage example passes both with a comment (L132 to L135). Correct reading: RE3 lists the first ten only;
of the seven later parameters, the two delivery percentages are also described by RE18 and the usage example, the
other five only by their own comments (L157 to L180).

**P03-S011** — CORRECTED (minor, interpretation). The facts hold (nine parameters without a default, eight with one;
the BUG-NI9 comment L158 to L165; fix item 1 L181 to L188, quote at L184 to L185; the switch comments L168 to L180).
The interpretation that the three switch defaults are each "the less restrictive setting" does not hold for
`daily_loss_include_unrealized`: with `True` and a fresh MTM the gate tests `daily_pnl + unrealized_mtm` (L699 to
L700, L722), so open positions in profit offset realized losses and `True` is the looser setting; only a net
unrealized loss makes it stricter. `False` is "SHADOW" (L169), not uniformly permissive. The observe mode and the
rule's `False` are the less restrictive settings, as stated.

**P03-S012** — CONFIRMED. L192 to L208: no range or type check on any numeric limit; L202 coercion without a log;
L203 `bool()`; L201 stored as passed, used by truth value at L699 and L704.

**P03-S013** — CONFIRMED. `grep` gives `_one_trade_per_symbol_direction` only at L203 in RE; the comment L175 to L179
is quoted exactly; SP L834 reads it through `getattr` with default `False`.

**P03-S014** — CONFIRMED. L212 to L214 (`_effect_handle`, the import alias of `handle`, L64); `_fx_verdict.inc()` at
L255 after `_approve` returns (L254); `_fx_sector_cap.inc()` at L742 before the mode branch; `_fx_daily_loss.inc()`
at L725 inside the enforced rejection. `core/effect_telemetry.py`: `inc` L84 to L87 (no lock), `handle` L102 to L114
(lock only there, one counter per name per process).

**P03-S015** — CONFIRMED. `config/expected_managers.yaml` L4 ("Frozen 01-Aug-2026 against deployed code 297b587."),
L51 to L56, L240 to L246, L247 to L253; quotes exact; the four line references quoted are present (the sector entry
also cites ":628-637" and ":622", not listed; no effect). Baseline branches: RE L736 to L763 and L722 to L731.

**P03-S016** — CORRECTED (minor). RE1 (L10 to L11) and the class docstring (L116 to L117) are quoted correctly, and
the interpretation (telemetry and logging only) holds. The FACT "every `approve` call mutates the process-wide verdict
counter ... and writes at least one log line (INFO always ...)" holds only for calls that return a verdict: when
`_approve` raises, `approve` neither increments `_fx_verdict` (L254 to L255) nor reaches the INFO line (L408 to L414),
as P03-S020 and P03-S034 themselves state (a raising call may still log, for example the CRITICAL at L233).

**P03-S017** — CONFIRMED. L216 to L220 (WARNING text exact); RE8 L27 to L28; check 1 skipped at L516. `main.py`
L2243 builds `KillSwitch(` unconditionally (four-space body level, no enclosing condition); the Q4(b) check L2881 to
L2889 returns 3 on `StartupCheckFailed`; `check_kill_switch_present` at `utils/startup_checks.py` L1015 to L1038
raises when live and `None`. Placer pointers `orders/order_placer.py` L1050 and L1335 are `is_active("entry")` tests.

**P03-S018** — CONFIRMED. L222 to L242; CRITICAL text, `ValueError` text and docstring quotes exact.

**P03-S019** — CONFIRMED. `_require_delivery` called only inside `if is_delivery_entry:` (L327 to L336), in the stated
key order; intraday branch L337 to L343; delivery counts read at L317 to L320 before the calls. (b) holds: all
limits are resolved before `_run_checks` (L392). (c): CL L776 to L777, L799 to L800 (`Optional[...]` with no default)
and the validators L831 to L846, L855 to L867 reject a missing or null key.

**P03-S020** — CONFIRMED. L248 to L256; docstring quote L249 to L253 exact; twelve `return reject(` sites (P03-S006).

**P03-S021** — CORRECTED (minor, incomplete list). The signature (L258 to L266) and the uses of `side`, `intent`,
`signal_id`, `sizing_result` and `processor_in_flight_count` (L397, L585, L616) hold, and the book is decided from
`bucket` (L316). The list for `symbol` omits two uses: check 9's WARNING and reason text (L778 to L780, L785) and the
INFO verdict line (L409, L411). Full list: sector lookup (L353), duplicate read (L361), direction read (L364), the
observe-mode WARNING (L758), check 9's WARNING and reason (L780, L785), and the INFO line (L411).

**P03-S022** — CONFIRMED. Docstring L283 to L286 exact; the count is added to `active_count` only at L585 (intraday
branch, L571 onward); the delivery branch (L564 to L570) does not use it. Bug E dated 2026-06-15 at L298.

**P03-S023** — CONFIRMED. L293 (`today`), RE16 L37 to L38; `today` used at L306, L310, L320, L349; FM L1596 to L1599
(`today = now_ist().date().isoformat()` at L1598 inside `get_snapshot`); SP L840 (the rule's own date).

**P03-S024** — CORRECTED (minor, one cell). Every SQL text, status set, day key and line in the table matches the
baseline (SS L618 to L656, L734 to L756, L831 to L853, L867 to L893, L909 to L1009; FM L1591 to L1613; `capital/
kill_switch.py` L510 to L526): the delivery counts use an inner `JOIN orders` with `leg='ENTRY' AND product='CNC'`
and `COUNT(DISTINCT t.trade_id)`; `get_active_position_direction` has `LIMIT 1` and no `ORDER BY`. The "Used by" cell
of `recent_trade_pnls` (L349) is incomplete: its result `consec` also fills the snapshot's `consecutive_losses`
(L386), so it reads "check 6; snapshot", as the other rows that feed the snapshot do.

**P03-S025** — CONFIRMED. Bug E comment L298 to L302; `open_count` at L607 and L615; `in_flight_count` only at L382
(snapshot), L394 (passed) and L478 (the parameter, never read again; grep).

<!-- END OF BLOCK 1 -->

---

## Block 2 — P03-S026 to P03-S050

**P03-S026** — CONFIRMED. L316 (`is_delivery_entry`); the comment L312 to L315 is quoted exactly; the per-book limits
are resolved at L327 to L343, before `_run_checks` (L392). (The comment's "ALWAYS while force_intraday_only coerces"
clause is conditional; the committed `force_intraday_only: false` is P03-S111.)

**P03-S027** — CONFIRMED. `count_live_reservations` through `getattr` at L605 to L606 and L660 to L661 (0 when absent);
`get_unrealized_mtm_status()` called directly at L695. Docstring L270 to L271 and RE11 (L31) quoted exactly. FM:
`portfolio_lock` returns `self._lock` (L426 to L443); `count_live_reservations` (L1575), `get_unrealized_mtm_status`
(L1665), `update_unrealized_mtm` (L1624) take `with self._lock:`. Checked further for the interpretation: every write
to `self._reservations` (L756, L858, L2177, L2193, L2206, through `release_slm_buffer`, `top_up_reservation`,
`_apply_reserve`, `_apply_release`, `_apply_commit`, and the restore helper called at L1112, L1156, L1199) runs under
`with self._lock:`.

**P03-S028** — CONFIRMED. L352 to L358; both quotes exact.

**P03-S029** — CONFIRMED. L366 to L369; `capital/kill_switch.py` L510 to L526: "entry" and "any" give `True` for
SOFT_KILL or HARD_KILL; `ValueError` only for another scope string; the engine calls `is_active()` with the default.

**P03-S030** — CONFIRMED. L371 to L375 (DB-truth `existing_sector_margin`), snapshot L385, observe-mode log L759 (`*
100.0`).

**P03-S031** — CONFIRMED. L377 to L388; `open_count` from `count_open_positions` (OPEN, PARTIAL; SS L618 to L626),
`in_flight_count` from `count_in_flight_orders` (PENDING_FILL; SS L628 to L637).

**P03-S032** — CONFIRMED. Call L392 to L405 (nineteen positional arguments, then `sector=` and the four `eff_*`
keywords); signature L470 to L503 with `*` at L496; comment L492 to L495 quoted exactly; defaults L489 to L491.

**P03-S033** — CONFIRMED. Code order L515 to L803 (1 at L516 only with a kill switch); RE5 L20 to L23 lists the same
order; no other `checks_run.append` exists in RE.

**P03-S034** — CONFIRMED. L407 to L414 (format string, `or "none"`, `len(checks_run)`, `margin_required`); RE12 L33.
The line follows `_run_checks`, so a raise inside `_approve` skips it.

**P03-S035** — CONFIRMED. `grep "sizing_result\."` gives code reads only of `success` (L523), `reason` (L526),
`bucket` (L316, L533, L539, L564, L652) and `margin_required` (L413, L536, L540, L737); the two other `bucket` hits
(L182, L313) are comments. RE2 L12 to L13 and the docstring L278 to L281 are quoted exactly. Point (a): only these
four fields are read.

**P03-S036** — CONFIRMED. L316 and L564, L652 (`== "positional"`); L531 to L535 (`== "intraday"`, else positional);
the sizer's `bucket = "intraday" if intent in _INTRADAY_INTENTS else "positional"` (`capital/position_sizer.py` L356;
sets L49 to L54); FM `_bucket_for_intent` L2337 to L2342 from `_INTRADAY_INTENTS` / `_POSITIONAL_INTENTS` (L100 to
L101), which SP `_pipeline_for_intent` imports (L792 to L793).

**P03-S037** — CONFIRMED. L515 to L519; reason text exact.

**P03-S038** — CONFIRMED. L521 to L527. SP: `SIZING_{constraint}` raised at L1127 to L1128, L2123 to L2124, L2464 to
L2465, each before the in-flight increment and the lock; the enforce hand-off (L1147 to L1160) is reached only after
L1127; `_build_candidate` puts the same `sizing` into the payload (L1633 to L1638); `admit_prepared` passes `p.sizing`
unchanged (L1654 to L1660).

**P03-S039** — CONFIRMED. L529 to L541; strict `<` at L536; reason text exact.

**P03-S040** — CONFIRMED. FM `reserve`: `base_margin = required_margin(...)`, `slm_buffer = base_margin *
self._slm_buffer_pct`, refusal when `total_margin > avail_before` (L557 to L576); constructor default 0.05 at L309,
stored at L341; YAML L203 0.05; `main.py` L2718 to L2735 passes no `slm_margin_buffer_pct` (A02 K-08 lists it). Note:
the equality of the engine's `margin_required` and the reservation's base margin rests on the same price on each path
(P02-S147), the same leverage map (P02-S119) and the sizer's entry offset never being passed (P02-S149); with those,
the arithmetic of the interpretation holds.

**P03-S041** — CONFIRMED. L543 to L570; reason text exact; SS L867 to L877 (OPEN, PARTIAL, PENDING_FILL; inner join on
CNC ENTRY); no in-flight, reservation or "+1" term. Note: the code writes "A5 — INTENTIONAL asymmetric coupling" with
an em dash (L549); the draft's "--" is a transliteration. NI-3 quote L562 to L563 exact.

**P03-S042** — CONFIRMED. L571 to L618: `legacy_total` L585; `_count_res` L605 to L606; `authoritative_total` L607;
`effective_total` L609; condition L610; reason L613 to L617 exact.

**P03-S043** — CONFIRMED. L572 to L604; the quotes are exact apart from inner double quotes rendered as single.

**P03-S044** — CONFIRMED (arithmetic re-derived). Cap 5 (YAML L271), processor count 1: four OPEN rows give
`active_count` 4, `open_count` 4, reservations 0, so `authoritative_total = max(4, 4) + 1 = 5` and `legacy_total = 4
+ 1 = 5`; `5 > 5` is false, admitted. Five give 6, rejected.

**P03-S045** — CONFIRMED. SP increment L1302 to L1305 before the lock (L1307); decrement only in `_process_one`'s
`finally` (L1248 to L1258), after `_admit_and_place` (which calls `place()` at L1446) returns; RE comment L621 to
L627 states the row is inserted by `place()` outside the lock. The over-count reasoning follows from L585, L607,
L609.

**P03-S046** — CONFIRMED (arithmetic re-derived). No product filter in SS L639 to L656 or L618 to L626, nor in FM
`count_live_reservations` (`len(self._reservations)`, L1575 to L1576). Delivery first: three CNC entries pass (counts
0, 1, 2 < 3); then intraday totals 4 and 5 pass and 6 is refused: 5 in all. Intraday first: five pass; then three CNC
entries pass (CNC counts 0, 1, 2): 8 in all. Mixed orders fall between. YAML quotes L267 ("PORTFOLIO-wide cap") and
L271 exact. Point (b): the per-book counting and the "5 to 8" range hold for the count rules (capital and the other
checks aside, as the draft says).

**P03-S047** — CONFIRMED. L564 to L570 read only `open_delivery_count` (SS L871 to L876, inner `JOIN`); RE L623 to
L625; A03 P-09 records the ENTRY rows at `orders/order_placer.py` L1617 and L4669 (A03 AUDIT, P-09).

**P03-S048** — CONFIRMED. L652 to L658; reason exact; SS L879 to L893 (executed set, `SUBSTR(t.created_at,1,10)`,
inner join on CNC ENTRY).

**P03-S049** — CONFIRMED. L659 to L671; reason exact; Bug B comment L621 to L642 (date L621, "18-Jun 8-vs-5" L626,
"Rama's requirement" L641).

**P03-S050** — CONFIRMED. (a) comment L633; FM L1575 to L1576 has no filter. (b) SS L738 to L756 and L835 to L853 have
no product filter. (c) SS L752 and L849 (`SUBSTR(created_at, 1, 10)`); executed set SS L734 to L736. (d) arithmetic:
`effective_daily >= 10` rejects (L664). Note: a trade that moves from PENDING_FILL to UNKNOWN_IN_FLIGHT on a placement
timeout also leaves both database terms, but its kept reservation (SP L1464 to L1483) keeps it in the intraday
authoritative term (P03-S122 (b)).

<!-- END OF BLOCK 2 -->

---

## Block 3 — P03-S051 to P03-S075

**P03-S051** — CONFIRMED. The delivery daily branch L652 to L658 has no reservation term; the Bug B window is stated at
L621 to L627.

**P03-S052** — CONFIRMED. L673 to L682 (reason exact); comment L674 to L675 exact; FIX-183 L346 to L348 ("A
cross-day streak was a deadlock" L346 to L347); YAML L315 (4). The interpretation follows from L349 (today-scoped
read) and L812 to L816 (the newest closed trade decides).

**P03-S053** — CONFIRMED. SS L988 to L998 (CLOSED, CLOSED_MANUAL; `net_pnl IS NOT NULL`; `SUBSTR(exit_time, 1, 10) =
?`; `ORDER BY exit_time DESC` only; no strategy or product filter); RE L349 asks for `self._max_consec + 1` rows.

**P03-S054** — CONFIRMED. L684 to L731: `limit` L693, `daily_pnl` L694, the MTM read L695, `use_unrealized` L699,
`enforced_pnl` L700, `shadow_pnl` L702, condition L722, counter L725, `u_note` L726, reason L727 to L731 exact.

**P03-S055** — CONFIRMED. WARNING L704 to L709 and INFO L711 to L720 (texts exact; the INFO needs `snap.total > 0`, a
fresh MTM and `not use_unrealized`); FM `_MTM_STALE_AFTER_SEC: float = 45.0` (L1649), `mark_unrealized_mtm_refreshed`
L1652 to L1658, `get_unrealized_mtm_status` L1660 to L1672 (`<=` 45 s), `update_unrealized_mtm` L1615 to L1625; FM
L1648 names the order reconciler as the populator (A12's).

**P03-S056** — CONFIRMED. SS L2647 to L2680 (`COALESCE(SUM(pnl_delta), 0.0) ... FROM fm_ledger WHERE date = ?`; docstring
L2663 to L2665 names RESET_PNL); FM L1596 to L1599; YAML L316 (0.03); arithmetic 0.03 × 10,000 = 300. The dashboard
document `ops_dashboard/docs/G2a_capacity_inventory.md` L53 (row 3) and L278 ("D2") say what the draft says. Note: "D2"
is that legacy document's own label for one of its ambiguity decisions, not a project decision.

**P03-S057** — CONFIRMED. RE18 L41 to L48 (scope note L45 to L48); L327 to L339; L693 to L695; YAML L309 to L317 (the
SCOPE comment L309 to L312; both percentages 0.03 at L316 and L317).

**P03-S058** — CONFIRMED. FM `reset_daily_pnl` L1687 to L1715 (RESET_PNL row L1704, `pnl_delta=-old_pnl` L1710); YAML
L49 to L53 (15:17; "It also does the WAL checkpoint and fund_manager.reset_daily_pnl", L50 to L51), L47 (15:00), L48
(15:15); `orders/eod_squareoff.py` L253 to L255 (second RESET_PNL row on a partial-failure retry); SS L2663 to L2665.

**P03-S059** — CONFIRMED. L722 (`snap.total > 0` in the rejection test), L736 (check 8 skipped), L531 to L541 (check 3
first). The interpretation follows.

**P03-S060** — CONFIRMED. L733 to L763: `projected` L737, strict `>` L738, counter L742, enforce rejection L746 to
L753, observe WARNING L754 to L763 (texts exact), then fall-through to check 9. YAML L313 to L314 (0.40, 0.40), L322
(`observe`). Point (d): observe-only holds at the committed value. Note: the WARNING and the counter are reached only
by calls that pass checks 1 to 7, so "on every call above the threshold" means every call that reaches check 8 with
`projected` above the threshold.

**P03-S061** — CONFIRMED. `orders/order_placer.py` L971 to L973 (`margin_reserved = self._fm.required_margin(qty=...,
price=entry_price, intent=...)`, no buffer), L1001 (sector), L1007 (`margin_reserved=`); FM reservation margin =
`total_margin` including the buffer (L603, L626 comment "includes buffer"); leverage YAML L208 to L210; arithmetic
0.40 × 5.0 = 2.0 times total capital in value; YAML L313 and CL L785 quotes exact.

**P03-S062** — CONFIRMED. SS L926 to L931 (no product filter); `reserved` sums all live reservations whose symbol
resolves to the sector (RE L456 to L459); both thresholds 0.40 (YAML L313 to L314).

**P03-S063** — CORRECTED (incomplete premise; the conclusion holds in the `main.py` build). The arithmetic is right
(YAML L226 and L254: 10 % concentration of total capital; leverage 5.0 and 1.0; 5 × 2 + 3 × 10 = 40 %), but the
statement omits why a position's value stays at the 10 % rung: the sizer applies the tier × performance multiplier
after `min(risk, capital, concentration)` and allows up to twice the rung (`capital/position_sizer.py` L602 to L605,
`tiered_qty = max(1, min(tiered_qty, raw_qty * 2))`; BUG-NI17 comment L644 to L645, "can reach 2x the tightest rung"),
and the YAML sets `dynamic_by_winrate: true`, `max_multiplier: 2.0` (L241 to L243). The 10 % bound holds only because
the committed tier weights are at most 1.0 (L238 to L240) and no performance weights reach the processor, so the
weight is 1.0 on every call (P02-S066, P02-S136: SP L236, L1120; `main.py` L3575 to L3623 passes no `perf_weights`).
With a weight above 1.0 a HIGH-tier position could reach 20 % of total capital in value (4 % intraday margin, 20 %
delivery margin), and the registry's "cap unapproachable at current sizing" would no longer follow from the counts.
The same premise carries into P03-S127 and P03-S142.

**P03-S064** — CONFIRMED. L765 to L786 (mapping L771; test L772 to L775; WARNING L777 to L781; reason L782 to L786,
exact).

**P03-S065** — CONFIRMED. L788 to L794 (an f-string with no placeholder); SS L934 to L948 (no product, no date term).

**P03-S066** — CONFIRMED. SS L940 to L948 and L961 to L970 use the same three statuses; `trades.direction` is `TEXT NOT
NULL` (`core/schema.sql` L123), so `active_direction is not None` exactly when `has_dup` (barring a row change between
the two reads). `docs/audit/rulings_1_2_verification_07aug2026.md` L84 to L85 (the zero-in-109,254 sentence) and L397
(OPEN-4) quoted correctly. Note: the same document says at L83 to L84 that gate 2 (CONTRARY_POSITION) "runs first;
gate 3 catches the remainder", which supports the draft's point that the code order does not make check 9
unreachable; its own gate numbering (gate 1 the symbol-direction rule, gate 2 check 9, gate 3 check 10) is at L69 to
L71.

**P03-S067** — CONFIRMED. SP `_PipelineReject` L94 to L100 (`self.check` "used as REJECTED_<check> suffix"); status
writes L1201, L2316 to L2318, L2598, L1662; raises L1324 to L1325, L2154 to L2155, L2488 to L2489. Note: the
`signals.status` CHECK admits every `REJECTED*` value by GLOB (`core/schema.sql` L60 to L70, L66), so all ten names
can be stored.

**P03-S068** — CONFIRMED. Every row agrees with sections 3.1 to 3.10 and YAML L271 to L272, L283 to L284, L313 to L317,
L322, L324; `main.py` L2896 to L2925. Note: row 7's test also requires `snap.total > 0` (L722).

**P03-S069** — CONFIRMED. L422 to L468: `getattr` L447; degrade WARNING L449 to L454; `reserved` L456 to L459;
`open_partial` L460; `max` L461; exception WARNING L462 to L468.

**P03-S070** — CONFIRMED. Docstring L425 to L446; the quotes are exact.

**P03-S071** — CONFIRMED. Buffered reservation margin (FM L557 to L612, L603); unbuffered trade-row margin
(`orders/order_placer.py` L971 to L973); RE L456 to L461. The gate-path price point is P02 CHECK O-02's.

**P03-S072** — CONFIRMED. RE L447 to L459; `orders/order_placer.py` L709 to L728 (sector frozen at insert from
`ic.sector`); `core/instrument_cache.py` L188 (`reload` returns a new instance); no non-test `.reload(` call exists
(`git grep`, tests excluded); `main.py` binds `instrument_cache` only at L2439 and L2441. Note: the placer receives the
same object at `main.py` L3088 (`order_placer.set_instrument_cache(instrument_cache)`), which completes the
"same cache" point.

**P03-S073** — CONFIRMED. L805 to L817; docstring quotes exact; SS L994 (`ORDER BY exit_time DESC`).

**P03-S074** — CONFIRMED. L819 to L839 (both WARNING texts exact); RE9 L29; "do not reject" L352.

**P03-S075** — CONFIRMED. `main.py` L2907 to L2908 (comment and lambda exact), L2432 to L2449 (`None` on a load
exception); `core/instrument_cache.py` L20 (IC8), L257 to L267 ("UNKNOWN" on a miss or a blank). (a) and (b) follow
from RE L826 to L838.

<!-- END OF BLOCK 3 -->

---

## Block 4 — P03-S076 to P03-S100

**P03-S076** — CONFIRMED. SS L926 to L931 (`sector = ?`); RE L456 to L459; `orders/order_placer.py` L710 to L728
("UNKNOWN" on a miss, a blank, no cache or a lookup error; docstring quote L714 to L715 exact), L1001; `main.py` L3086
(`sector_unknown_alert_pct=risk_cfg.sector_unknown_alert_pct`); YAML L323 (0.20). The alert also needs at least ten
inserts (`_SECTOR_DQ_MIN_SAMPLE = 10`, `orders/order_placer.py` L708; A10's).

**P03-S077** — CONFIRMED. Definitions at L145, L222, L248, L258, L422, L470, L805, L819 and the closure at L506; no
store, fund-manager or kill-switch write exists in RE (its store calls are the reads of P03-S024).

**P03-S078** — CONFIRMED. The only `except` clauses in RE are L462 (in `_effective_sector_margin`, `try` at L455) and
L834 (in `_resolve_sector`, `try` at L824) (grep). The propagation cases follow from L248 to L256 and L293 to L416.

**P03-S079** — CORRECTED (minor). The routing holds: `try ... except BrokerError` around each `approve` (SP L1314 to
L1322, L2144 to L2152, L2480 to L2487); other exceptions reach the outer `except Exception` (L1233 to L1246, L2340 to
L2355, L2616 to L2628), which writes `PLACEMENT_FAILED` (L1238, L2345, L2620) and releases a reservation only when
one is set; each `finally` decrements only when incremented (L1248 to L1258, L2357 to L2364, L2630 to L2636). But
"admit_prepared does the same" is not exact for the log: its ERROR line carries no traceback (L1682, `f"allocator
admit exception for ...: {exc}"`), while the three paths append `traceback.format_exc()` (L1236, L2343, L2619). The
status write, the release (L1684 to L1688) and the decrement (L1693 to L1698) match.

**P03-S080** — CONFIRMED. `grep BrokerError` gives nothing in RE, FM, SS or `core/instrument_cache.py`; in
`capital/kill_switch.py` only L813 and L836, both inside `record_api_failure`'s docstring and comments (L791 onward).
The constructor takes no adapter (L145 to L191).

**P03-S081** — CONFIRMED. Each row matches the cited statements and lines (L202; L605 to L606, L660 to L661; L690 to
L691 "never block-all"; L704 to L709; CL L869 to L874).

**P03-S082** — CONFIRMED. RE reads `is_active()` only (L368 to L369) and calls no state-changing kill-switch method
(grep `self._ks`: L208 assignment, L368 and L516 `is not None` tests, and the one call, `is_active()` at L369); RE7 L25 to L26; `main.py` L2729 to L2734 builds `on_daily_loss_breach` with the kill
switch; `capital/kill_switch.py` L510 to L526, L791 onward.

**P03-S083** — CORRECTED (minor). The list of eleven log calls is complete (`grep "self._log\."` in RE: L217, L233,
L408, L449, L463, L705, L715, L754, L777, L828, L835), the logger is `get_logger("risk_engine")` (`main.py` L2912), and
no call is rate-limited. "The per-call WARNINGs repeat on every approval while their condition holds" is not exact:
each repeats on every call that reaches its logging point while the condition holds, whatever the final verdict (the
sector would-reject WARNING is also logged on calls that checks 9 or 10 then reject, and not on calls rejected at
checks 1 to 7; the MTM WARNING is reached only by calls that pass checks 1 to 6).

**P03-S084** — CORRECTED (minor). The engine side holds (check 9's WARNING L777 to L781 is its only rejection-specific
log; the INFO verdict line L408 to L414). The processor side is stated for one path only: the FCFS path logs "Signal
... rejected at {check}: {reason}" (SP L1194 to L1196); the gate path logs "Gate signal ... rejected at ..." (L2310 to
L2312); the retest path "Retest signal ... rejected at ..." (L2595); `admit_prepared` writes the status (L1662) with
no INFO line.

**P03-S085** — CONFIRMED. SP L745 to L759; the quotes are exact.

**P03-S086** — CONFIRMED. SP L760 (`getattr(..., 2)`), L761 to L767 (SQL exact, through `fetch_one`, SS L564 to
L574), L768 to L769 (NULL to 0), L770 (direct call), L772 (`effective`), L773 to L779 (raise; reason exact); FM L1578
to L1589 (`r.strategy == strategy` under `self._lock`).

**P03-S087** — CONFIRMED (arithmetic re-derived). Cap 2: one active entry gives `max(1, 1) + 1 = 2`, admitted; two give
3, rejected. No date term in L761 to L767; the tag `strategy=strategy_name` at L1330, L2160, L2493.

**P03-S088** — CORRECTED (count). Schema default `max_concurrent_positions: int = 2` (`strategies/schema.py` L127, with
the FIX-135 comment); `load_all_strategies` returns `StrategyConfig` objects (`strategies/loader.py` L102 to L110);
no validator names the field (grep: L127 only; the validators run from L143 to L286, with a `model_validator` at
L300, so the cited range L143 to L272 is short but the conclusion holds). The file count is wrong: there are sixteen
strategy files; the value 2 is committed in twelve (eleven enabled and `pb01_breakout_retest`, `enabled: false`, L30,
`max_concurrent_positions: 2`, L65) and 3 in four (`gap_fade_long`, `gap_fade_short`, `gap_go_long`, `gap_go_short`,
all enabled, INTRADAY). Over the fifteen enabled strategies the stated sums hold: 28 for the twelve INTRADAY ones
(eight at 2, four at 3) and 6 for the three DELIVERY ones. The interpretation holds.

**P03-S089** — CONFIRMED. FM L689 to L760, rebuild L744 to L756 without `strategy` (so the dataclass default `None`
applies, `_Reservation.strategy` L241); non-test `git grep release_slm_buffer` finds only FM (L561 comment, L689,
L708, L715, L760).

**P03-S090** — CONFIRMED. Literal sets at SP L763 to L764; the cap (L1311) precedes `approve` (L1315).

**P03-S091** — CONFIRMED. SP L781 to L800 (`@staticmethod` L781; import in `try` L791 to L793; returns L794 to L800;
docstring L783 to L790 quoted exactly); FM L100 to L101.

**P03-S092** — CONFIRMED. `strategies/schema.py` L152 to L158 (intent must be INTRADAY or DELIVERY); SP L792 to L800.

**P03-S093** — CONFIRMED. SP L804 to L807 ("DEFAULT OFF ... byte-identical"), L834 to L835; RE L203; YAML L302 (`true`).

**P03-S094** — CONFIRMED. SP L839 (`direction`), L840 (`today`), L849 to L854 (class-qualified call and its comment),
L855 to L856 (store call), L857 to L864 (raise; reason exact, `book` L858); the three call sites L1312 to L1313, L2142
to L2143, L2478 to L2479 pass `intent=getattr(strategy_obj, "intent", None)`.

**P03-S095** — CONFIRMED. SS L734 to L736 (executed set), L758 to L822 (SQL, scopes L807 to L811, docstring quotes
L790 to L791, L798 to L800, L802 to L804).

**P03-S096** — CORRECTED (attribution). The behaviour described holds (SS L816 to L818; executed set; TICK 2 scope; the
opposite direction unaffected, SP L817 to L819; check 10 account-wide). The wording "one COMPLETED trade" is not the
processor docstring's: SP L804 says "at most ONE executed trade per symbol+DIRECTION per trading day". The "COMPLETED"
wording is in the engine's parameter comment (RE L175), the YAML comment (L285) and the loader comment (CL L778), and
lower case in the rejection reason ("one completed trade per symbol+direction per day, per pipeline", SP L862 to
L863) and the TICK 2 comment ("DAY-scoped completed-trade rule", SP L844). The point (the label against the code,
which counts executed entries, filled or not) stands with that attribution; it carries into P03-S139.

**P03-S097** — CONFIRMED. SP L804 to L833 and L841 to L853 (quotes exact; the draft leaves the symbol unnamed); YAML
L290 ("27-Jul EVENING: TURNED ON by Rama. Earliest LIVE = MON 3-Aug 08:15"), L299 ("a JUDGEMENT, not a measured
optimum"); the attributions are the legacy's.

**P03-S098** — CONFIRMED. SS L817 (`SUBSTR(t.created_at, 1, 10) = ?`); RE L788 to L794.

**P03-S099** — CONFIRMED. SP L855 to L856; `_in_flight_release` is called at L456 to L458, L1267 to L1269, L1699 to
L1701 and L1733 to L1735 (grep), none of them in `continue_from_gate` (L2010 onward) or `continue_from_retest` (L2375
onward); RE L361 to L364, L621 to L627.

**P03-S100** — CONFIRMED. No `try` in SP L744 to L780; in L802 to L865 only the import `try` inside
`_pipeline_for_intent` (L791 to L799); L770 calls `count_live_reservations_for_strategy` directly.

<!-- END OF BLOCK 4 -->

---

## Block 5 — P03-S101 to P03-S125

**P03-S101** — CONFIRMED. SP L711 to L737 (comment L711 to L722, "identical to risk_engine's effective_daily" L719,
"live_test override aware" L720; `_max_daily` L730; `except Exception: pass` L736 to L737); CL L818 to L822 (the
live_test fields deleted in BUILD 1, 24-Jun-2026).

**P03-S102** — CONFIRMED. Every cell of the table re-read: FCFS L1302 to L1305, L1307, L1311, L1312 to L1313, L1314 to
L1322, L1324 to L1325, L1327 to L1335 (`entry_price`), L1337 to L1338, L1340, L1344; gate L2133 to L2136, L2138,
L2141, L2142 to L2143, L2144 to L2152, L2154 to L2155, L2157 to L2165 (`entry_price`), L2167 to L2168, L2170, L2171;
retest L2469 to L2472, L2474, L2477, L2478 to L2479, L2480 to L2487, L2488 to L2489, L2490 to L2497 (`entry_est`),
L2498 to L2499, L2500, L2501. The `processor_in_flight` value is read after this admission's own increment (L1305,
L2135, L2471).

**P03-S103** — CONFIRMED. FM L426 to L443 (docstring quoted exactly; returns `self._lock`, an `RLock` created at L354);
`with self._lock:` in `get_live_reservations` (L1559), `count_live_reservations` (L1575),
`count_live_reservations_for_strategy` (L1588), `get_snapshot` (L1596), `get_unrealized_mtm_status` (L1665); SP L1291
to L1292 ("Audit 1.2 / Portfolio Lock: approve + reserve must be a single critical section.").

**P03-S104** — CONFIRMED. Interpretation consistent with P03-S027 (all reservation writes under the lock, block 2) and
RE L621 to L627; the classification of the trade-row-only decisions matches P03-S047, P03-S051, P03-S099.

**P03-S105** — CONFIRMED (count re-derived). Inside the lock, for an admission that reaches the engine: the cap's
`fetch_one` (SP L761 to L767), the rule's count (L855 to L856, the rule being on at YAML L302), `get_snapshot`'s one
read (FM L1599), the five counts (RE L303 to L306, L310), the streak (L349), the two sector reads (L354, L460), the
duplicate and direction reads (L361, L364): 13; plus the two delivery counts (L317 to L320) for a delivery entry: 15.
The other calls inside the lock are memory reads (`count_live_reservations`, `get_live_reservations`,
`get_unrealized_mtm_status`, `count_live_reservations_for_strategy`, `KillSwitch.is_active`, the cache lookup).
`reserve` adds no store read: `_apply_reserve` (FM L2153 onward) and `_check_invariant` (L2391 to L2519) contain no
`_store` reference, and `_write_ledger` writes through `self._store.transaction()` (L2520 onward); then the `RESERVED`
write (SP L1344). All 13 or 15 reads also run when check 1 or 2 rejects, because they precede `_run_checks`. Point
(c): the counts hold.

**P03-S106** — CONFIRMED. SP L1302 to L1305, L2133 to L2136, L2469 to L2472 (read under `_in_flight_lock`, before the
lock); decrements L1248 to L1258 (FIX-165c comment L1249 to L1252), L2357 to L2364, L2630 to L2636, each guarded by
the incremented flag; RE L578 to L585.

**P03-S107** — CONFIRMED (at the committed files). SP handlers L1193 to L1217, L2309 to L2338, L2594 to L2614; the
reservation id is set only at L1340, L2170, L2500. Note: in allocator enforce mode (not at the committed "shadow",
YAML L565) the allocator calls `admit_prepared` inside its own `with self._portfolio_lock:`
(`allocation/portfolio_allocator.py` L302, call at L318), so leaving `_admit_and_place`'s `with` block does not
release the re-entrant lock for that thread; the refusal's status write (SP L1662) then happens with the lock still
held (A18's and A06's subject; see omission O-04).

**P03-S108** — CONFIRMED. FCFS L1384 to L1418 (FIX-070 re-check L1389 to L1396; shutdown L1398 to L1405; throttle
L1407 to L1418), L1461 ("placer owns it now"), L1464 to L1483 (timeout: reservation kept for the recovery); gate L2206
to L2232 (its re-check is labelled FIX-165e, "Mirrors FIX-070", L2203 to L2205), L2267; retest L2519 to L2536, L2563.

**P03-S109** — CONFIRMED. `main.py` L55 (import), L2233 (`StateStore`), L2243 (`KillSwitch`), L2718 (`FundManager`),
L2881 to L2889 (Q4(b)), L2891 (`risk_cfg`), L2896 to L2925; every row of the table matches its line.

**P03-S110** — CONFIRMED. Seventeen keyword arguments at L2897 to L2924; comment L2892 to L2895 quoted exactly; the
`try` of the Q4(b) check ends at L2889, before L2891; the constructor has no `raise` (L145 to L220), and
`core/effect_telemetry.py` `handle` (L102 to L114) does not raise.

**P03-S111** — CONFIRMED. `main.py` L2914 to L2917 (NI-12 quote exact); YAML L276 to L277 (":89", ":102", ":96"),
L142 (`force_intraday_only: false`), L149 (`trade_type: BOTH`), L155 (`delivery_enabled: true`).

**P03-S112** — CONFIRMED. `grep` of `risk_cfg.` and `system.risk` in `main.py`: L2727 (fund manager), L2891, L2899 to
L2924 (engine), L3086 (placer); nothing else.

**P03-S113** — CONFIRMED. `main.py` L3575 to L3581 (`risk_engine=risk_engine`), SP L204 (`self._risk`); `main.py`
L3633 (mode not "off"), L3639 (`max_open=int(getattr(risk_engine, "_max_open", 5))`), L3640
(`active_count_fn=store.count_active_positions`); YAML L565 ("shadow"); `allocation/portfolio_allocator.py` L41, L52,
L162 to L172 (free slots L169; on an exception the full `max_open`, L171). `grep risk_engine` in `main.py`: L55, L1108
(comment), L2896, L2912, L3581, L3639 only.

**P03-S114** — CONFIRMED. `main.py` L2718, L2815 to L2825, L2840 (`PositionSizer(`), L2896, L3575; `instrument_cache`
bound only at L2439 and L2441 (grep; the other hits pass it as an argument).

**P03-S115** — CONFIRMED. Every row re-read: YAML L271, L272, L283, L284, L302, L313 to L317, L322 to L325 (values as
stated); CL L749, L750, L776, L777, L784, L785, L786, L787, L799, L800, L806, L807, L815, L816 (types and defaults as
stated), validators L824 to L829, L831 to L846, L848 to L853, L855 to L867, L869 to L874, L876 to L881;
`model_config` L748; `main.py` lines as stated; placer default `price_drift_threshold: float = 0.005`
(`orders/order_placer.py` L585); A02 K-08 lists `risk.price_drift_threshold` among its four keys.

**P03-S116** — CONFIRMED. `strategies/schema.py` L127, L152 to L158; the strategy files' `name:`, `intent:` and
`max_concurrent_positions:` keys (lines in block 4, P03-S088); YAML L142, L149, L155; YAML L267 to L270 quoted
exactly.

**P03-S117** — CONFIRMED. YAML L197 to L198 (0.70, 0.30), L203 (0.05), L207 to L211 (`leverage_map`), L47 to L49
(15:00, 15:15, 15:17), L345 (`worker_count: 5`), L353 (`per_symbol_cooldown_sec: 300`, under `signal_processor:`
from L344).

**P03-S118** — CONFIRMED. CL: the five caps without defaults (L749, L750, L785 to L787), the four delivery limits
`Optional[...]` without defaults (L776 to L777, L799 to L800); schema defaults for the three switches (L784, L806,
L815) and the two other keys (L807, L816); NI-4 comment L762 to L775, fix item 1 comment L788 to L798. A02 L-42 (A02
AUDIT L524) records the direction flag's differing default as intended (MATCH).

**P03-S119** — CONFIRMED. CL L824 to L881 (no upper bound on a count; no cross-field check; `0 < v <= 1` accepts 1.0);
YAML L281 to L282 and CL L772 to L774 ("deliberately TIGHTER"); `core/config_auditor.py` L175 to L180 (two rows, no
`RiskEngine` row), C5 at L513 to L523 (arithmetic: 5 × 0.01 = 0.05, not above 2 × 0.03 = 0.06; no warning); the
pre-flight literals `CAPS_EXPECTED_MAX_OPEN = 5`, `CAPS_EXPECTED_MAX_DAILY = 10`
(`scripts/preflight/checks/config_integrity.py` L71 to L72; A02 F-41, MATCH).

**P03-S120** — CORRECTED (minor, citation). The file list matches a non-test `git grep -l` for the risk key names
(the remaining hits are the construction path, FM, the placer, and SS comments at L733 and L2731), and
`scripts/revert_temp_config.py` holds `"prod_value": "4"` (L41) and `"0.05"` (L50) with the substring test at L125.
The citation is incomplete: the record for the table's "production" values against the committed 0.03 is A02 F-22
(ISSUE; its Rama question is Open Issues A02-01 (b)); F-20 is the "TEMP" substring test, and K-49's row refers the
0.05 to "13.2 item 16 (other part)". Correct citation: A02 F-20 (the "ATTEMPT" match), A02 F-22 and Open Issues A02-01
(b) (the 0.05), A02 K-49 (the `risk` block).

**P03-S121** — CONFIRMED. A01 AUDIT C36d (section L1090 to L1101; table row L416): ISSUE (minor; a design coupling);
owner "A01 wiring; A04, A14 and A09 for the attributes"; Rama not needed; names `getattr(risk_engine, "_max_open", 5)`
(L3639). RE L194; SP L834 and L730; A06 EV-10 names both (A06 AUDIT, EV-10 code path).

**P03-S122** — CONFIRMED. A03 AUDIT P-07 (classification, owner field and "Rama: needed for treatment (question 16)"
as stated); Open Issues A03-32. FM L1562 to L1589 (docstrings: a reservation lives until fill or failure); SP L1464 to
L1483 (timeout keeps the reservation). Interpretations (a) and (b) re-derived from the status sets (SS L734 to L736,
L831 to L833, L909, L940 to L948, L961 to L970, L871 to L876, L884 to L891; SP L763 to L764) and from
`count_live_reservations` (FM L1575 to L1576).

**P03-S123** — CONFIRMED. A03 AUDIT P-12: UNKNOWN / NOT ESTABLISHED; owner "A03 (lock wait); A06, A09 (lock scope)";
the engine side follows P03-S105 and P03-S103.

**P03-S124** — CONFIRMED. A03 AUDIT P-13: UNKNOWN / NOT ESTABLISHED; owner "A09; A03 (snapshot semantics only)"; the
quoted question is P-13's text. (1) holds: every write to `self._reservations` is under `with self._lock:` (block 2,
P03-S027). (3) holds: the floors `active_count` (SS L652 to L655), `daily_count` (SS L750 to L755) and
`existing_sector_margin` (default statuses SS L909) include PENDING_FILL.

**P03-S125** — CORRECTED (minor). A03 AUDIT P-14: UNKNOWN / NOT ESTABLISHED; owner "A09; A03 (SQL)"; the engine side
(a non-empty sector string, so `sector = ?` never matches NULL) holds. "NULL rows change only the logged would-reject
figure and the snapshot's `sector_exposure_pct`" omits one effect: in observe mode the same branch increments the
`risk.sector_cap_bound` counter (RE L742, before the mode test at L746), which the registry treats as the soak's
evidence ("acted>0 = the soak finally has evidence", `config/expected_managers.yaml` L246). Exposure hidden by NULL
rows can therefore also keep that counter at zero.

<!-- END OF BLOCK 5 -->

---

## Block 6 — P03-S126 to P03-S148

**P03-S126** — CONFIRMED. A03 AUDIT Q-42 (table row L2269): MATCH; owner "A09; A03"; "the effect of the EOD RESET_PNL
counter-entry on this sum is A09's meaning". FM L1596 to L1599 (`get_daily_realized_net_pnl(today)` under the lock);
the reset behaviour as P03-S058.

**P03-S127** — CONFIRMED. A05 AUDIT IR-06: ISSUE (latent); owner "A05 (the refresh); A02 (the files; F-35 unchanged);
A09, A18 (consumers of the sector)"; Open Issues A05-47. The accessor and pooling facts as P03-S075 and P03-S076. Note:
the arithmetic carries P03-S063's premise (tier weights at most 1.0, performance weight 1.0).

**P03-S128** — CONFIRMED. A06 AUDIT ET-05: title, "ISSUE, with MATCH part", owner "A06 (the cooldown); A09 (the
symbol-direction rule and the ruling it concerns)" and "the intended rule is OPEN FOR RAMA (STUDY question 42; the
legacy's OPEN-2)" as quoted; `signals/entry_throttle.py` L97 to L113 (keyed on the symbol text, recorded at the admit);
YAML L302, L353; `docs/audit/rulings_1_2_verification_07aug2026.md` L127 and L394 quoted exactly; SP L841 to L846 for
TICK 2. Note: the same document's §8.8 (L705 to L744) frames OPEN-1 further (the rule was switched on in response to
the 27-Jul re-entry and is measured there as the only control that blocks that re-entry shape) and states that it
takes no decision (L822: "No recommendation on OPEN-1 or OPEN-2"). HISTORICAL; it does not change the statement.

**P03-S129** — CONFIRMED. A07 AUDIT RP-18 (table row L3738): MATCH; owner "A07; A09". The engine's inputs as P03-S021
and P03-S035; no tier or score reaches `approve` (SP L1315 to L1318).

**P03-S130** — CONFIRMED. Open Issues Register A03-32 (summary row L715; entry L1201 onward): the Evidence field holds
"whether the capital side covers it through its reservations is A09's"; status as quoted.

**P03-S131** — CONFIRMED. Open Issues A03-33 (L716; entry L1216 onward): P-17, P-19, P-16, P-24, P-36, all MATCH;
history OPEN for (b), (c) and (d). The uses listed match SS L734 to L756, L831 to L853, L618 to L626; RE L306, L310,
L320, L460; SP L725 to L729, L855 to L856.

**P03-S132** — CONFIRMED. Open Issues A05-47 (L2154; entry L2824 onward): IR-06 part a; history OPEN QUESTION;
treatment AGREED in part.

**P03-S133** — CONFIRMED. Open Issues A06-02 (L2968; entry L3030 onward); A06 AUDIT ET-06 owner field quoted exactly;
FM L354 (`threading.RLock()`); the in-flight value is read at L1305, L2135, L2471, before the lock.

**P03-S134** — CONFIRMED. A06 AUDIT EV-10: ISSUE (minor); owner includes "A09 (the shadow engine; the rule and the
private names; CD-12)"; code path names SP L834 and L730. A06 AUDIT XA-01 (two A15 readers match `DUPLICATE` by
substring). `allocation/portfolio_allocator.py` L182 to L183. A02 AUDIT K-49 (row L2316: `risk` block, 14 keys, "MATCH
(13)", K-08 for `price_drift_threshold`); L-42 (L524); F-20 (L1630); F-41 (L1740). See omission O-03 for related
records the section does not name.

**P03-S135** — CONFIRMED. Each row lists the statements that cite the item in sections 1 to 11.

**P03-S136** — CONFIRMED. No production configuration, database or log was examined by the draft or this check; the
runtime counts quoted are documents' claims (P03-S015, P03-S066).

**P03-S137** — CONFIRMED. Each item points to a statement that marks it UNKNOWN / NOT ESTABLISHED.

**P03-S138** — CONFIRMED. `git rev-parse --is-shallow-repository` gives `true`; `git log --oneline` gives one commit.

**P03-S139** — CONFIRMED. Each item is supported at the statement it cites. Note: per the P03-S096 correction, the
"one COMPLETED trade" wording is the engine, YAML and loader comments' and the rejection reason's, not the processor
docstring's; omission O-01 lists further code-carried descriptions not in this list.

**P03-S140** — CONFIRMED. As P03-S046, P03-S050, P03-S057, P03-S062, P03-S119; RE L549 to L556 (em dash in the code,
as at P03-S041); A02 AUDIT L-13 detail table row 4 ("Q1 (LOCKED-YAML L187 to L193): `max_open_positions` "Default
value: 10" | required (L749); file 5"); `docs/locked_decisions.yaml` L187 to L193. The OPEN FOR RAMA candidate is left
to the lead.

**P03-S141** — CONFIRMED. Each item is supported at the statement it cites.

**P03-S142** — CONFIRMED. Each item is supported at the statement it cites. Note: "appears unreachable at the committed
sizing" carries P03-S063's corrected premise (tier weights at most 1.0 and no performance weights reaching the
processor).

**P03-S143** — CONFIRMED. As P03-S012, P03-S081, P03-S088, P03-S093, P03-S101, P03-S113, P03-S118, P03-S075 and
P03-S076.

**P03-S144** — CONFIRMED. YAML L318 to L321 (the quote is the YAML's, L320 to L321); the loader's comment says the same
in its own words ("Flip observe->enforce ONLY after an observe soak (>=1 session) + Rama's explicit approval", CL L811
to L812) and `main.py` more briefly ("flip to enforce only after an observe soak + Rama's approval", L2909 to L2910);
`allocation/portfolio_allocator.py` L181 ("per-sector 0.40 is enforced there, independently") against the committed
`observe` (YAML L322). The OPEN FOR RAMA candidate is left to the lead.

**P03-S145** — CONFIRMED. The facts (P03-S079 as corrected, P03-S080, P03-S083 as corrected, P03-S100) hold. Point (f):
the ownership question is raised as an OPEN QUESTION for the lead and is not decided; it parallels P02-S183, which the
P02 CHECK also kept open (D-44 P1 gives A06 "exception routing"; D-44 P5 has A09 study each A09-owned function's
"failure routes and return or exception contract").

**P03-S146** — CONFIRMED. As P03-S096 (as corrected) and P03-S128 (with its note on §8.8).

**P03-S147** — CONFIRMED. P04 and P05 pointers as cited; SP `_sector_for` L1605 to L1617 looks up `sector_for` and
`get_sector`; `core/instrument_cache.py` defines `has`, `get_by_symbol`, `get_by_token`, `all_rows`, `sector`,
`lot_size`, `tick_size`, `token_map`, `count` (L219 to L295) and neither looked-up name, so the allocator candidate's
sector (SP L1601, L1644) is "UNKNOWN" for every symbol.

**P03-S148** — CONFIRMED. 148 unique `**P03-Sxxx**` IDs (grep); section counts 19, 17, 32, 9, 7, 17, 7, 6, 6, 15, 13
(total 148).

<!-- END OF BLOCK 6 -->

---

## Omissions within BRIEF_P03's scope

**O-01** — FACT (code-carried descriptions not in P03-S139's list). (1) Check 4's header comment, L543: "OPEN_POSITIONS
— active (OPEN+PARTIAL+PENDING_FILL) + processor_in_flight < cap", the pre-FIX-181 strict rule; the code admits at
equality and adds the authoritative term (`effective_total > self._max_open` rejects, L585 to L610). (2) Check 7's
header, L684: "abs(realized + unrealized_mtm) >= limit_pct * total"; at the committed `false` the unrealized term is
shadow only (L699 to L702). (3) RE4, L18 to L19: `approve(symbol, side, intent, sizing_result, signal_id)` without the
`processor_in_flight_count` keyword (L265) that every caller passes. (4) The class docstring's "(RE1-RE17)", L114,
while RE18 exists (L41). Bears on P03-S022, S042, S054, S139.

**O-02** — FACT (the observe-mode WARNING mixes bases). Its `current_pct` is the DB-truth `sector_exposure_pct` (L759;
no reservations, P03-S030), while `projected_pct` is the hardened figure plus the candidate (L737, L760; reservations
with the SL-M buffer, P03-S071). When live reservations exist in the sector, `projected_pct - current_pct` exceeds the
candidate's share, so the logged pair cannot be read as "before" and "after" the candidate. Bears on P03-S028,
S030, S060.

**O-03** — FACT (related records naming A09, not listed in section 10; for the lead to place; unchanged). A03 AUDIT
P-22 "Delivery counts" (L1778), P-23 "Duplicate and contrary checks" (L1779) and P-25 "Consecutive-loss streak
(FIX-183)" (L1781), each MATCH with owner "A03; A09" (they concern P03-S041, S048; S065, S066; S052, S053); A06 AUDIT
EV-20 "The `RESERVED` write and `portfolio_lock`" (L4919), MATCH, owner "A06; A09 (the lock); A03" (it concerns
P03-S102, S105, S123). Bears on P03-S134, S135.

**O-04** — FACT (interface; A18's and A06's subject). In allocator enforce mode (not at the committed "shadow", YAML
L565) `PortfolioAllocator` holds `portfolio_lock` for its whole batch (`allocation/portfolio_allocator.py` L302) and
calls `admit_prepared` inside it (L318). The re-entrant lock is then not released when `_admit_and_place` leaves its
own `with` block (SP L1307 to L1344): the refusal status writes (P03-S107), the post-lock re-checks and throttle, and
the placement (P03-S108) run with the lock still held, after the 13 or 15 reads of P03-S105. Section 7 describes the
committed mode only, without this qualification. Bears on P03-S104, S105, S107, S108, S133.

**O-05** — FACT (cost of an early rejection). All the store reads and sector lookups of `_approve` (P03-S105: 13 or 15
reads; one `_resolve_sector` call per live reservation, L456 to L459) run before `_run_checks` (L392), so an entry
that check 1 (KILL_SWITCH) or check 2 rejects still makes the full set inside `portfolio_lock`. Implicit in P03-S019
(b) and P03-S105, not stated. Bears on P03-S105, S123.

**O-06** — HISTORICAL (pointer; A15's subject). The dashboard document cited at P03-S056 also defines the
consecutive-loss streak differently from check 6: row 5 (`ops_dashboard/docs/G2a_capacity_inventory.md` L55) counts
trailing `net_pnl<0` over all closed trades with no day term (the engine's streak is today-only since FIX-183, SS
L993) and a zero threshold (the engine's is -1e-6, RE L76), and its headroom formula reads "max(0, 5 − streak)"
against the committed 4 (YAML L315), though the same row records the 4. Whether the dashboard code follows the
document was not examined. Bears on P03-S053, S056, S147.

**O-07** — FACT (interface; A13's implementation). `KillSwitch.record_api_failure` counts only `BrokerTimeoutError`
and `BrokerRateLimitError`; any other exception is logged as "NOT counted toward auto-trip" and the method returns
(`capital/kill_switch.py` L842 to L850). So even if `RISK_BROKER_ERROR` were raised with a generic `BrokerError`, the
call would not move the auto-trip counter. Strengthens P03-S080 and P03-S082.

(Recorded as corrections rather than omissions: the premise of the 10 % bound, P03-S063; the strategy file count,
P03-S088; the A02 F-22 citation, P03-S120; the `risk.sector_cap_bound` counter, P03-S125.)

---

## Notes on the caller's points (a) to (f)

- **(a) Check order, pass/fail conditions, sizer fields.** The order (1 KILL_SWITCH, only with a kill switch; 2
  SIZING_VALID; 3 CAPITAL; 4 OPEN_POSITIONS; 5 DAILY_TRADES; 6 CONSECUTIVE_LOSSES; 7 DAILY_LOSS; 8 SECTOR_EXPOSURE; 9
  CONTRARY_POSITION; 10 DUPLICATE_SYMBOL) and every condition were re-read: 1 `kill_active` (L518); 2 `not success`
  (L523); 3 `bucket_avail < margin_required` (L536); 4 delivery `open_delivery_count >= cap` (L565), intraday
  `effective_total > max_open` (L610); 5 delivery `daily_delivery_count >= cap` (L653), intraday `effective_daily >=
  max_daily` (L664); 6 `consec >= max_consec` (L677); 7 `enforced_pnl < 0 and total > 0 and abs(enforced_pnl) >=
  limit` (L722); 8 `total > 0` and `projected > pct × total`, rejecting only in "enforce" (L736 to L753); 9 opposite
  direction (L769 to L776); 10 `has_dup` (L790). Only four `SizingResult` fields are read (P03-S035).
- **(b) Per-book counting and "5 to 8".** Re-derived from the SQL and the branch code (P03-S046): intraday entries see
  every position and reservation of both books; delivery entries see only CNC rows; 5 (delivery first) to 8
  (intraday first). The delivery branches have no reservation term (P03-S047, S051).
- **(c) Per-strategy cap and "13 / 15".** Formula `max(open_partial + reserved, active_incl_pending) + 1 > cap`
  confirmed (P03-S086, S087). The read counts confirmed (P03-S105), with `reserve` adding no read; see O-04 and O-05.
- **(d) Observe and shadow at the committed files.** `sector_cap_mode: observe` (YAML L322) and
  `daily_loss_include_unrealized: false` (YAML L324) are committed values; the draft states them as committed and
  code-effective under the `main.py` wiring, with production values UNKNOWN / NOT ESTABLISHED (P03-S060, S054, S055,
  S068, S136).
- **(e) Executing legacy code.** No statement relies on running, importing or testing legacy code. The worked numbers
  (P03-S044, S046, S050 (d), S056, S061, S063, S087, S088, S119) are plain arithmetic from the code's formulas and the
  committed values, re-derived by hand here; P03-S120's file list and other "text search" evidence are `git grep`
  results.
- **(f) P03-S145.** The `PLACEMENT_FAILED` ownership point stays an OPEN QUESTION for the lead; nothing in the draft or
  this check decides it (D-44 P1 and P5 quoted at P03-S145).

---

## Totals

| Verdict | Count | Statements |
|---|---|---|
| CONFIRMED | 135 | all statements not listed below (several with notes) |
| CORRECTED | 13 | P03-S010, S011, S016, S021, S024, S063, S079, S083, S084, S088, S096, S120, S125 |
| NOT SUPPORTED | 0 | none |
| **Total checked** | **148** | P03-S001 to P03-S148 |

Omissions: 7 (O-01 to O-07). Substantive corrections: P03-S063 (the 10 % position-value bound, and with it the
sector cap's unreachability, rests on tier weights at most 1.0 and a performance weight of 1.0; the code allows twice
the rung), P03-S088 (sixteen strategy files, value 2 in twelve including the disabled `pb01_breakout_retest`; the sums
hold), P03-S096 (the "one COMPLETED trade" wording belongs to the engine, YAML and loader comments and the rejection
reason; the processor docstring says "executed"), P03-S011 (`daily_loss_include_unrealized: false` is not uniformly
the less restrictive setting). The others are minor (an incomplete list, a citation, a log detail).
