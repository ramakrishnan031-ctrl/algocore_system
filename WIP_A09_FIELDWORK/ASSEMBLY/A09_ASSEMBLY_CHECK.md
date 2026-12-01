# A09 ASSEMBLY — CHECK OF THE ASSEMBLY (second helper)

Working file of the read-only assembly checker, 01-Dec-2026 (IST), under Rama's assembly decision of 01-Dec-2026 (a
helper assembles, a second helper checks the assembly, Claude then checks it independently). Not a project record: it is
kept on the temporary branch `wip/a09-fieldwork` only and is not to be committed (D-17). The checker edits nothing it
checks; Claude applies the corrections in the independent check.

| Field | Entry |
|---|---|
| Role | CHECK of the assembly (BRIEF_ASSEMBLY.md, last section) |
| Checked | `ASSEMBLY/A09_STUDY_2026-12-01.md` (904 lines); the nine files in `ASSEMBLY/evidence/`; `ASSEMBLY/ASSEMBLY_NOTES.md` |
| Against | the seven checked parts (`P01` to `P07`: each a DRAFT and a CHECK; the CHECK governs); the legacy code where a STUDY sentence re-reads it (local read-only clone at `970aabf3c78d777d9d34549e021f7c8e756c7bdb`, read with Read, grep, `git grep` with the four mandatory exclusions, sed and `wc`); the governing records in algocore_system `main` @ `a4a2c12` (read only); ChatGPT's A09 direction, Revision 3 (`tools/CHATGPT_A09_DIRECTION_REV3.txt`) |
| Method | Scripts (Python, `python3 -I`, in `/tmp`, removed at the end) parse every statement of the 7 DRAFT, 7 CHECK and 7 evidence files and every citation of the STUDY; each STUDY unit (bullet, paragraph or table row) was read against the full text of the statements it cites; flagged units were re-read by hand. Nothing in the legacy clone was written, run, imported or tested; no endpoint was contacted; nothing was written to algocore_system |
| Started | 01-Dec-2026 17:37 IST |

Verdict key: **CONFIRMED** (the sentence or group is supported by the statements or records it cites, with the label they
carry); **CORRECTED** (exact replacement text given; Claude applies it); **NOT SUPPORTED** (the cited evidence does not
support it). "Minor" marks a correction of wording, pointer or count that leaves the substance; "substantive" marks a
wrong fact, label or boundary.

## 1. The STUDY, section by section

**How the sentences were checked.**
- **Reading.** Each STUDY unit (bullet, paragraph or table row) was read against the full text of the statements it cites, the corrected text where a check corrected one.
- **Two scripts flagged units for re-reading by hand:**
  - a token script: every backticked name, number and quotation of a unit must occur in the statements it cites;
  - a label script: each FACT, INTERPRETATION or HISTORICAL clause against the labels of the statements it cites.

  Neither script found a unit in which a cited statement says something different from the sentence. The flags were notation (× for `*`), section numbers, register line numbers, or a range that holds an INTERPRETATION statement the FACT clause does not rest on. The real points are listed below.
- **Records re-read:** the records named in a sentence. **Code re-read:** where a sentence re-reads the code (INV-S01 to INV-S11, section 2.7).
- **Not repeated here:** a unit not listed is CONFIRMED.

### STUDY header (Status, Date, Revision history, Purpose and scope, Source, Related documents)

CONFIRMED. The fields follow the A08 model. The Source line agrees with INV-S02 (one commit, shallow) and with the
read-only method of all seven parts. The Related documents agree with D-44's evidence field.

### STUDY 1.1 to 1.8 and 1.10

**CONFIRMED:**
- **1.1:** index entry A09; Document 08 coverage items 8 and 9; Topic Completion Register Scope.
- **1.2:** P1 to P5 follow D-44 closely. The STUDY's P3 leaves out D-44's parenthesis "(S-53 and CS-31 involve no A09 component)", and its P4 leaves out "in `orders/price_math.py`"; both are summaries with no change of meaning. The index boundary, `capital/kill_switch.py` A13's and INV-S04 also hold.
- **1.3:** Document 08, section 2: "Paper-mode workflows are excluded".
- **1.4 and 1.8:** the approved A06 RECONCILED TOPIC RECORD, lines 23 to 27, gives exactly the deployment commits, the 32 commits, the six processor commits with 216 lines added and 1 removed, and `main.py` L3622. INV-S02 holds (shallow, one commit).
- **1.5:**
  - The pair times are supported by the parts' headers and progress logs: P01 draft started 12:22, P02 and P01 checks ended 13:07; P04 draft started 13:08, P03 check ended 14:08; P06 draft started 14:23 (P06 draft header line 4), P05 check ended 15:15; P07 15:30 to 16:25.
  - Each pair's checks started only after both its drafts were complete:
    - P01/P02: drafts 12:41 and 12:39; checks 13:00 and 12:47;
    - P03/P04: drafts 13:38 and 13:40; check 13:59;
    - P05/P06: drafts 14:45 and 14:40; checks 14:46;
    - P07: draft 15:50; check 15:53.
  - All seven checks state that no statement relies on executing legacy code (P01 CHECK L475; P02 CHECK L13; P03 CHECK L749; P04 CHECK L21; P05 CHECK L21; P06 CHECK L25; P07 CHECK L27).
  - The table's counts match section 2.1.
  - The assembly decision is worded as BRIEF_ASSEMBLY words it. The Decision Register at `a4a2c12` ends at D-44 and does not yet record it (section 4, doubt 7 context).
- **1.6:** Document 06, section 4.2, verbatim in substance ("reported by Rama on 05-Oct-2026").
- **1.7:** "KNOWN DEFECT" occurs only in the parts' label lists (P02 L22, P03 L27, P06 L28), in the P07 convention "no ISSUE, MATCH or KNOWN DEFECT" (L14), and in a quotation of an A03 record (P06 L936). The STUDY never uses it as a label.
- **1.10:** on the A08 model, which quotes the briefs' rules the same way. The quotations match the project instructions (rule 7) and BRIEF_COMMON verbatim. P07-S002, P05-S003 to P05-S006, P05-S093 and P07-S041 hold.

### STUDY 1.9 (against ChatGPT's direction, Revision 3) — CORRECTED (substantive, records)

**Finding.** The direction is now available (`tools/CHATGPT_A09_DIRECTION_REV3.txt`), so the sentence "was not available to
the assembly" no longer holds. The current table maps the index entry's scope and four of the ten focused questions; it
does not map the direction's section 3, its section 5 items A to H, or focused questions 4 to 10 item by item.

Checked against the direction, every requirement of its sections 3, 5 and 6 is answered somewhere in the STUDY, except
these, which the STUDY does not name:
- **A07 XS-17**, which the direction pairs with IC-011 (the evidence has it at P06-S115 and in P07's Table 3.3);
- **A08-14** (Rama's Phase 2 input), which the direction says does not change A09's scope;
- **A06 TG10** by name, though its substance, a second release, is at 6.3;
- **the EOD11 intent source** behind A03 P-28 (P07-S041's table has it);
- **the fact that nothing passes from the metrics script to A09 code** (P06-S094, P06-S112), the A09 side of focused question 10.

Small additions are proposed at 8.5, 13.5 and 16 below. Replace the intro paragraph of 1.9 (from "ChatGPT's A09
investigation direction (Revision 3, 01-Dec-2026) is not kept as a file" to "even where its code side is answered.") and
its whole table with:

> The table maps each requirement of ChatGPT's A09 investigation direction (Revision 3, 01-Dec-2026; not kept as a file,
> D-17) to the STUDY sections and the evidence statements that answer it: its section 3 (the inherited findings and
> handoffs, by source topic, and the Open Issues Register), its section 5 (the trace and items A to H) and its section 6
> (focused questions 1 to 10), with the index entry's paths and the checks for the AUDIT. Rama's boundary decisions P1 to
> P5 (D-44) apply as section 1.2 states. No runtime evidence survives (section 1.6), so each requirement's production side
> is UNKNOWN / NOT ESTABLISHED even where its code side is answered.
>
> | Direction item | Requirement (in brief) | STUDY section(s) | Evidence statements |
> |---|---|---|---|
> | Index entry A09 | the A09 paths, call sites, wiring and tests | 17.1, 1.2, 10 | INV-S01 to INV-S13; P07-S046, P07-S047 |
> | 3 | every ID of the eight section 15.2 owner rows (76) and every Open Issues Register entry naming A09 (22), each recorded at A09's side with its ID, owner, classification, treatment and status unchanged | 13 | P07-S032 to P07-S036, P07-S058; each part's inherited-items section; the prior-topic handoffs file |
> | 3, A01 (7) | C22 and A01-12 (the 09:15 re-sync, a deposit after a pre-market start, the absolute drift ladder; history OPEN; the Phase 2 input is not a design decision); M-11 (the drift handler and its effects; A13 owns the kill switch); C27, C29, C36d, B-22, M-28 | 7.1, 7.2, 7.4, 7.6, 13.2, 13.3 | P05-S008, P05-S011 to P05-S021, P05-S065 to P05-S077, P05-S083 to P05-S085; P01-S137, P03-S121; P02-S162, P04-S120 |
> | 3, A02 (5) | V-27, V-33, K-06, K-08, K-09: the configuration A09 consumes (A02 keeps sources, schema, loading, validation and precedence); A06-09 OPEN on T-07, T-12 and A02-03 | 3.7, 4.6, 9, 13.2 | P02-S162 to P02-S167; P06-S102; P07-S010 to P07-S014, P07-S029; P01-S109 to P01-S117 |
> | 3, A03 (21) | the `fm_ledger` write-ahead and replay; the risk engine's and the fund manager's reads; the reservation lifecycle and the meaning of "active" reservations; the A09 side of `shadow_trades` (ownership OPEN); the SQL and storage interfaces of the unconstructed classes | 5.2, 6, 7.3, 7.4, 7.7, 8.3, 8.4, 13.2, 16 | P03-S024 to P03-S029, P03-S122 to P03-S126; P04-S027 to P04-S030, P04-S100 to P04-S104, P04-S120 to P04-S125; P05-S024 to P05-S052, P05-S078, P05-S079; P06-S057, P06-S078 to P06-S084, P06-S104 to P06-S106 |
> | 3, A04 (9) | the funds read behind the seed and the sync (absent data defaults to 0.0 and cannot be told from a valid zero; malformed data raises); the live-margin path, not reached in the `main.py` wiring; all nine IDs; A04-20's history OPEN and not asked | 4.2, 7.1, 7.2, 13.2, 13.3 | P02-S042 to P02-S047, P02-S168, P02-S169; P05-S005, P05-S006, P05-S018, P05-S093; P01-S120, P01-S138, P01-S139; P04-S120, P04-S126 |
> | 3, A05 (4) | lot size, sector, instrument data and tick size at the interface; `DEFAULT_TICK` the shared fallback | 3.1, 4.2, 5.4, 14 | P01-S004 to P01-S006, P01-S140; P02-S030, P02-S031, P02-S170; P03-S074 to P03-S076, P03-S127; P06-S109; P07-S030 |
> | 3, A06 (11) | the release around placement failures and a second release of the same reservation (A06 TG10); A06-09 OPEN; the A09 decision content at A06's call sites (D-44 P1) | 1.2, 3, 5.6, 5.7, 6.3, 8.2, 13.2, 14 | P04-S047 to P04-S050, P04-S127, P04-S128; P01-S054 to P01-S108; P03-S085 to P03-S108, P03-S128, P03-S133, P03-S134; P06-S038 to P06-S046, P06-S110; P07-S017 to P07-S019, P07-S028, P07-S029 |
> | 3, A07 (16) | A07-06 (the capital metrics; not pre-judged); RP-09 and A07-SP-167 (D-44 P4); IC-011 and XS-17 (D-44 P3; IC-011 not closed); the `score_tier` and score handoff; A07-33 cited only; no handoff from the metrics script to A09 code | 3.1, 4.5, 8.1, 8.5, 13.2, 13.5, 16 | P06-S085 to P06-S098, P06-S111 to P06-S115, P06-S126, P06-S131; P01-S036 to P01-S051, P01-S142 to P01-S148; P02-S139, P02-S171, P02-S172; P07-S020 to P07-S027 |
> | 3, A08 (3) | the retest values A09 receives and uses (the band, the buffer, the MARKET entry; D-41 P1); A08-29 not reopened; A08-14 changes nothing in A09's scope | 3.5, 13.2, 13.5 | P01-S094 to P01-S102, P01-S133, P01-S149, P01-S159 to P01-S163; P04-S120; P05-S052 |
> | 3, Open Issues Register | every entry naming A09, with its ID, wording, owner, status and treatment preserved; A06-09, RP-09 and IC-011, A07-33, A08-29 and the `shadow_trades` question kept OPEN | 13.3, 13.5 | P07-S029 to P07-S031; P06-S112, P06-S114, P06-S125; the prior-topic handoffs file, section 3 |
> | 5 | the trace SOURCE / CONFIGURATION to NEXT CONSUMER for every component and flow | 3 to 11 | each part's statements; section 9 (sources) and section 11 (consumers) |
> | 5.A | entry-price derivation and price math: every caller and route; inputs, units, rounding, ticks, buffers, defaults, fallbacks and hard-coded values; derivation, validation, adjustment and rejection; the circuit margin and the price band (D-44 P4); the values handed to A10 and A11 | 3, 11 | P01-S001 to P01-S108, P01-S118 to P01-S128, P01-S158 to P01-S166; INV-S06, INV-S09 |
> | 5.B | stop, target and R:R: each formula and its inputs; direction handling; zero, negative, invalid and missing values; rounding; calculated, stored, displayed and submitted values; every entry pathway, direct, retest and resume | 3.2 to 3.8, 4.2, 4.5 | P01-S054 to P01-S082, P01-S094 to P01-S108, P01-S118 to P01-S127, P01-S160 to P01-S163; P02-S036, P02-S037, P02-S144, P02-S145, P02-S190, P02-S195 |
> | 5.C | quantity and risk: every sizing route and formula; the risk budget, stop distance, caps, floors, available capital, score and tier, overrides; units and rounding; invalid, missing, zero-distance and extreme values; the per-trade, daily, portfolio, strategy and concentration limits; approval outputs and the handoff to A10 | 4, 5 | P02-S001 to P02-S161, P02-S189 to P02-S195; P03-S001 to P03-S120, P03-S149 to P03-S155 |
> | 5.D | the capital and reservation lifecycle: broker cash and margin inputs; fund-manager state and calculation paths; creation, persistence, commit, release, rollback, replay and restart; the `fm_ledger` write-ahead and replay (A03 boundary); active-reservation selection, the implemented query against documented intent; invariants, drift, reconciliation, deposits and withdrawals; the quantities kept apart; the error, partial-failure and concurrency routes | 6, 7, 10 | P04-S001 to P04-S119, P04-S137 to P04-S143; P05-S001 to P05-S082, P05-S093 to P05-S095 |
> | 5.E | the risk engine and the governor: every decision, guard, threshold and fallback; how identity, direction, tier, history and P&L reach the governor; the data sources, windows, status filters and methods of the capital metrics and the performance allocation; how allocations change, what is written, which consumer reads it; the governor and the allocator separately and together; A18 at the interface only | 5, 8, 11 | P03-S001 to P03-S120; P06-S001 to P06-S098, P06-S129 to P06-S132 |
> | 5.F | capital drift and control interactions: event production and consumption, A01 wiring; thresholds, signs, comparisons, units, repeated readings and escalation; the A13 interface; deposits and withdrawals against unexplained differences; start-up, the 09:15 resync, live updates, failure and restart | 7.1, 7.2, 7.4, 7.6, 10, 11 | P05-S001 to P05-S023, P05-S033 to P05-S052, P05-S065 to P05-S077, P05-S093 to P05-S095 |
> | 5.G | state, persistence, concurrency and recovery: every state transition and its persistence; locks, threads, races, idempotency, retries, transactions and ordering; every route to partial completion; whether failures are returned, logged, alerted, swallowed or defaulted; code apart from runtime | 10 (with 4.3, 5.5, 5.7, 6, 7.4) | P02-S086 to P02-S111, P02-S121; P03-S078 to P03-S084, P03-S102 to P03-S108, P03-S152, P03-S153; P04-S021 to P04-S026, P04-S047 to P04-S050, P04-S073 to P04-S076, P04-S097, P04-S099, P04-S137, P04-S138; P05-S033 to P05-S052; P06-S011, P06-S028, P06-S030 |
> | 5.H | configuration and intent sources: every key and environment variable (names only); reads, overrides, defaults, fallbacks and hard-coded counterparts; committed, schema and code-effective values kept apart; production values UNKNOWN; every admitted intent source; conflicts side by side | 9, 12, 15.2 | P07-S001 to P07-S016, P07-S037 to P07-S047, P07-S059, P07-S060; each part's configuration section |
> | 6.1 | A07-06, the capital metrics: the facts traced; the question put without pre-judging a defect | 8.5, 16 (A09-Q-01) | P06-S085 to P06-S098, P06-S126, P06-S131 |
> | 6.2 | active reservations: asked only if the intended meaning stays material after the AUDIT | 6.7, 7.4, 16 (A09-Q-02) | P04-S100 to P04-S104, P04-S125; P05-S037, P05-S050; P07-S041 (EOD11) |
> | 6.3 | the `shadow_trades` ownership: the paths and the evidence; nothing assigned | 8.4, 13.5, 16 (A09-Q-03) | P06-S079 to P06-S084, P06-S125 |
> | 6.4 | RP-09: settled by D-44 P4; not asked | 3.1, 13.5 | P01-S036 to P01-S051, P01-S145 |
> | 6.5 | A01-12 and C22: the A09 facts only; not asked again; status unchanged | 7.2, 13.3 | P05-S017, P05-S019, P05-S083 |
> | 6.6 | A08-29: the entry-side facts; not asked again | 3.5, 13.5 | P01-S133, P01-S149 |
> | 6.7 | A06-09: OPEN; not asked (D-44 P2) | 3.7, 13.3 | P01-S109 to P01-S117; P07-S029 |
> | 6.8 | the boundary in A06's processor: decided by D-44 P1 | 1.2, 14 | INV-S06 |
> | 6.9 | IC-011 and XS-17: D-44 P3; the earlier owner cells unchanged; IC-011 not closed | 1.2, 8.2, 13.5 | P06-S035 to P06-S037, P06-S115, P06-S122 |
> | 6.10 | A07-33: cited only; A09's own governor and capital-metrics reads traced | 8.1, 8.5, 13.3 | P06-S017, P06-S019, P06-S094, P06-S112, P06-S114 |
> | 6 (closing) | any further intent question from the AUDIT: evidence-based, grouped, without a preselected answer, reviewed by ChatGPT first | 16 | section 16's preface |
> | The checks the AUDIT is to make | the points for the AUDIT and what cannot be established | 15 | every part's points for the AUDIT (P01 section 11.2, P02-S177 to P02-S187, P03-S139 to P03-S147, P04 section 12.2, P05 section 9.2, P06-S119 to P06-S127, P07-S056) |

### STUDY 2 (A09 in brief)

CONFIRMED, with these corrections:
- **2-1 (minor, completeness of a FACT).** Under "The capital lifecycle", second bullet. The sentence omits Phase 2, so a reader could take the total to be broker net minus the day's P&L.
  - Old: "FACT: at boot the fund manager is seeded with broker net minus the day's realized P&L, replays only the OPEN and PARTIAL trades' RESERVE and COMMIT rows, adds the positional carry and checks the invariant once; a failure exits with code 3 and leaves a hard kill for the rest of the day (P05-S002 to P05-S004, P05-S034, P05-S047; P05-S095, added at check)."
  - New: "FACT: at boot the fund manager is seeded with broker net minus the day's realized P&L, replays only the OPEN and PARTIAL trades' RESERVE and COMMIT rows, adds the positional carry, adds the day's realized P&L back and checks the invariant once, so that after every live boot the total is broker net plus the positional carry; a failure exits with code 3 and leaves a hard kill for the rest of the day (P05-S002 to P05-S004, P05-S008, corrected at check, P05-S034, P05-S045, P05-S047; P05-S095, added at check)."
- **2-2 (minor).** Under "Strategy allocation". The tier weight is not 1.0, and "the governor is built" cites no wiring statement.
  - Old: "(P06-S010, P06-S011, P06-S017, P06-S019, P06-S028)". New: "(P06-S010, P06-S011, P06-S017, P06-S019, P06-S028, P06-S035, P06-S037)".
  - Old: "so every sizing weight is 1.0". New: "so every performance weight passed to the sizer is 1.0".
- **2-3 (minor; P06-S044 and P07-S024 say that no route adds a new gate entry and that the rows rehydrated from `gate_state` can still reach the path).** Under "What is built".
  - Old: "the gate path fed by nothing". New: "the gate path fed only by rows rehydrated from `gate_state` (no route adds a new entry)".
  - Old: "P06-S044, P06-S061, P06-S080;". New: "P06-S044, P06-S061, P06-S080; P07-S024;".
- **2-4 (minor, pointers).** Under "Risk".
  - Old: "(P03-S033, P03-S068, P03-S086, P03-S093 to P03-S096)". New: "(P03-S033, P03-S068, P03-S086, P03-S088, corrected at check, P03-S093 to P03-S096, P03-S102)". These add the caps 2 and 3 and `portfolio_lock`.
- **2-5 (minor, pointer).** Under "Records".
  - Old: "(sections 13 and 14; P07-S032 to P07-S036; P02-S183, P03-S145)". New: "(sections 13 and 14; P07-S032 to P07-S036; P06-S125; P02-S183, P03-S145)".

### STUDY 3 (price derivation and price math)

CONFIRMED for 3.2 to 3.9 and for every other unit of 3.1. Each unit was read against P01-S001 to P01-S166 as corrected.
- **The corrected statements are used in their corrected form:**
  - P01-S012: the 100.175 example;
  - P01-S014: no `raise`, but its calls raise;
  - P01-S017 and P01-S018: L361;
  - P01-S027: five callers fall back to MARKET, the A19 script raises;
  - P01-S087, P01-S092 and P01-S103: the shadow copy holds only `margin_required`;
  - P01-S100: "any well-formed band with positive edges";
  - P01-S120: `place_order` and symbol-carrying `modify_order`, and `slippage_engine` L147-186;
  - P01-S122: the gate-path qualifier.
- **3.7 uses the neutral wording** that the P01 check suggested for P01-S110: "A02 T-07's own INTERPRETATION, unchanged, says ...". Labels follow D-44 P2. See section 5 on P01-S110's own wording.
- **The arithmetic was re-traced:**
  - 3.7: 0.998, 0.98 and 1.03 for A02-03;
  - 3.8: 2.5 times the entry difference (P01-S126);
  - 3.1: 0.05 and 0.04 give 0.0 (P01-S032), and 100.175 gives 100.2.

Corrections:
- **3-1 (minor, overstated scope).** In 3.1, second bullet. P01-S120, as corrected, limits the snap to `place_order` and to `modify_order` calls that carry a symbol, with the 0.05 fallback; 3.8 states it correctly.
  - Old: "the adapter re-snaps every submitted price with the instrument tick (P01-S006; P01-S120)".
  - New: "the adapter re-snaps the price of every `place_order` and of every `modify_order` that carries a symbol, with the instrument tick or the 0.05 fallback (P01-S006; P01-S120, corrected at check)".
- **3-2 (minor, label).** In 3.1, fourth bullet. P01-S017 labels the NaN and malformed-tier behaviours INTERPRETATION; the STUDY puts them under FACT.
  - Old: "FACT: `tier_slippage_tolerance_rs` returns the slippage allowance of the first price tier above the price, or a default; it validates nothing (a NaN price returns the default; a malformed tier raises in the sort key or on unpacking); its one non-test caller is A10's `_compute_slippage_tolerance`, which caps the result at `hard_max_slippage_rs` (P01-S015 to P01-S017, corrected at check; P01-S018, corrected at check)."
  - New: "FACT: `tier_slippage_tolerance_rs` returns the slippage allowance of the first price tier above the price, or a default, and validates nothing; INTERPRETATION: a NaN price returns the default, and a malformed tier raises in the sort key or on unpacking; FACT: its one non-test caller is A10's `_compute_slippage_tolerance`, which caps the result at `hard_max_slippage_rs` (P01-S015 to P01-S017, P01-S017 corrected at check; P01-S018, corrected at check)."

### STUDY 4 (the position sizer)

CONFIRMED. Every unit was read against P02-S001 to P02-S195 as corrected.
- **Corrected statements used in their corrected form:**
  - P02-S009: `success`, `qty` or the reason tell the outcomes apart;
  - P02-S015: the only construction in code;
  - P02-S031: the whole load fails;
  - P02-S067: the reduction visible in `raw_qty` and `tiered_qty`;
  - P02-S089: two cases remain;
  - P02-S115: the bucket helpers;
  - P02-S120: any binding rung within about 5 %;
  - P02-S144: five code reads of `bucket`;
  - P02-S150: the committed "shadow" mode and the disabled V3 playbook strategy;
  - P02-S161: the dashboard and report readers.
- **The seven additions are cited where their facts are used.**
- **The arithmetic was re-traced:**
  - 500.00 with a 1 % stop gives 20, 70 and 2 shares, sized to 1 at LOW;
  - the 10 % stop and the 2 % and 10 % availability thresholds;
  - a 1 % stop below Rs5.00.
- **Labels:** the label script's flags in this section are ranges holding INTERPRETATION statements that the FACT clause does not rest on. 4.4's INTERPRETATION on P02-S120 matches that statement's corrected content.

### STUDY 5 (the risk engine and the processor's cap and direction rules)

CONFIRMED. Every unit was read against P03-S001 to P03-S155 as corrected.
- **Corrected statements used in their corrected form:**
  - P03-S010: RE18 and the usage example;
  - P03-S011: `daily_loss_include_unrealized=False` not uniformly permissive;
  - P03-S016: a raising call neither counts nor logs INFO;
  - P03-S021, P03-S024, P03-S079, P03-S083 and P03-S084;
  - P03-S063: the premise of weights at most 1.0;
  - P03-S088: 2 in twelve of sixteen files, 3 in four; 28 and 6;
  - P03-S096: "completed" against "executed";
  - P03-S120 and P03-S125.
- **The table of the ten checks** matches P03-S068 and P03-S033.
- **On HISTORICAL for P03-S008** (the docstring's "Thread-safe: stateless after construction"), labelled FACT in the part: this follows STUDY 1.7's definition of HISTORICAL for what a docstring states and changes no fact. It is accepted, and it is not a change to any earlier record's classification.

### STUDY 6 (the fund manager's reservation, commit and release)

CONFIRMED, with one correction. Every unit was read against P04-S001 to P04-S143 as corrected.
- **Corrected statements used in their corrected form:**
  - P04-S027: eight entry types, schema lines;
  - P04-S030: the column comments; the A12 script;
  - P04-S041: no non-test release before the restart;
  - P04-S093: the reconciler lines;
  - P04-S096: the RESET_PNL restart of the day's sum, the 2-second sleep, the unwrapped `soft_kill`;
  - P04-S104: the three-way split;
  - P04-S108: fresh and unavailable stamps;
  - P04-S111: the sum after a reset;
  - P04-S114, P04-S116 and P04-S117.
- **The arithmetic was re-traced:**
  - 5,250.00 and 26,250.00;
  - a full fill returns 250.00, a partial fill of 6 returns 2,250.00;
  - 170.00 and −230.00;
  - 291.27: the smallest loss in paise at or past 300 ÷ 1.03 = 291.2621, so "291.27, not 300.00" holds.
- **6-1 (minor, garbled wording).** In 6.2, second bullet. P04-S038 reads "the same order as DELIVERY reserves 26,250.00".
  - Old: "10 shares at 2,500 INTRADAY reserve 5,250.00, the same as DELIVERY 26,250.00".
  - New: "10 shares at 2,500 INTRADAY reserve 5,250.00, and the same order as DELIVERY reserves 26,250.00".

### STUDY 7 (ledger, rehydration, invariant, drift and broker sync)

CONFIRMED, with one correction. Every unit was read against P05-S001 to P05-S095 as corrected.
- **Corrected statements used in their corrected form:**
  - P05-S002: any seed below −1.0; the paper branch named only;
  - P05-S006: the mid-day zero read;
  - P05-S008: the minus sign of ΔT;
  - P05-S015: the tier-dependent effect of the overflow event; the converse;
  - P05-S029: the reader list;
  - P05-S036: two ENTRY writers.
- **The arithmetic was re-traced:** the 41 % threshold in P05-S044: (0.70 × 10,000 + 1.0) ÷ 1.70 = 4,118.24.
- **7-1 (minor, a condition dropped).** In 7.1, second bullet. P05-S006, as corrected, says a zero read gives a zero-capital session only when Σ is zero or split about 70/30, and no intraday trade is open.
  - Old: "the boot fails unless that P&L is zero or split about 70/30 between the buckets (P05-S006, corrected at check)".
  - New: "the boot fails unless that P&L is zero or split about 70/30 between the buckets and no intraday trade is open (P05-S006, corrected at check)".

### STUDY 8 (the governor, the performance allocator and the shadow engine)

CONFIRMED, with two corrections. Every unit was read against P06-S001 to P06-S132 as corrected (P06-S054 and P06-S123:
0.667 and 1.333; "only when it has at least one win or no fallback strategy is present").
- **8-1 (minor, label and pointer).** In 8.3, second bullet. The returned `{}` is FACT in P06-S057; the "no_sufficient_history" reading is P06-S059, an INTERPRETATION.
  - Old: "a read failure returns no weights, logged as "no_sufficient_history" (P06-S059)".
  - New: "a read failure returns no weights (P06-S057); INTERPRETATION: the INFO line then gives the reason "no_sufficient_history" for what was a read failure (P06-S059); FACT:".

  The sentence then continues "its docstrings name CLOSED only ..." unchanged.
- **8-2 (minor, completeness against the direction, section 3, A07, and focused question 10).** In 8.5, after the sentence ending "(P06-S094); when each runs is recorded at P06-S095.", insert:
  > FACT: no file under `capital/` refers to `strategy_metrics`, and nothing passes from the metrics script to the governor or to any `capital/` module; the governor's inputs are the `trades` rows of its two queries and its configuration (P06-S094, P06-S112). No reading of the index sentence on the script's "capital and governor handoff" is adopted; A07-33 stays A07's OPEN records question and A07 SL-09 is unchanged (P06-S112, P06-S114).

### STUDY 9 (configuration)

CONFIRMED. Every cell of the summary table was read against P07-S003 to P07-S009 and its cited part statements:
- `sl_pct` 0.008 to 0.02, the bounds, `max_concurrent_positions`;
- intent 12 and 3 of the enabled files (P07 Table 1.1 gives 13 and 3 over sixteen files with the disabled one);
- the leverage map, the risk keys, the drift thresholds and the breaker keys.

The "256 line assertions and two absence checks" are P07-S001's. The P07 check independently asserted 271 entries, and
all hold (P07 CHECK L37-42). P07-S010 to P07-S014 and P07-S059 hold as cited.

### STUDY 10 (wiring, threads, locks, clocks, failure, missing or invalid data, restart)

CONFIRMED, with three corrections:
- **Threads:** five workers, the gate-release pool of two (P06-S030), the retest thread, A10's and A12's threads, the 09:15 thread and the bus.
- **Locks:** P04-S021, P04-S022 and P04-S024; C.1 with the daily-loss exception (P04-S096 as corrected, P04-S138); P03-S152.
- **Failure routes:** with P04-S041 as corrected and P05-S095.
- **Restart:** P05-S094.

Corrections:
- **10-1 (minor, wrong recipient).** Under "Wiring". `perf_weights` is a parameter of the signal processor, not of the sizer (P06-S062: "`main.py` passes no `perf_weights` (L3575 to L3623)" to the processor).
  - Old: "and passes no `perf_weights` and no broker adapter to the sizer".
  - New: "and passes no `perf_weights` to the processor and no broker adapter to the sizer".
- **10-2 (minor, label).** Under "Clocks". P07-S019 is an INTERPRETATION.
  - Old: "the signal's age enters no A09 decision, and on the resume paths no age test precedes the A09 steps (P07-S018, P07-S019)."
  - New: "INTERPRETATION: the signal's age enters no A09 decision (P07-S019); FACT: on the resume paths no age test precedes the A09 steps (P07-S018)."
- **10-3 (minor, label).** Under "Missing or invalid data". That the two zeros cannot be told apart is an INTERPRETATION in P05-S006 and P05-S093; only the raise for malformed data is FACT.
  - Old: "FACT: a zero or absent broker funds value is not told apart from a valid zero, and a malformed one raises (P05-S006, corrected at check; P05-S093, added at check); a cache miss keeps lot size 1 silently (P02-S030);"
  - New: "INTERPRETATION: a zero or absent broker funds value cannot be told apart from a valid zero (P05-S006, corrected at check; P05-S093, added at check). FACT: a present but malformed funds value raises (P05-S093, added at check); a cache miss keeps lot size 1 silently (P02-S030);"

### STUDY 11 (values handed to A10, A11, A12, A13, A18)

CONFIRMED in substance, with three minor pointer corrections. Three rows name `orders/price_math.py` helpers whose callers
are recorded in statements the rows do not cite. The facts hold: P01-S014, P01-S018, P01-S021, P01-S023, P01-S027 and
P01-S033 name those callers. P01-S052 refers to the importer table above it (P01 section 1.14) without naming the
helpers.
- **11-1.** A10 row.
  - Old: "P01-S103, P01-S119, P01-S122, P01-S124, P01-S051, P01-S052; P02-S144".
  - New: "P01-S103, P01-S119, P01-S122, P01-S124, P01-S051, P01-S052, P01-S018, P01-S027, P01-S033; P02-S144".
- **11-2.** A11 row.
  - Old: "P01-S033, P01-S035, P01-S052, P01-S053; P04-S112".
  - New: "P01-S014, P01-S021, P01-S023, P01-S027, P01-S033, P01-S035, P01-S052, P01-S053; P04-S112".
- **11-3.** A12 row.
  - Old: "P01-S006, P01-S027; P04-S030".
  - New: "P01-S006, P01-S027, P01-S033; P04-S030".

The closing FACT and INTERPRETATION sentences are CONFIRMED.

### STUDY 12 (documents, legacy records, tests; intent sources and conflicts)

CONFIRMED. Each bullet of 12.1 matches its part statements and points: P01-S003, S004, S006, S031, S032, S039, S045,
S102, S107; P02-S177, S187, S189, S191; P03-S139, S149, S096; P04-S030, S051, S052, S101, S102, S104; P05-S010, S023,
S033, S039, S064, S073; P06-S026, S060, S063, S070, S119, S123, S124, S129; P07-S026, S027.
- **12.2:** matches P07-S037 to P07-S047:
  - 474 files and six root documents;
  - 60 names;
  - 233 documents and 3,092 hit lines;
  - 90 test files, 44 of them dedicated.
- **12.3:** each conflict is stated side by side and none is resolved. The labels hold: HISTORICAL for the intent sources; INTERPRETATION for the 2026-04-17 date, as P07-S041's corrected text labels it.

### STUDY 13 (inherited items)

CONFIRMED, with corrections of wording:
- **Tables:** the script found the 13.2 and 13.3 tables identical, cell for cell (Primary and Check columns), to P07's Tables 3.1 and 3.2.
- **13.1 and 13.4:** match P07-S032 to P07-S035 as corrected (13 of 76; 109 = 63 + 8 + 38; 12; 19 register rows; 63 rows = 16 + 47 holding 50 records) and P07-S058.
- **13.5:** matches P06-S036, P06-S122, P06-S127, P07-S036, D-44 P3 and P4.

Corrections:
- **13-1 (minor, D-17).** Three cells cite CHECK notes, which will not be kept: 13.2, A01 C36d and A03 R-05; 13.3, A06-09. Replacement text is in section 4, doubt 1.
- **13-2 (minor, D-17).** In 13.3, first paragraph.
  - Old: "P01-S110's wording ("agrees with A02 T-07's own INTERPRETATION") was flagged at the P01 check as readable as a confirmation, and this STUDY states the point neutrally (section 3.7)."
  - New: "the A09-side reading of T-07 is set beside A02 T-07's own INTERPRETATION, unchanged, without confirming it (section 3.7; P01-S110)."
  - If Claude adopts the rewording of P01-S110 proposed in section 5, no other change is needed.
- **13-3 (minor, completeness against the direction, section 3, A07).** In 13.5, the D-44 P3 bullet.
  - Old: "A07 IC-011 is not closed by D-44 (D-44; P06-S115)."
  - New: "A07 IC-011 is not closed by D-44, and A07 XS-17, the records observation on the same owner cells, is unchanged (D-44; P06-S115; P07 Table 3.3)."

### STUDY 14 (cross-topic boundaries and handoffs)

CONFIRMED, with one correction:
- **The PLACEMENT_FAILED point** is stated once, as an OPEN QUESTION between A06 and A09 under D-44 P1 and P5, not decided. It matches P02-S183, P03-S145 and both checks, and it is put as A09-Q-04.
- **The other bullets** match their statements. The A06 bullet's private reads: P03-S101, P03-S121, P03-S134; the doubled prefixes: P01-S068, P01-S113; P02-S110.
- **14-1 (minor, code path).** In the PLACEMENT_FAILED bullet. Re-read in the code: the per-strategy cap and the direction rule are called inside `portfolio_lock` but before the `try ... except BrokerError` that wraps `approve` (`signals/signal_processor.py` L1311-1313 against L1314-1322; L2141-2143 against L2144; L2477-2479 against L2480). P03-S100 says the same ("a store or fund-manager exception inside `portfolio_lock` propagates to the path's outer handler"). The outcome, PLACEMENT_FAILED, is unchanged.
  - Old: "FACT: a `ValueError` raised by the sizer (for example for an empty retest tier) and any exception raised inside the risk engine or the processor's two A09 rules leave the call sites' `try`, which catches only `BrokerError`, and each path's outer handler records the signal `PLACEMENT_FAILED`, not as a rejection"
  - New: "FACT: a `ValueError` raised by the sizer (for example for an empty retest tier) and any exception raised inside the risk engine pass through the call sites' `try`, which catches only `BrokerError`; the processor's two A09 rules are called outside that `try` and catch nothing, so their exceptions propagate too; each path's outer handler records the signal `PLACEMENT_FAILED`, not as a rejection"
  - The citations that follow stay as written.

### STUDY 15 (points for the AUDIT; what cannot be established)

CONFIRMED, with these corrections:
- **15.1:**
  - The three table-based blocks are identical to the parts' tables (section 3.3).
  - The statement-based rows were read against P02-S177 to S187, P03-S139 to S147, P06-S119 to S124, S126, S127 and P07-S056 (points 7 and 8), and each row summarises its statement faithfully. Examples: AP-25 keeps P02-S181's OPEN FOR RAMA candidate; AP-33 and AP-37 keep the OPEN QUESTIONs of P03-S140 and P03-S144.
  - Each mapping in the list of facts added at check was checked and fits its point.
- **15.2:** every UNKNOWN row cites the statements whose UNKNOWN it states, and its "evidence that would settle it" column is evidence, not a recommendation.
- **15-1 (minor, an inaccurate note).** P01-S164 to P01-S166 are not named in any row, and P03-S151 and P07-S058 bear on no point.
  - Old: "Facts added at the parts' checks that bear on these points (the P01 and P05 additions are already named in their rows):"
  - New: "Facts added at the parts' checks that bear on these points (the P01 additions P01-S158 to P01-S163 and the P05 additions are already named in their rows; P01-S164 to P01-S166, P03-S151 and P07-S058 are context or records only and bear on no point):"
- **15-2 (minor, traceability).** The pointers to add to U-04, U-15, U-19, U-22 and U-23 are in section 3.4.

### STUDY 16 (draft questions for Rama)

CONFIRMED in substance:
- **A09-Q-01 to Q-14** each state the facts they rest on, with no answer preselected, and each is OPEN FOR RAMA.
- **Not re-asked:** A01-12 (P05-S083; the instruction at P07-S056 point 8) and A08-29.
- **A06-09 is kept OPEN without a question,** as D-44 P2 decides.
- **RP-09** is not asked (D-44 P4).
- **A05-55's OPEN answer of 17-Nov-2026** matches the register (L2944 onward) and P06-S114.
- **Q-03** puts the `shadow_trades` question with paths and evidence and assigns nothing.
- **Q-04** is the PLACEMENT_FAILED boundary.

Corrections against the direction's section 6:
- **16-1 (minor, D-17 and completeness).** In the preface.
  - Old: "(assembly brief; P05-S083; P01-S149)". New: "(the direction's section 6, points 5 and 6; P05-S083; P01-S149)".
  - After "RP-09 is settled by D-44 P4 and is not asked (section 13.5)." add: "The direction's focused questions 8 and 9 were decided at the first checkpoint (D-44 P1 and P3; A07 IC-011 is not closed), and its question 10, A07-33, is A07's records question, cited only (section 13.3)."
- **16-2 (minor, the direction's point 1 asks what behaviour or incident Rama had in mind, if he remembers).** In A09-Q-01.
  - Old: "Which capital metric did the note have in mind, and which measure of a strategy's daily result was the governor meant to use?"
  - New: "If you remember, which capital metric, behaviour or incident did the note have in mind (if not, the history stays OPEN)? Separately: which measure of a strategy's daily result was the governor meant to use?"
- **16-3 (minor, the direction's point 2: ask only if still material; evidence-based).** A03 P-28 (MATCH; A03 AUDIT L1784) records the lookup as matching the EOD11 intent source, which P07-S041's table also lists. Replace A09-Q-02's question cell with:
  > Active reservations (focused question; A03 P-28): the ledger lookup by signal returns the latest RESERVE row's ID whether or not a RELEASE or COMMIT row followed it, which A03 P-28 records as matching the EOD11 intent source ("the most recent RESERVE row with matching signal_id"), while the store docstring's word "active" is not a release check; the live-reservation counts include every record held in memory, among them records that no caller can release. If the AUDIT finds the intended meaning still material and not settled by these sources: what was an "active" reservation meant to include?

  Add to its facts cell: "; P07-S041 (EOD11); A03 P-28".
- **16-4 (minor; the finding is section 4, doubt 8 context).** In A09-Q-14.
  - Old: "(A02 K-09's record should be checked first, so that the question is not put twice.)"
  - New: "(A02 K-09 records the unwired keys as an ISSUE without a question to Rama ("Rama: not needed"), and its treatment is A02's batch T5, group G1; this question is about intent and changes nothing in K-09.)"

### STUDY 17 (evidence index)

CONFIRMED, with one correction. The 17.1 line counts match the code (section 2.7). The 17.2 statement ranges and counts
match section 2.1. The line counts match the files except one:
- **17-1 (minor).** P05 row, "Lines". Old: "990". New: "991" (`wc -l`; ASSEMBLY_NOTES gives 991).

## 2. The evidence files

All results in this section come from scripts that parse every statement of the seven DRAFT, seven CHECK and seven
part evidence files (both statement styles: `- **P0n-Snnn** | LABEL |` and `**P0n-Snnn** — LABEL.`). Each corrected
and each added statement was then read against its CHECK text.

### 2.1 Statement counts per part (in-file totals)

| Part | In the evidence file | Expected | Written (draft) | CORRECTED in the CHECK | Marked corrected | Omissions | Added and marked | Gaps or duplicates |
|---|---|---|---|---|---|---|---|---|
| P01 | 166 | 166 | 157 | 11 | 11 | 9 | 9 (S158 to S166) | none |
| P02 | 195 | 195 | 188 | 10 | 10 | 7 | 7 (S189 to S195) | none |
| P03 | 155 | 155 | 148 | 13 | 13 | 7 | 7 (S149 to S155) | none |
| P04 | 143 | 143 | 136 | 12 | 12 | 7 | 7 (S137 to S143) | none |
| P05 | 95 | 95 | 92 | 6 | 6 | 3 | 3 (S093 to S095) | none |
| P06 | 132 | 132 | 128 | 2 | 2 | 4 | 4 (S129 to S132) | none |
| P07 | 60 | 60 | 57 | 10 | 10 | 3 | 3 (S058 to S060) | none |
| Total | 946 | 946 | 906 | 64 | 64 | 40 | 40 | none |

CONFIRMED. No check marks any statement NOT SUPPORTED. P05's check gives P05-S087 to P05-S092 one grouped CONFIRMED
verdict (P05 CHECK, line 494); every other statement has its own verdict line. Each evidence file's revision history
gives the same kept, corrected and added counts. The two in-place additions inside corrected statements are P05-S029
(two reader rows) and P07-S032 (11 mentions in Table 3.1). No other statement carries an in-place "(added at check)".

### 2.2 Every CORRECTED statement carries the CHECK's wording

CONFIRMED for all 64. The script showed the draft-to-evidence change for each one beside the CHECK's verdict text, and
each change was read against that text. Every corrected fact, line reference, count and example of the CHECK is in the
evidence text. Every statement carries "(corrected at check)" or a variant naming the corrected cell ("(corrected at
check: the shadow allocator row)" P01-S103; "(corrected at check: ...)" P03-S024, P04-S116, P05-S029, P07-S032, P07-S039,
P07-S041, P07-S042, P07-S046, P07-S056).

The substantive corrections are all carried:
- P01-S103's shadow row;
- P04-S104's three-way split of the per-strategy cap effect;
- P06-S054 and P06-S123 (the zero-win weight 0.667);
- P03-S088 (twelve and four of sixteen files);
- P05-S002, P05-S006 and P05-S008 (the threshold, the mid-day zero read and the minus sign of ΔT);
- P07-S034 and P07-S035 (thirteen; 63, 38 and 12).

The P07 check says Table 3.1 "misses 11 mentions in 10 rows". The mentions it names are in 11 rows: A02 K-08, A03 H-04,
A03 H-10, A03 H-49, A04 CG-12, A05 IR-06, A06 ET-05, A06 XA-01, A07 QS-05, A07 RP-09 and A07 RP-16. The script found all
11 mentions, each marked "(added at check)", in the P07 evidence file's Table 3.1 and in the handoffs file. The assembler's
reading (ASSEMBLY_NOTES, section 3, point 4) is CONFIRMED.

### 2.3 Every omission is added

CONFIRMED for all 40. Each added statement carries the number of the part's last written statement + k, and its marker
"(added at check, O-0k)" names the right k. Each one was read against its omission. The facts, lines and arithmetic are
carried in full, and the labels are made explicit inside the statement:
- P01-S158 to P01-S160, P01-S163, P04-S137 to P04-S140 and P05-S093 split FACT from INTERPRETATION;
- P05-S094 and P05-S095 add HISTORICAL for the legacy texts they quote, which the omissions quote too.

One pointer of an omission is not carried: P07-S059 drops "P02 CHECK on P02-S007", the CHECK's own provenance note (see
section 4, doubt 2). Nothing else is dropped.

### 2.4 Statements kept as written

CONFIRMED. Of the 842 statements their checks CONFIRMED, 770 equal the draft text exactly once whitespace and markers
are normalised. The other 72 differ by assembly wording only (the full list is in the script output, summarised here):
- **End-of-section HTML comments and rules removed** (most of the 72).
- **"For the lead" removed:**
  - from the OPEN QUESTIONs P02-S181, P02-S183, P03-S140, P03-S144 and P03-S145;
  - from the label qualifiers of P03-S134, P06-S107, P06-S115, P06-S125 and P06-S127 ("for the lead and Rama" becomes "for Rama" in P06-S083 and P06-S125);
  - from P07-S057.
- **References to a check's omissions rewritten as the added statements:**
  - P03-S040, P03-S071; P04-S072;
  - P05-S041, P05-S050, P05-S083, P05-S084, P05-S085;
  - P07-S003, P07-S004, P07-S006, P07-S009, P07-S010, P07-S013, P07-S016, P07-S024, P07-S047;
  - inside the corrected statements P03-S016, P04-S114 and P07-S041.

The five label differences, in P03-S134, P06-S107, P06-S115, P06-S125 and P06-S127, are only the removal of "for the
lead (to place)" from the qualifier; the base label is unchanged. Every rewritten reference applies the stated rule
(omission O-0k of a part = its last written ID + k), and each target was checked by content (2.3). For example, the P02
check's O-04, which P03-S040 cites across a line break, is the live-margin leverage statement P02-S192. No fact, line or
label of a confirmed statement was changed.

### 2.5 Every ID resolves

CONFIRMED with one correction. Every P0n-Snnn and INV-Snn cited in the STUDY and in the nine evidence files resolves to an
existing statement, and A09-AP-01 to AP-92, A09-U-01 to U-34 and A09-Q-01 to Q-14 are each defined once, without gaps.
Two cited strings do not resolve:
- **"P04-S212"** (P07 evidence L670; handoffs L216) sits inside A03 P-09's owner cell, quoted as written. It is A03's own
  STUDY statement (A03 AUDIT L1697), and both files' prefaces say so (P07 evidence L635-636; handoffs L182). CONFIRMED;
  no change.
- **"P02-S321"** (P01 evidence L1073, in P01-S156) is A04's own statement ID, from the A04 AUDIT's UNKNOWN table, L2034.
  In an A09 evidence file it reads as an A09 P02 statement, which does not exist (P02 ends at S195). CORRECTED (minor).
  In P01-S156 replace "Evidence: A04 AUDIT, OA-36 and P02-S321's row." with "Evidence: A04 AUDIT, OA-36, and the A04
  AUDIT's row for A04's own statement P02-S321 ("stays UNKNOWN", A04 AUDIT L2034)."

### 2.6 Headers and revision histories

CONFIRMED with one correction. All nine files carry Status (DRAFT), Date (2026-12-01), Revision history, Purpose and
scope, Source (the full baseline hash) and Related documents, on the A08 model.

The P03 file's revision history names two mappings of the P02 check's omissions, O-02 and O-04, but P03-S016 also maps
O-03, as P02-S191. CORRECTED (minor). In the P03 revision history replace "Cross-references to the P02 check's
omissions O-02 and O-04 are written as P02-S190 and P02-S192" with "Cross-references to the P02 check's omissions O-02,
O-03 and O-04 are written as P02-S190, P02-S191 and P02-S192".

### 2.7 The source file inventory

CONFIRMED, re-verified read-only against the working tree of the clone at HEAD `970aabf3c78d777d9d34549e021f7c8e756c7bdb`
with `wc`, `sha256sum` and grep.
- **Files:**
  - `capital/` holds ten files;
  - the nine A09 files' lines, bytes and SHA-256 values match INV-S01, with totals of 5,773 lines and 269,860 bytes;
  - `capital/kill_switch.py` has 2,151 lines and 108,965 bytes, and `capital/__init__.py` is empty;
  - the processor has 2,703 lines.
- **Wiring:** the `main.py` lines L846, L856, L2718, L2840, L2896, L3618, L3853 and L3858 match.
- **Top-level contents:** INV-S03's def, class and constant lines match for all nine files (all 51 methods of the fund manager).
- **Call sites in the processor:** the sizer L1112, L2108 and L2455; `approve` L1315, L2145 and L2481; the governor's `check(` L986, L2089 and L2428; `reserve` L1328, L2158 and L2491; 21 `release(` lines; `with ... portfolio_lock` at L1307, L2138 and L2474; L727 and L770; the private reads L730 and L834.
- **Call sites elsewhere:**
  - the placer L971, L1224, L1225, L1230, L1849, L1991, L2040, L2118, L2449 and L4452;
  - the reconciler: 18 call lines over ten methods, six of them `mark_unrealized_mtm_refreshed` (its L31 and L3999 are docstring mentions);
  - the end-of-day square-off L531 and L910; the GTT monitor L582; the allocator L164, L302 and L305; the start-up checks L994;
  - `main.py` L1015, L1016, L2077, L2761, L2815, L2832 and L3643;
  - the invariant: imported at L85, called at L2430, L2444 and L2455.

INV-S11's three differences from the checkpoint are CONFIRMED. Git blob values and file modes were not re-derived (git
object commands were not used). INV-S10 rests on the A06 record (section 4, doubt 3).

### 2.8 The prior-topic handoffs file

CONFIRMED.
- **Rows:** the file has 165 table rows. 161 of them are identical, character for character, to the rows of P07's
  Tables 3.1 (76), 3.2 (22) and 3.3 (63) in the P07 evidence file. The other 4 are built from P07-S058.
- **Counts:** the sections count 7, 5, 21, 9, 4, 11, 16 and 3 items, then 22 entries, 63 rows and 4 rows.
- **Lists:** the 76 IDs match the direction's section 3 list one for one. The 22 entries match the Topic Completion
  Register, entry A09, "Open issues" (19 Owner-field entries and A07-02, A07-21, A07-33).
- **Line references:** each Open Issues Register line cited (L219 to L4242) is the entry's heading line in the register.

## 3. Completeness scripts

The scripts expanded every citation in the STUDY, including ranges ("P01-S054 to P01-S108", "P01-S015 to S017"), and
recorded the STUDY section of each one.

### 3.1 Every part statement cited in the STUDY or deliberately left to the evidence files

CONFIRMED. All 946 statements are cited in the STUDY's body, outside the section 1.9 table and the section 17.2 index:
- **897** are cited individually or as the endpoint of a range.
- **49** are cited only inside a body range of 3 to 11 statements: P01 8, P02 22, P03 6, P04 1, P05 1, P06 11. Examples:
  - P02-S090 to P02-S098, the failed results in section 4.3;
  - P06-S071 to P06-S077, the shadow engine's methods in section 8.4;
  - P03-S024 to P03-S029, the engine's reads in section 5.2.

  Each such range sits in a sentence that summarises the run or says where it is tabulated, so their detail is left to the evidence files on purpose, with a pointer.
- **No statement** is cited only in the 1.9 table.
- **Three statements** are cited only in sections 1.5 and 17.2: P02-S188 and P03-S148 (the drafts' counts by section) and P06-S128 (P06's method). This is the assembler's deliberate choice (doubt 9) and fits their content.

### 3.2 CORRECTED wording, IDs, counts

- **Corrected wording:** carried into the evidence files for all 64 statements (section 2.2). Each STUDY sentence that cites a corrected statement was read against the corrected text, not the draft's; the results are in section 1.
- **IDs:** all resolve, except P01-S156's "P02-S321" (section 2.5).
- **Counts:** the STUDY's section 1.5 table and section 17.2 table match the script's counts (section 2.1). One exception: the P05 file's line count in 17.2 (section 1, STUDY 17).

### 3.3 The 92 points for the AUDIT

CONFIRMED. 92 = 20 (P01's table) + 11 (P02-S177 to P02-S187) + 9 (P03-S139 to P03-S147) + 21 (P04's table, points 1 to
21) + 22 (P05's table) + 8 (P06-S119 to P06-S124, P06-S126, P06-S127) + 1 (P07-S056). The script compared the three
table-based blocks with the parts' tables cell for cell: A09-AP-01 to AP-20, AP-41 to AP-61 and AP-62 to AP-83 are
identical to P01 section 11.2, P04 section 12.2 and P05 section 9.2. Section 1 (STUDY 15) checks the statement-based rows
and the list of "facts added at the parts' checks".

### 3.4 The UNKNOWN items

All 41 statements whose first label is UNKNOWN / NOT ESTABLISHED are cited in section 15.2. Six statements carry an
UNKNOWN clause beside other labels and are not cited there: P01-S104, P05-S019, P05-S036, P05-S041, P05-S044 and P05-S084.
Their subjects are covered by U-04, U-23, U-15, U-25, U-22 and U-19, which cite other statements. CORRECTED (minor, for
traceability), in the "Statements" column of section 15.2:
- U-04: "P01-S153; P02-S175" → "P01-S153, P01-S104; P02-S175"
- U-15: "P04-S130; P05-S091" → "P04-S130; P05-S091, P05-S036, P05-S041"
- U-19: "P04-S134" → "P04-S134; P05-S084"
- U-22: "P05-S088; P05-S009" → "P05-S088; P05-S009, P05-S044"
- U-23: "P05-S089" → "P05-S089, P05-S019"

## 4. The assembler's doubts 1 to 7 (ASSEMBLY_NOTES, section 5)

(pending)

## 5. Labels and records

(pending)

## 6. Identifiers

(pending)

## 7. Residual doubts for Claude

(pending)
