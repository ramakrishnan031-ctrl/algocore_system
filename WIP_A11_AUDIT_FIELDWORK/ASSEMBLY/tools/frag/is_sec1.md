### 1.1 What this file is

The companion of the A11 AUDIT (A11_AUDIT_2026-12-16.md): every intended-behaviour source that the seven parts (AU1 to
AU7) and their seven checks cite, numbered IS-001 to IS-504 without gaps, with the conflicts between sources (IC-nnn),
Rama's recorded intent as the parts cite it (RS-nn), the coverage of the Document 04 section 5.1 families and the table
that maps every local intent-source ID of the drafts and checks to its IS number. The AUDIT's part sections cite the IS
numbers (the local IDs were replaced by script, AUDIT section 1.5). Baselines: legacy trading-system-prod-snapshot at
970aabf3c78d777d9d34549e021f7c8e756c7bdb (static reading only; every git grep with the four D-07 exclusions) and
algocore_system main at 5537631d1fcfc732617cc02c9da02064518fbf51, both read-only. Nothing here decides intended
behaviour: a source is listed as the citing part quotes it, and a conflict is listed with both sides, none chosen.

### 1.2 How it was made

- Inventory (tools/is_collect.py): every local ID defined in a draft's section 9 (AU<k>-IS-nnn) or a check's section D
  (AU<k>C-IS-nnn), with its file:lines, quoted words and citing records as the defining row gives them, and every place
  another part or check names it (carried as "check note" in section 2).
- Numbering (tools/is_build.py): two local IDs share an IS number only where they cite the same passage (the same
  file(s) and the same line list); groups cited by two or more parts are in 2.1, the others by part (2.2 to 2.8), and
  sources first defined at the checks and cited by one part only in 2.9. Retired IDs map to "retired" and keep their
  local form in the text: AU1C-IS-010, AU2C-IS-011 and AU2C-IS-015 (RESOLUTION 8.6), and two numbers that the AU4 and
  AU6 writers left unassigned (AU4-IS-069, AU6-IS-040: no source carries them; AUDIT section 15.4).
- Sections 3 to 5 (tools/is_secs.py) are drawn from the assembled AUDIT part sections (so the checks' corrections, as the
  RESOLUTION upholds them, are applied) and from the checks' section D tables.
- Abbreviations are expanded at their first use in a row (OP orders/order_placer.py, LIM orders/order_protocol_limit.py,
  OM orders/order_manager.py, FEE orders/full_entry_engine.py, CO orders/order_protocol_co.py, CG orders/cnc_gtt.py, CGM
  orders/cnc_gtt_monitor.py, TRM orders/tgt_retry_manager.py, STM orders/smart_tgt_manager.py, SR
  orders/slippage_recorder.py, ST orders/shadow_tracker.py, SEM orders/structure_exit_manager.py, BEM
  orders/breakeven_manager.py, SBM orders/sl_breach_monitor.py, PM orders/price_math.py, KS capital/kill_switch.py, ORC
  orders/order_reconciler.py, MON broker/order_monitor.py, ZA broker/zerodha_adapter.py, LF data/live_feed.py, SS
  core/state_store.py, SYS config/system_config.yaml, CL core/config_loader.py, as the parts use them).

### 1.3 Kinds, dates and labels

Every legacy text is HISTORICAL (a statement of intent made in the legacy repository, or an account of a decision); a
committed configuration value is FACT about the file only and the production value UNKNOWN / NOT ESTABLISHED; project
records (the Decision Register, the Open Issues Register, the approved AUDITs and reconciled topic records) are quoted as
recorded and are unchanged; a test is a stated expectation only and was never run. Code is never an intent source for
itself. The date column gives the date the source states, else "not stated"; no order of sources is decided here
beyond what a record states.

### 1.4 Notes on rows (carried, not changed)

- IS-488 (AU6C-IS-009, the earlier Module 39 lock and its re-issued full specification): the AU6 check's own erratum
  (its section D.4) gives the full specification's SH3 step 6 at L83-85, not L82-83; SH-46 cites L83-85.
- The check corrections to cited sources (each check's section D) are applied in the citing records of the AUDIT and,
  for the AU7 sources, in AUDIT section 11.9; section 2 below quotes the defining rows and lists the check notes.
