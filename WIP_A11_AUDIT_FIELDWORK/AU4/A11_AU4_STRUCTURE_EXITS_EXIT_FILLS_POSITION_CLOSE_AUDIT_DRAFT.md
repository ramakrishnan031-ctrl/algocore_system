# A11 AUDIT — PART AU4: STRUCTURE EXITS, EXIT FILLS AND POSITION CLOSE (writer's draft)

- Topic: Phase 1 topic A11 (position management, protection and trade exits), AUDIT Round 3, part AU4 (writer).
- Baseline: legacy clone trading-system-prod-snapshot at 970aabf3c78d777d9d34549e021f7c8e756c7bdb (970aabf);
  project records algocore_system at 5537631d1fcfc732617cc02c9da02064518fbf51 (5537631), read-only.
- STUDY part audited: P4 (STUDY section 6; evidence file A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md).
- Record prefix: XF. Draft created: 14-Dec-2026 12:48 IST. This draft decides nothing for the project; points for Claude are in section 12.

## 1. Scope, method and intent-source search record
STATUS: IN PROGRESS, continues at 1.1 (code read; searches run)

### 1.1 Clone checks, inputs read, code read, searches run

Clone checks at start (14-Dec-2026 12:47 IST; full lines in AU4/START_LOG.md):
- (i) algocore_system HEAD 5537631d1fcfc732617cc02c9da02064518fbf51: MATCH.
- (ii) algocore_system `git --no-optional-locks status --short`: empty: MATCH.
- (iii) legacy clone HEAD 970aabf3c78d777d9d34549e021f7c8e756c7bdb: MATCH.
- (iv) legacy clone `git --no-optional-locks status --short`: empty: MATCH.
- (v) legacy clone `find ... ! -type l -perm /222 -print -quit`: no output (no write bit): MATCH.
- The 19 pinned files (two briefs, three inputs, the AU4 slice, the two tools, the STUDY, its nine evidence files and
  the Decision Register): SHA-256 MATCH for each. Tool pins re-checked on resume at 14-Dec-2026 12:52 IST: MATCH.

Clone checks at end: see the end of this sub-section (written at completion).

Inputs and records read (in this order):
- briefs/BRIEF_AUDIT_COMMON.md and briefs/BRIEF_AU4.md, in full.
- inputs/A11_AUDIT_INVESTIGATION_DIRECTION_FOR_CLAUDE_2026-12-13.txt, A11_AUDIT_PLAN_CHECKPOINT_REV1_FOR_CHATGPT_2026-12-13.txt,
  A11_AUDIT_ALLOCATION_MANIFEST_REV2_2026-12-13.txt, in full; inputs/allocation/AU4_ALLOCATION.txt, in full (142 lines:
  A 44, B 36, C 0, D 1, E 19, F 8, G 15, H 2).
- STUDY A11_STUDY_2026-12-12.md: sections 1 and 2, section 6 (6.1 to 6.14) in full, sections 10 to 17 where they name
  P4, section 18.5 (P4 AP-01 to AP-44) in full, section 19 and the evidence index.
- Evidence file evidence/A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md in full: P4-S001 to P4-S193 and
  P4-M01 to P4-M03 (196 statements).
- Evidence file A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md (EV-HO): the entries of the 36 primary inherited items and the
  11 added-side items of the AU4 slice (owner, classification, status, treatment, A11 receiving-side question).
- Evidence file A11_SOURCE_FILE_INVENTORY_2026-12-12.md (EV-INV): rows FH-02 to FH-04 and FH-30 to FH-37.
- Decision Register: D-54, D-53, D-52, D-50, D-49, D-48 in full; D-44, D-42, D-07 (decision text).
- The approved A10 AUDIT: sections 1.6 and 1.7 and one part's 5.1 to 5.3 (record form precedent only).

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
