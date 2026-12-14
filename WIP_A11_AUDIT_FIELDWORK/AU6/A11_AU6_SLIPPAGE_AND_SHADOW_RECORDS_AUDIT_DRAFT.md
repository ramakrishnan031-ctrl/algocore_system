# A11 AUDIT — PART AU6 — SLIPPAGE AND SHADOW RECORDS — WRITER'S DRAFT

- Part: AU6 (slippage recorder and shadow tracker; STUDY part P6, STUDY section 8)
- Round: AUDIT Round 5 (run 10 of 16)
- Legacy baseline: trading-system-prod-snapshot at 970aabf (970aabf3c78d777d9d34549e021f7c8e756c7bdb), static reading only
- Project records: algocore_system main at 5537631 (5537631d1fcfc732617cc02c9da02064518fbf51), read only
- Record prefix: SH. Started 14-Dec-2026 17:49 IST.
- Status of this draft: writer's draft for Claude; decides nothing for the project.

## 1. Scope, method and intent-source search record

### 1.1 Clone checks, inputs read, code read and searches run

Clone and pin checks at start (14-Dec-2026 17:48 IST; also in AU6/START_LOG.md, 24 lines, all MATCH):

| Check | Result |
|---|---|
| SHA-256 of the 8 fieldwork files and 11 algocore files pinned in the run prompt | 19 of 19 MATCH |
| (i) algocore_system HEAD | 5537631d1fcfc732617cc02c9da02064518fbf51, MATCH |
| (ii) algocore_system `git --no-optional-locks status --short` | nothing, MATCH |
| (iii) legacy clone HEAD | 970aabf3c78d777d9d34549e021f7c8e756c7bdb, MATCH |
| (iv) legacy clone `git --no-optional-locks status --short` | nothing, MATCH |
| (v) legacy clone write-bit find | no output, MATCH |

Clone checks at end: see the end of this sub-section (added at the close of the run).

Inputs read (all read only): briefs/BRIEF_AUDIT_COMMON.md and briefs/BRIEF_AU6.md in full; the investigation direction, the plan checkpoint REV1 and the allocation manifest REV2 (the AU6 parts and the general rules); inputs/allocation/AU6_ALLOCATION.txt in full; tools/backup_wip_audit.sh and tools/scan_identifiers.py (read, never edited); the A11 STUDY lines 1-147 and 517-1020 (sections 8, 10 to 19.3 and 20 as they bear on P6); the P6 evidence file A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md in full (L1-1735, 146 statements); the prior-topic hand-off entries for L1-010, L1-017, L1-018, L1-019, L1-021, L1-025, L1-027, L1-038, L1-048, L1-056, L1-057, L1-069, L1-070, L1-082 and R-02, R-04, R-22, R-25, R-34, R-38; the source-file inventory rows E-078 to E-108; the Decision Register entries D-54 (full), D-52, D-53, D-07, D-42, D-44 and D-48 to D-51 (the parts on audit method and access).

Code read at 970aabf (static, `cat -n`, `sed -n` or `git grep` with the four D-07 exclusions): orders/slippage_recorder.py L1-299 in full; orders/shadow_tracker.py L1-896 in full; the call sites and contracts listed at each record (main.py, core/events.py, core/state_store.py, core/schema.sql, config/system.yaml, config/loader.py, broker/order_monitor.py, broker/zerodha_adapter.py, data/live_feed.py, orders/order_placer.py, orders/eod_squareoff.py, orders/signal_processor.py, config/expected_managers.yaml, core/effect_telemetry.py, scripts/reconstruct_excursions.py, the tests named at each record). (IN PROGRESS: completed list and searches below.)

## 2. Disposition of every allocated item

STATUS: IN PROGRESS

## 3. ISSUE and UNKNOWN records

STATUS: IN PROGRESS

## 4. MATCH records

STATUS: IN PROGRESS

## 5. Handoffs to other topics

STATUS: IN PROGRESS

## 6. Totals

STATUS: IN PROGRESS

## 7. Could not establish

STATUS: IN PROGRESS

## 8. Draft questions about intent for Rama (NOT asked)

STATUS: IN PROGRESS

## 9. Intent sources cited

STATUS: IN PROGRESS

## 10. Records depending on P7-S129, P7-S130 or P7-S132

STATUS: IN PROGRESS

## 11. Records observations (not counted)

STATUS: IN PROGRESS

## 12. Scope notes and open points for Claude

STATUS: IN PROGRESS
