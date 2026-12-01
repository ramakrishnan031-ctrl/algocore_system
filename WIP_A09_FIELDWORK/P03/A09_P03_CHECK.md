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
