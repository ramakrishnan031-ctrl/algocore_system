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

On applying corrections:
- Every "Old" text quoted from the STUDY occurs in it verbatim; this was checked by script, 34 strings.
- Every "Text now" or "Old" quoted from an evidence file occurs in it once line breaks are read as spaces, because the evidence files wrap their lines; this was checked by script, 45 strings, among them P01-S110's sentence.
- "only after a start before 09:15" occurs twice in the STUDY (section 2 and section 7.2); each correction names its place.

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

### Doubt 1 — references to CHECK notes (D-17: the CHECK files are not kept)

**Finding:**
- **The assembler's list is incomplete.** A full scan of the STUDY and the nine evidence files found 4 references in the STUDY and about 60 in the evidence files. The scan excluded schema CHECK constraints, the reconciler's CHECK1 to CHECK5 and "CHECK 2", `TYPE_CHECKING`, the "(corrected at check ...)" and "(added at check ...)" markers, and the "(added at the P0n check)" cross-references to added statements.
- **The approved A08 and A07 records are the model.** They keep process provenance: A08 writes "(corrected in the check: ...)", "(added in the check)" and `<workspace>/parts/`; A07 writes "Checked on 2026-11-21 (IST) by the P06 checker".
- **Recommendation:**
  - keep the markers and cross-references named above;
  - change every reference whose content lives only in a CHECK note (group 1A and 1B below);
  - optionally make the wording of the process references (group 1C) uniform.

**1A. STUDY (change):**

| STUDY line | Text now | Proposed replacement |
|---|---|---|
| 545 (13.2, A01 C36d, Check) | none CORRECTED; P01 CHECK note on S137 | none CORRECTED; P01-S035 (`_safe_tick` falls back to `DEFAULT_TICK`) |
| 569 (13.2, A03 R-05, Check) | P04-S124 CORRECTED; P04 CHECK on S124 (R-05 case (i)) | P04-S124 CORRECTED (R-05 case (i)) |
| 640 (13.3, A06-09, Check) | none CORRECTED; P01 CHECK point (c) | none CORRECTED (if P01-S110 is reworded as section 5 proposes); otherwise "none CORRECTED; P01-S110 (wording; section 3.7)" |
| 621 (13.3, first paragraph) | P01-S110's wording ("agrees with ...") was flagged at the P01 check ... | as section 1, correction 13-2 |

**1B. Evidence files (change; the content is in a CHECK note or is already in an evidence statement):**

| File and line | Text now | Proposed replacement |
|---|---|---|
| P07 L527; handoffs L26 (A01 C36d) | none CORRECTED; P01 CHECK note on S137 | none CORRECTED; P01-S035 (`_safe_tick` falls back to `DEFAULT_TICK`) |
| P07 L551; handoffs L64 (A03 R-05) | P04-S124 CORRECTED; P04 CHECK on S124 (R-05 case (i)) | P04-S124 CORRECTED (R-05 case (i)) |
| P07 L622; handoffs L170 (A06-09) | none CORRECTED; P01 CHECK point (c) | as STUDY line 640 |
| handoffs L151 (last sentence) | The "P01 CHECK point (c)" in the A06-09 row refers to the P01 check's note ... (a working note of the part's check, not an evidence statement). | delete it once the A06-09 row is changed; otherwise: P01-S110's words "agrees with" A02 T-07 are not a confirmation of T-07 (D-44 P2; STUDY 3.7). |
| P07 L71, L75 (Table 1.1, `entry_method`, `sl_min_pct`) | P01-S129 (CHECK note) | P01-S129 (the note's reject and warning texts are already in the read-location cells: "texts also L1794-1795", "text L1854") |
| P07 L90 (P07-S003) | P01-S166 (added at the P01 check); P06-S101 CHECK note) | P01-S166 (added at the P01 check); P06-S101) (carry the note into P06-S101: doubt 2, item 4) |
| P07 L144 (Table 1.4, `min_multiplier`) | P02-S151 (CHECK note); P06-S099 | P02-S161, corrected at check; P06-S099 |
| P07 L239 | (the A15 dashboard displays all three from the raw file, P02-S151 CHECK note) | (the A15 dashboard displays all three from the raw file, P02-S161, corrected at check) |
| P07 L187 | (P05-S080, CHECK note): | (P05-S080; `orders/order_reconciler.py` L4024 for check 7, L3871-3880 for G3): |
| P07 L280-289 (P07-S016, body after the label) | CHECK results carried into this section (the CHECK governs): ... Evidence: the CHECK files named. | Corrections and additions from the parts' checks that this section carries: P04-S116's line for `conditional_allocation_enabled` is L340 (P04-S116, corrected at check); P04-S117: A02 K-07 covers `emergency_exit_buffer_pct` and `sl_limit_offset_pct`, not `gtt_sl_limit_offset_pct`, and `product_map` spans L157-162 (P04-S117, corrected at check); P02-S161: the readers of `position_sizing` also include `reports/daily_trade_review.py` L1209 and further dashboard files (P02-S161, corrected at check; none changes what the sizer receives); P03-S120: the "production" 0.05 for `risk.daily_loss_limit_pct` in `scripts/revert_temp_config.py` is A02 F-22 with Open Issues A02-01 (b), F-20 being the "TEMP" substring test (P03-S120, corrected at check); the three performance keys are also displayed by the dashboard (`ops_dashboard/backend/services/capacity.py` L272-274, `config_view.py` L822-831; P02-S161, corrected at check); check 7 uses `capital_drift_tolerance` alone, while `capital_drift_tolerance_pct` and `human_order_margin_tolerance` widen only G3's tolerance (`orders/order_reconciler.py` L4024, L3871-3880); P01-S159 (added at the P01 check) (no validator on `sr_detector.sl_buffer_pct`) and P01-S166 (added at the P01 check) (the strategy entry-window fields); P04-S143 (added at the P04 check) (the auditor's reads of the fund-manager default and its G2 leverage warning). Evidence: the statements and lines named. |
| P07 L438 (P07-S028) | (CONFIRMED in the P04 CHECK: a RESERVE row and then a RELEASE row with the reasons | (a RESERVE row and then a RELEASE row with the reasons |
| P07 L441 (P07-S028) | Evidence: P04-S120, P04-S127 and their CHECK verdicts. | Evidence: P04-S120, P04-S127; `signals/signal_processor.py` L1403, L2220, L2526. |
| P07 L452 (P07-S029) | (as CORRECTED in the P04 CHECK, the shared description fits U-01) | (as corrected at check: the shared description fits U-01) |
| P07 L454 (P07-S029) | lines as corrected in the P04 CHECK | lines as corrected at check |
| P07 L457-458 (P07-S029) | (P01 draft section 7 preface; P01 CHECK point (c), with its wording note on P01-S110), ... Evidence: the statements and CHECK files named; | (the P01 evidence file, section 7 preface; P01-S110), ... Evidence: the statements named; |
| P07 L515 (P07-S034) | as the P04 check of P04-S120 notes | A04 AUDIT L3575 |
| P07 L651; handoffs L197 (A02 F-20 row, last cell) | P03 draft and CHECK (S120 CORRECTED) | P03-S120 (corrected at check) |
| P07 L724 (P07-S036) | (P06-S127 (a), CONFIRMED in the P06 CHECK) | (P06-S127 (a)) |
| P07 L751 (P07-S038) | P03-S001 and its CHECK | P03-S001; RE13 at `config/system_config.yaml` L261, RE15 at `core/state_store.py` L614 |
| P07 L817 (Table 4.1, rulings verification row) | P03-S128 (and its CHECK note); A06 RS-12 | P03-S128; A06 RS-12 (the row already lists L705-744 and L822, which the note adds) |
| P07 L1210 (P07-S047) | `tests/unit/test_sr_v2_continue.py`, P06-S062 CHECK; `tests/conftest.py`, P06-S063 CHECK; | `tests/unit/test_sr_v2_continue.py` L109 (writes `_perf_weights`); `ops_dashboard/tests/conftest.py` L204 (a fixture holding the three performance keys); — this also corrects a wrong path: `tests/conftest.py` holds no such line; the fixture is `ops_dashboard/tests/conftest.py` L204 (re-read with `git grep` at the baseline). |
| P07 L1296-1298 (P07-S056, point 1) | twenty-five statements cited in the matrix are CORRECTED in their CHECK (...), so the assembled STUDY should carry the CHECK's text for them (...; P03-S088's file count, also CORRECTED in its CHECK, ...) | twenty-five statements cited in the matrix are corrected at check (...), and the STUDY carries their corrected text (...; P03-S088's file count, also corrected at check, ...) |
| P07 L1308 (P07-S056, point 6) | (6) A06-09 stays OPEN (D-44 P2), with the P01 CHECK's wording note on P01-S110's "agrees with" (P07-S029); | (6) A06-09 stays OPEN (D-44 P2) (P07-S029; P01-S110); |
| P05 L166 | P04-S030 as corrected by the P04 CHECK | P04-S030, corrected at check |
| P05 L277 (P05-S024) | the P04 CHECK corrects its line references | its schema line references are corrected at check |
| P05 L458 (P05-S040) | (P04-S062, CONFIRMED by the P04 CHECK's line-by-line trace; not re-proved here) | (P04-S062; not re-proved here) |
| P05 L461-462 (P05-S040) | (P04 CHECK precisions (iii) and (iv)) ... (P04 CHECK precision (i)) | (for example a DELIVERY entry of 10 at 2,500, topped up by 200.00 on a drift to 2,520 and filled there, leaves the replayed buckets 200.00 above `_total` once the carry is added, `capital/fund_manager.py` L1832-1837) ... (`main.py` L2814-2825 logs CRITICAL `capital_state_inconsistent`, closes the store and returns 3) |
| P05 L479 (P05-S041) | (P04-S123 and its CHECK note) | (P04-S123; P04-S101) |
| P05 L580 | (P04-S044; by the P04 CHECK's correction of P04-S104 (b), replayed records cause no per-strategy cap gap) | (P04-S044; replayed records cause no per-strategy cap gap, P04-S104, corrected at check, case (b)) |
| P05 L619 | (the P04 CHECK's note to P04-S066) | (`capital/invariant.py` L155-160, L232-233; for NaN the per-bucket guards, L2427-2443, do not fire) |
| P04 L408 (P04-S046) | P02-S120 (CHECK correction). | P02-S120 (corrected at check). |
| P06 L409 (section 3 preface) | (...; all confirmed in the P02 CHECK) | (P02-S061 to P02-S066, P02-S131, P02-S136, P02-S158, P02-S167) |
| P06 L534 (P06-S062) | FACT (P02-S136, confirmed in the P02 CHECK; restated from the allocator side) | FACT (P02-S136; restated from the allocator side) |
| P06 L968 | (P03-S134, confirmed in the P03 CHECK) | (P03-S134) |
| P06 L1068 (P06-S123) | P02-S062 with its CHECK note | P02-S062; P02-S136 (no performance weight reaches the sizer) |
| P03 L361 (P03-S035) | (as P02-S144, corrected by its CHECK, | (as P02-S144, corrected at check, |
| P03 L1122 (P03-S113) | (committed "shadow", P02 CHECK at P02-S150) | (committed "shadow", P02-S150, corrected at check) |

**1C. Process references (keep, as the A07 and A08 models do, or make uniform as proposed):**
- **Section intros** of the added statements: P01 L1107 "(CHECK section 3, O-01 to O-09)", P02 L1372, P03 L1476, P04 L1179, P05 L951, P06 L1112, P07 L1325. Proposed: "(O-01 to O-0n)".
- **Context-part notes:** P03 L17, P04 L36-37, P05 L35, P06 L26-27. Proposed for P04, and alike for the others: "Parts used for context: P01 and P02 as checked (their evidence files `A09_PRICE_DERIVATION_AND_PRICE_MATH_2026-12-01.md` and `A09_POSITION_SIZER_2026-12-01.md`). Cross-references name their statement IDs."
- **P07 L17 convention, now stale** (no "Pnn CHECK O-xx" reference remains). Proposed: '"(added at check, O-xx)" marks a statement added from omission O-xx of that part's check.'
- **P07 L39.** "with their CHECK verdicts, notes and omissions applied" → "with the checks' corrections and additions applied".
- **P07 L483-485** (the Table 3.1 preface) and the "CHECK" column heading (P07 L522, L605; handoffs L21, L35, L47, L75, L91, L102, L120, L143, L153):
  - Preface: '"CHECK" names any cited statement that its CHECK corrected (the CHECK governs) and any CHECK omission that adds to the item ("none CORRECTED": every cited part statement is CONFIRMED in its CHECK; ...' → '"Check" names any cited statement corrected at its part's check and any statement added at a check that adds to the item ("none CORRECTED": no cited part statement was corrected at check; ...'.
  - Heading: "CHECK" → "Check", as STUDY 13.2 and 13.3 already write it.
- **P07 L498 and L500 (P07-S032).** "25 of them CORRECTED in their CHECK" → "25 of them corrected at check"; "(found at check, P07 check of P07-S032)" → "(found at the P07 check)".

### Doubt 2 — CHECK confirming notes that hold supporting facts found nowhere else

**Finding.**
- **The script.** It extracted the file paths, line references and code names of all 124 notes attached to CONFIRMED verdicts and looked for them in the nine evidence files. Each note whose tokens were absent was then read.
- **Notes already carried elsewhere** (no action):
  - P01-S137, in P01-S035 (`_safe_tick`);
  - P02-S151, in P02-S161 as corrected;
  - P05-S005 and P05-S066, in P05-S093;
  - P05-S080, in P07's Table 1.7 text, L190;
  - P03-S107, in P03-S152;
  - P07-S003, in P02-S030.
- **Notes not worth carrying:** they are cosmetic (annotations omitted from quoted signatures; a `from __future__` import omitted from import lists; log-key and comment wording), or they point to the check's own omissions, which are added statements now.
- **The notes below hold supporting facts found nowhere else.** Proposed statement text follows. Claude decides whether to carry them, for example as a sentence beginning "Note carried from the P0n check:" in the statement named, in the A08 style of marking.

| # | CHECK note on | Proposed statement text (add to the statement named) | Bears on |
|---|---|---|---|
| 1 | P05-S020 | Note carried from the P05 check: the 09:15 test runs when the thread starts (`main.py` L997, L1004-1007), late in the boot (L4113), so a process that began before 09:15 but reaches L4113 after it skips the sync ("started after 09:15, skipping re-sync"). | STUDY 2 and 7.2 ("only after a start before 09:15"); A01 C22 facts. STUDY 7.2: replace "which returns at once on a holiday or when started at or after 09:15, so the sync runs only after a start before 09:15 (P05-S020)" with "which returns at once on a holiday or when the thread itself starts at or after 09:15 (it starts late in the boot), so the sync runs only when the boot reaches that thread before 09:15 (P05-S020)"; in STUDY 2, "only after a start before 09:15" with "only when the boot reaches the 09:15 thread before 09:15" |
| 2 | P05-S044 | Note carried from the P05 check: the 41 % example assumes that the broker blocks exactly the fund manager's margin; the G3 docstring itself records the broker's MIS margin as per instrument and marked to market (`orders/order_reconciler.py` L3739-3741), so the exact threshold is UNKNOWN / NOT ESTABLISHED as well. | STUDY 7.4, third bullet: after "if it does not, the boot passes" add "(the exact threshold is UNKNOWN / NOT ESTABLISHED: the broker's margin is per instrument and marked to market)" |
| 3 | P06-S008 | Note carried from the P06 check: through `load_all` a non-string never reaches `_parse_hhmm`: PyYAML resolves an unquoted `12:00` as the YAML 1.1 base-60 integer 720 (`requirements.txt` L6), and Pydantic does not convert an integer into a `str` field by default (`requirements.txt` L7; the class sets no `coerce_numbers_to_str`), so such a file fails the load (`ConfigSchemaError`, `core/config_loader.py` L2506-2514) instead of becoming 12:00. | STUDY 8.1: "a malformed cutoff silently becomes 12:00" → "a malformed cutoff string silently becomes 12:00, while an unquoted time fails the load"; AP-86 |
| 4 | P06-S101 | Note carried from the P06 check: fifteen committed strategy files end their own window at 15:00 and `config/strategies/pb01_breakout_retest.yaml` L73 ends it at 11:00; for a strategy whose own window closes earlier, the per-strategy check (`signals/signal_processor.py` L977) rejects its signals first from that time, so "rejected by the governor for the rest of the global window" holds for strategies whose own window ends at 15:00. | STUDY 8.6: "and a paused strategy's signals are rejected by it for the rest of the global window (P06-S101)" → "and a paused strategy's signals are rejected by it for the rest of the global window, or until its own window closes first (11:00 in `pb01_breakout_retest`) (P06-S101; P01-S166)" |
| 5 | P07-S019 | Note carried from the P07 check: of the ten strategies without pullback wait, `pb01_breakout_retest` is disabled (`enabled: false`, `config/strategies/pb01_breakout_retest.yaml` L30), so strategy control refuses it before the re-anchor; nine enabled strategies can reach it. | STUDY 3.4, last bullet: after "(P01-S093)" add "; one of the ten, `pb01_breakout_retest`, is disabled, so nine enabled strategies can reach the re-anchor (P07-S019)" |
| 6 | P06-S083, P06-S105 | Note carried from the P06 check: A03 H-49 records the ownership in its Owner field as "A09 or A18 (index question)" under the classification ISSUE; OPEN QUESTION is this part's label for that open point only. | STUDY 8.4, 13.5 and 14 (section 5 below) |
| 7 | P06-S039 | (line correction, not a note to carry) In P06-S039's evidence list, "L2029" → "L2030" and "L2388" → "L2389": `reservation_id = None` is at L890, L2030 and L2389; L2029 and L2388 are the `start_mono` lines (re-read at the baseline). | evidence accuracy |
| 8 | P05-S040 | Note carried from the P05 check: `main.py` L2823 logs `exc_info=True` without the exception's context, so on this route the anomaly list is not logged at all. | P05-S040's "This part adds"; AP-67 |
| 9 | P05-S067 | Note carried from the P05 check: CHECK5 and G3 both publish `source_module="order_reconciler"` (`orders/order_reconciler.py` L2569, L3915), so the handler cannot tell those two apart even by source; among the three escalating sources it applies one rule. | AP-77 |
| 10 | P05-S017 | Note carried from the P05 check: "counted once" assumes that the shared counter is not already at 2 from check-7 LOG_ONLY events, which would make a LOG_ONLY 09:15 event SOFT_ESCALATED (P05-S071). | AP-64, AP-76; A01 C22 facts |
| 11 | P05-S003, P05-S049 | Note carried from the P05 check: an uncaught exception leaves `_main_locked` through `main()`'s `finally` (`main.py` L2187-2190) to the module handlers: a `TradingSystemError` exits 1 (L4288-4290), any other exception 2 (L4291-4293). | STUDY 7.4, last bullet; AP-78 |
| 12 | P06-S024 | Note carried from the P06 check: both financial close writers set `gross_pnl` to `net_pnl` when no gross is passed ("a zero-cost close", `core/state_store.py` L1846-1850, L1857, L2454-2457); the reconciler's manual-close call passes `gross_pnl = pnl_delta + charges` (`orders/order_reconciler.py` L1396). | A07-06 groundwork (8.5: gross against net); AP-85, AP-90 |
| 13 | P04-S102 | Note carried from the P04 check: for A03 P-11 point (4), the record stays held in the running process only when the step between the CANCELLED commit and the release fails by an exception (for example in the lookup at `orders/eod_squareoff.py` L908, caught at L937-940); after a process stop the restart rebuilds memory at once. | AP-52; A03 P-11 |
| 14 | P04-S034 | Note carried from the P04 check: `get_live_reservations` (L1543-1560) and `today_realized_pnl_carryover` (L1938-1965; by design, docstring L1953-1954) also skip the initialisation guard. | AP-61 |
| 15 | P04-S009 | Note carried from the P04 check: the `main.py` comment at L2692 ("While force_intraday_only=true (current state)") is stale against the committed file (HISTORICAL; A01's file). | 12.3 (an intent source against the committed value) |
| 16 | P04-S080 | Note carried from the P04 check: with the buffer, the original COVER_ORDER RESERVE row holds 1,050.00, so the restored commit at the same price has an excess of 1,050.00 − 1,200.00 = −150.00, which reaches the per-bucket guard if the bucket has less than about 149.00 of slack (P04-S072's mechanism). | AP-48 |
| 17 | P02-S037 | Note carried from the P02 check: on the retest path the bad-structure reject runs before sizing (`signals/signal_processor.py` L2446-2452), so a wrong-side stop cannot reach the sizer there. | STUDY 4.2, second bullet |
| 18 | P02-S139 (optional) | Note carried from the P02 check: the default tier route is the one in force at the committed files, since `v3_hardgate_mode` is "shadow" (`config/scoring_weights.yaml` L39; `screening/secondary_screener.py` L96, L202, L310: only "enforce" changes the live tier). | STUDY 4.5 (the tier from the screener) |
| 19 | P07-S059's dropped pointer "P02 CHECK on P02-S007" | none needed: the P02 check's note on P02-S007 (the three call sites pass seven positional arguments and `perf_weight`, so `entry_offset_pct` keeps 0.0) is P02-S149 and P07-S059 itself | — |

### Doubt 3 — changes after the deployment rest on one record

**Finding: CONFIRMED that STUDY 1.4, 1.8 and INV-S10 rest on the approved A06 RECONCILED TOPIC RECORD, lines 23 to 27.**
Their wording matches that record. They are correctly labelled HISTORICAL (record) for the deployment and the processor
changes, and UNKNOWN for the A09 files (A09-U-34).

A second approved record narrows the UNKNOWN, and the STUDY does not cite it. The Source Inventory, row "Changes after
the last recorded deployment", states: "FACT: the 33 commits after `686df1c` (32 after `7d4970a`) ... change 52 files ...
`signals/`, `orders/` and `config/` 2 each, and ... `capital/` ... 1 each". The approved A04 STUDY (L56) names
`orders/mis_autosquareoff.py` (commit `1955ae1`, 10-Sep-2026) as changed after `7d4970a`. So at most one of the eight
`capital/` A09 files changed, possibly none if the one `capital/` file is `capital/kill_switch.py`. Likewise at most one
other `orders/` file changed, which may or may not be `orders/price_math.py`. No record names which.

CORRECTED (minor, completeness). In STUDY 1.8, after the first HISTORICAL sentence, insert:
> FACT (record; Source Inventory, row "Changes after the last recorded deployment"): the 32 commits after `7d4970a`
> change 52 files, one of them under `capital/` and two under `orders/`; the approved A04 STUDY names
> `orders/mis_autosquareoff.py` (commit `1955ae1`, 10-Sep-2026) as changed after `7d4970a`. Which `capital/` file changed
> (an A09 file or `capital/kill_switch.py`) and which the second `orders/` file is are not named in the records.

Then replace "UNKNOWN / NOT ESTABLISHED: whether any of the nine A09 files changed after `7d4970a`" with "UNKNOWN / NOT
ESTABLISHED: whether any of the nine A09 files changed after `7d4970a` (at most one `capital/` file and one `orders/`
file besides `orders/mis_autosquareoff.py` can have)". Add "Source Inventory (changes after the last recorded
deployment); A04 STUDY L56" to INV-S10's sources and to A09-U-34's "Statements" cell. Settling it still needs a clone with
the history; no endpoint was contacted.

### Doubt 4 — the direction was not available to the assembly

**Finding.** The direction (Revision 3) is now in `tools/` and was checked. STUDY 1.9 must be replaced: section 1, the
1.9 correction, gives the full table.
- **Answered:** every requirement of the direction's sections 3, 5 and 6 is answered or pointed to in the STUDY.
- **Not named:** XS-17 (with IC-011), A08-14, A06 TG10, the EOD11 source behind A03 P-28, and the fact that nothing passes from the metrics script to A09 code. Additions are proposed at 8.5 (8-2), 13.5 (13-3) and 16 (16-1 to 16-3), and doubt 3 adds the record on changes after the deployment.
- **Conflicts:** the direction's section 4 rule on post-baseline changes is met (1.4, 1.8). No requirement of the direction conflicts with D-44. Where D-44 decided a focused question (P1, P2, P3, P4), the STUDY follows D-44.

### Doubt 5 — the times and wording of section 1.5

**Finding: CONFIRMED** (section 1, STUDY 1.5). Every pair time is supported by the parts' headers or progress logs. In
particular P06's draft header gives 14:23, P04's header 13:08, and P07's draft header 15:30, with its check ending at
16:25. Each check started only after both drafts of its pair were complete. The models-and-effort sentence repeats
D-44's wording, and the parts do not record the models.

### Doubt 6 — omission references missed by the first mapping

**Finding: CONFIRMED.**
- **Re-scan:** a full-text re-scan of the STUDY and all nine evidence files finds no remaining "Pnn CHECK O-0k" reference. The "O-0" strings that remain are in the section intros and revision histories (provenance) and in P07's now stale convention line, L17 (doubt 1, 1C). Both fixes the assembler made are correct by content: P03-S040 points to P02-S192, and P07-S016 to P01-S166.
- **Mapping:** every rewritten reference follows the rule "last written + k", and its target was checked by content (section 2.4).
- **One omission in a revision history:** the P03 file's revision history does not list the O-03 mapping (P03-S016 to P02-S191). The correction is in section 2.6.

### Doubt 7 — two mistakes in the assembly progress log

**Finding: CONFIRMED.** The log's line for section 15 says U-01 to U-33; the STUDY holds A09-U-01 to U-34, and the next
line corrects it. The line for the doubt-6 fix names P03-S112; the fix is in P03-S040, and the line of 17:31 corrects it.
The log is a working file, not kept (D-17), and needs nothing more.

### Doubts 8 to 10 (outside the brief's 1 to 7; findings for Claude)

- **Doubt 8 (A09-Q-14 against A02 K-09).** A02 K-09 is an ISSUE recorded with "Rama: not needed". Its treatment is A02's batch T5, group G1, "settings that govern nothing", in the Audit Findings Register, decided. No A02 or Open Issues entry put the intent of performance weighting to Rama, so Q-14 repeats no question. Its parenthesis should state this (section 1, correction 16-4).
- **Doubt 9 (editorial choices):**
  - the IDs A09-AP, A09-U and A09-Q are unique and complete;
  - the mapping in section 15 of the facts added at check fits, with correction 15-1;
  - the question set is neutral, with corrections 16-2 and 16-3;
  - section 2 is faithful, with corrections 2-1 to 2-5;
  - citing the method and count statements only in 1.5 is sound (section 3.1).
- **Doubt 10 (Rama's assembly decision).** The Decision Register at `a4a2c12` ends at D-44 and does not record it. STUDY 1.5's "to be recorded at the next register commit" is accurate as of now. Claude should confirm that it is recorded before the STUDY is committed, and then cite the decision ID in 1.5.

## 5. Labels and records

### 5.1 No MATCH or ISSUE classification in the STUDY

CONFIRMED. "MATCH" and "ISSUE" occur 0 times in the STUDY, and "KNOWN DEFECT" occurs once, in 1.7's statement that it is
not used. In the evidence files these words occur only:
- in the label lists and conventions ("no ISSUE, MATCH or KNOWN DEFECT");
- in quotations of earlier records' own classifications, each cited unchanged. Examples: A03 P-22 "MATCH" in P03-S151; A03 R-12 "ISSUE (latent)" in P06-S107.

No A09 finding is classified.

### 5.2 FACT, INTERPRETATION, HISTORICAL, UNKNOWN and OPEN QUESTION kept

CONFIRMED, with four label corrections (section 1: 3-2, 8-1, 10-2, 10-3).
- **The four corrections.** In each, a STUDY clause labelled FACT rests on a part statement or clause labelled INTERPRETATION: P01-S017, P06-S059, P07-S019 and P05-S006/P05-S093. The corrections restore STUDY 1.7's own rule.
- **Other flags of the label script:**
  - FACT clauses that cite a range containing an INTERPRETATION statement they do not rest on;
  - HISTORICAL used for a docstring that a part labels FACT ("the docstring says ...": P03-S008, P06-S063), which follows 1.7's definition;
  - INTERPRETATION used where the part's corrected text itself carries an INTERPRETATION clause (P02-S120, P03-S011, P03-S016).

  None of these changes a fact.
- **Evidence-side labels.** Five labels differ from the drafts only by the removal of "for the lead (to place)" (section 2.4).

### 5.3 Production values UNKNOWN / NOT ESTABLISHED

CONFIRMED. Every committed value is stated as FACT about the file. Every production value, every runtime occurrence and
the production commit are UNKNOWN / NOT ESTABLISHED:
- the general statements: 1.6, 9, 15.2;
- the per-section closing sentences: 3.9, 4.6, 5.8, 6.8, 7.7, 8.6.

A scan for "production", "fired", "occurred", "happened" and "traded" finds no runtime claim outside an UNKNOWN row, a
"whether" clause or a HISTORICAL quotation. Legacy runtime claims are HISTORICAL (1.6; 12.1): "20 of 20", "three real
CNC entries", "0 ever", "Fired live".

### 5.4 D-44 P1 to P5 respected

CONFIRMED, with one recommendation on the evidence side:
- **P1.** The STUDY studies the A09 decision content in A06's processor and leaves A06 the orchestration, routing, statuses, in-flight counter, throttle, kill-switch and shutdown checks and which branch calls `release()` (marked "A06's routing" throughout: 3.3, 4.3, 5.5, 5.7, 14). The PLACEMENT_FAILED point is stated once, left open between A06 and A09, and put as a neutral question (Q-04).
- **P2.** STUDY 3.7, 13.3 and 14 record the effects behind T-07, T-12 and A02-03 as A09-side facts, never as a confirmation, and A06-09 stays OPEN.
  - **Recommendation (minor, evidence wording; the P01 check's point (c) proposed it as "a neutral pointer").** P01-S110 in the P01 evidence file still says "This agrees with A02 T-07's own INTERPRETATION". In P01-S110 replace "This agrees with A02 T-07's own INTERPRETATION that "at the baseline file values it may never act", and is recorded as an A09-side code reading only (D-44 P2)." with "A02 T-07's own INTERPRETATION, unchanged, says that "at the baseline file values it may never act"; this statement is an A09-side code reading only, not a confirmation of T-07 (D-44 P2)."
  - The change is wording only, with no change of fact or label. It also lets the CHECK references of doubt 1 (A06-09 rows; handoffs L151) be dropped.
- **P3.** The governor class is studied (8.1). The builder and its call site are A01's (8.2, 14). The owner cells of A01 W-23, A01 S-53 and A04 CS-31 stay as written, and IC-011 is not closed (13.5). Correction 13-3 adds XS-17.
- **P4.** The STUDY covers A09's side only: the shared margin and `clamp_exit_into_band` (3.1). A07's pre-fill rule and A10's post-fill use are interfaces. RP-09 and A07-SP-167 keep their A07 records (13.5), and RP-09 is not asked (16).
- **P5.** Every A09-owned function is studied fully, including the `FundManager` methods called only from other topics' files (6.3 to 6.7). The callers' sequencing is marked as the callers' topic's ("A10's sequencing", "A12's", "A01's sequencing").

### 5.5 No earlier record's ID, owner, classification, treatment or status changed

CONFIRMED, with one wording clarification.
- **The inherited tables.** The 76 owner-row items and the 22 entries are copied unchanged from P07's checked matrix (13.2 and 13.3 identical to Tables 3.1 and 3.2).
- **The statuses keep their records' wording:**
  - A06-08 decided by Rama (D-38);
  - A06-09, A01-12, A04-20 and A05-55 OPEN;
  - A07-06 an OPEN QUESTION, not a defect;
  - A08-29 not answered;
  - A07-33 cited only;
  - A07 SL-09 a records observation;
  - IC-011 not closed.
- **The section 13.5 records observation on A03 H-10** is labelled "no change to A03".
- **Clarification (minor).** A03 H-49 is classified ISSUE with the Owner field "A09 or A18 (index question)" (A03 AUDIT L1017 onward; "Result and classification: ISSUE"). The STUDY's "OPEN QUESTION (A03 H-49, unchanged; ...)" labels the open ownership point, as the direction's section 3 does, but it can be read as a classification of H-49. The P06 check made the same observation (doubt 2, item 6).
  - 8.4. Old: "OPEN QUESTION (A03 H-49, unchanged; for Rama, not decided here):". New: "OPEN QUESTION (the ownership point of A03 H-49, which stays an ISSUE with the Owner field "A09 or A18 (index question)", unchanged; for Rama, not decided here):".
  - 13.5, last bullet. Old: "OPEN QUESTION (A03 H-49, unchanged):". New: "OPEN QUESTION (the ownership point of A03 H-49, whose ISSUE classification and Owner field are unchanged):".

## 6. Identifiers

CONFIRMED: none.
- **The scanner.** `python3 -I tools/scan_identifiers.py ASSEMBLY/` printed "SCANNED 13 files; FINDINGS 0" (exit 0). The files are the STUDY, the nine evidence files, ASSEMBLY_NOTES, PROGRESS_LOG and this check.
- **Extra greps** over the STUDY and the evidence files, for the GitHub owner handle, `github.com`, `/home/`, an "@" outside code, the account-code pattern and the VM address, found only:
  - the generic `/tmp` method notes in P07's conventions and P07-S057 (no machine path);
  - Python decorators;
  - "@" inside quoted legacy prices.
- **Security handling:** no credential file was opened; credential variables do not occur; the legacy `AGENTS.md` is read as a document only (P07-S041). The STUDY's 1.10 handling is CONFIRMED.

## 7. Residual doubts for Claude

1. **STUDY 1.9.** The replacement table maps the direction's sections 3, 5 and 6 item by item, on the A08 1.9 form. It is long. Claude may shorten it, provided every requirement of those sections stays answered or pointed to.
2. **Doubt 1, group 1C.** Whether to keep the process provenance (section intros, context-part notes, the "Check" column) as A07 and A08 did, or make it uniform as proposed. Groups 1A and 1B should change, because their content is not in the evidence files.
3. **Doubt 2.** Which of the 18 notes to carry, and in what form; "Note carried from the P0n check:" is proposed by analogy with A08's "(added in the check)". Items 1 to 5 also change STUDY sentences (2, 3.4, 7.2, 7.4, 8.1, 8.6). Item 7 is a plain line correction in P06-S039: the P06 check noted it, but it was carried uncorrected because the statement was CONFIRMED.
4. **P01-S110 (section 5.4).** Rewording a CONFIRMED statement in the evidence is outside the assembly rule ("confirmed statements are not reworded"), but it serves D-44 P2, and the P01 check proposed it. If applied, list it in the P01 file's revision history.
5. **A new factual error found at this check, not by a part check: P07-S047.** It names `tests/conftest.py` for the performance-key fixture. `git grep` at the baseline finds the three keys only in `ops_dashboard/tests/conftest.py` L204 (as the P06 check's note on P06-S063 says), and `tests/conftest.py` holds no such line. The correction is in doubt 1, 1B. Whether `ops_dashboard/tests/conftest.py` belongs to P07-S046's 90 test files was not checked.
6. **Changes after the deployment (doubt 3).** The Source Inventory narrows A09-U-34 to at most one `capital/` file and one further `orders/` file. Settling it needs a clone with the history, which this fieldwork does not have. D-21 asks each topic to note the changes "topic by topic", so the AUDIT, or a later read of a full clone, may need to say which `capital/` file changed.
7. **Not re-derived here:**
   - INV-S01's Git blob values and file modes, since git object commands were not used under the brief's read-only tools; the bytes and SHA-256 were re-derived instead;
   - P07 Table 4.1's per-row hit counts, which the P07 check also left as stated;
   - the EOD11 line range: the A03 AUDIT cites `docs/locked_decisions.yaml` L1530 to L1543 and P07-S041's table L1542-1552. Correction 16-3 cites no lines, but any later citation should be checked.
8. **Rama's assembly decision of 01-Dec-2026** is not in the Decision Register at `a4a2c12` (doubt 10). STUDY 1.5 should cite its ID once it is recorded.
9. **The evidence files' Status line** says "not yet checked by the assembly checker or by Claude". Claude may update it after the independent check.
10. **Totals of this check** (STUDY 904 lines, about 230 units read):
    - **NOT SUPPORTED:** 0.
    - **CORRECTED, substantive:** 1, STUDY 1.9 against the direction.
    - **CORRECTED, minor, in section 1:** 28 (2-1 to 2-5; 3-1, 3-2; 6-1; 7-1; 8-1, 8-2; 10-1 to 10-3; 11-1 to 11-3; 13-1 to 13-3; 14-1; 15-1, 15-2; 16-1 to 16-4; 17-1).
    - **Proposed further STUDY changes:** the 1.8 insertion (doubt 3); the two H-49 wordings (5.5); the five STUDY wordings of doubt 2, items 1 to 5; the five U-row pointers (3.4).
    - **Evidence corrections:**
      - P01-S156's "P02-S321";
      - the P03 revision history;
      - P07-S047's path;
      - P06-S039's lines;
      - the P01-S110 wording (recommended);
      - the replacements for the CHECK-note references of doubt 1, 1B;
      - the optional notes of doubt 2.
    - **Everything else** is CONFIRMED.
