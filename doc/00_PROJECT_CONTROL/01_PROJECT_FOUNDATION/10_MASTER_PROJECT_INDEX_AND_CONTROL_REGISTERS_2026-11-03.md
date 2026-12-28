# 10 — Master Project Index & Control Registers

**Status:** APPROVED — Revision 7, approved by Rama on 2026-12-28 (Decision Register, D-82)
**Date:** 2026-11-03
**Revision history:** Consolidated baseline draft, 2026-11-03. Revision 1, 2026-11-03: Rama's clarifications of 03-Nov-2026, ChatGPT's revision instruction of 03-Nov-2026 and Claude's review (Revision 1); changes are listed in the Revision 1 report. Revision 2, 2026-11-03: the audit rule widened to the entire system, every area and flow, not only configuration settings (Rama, 03-Nov-2026); changes are listed in the Revision 2 report. Revision 3, 2026-11-04: section 5 names the Decision Register's folder; section 8 states where the one authoritative Source Inventory is kept; section 11 adds a status column and closes OI-01 and OI-05 (Decision Register, D-01, D-03 and D-04). Revision 5, 2026-11-04: section 1 distinguishes the Master Project Index from the Master System Investigation Index and gives the index's minimum content (D-16); section 2 gives the folders and the Decision Register's file name; sections 3 and 4 add Rama's approval of each topic document (D-11); section 5 states how evidence that is not kept as a file is recorded (D-17); sections 6, 8 and 9 keep the Open Issues Register apart from the open items table, limit the Source Inventory to admitted sources and record register governance (D-12 and D-13); section 10 names both indexes; section 11 closes OI-02 and OI-03, and the new OI-08 to OI-10 (D-12, D-13, D-16 and D-17); changes are listed in the Revision 5 report. This document did not change in Revision 4. Carried forward (Document 05, section 10; Rama, 04-Nov-2026): the labels "Suggested fields:" in section 3 and "Proposed sequence:" in section 4 are corrected in the revision that settles OI-04 and OI-07, before Phase 1. Revision 6, 2026-11-04: sections 3 and 4 drop the labels "Suggested" and "Proposed" carried forward from Revision 5; section 3 names the topic document types (Decision Register, D-25); section 4 refers to the closure rule (D-24); section 11 closes OI-04 and OI-07 (D-24 and D-25); changes are listed in the Revision 6 report. Revision 7, 2026-12-28: the new section 12 defines the Synthesis Completion Register for S1 to S5, apart from the Topic Completion Register (Decision Register, D-82); the heading of section 11 names the revision, and no open item changes; changes are listed in the Revision 7 report.

## 1. Purpose

Provide a central navigation and tracking point for the project.

The Master Project Index (this document) identifies the authoritative documents and registers, and tracks the investigation topics' progress, the decisions and the outstanding items.

The Master System Investigation Index is a separate record: the Pre-Phase deliverable that lists the Phase 1 topics (Document 02, section 2), kept in `doc/01_PRE_PHASE/04_MASTER_SYSTEM_INVESTIGATION_INDEX/` (Document 07, section 3). Where Document 01, section 5 speaks of "the Master Index", it means the Master System Investigation Index, not this document. This document tracks the topics' completion (section 3) and keeps no second list of topics. ChatGPT proposes the index's content, Claude keeps the file, and Rama approves it at the Pre-Phase → Phase 1 gate (Document 05, section 11.1).

Minimum content (Decision Register, D-16): for each Phase 1 topic, the Master System Investigation Index gives its scope, the components and paths it covers, the coverage items of Document 08, section 3 that it serves, its dependencies and its order.

## 2. Master document index

| ID | Document | File |
|---|---|---|
| 01 | Project Foundation & Scope | `01_PROJECT_FOUNDATION_AND_SCOPE_2026-11-03.md` |
| 02 | Project Phases & Master Workflow | `02_PROJECT_PHASES_AND_MASTER_WORKFLOW_2026-11-03.md` |
| 03 | AI Roles, Responsibilities & Operating Instructions | `03_AI_ROLES_RESPONSIBILITIES_AND_OPERATING_INSTRUCTIONS_2026-11-03.md` |
| 04 | Topic Investigation Workflow & AI Continuity Protocol | `04_TOPIC_INVESTIGATION_WORKFLOW_AND_AI_CONTINUITY_PROTOCOL_2026-11-03.md` |
| 05 | Project Governance & Decision Control | `05_PROJECT_GOVERNANCE_AND_DECISION_CONTROL_2026-11-03.md` |
| 06 | Technical Environment, Tools & Research Sources | `06_TECHNICAL_ENVIRONMENT_TOOLS_AND_RESEARCH_SOURCES_2026-11-03.md` |
| 07 | Repository, Documentation & Record Management | `07_REPOSITORY_DOCUMENTATION_AND_RECORD_MANAGEMENT_2026-11-03.md` |
| 08 | Legacy Study & Audit Methodology | `08_LEGACY_STUDY_AND_AUDIT_METHODOLOGY_2026-11-03.md` |
| 09 | New-System Design & Development Phase Framework | `09_NEW_SYSTEM_DESIGN_AND_DEVELOPMENT_FRAMEWORK_2026-11-03.md` |
| 10 | Master Project Index & Control Registers | `10_MASTER_PROJECT_INDEX_AND_CONTROL_REGISTERS_2026-11-03.md` |

The ten documents are kept in `doc/00_PROJECT_CONTROL/01_PROJECT_FOUNDATION/`. The registers are kept in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`, the Decision Register in `DECISION_REGISTER_2026-11-04.md`; the open items table is section 11 of this document (Document 07, section 3).

Legacy technical manuals, including the existing technical records of Document 08, section 9, are kept separately under Phase 1.

## 3. Topic completion register

Fields:

| Field | Purpose |
|---|---|
| Topic ID | Unique topic reference |
| Topic name | Investigation subject |
| Scope | Agreed boundaries |
| Phase | Current phase |
| Status | Current workflow stage |
| STUDY | The topic's STUDY (Document 07, section 5) |
| AUDIT | The topic's AUDIT |
| RECONCILED TOPIC RECORD | The topic's authoritative topic document |
| Issues raised with Rama | Count and date of discussion (Document 04, section 5.5) |
| Open issues | Outstanding questions, and issues left OPEN |
| Reviewer | Review responsibility |
| Approval | Rama's approval or rejection of the topic document and package, with its date (Document 07, section 6) |
| Publication reference | Repository path/commit |
| Closure date | Verified closure date |

## 4. Topic workflow statuses

Sequence:

IN PROGRESS → UNDER REVIEW → RECONCILED → APPROVED BY RAMA → PUSH VERIFIED → CLOSED

These are topic statuses, not document statuses.

A topic can close with unresolved issues only under the conditions of Document 05, section 11.2 (Decision Register, D-24). Unresolved issues stay visible in every case (Document 05, section 11.3).

## 5. Decision register

Record:
- Decision ID.
- Date.
- Subject.
- Exact decision.
- Rationale.
- Evidence.
- Rama approval.
- Affected documents.
- Status.

The Decision Register is kept in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/` (Document 07, section 3). It uses exactly these nine fields, which Document 05, section 4 also uses.

Evidence names each source. Where a source is not kept as a file in the repository (Document 07, section 3), the entry itself states what decides it, and quotes Rama's words where they are the decision.

## 6. Open Issues Register

This register holds the issues of Phase 1 topics. It is separate from the open items table of section 11, which holds the foundation's open items.

Record:
- Issue ID.
- Topic.
- Question or discrepancy.
- Evidence.
- Impact.
- Owner.
- Raised with Rama (date).
- Next action.
- Status.
- Resolution.

## 7. Audit Findings Register

Record:
- Finding ID.
- Topic.
- Component.
- Area and flow.
- Finding description.
- Issue category (Document 04, section 5.3).
- Intended behaviour and its source (file, key or passage, line; or Rama's statement and its date).
- Code path (file, function or class, lines, commit).
- Actual behaviour and effective value.
- Evidence.
- Classification.
- Severity or impact where established.
- Raised with Rama (date).
- Agreed treatment (Phase 2 input), or OPEN.
- Status.

## 8. Source inventory

Maintain a source inventory containing:
- Filename.
- Repository or upload location.
- Commit, for repository sources.
- Source type (surviving external runtime evidence is listed with the source type "external evidence" and its origin; Document 06, section 4.2).
- Relevant topic.
- Evidence status.
- Inspection status.
- Related document.

There is one authoritative Source Inventory, kept with the registers in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/` (Document 07, section 3; Decision Register, D-03). Pre-Phase populates and reviews it (Document 02, section 2). `doc/01_PRE_PHASE/01_SOURCE_INVENTORY/` holds only non-authoritative working notes. Only admitted sources are listed; ignored repositories are not inventoried (Document 06, section 3; Decision Register, D-12).

## 9. Register governance

Who maintains, reviews and decides each register, and when each is updated, including the Master System Investigation Index and the open items table of section 11, is set in Document 05, section 11.1 (Decision Register, D-13).

## 10. Continuity rule

Before opening any new topic, both ChatGPT and Claude must review Document 04, the Master System Investigation Index and the current status in this Master Project Index.

This Master Project Index, the Master System Investigation Index and the approved project records are the authoritative source for project continuity—not conversational memory. Their current versions are those in algocore_system, branch main (Document 07, section 2).

## 11. Open items at Revision 7

| Ref | Open item | Where | Decides | Status |
|---|---|---|---|---|
| OI-01 | Who creates algocore_system, and its first folder layout, including where the existing technical records go | 06 §3 and §6; 07 §2 and §3; 08 §9 | Rama | CLOSED, 2026-11-04 (Decision Register, D-01): Rama created algocore_system and approved the `doc/` folder layout, in which the files are staged |
| OI-02 | The earlier project's work in trading-system-v2 (39 frozen manuals, A-001 to D-005, and later records): retain as reference material, or set aside | 01 §2; 06 §3 | Rama | CLOSED, 2026-11-04 (Decision Register, D-12): every repository other than algocore_system and trading-system-prod-snapshot is ignored, trading-system-v2 and trading-system-sbx-snapshot included; the five existing technical records are the admitted legacy records |
| OI-03 | Register responsibilities and update timing | 05 §11.1 | Rama | CLOSED, 2026-11-04 (Decision Register, D-13): ChatGPT proposes and reviews the Master System Investigation Index, Claude keeps it and the registers, ChatGPT reviews them, and Rama decides; update timing in Document 05, section 11.1 |
| OI-04 | Whether a topic can close with unresolved issues | 05 §11.2 | Rama | CLOSED, 2026-11-04 (Decision Register, D-24): only when each unresolved issue was discussed with Rama, he agreed that it stays open, it is recorded as OPEN and carried forward, and the topic is otherwise complete |
| OI-05 | Claude's working environment: a new Claude Project, or new instructions in the current one | 06 §6 | Rama | CLOSED, 2026-11-04 (Decision Register, D-04): a dedicated Claude Project, with ChatGPT in a dedicated ChatGPT project |
| OI-06 | Recording "change" and "modify" as REVISE or UPGRADE | 09 §2 | Rama | OPEN |
| OI-07 | Names for the topic document types | 07 §5 | ChatGPT proposes (Claude if ChatGPT does not); Rama | CLOSED, 2026-11-04 (Decision Register, D-25): STUDY, AUDIT and RECONCILED TOPIC RECORD, with an `evidence/` subfolder; the file names are in Document 07, section 5 |
| OI-08 | How Pre-Phase prepares the application of Document 08, which remains the governing Phase 1 methodology | 02 §2; 07 §3 | Rama | CLOSED, 2026-11-04 (Decision Register, D-16): Pre-Phase prepares the order, depth and deliverables for applying Document 08, and applies it to no individual module |
| OI-09 | The minimum content of the Master System Investigation Index | 10 §1; 02 §2 | Rama | CLOSED, 2026-11-04 (Decision Register, D-16): scope, components and paths, Document 08 coverage items, dependencies and order of each topic |
| OI-10 | Where the instructions, reviews and reports of Pre-Phase deliverables and Phase 1 topics are kept | 07 §2 and §3 | Rama | CLOSED, 2026-11-04 (Decision Register, D-17): they are not kept; the repository keeps project knowledge and evidence under the retention rule of Document 07, section 3 |

## 12. Synthesis Completion Register

This register tracks the synthesis deliverables S1 to S5 (Master System Investigation Index, section 4). It is separate from the Topic Completion Register of section 3, which holds topics only (Decision Register, D-82). It is kept with the other registers in `SYNTHESIS_COMPLETION_REGISTER_2026-12-28.md`.

Record:
- Deliverable ID.
- Name.
- Status.
- Files.
- Open points.
- Approval, with its date and decision.
- Commit.
- Closure date.

Statuses: NOT STARTED → IN PROGRESS → UNDER REVIEW → APPROVED BY RAMA → CLOSED. The steps are those of Document 04, section 14. These are not topic statuses (section 4) and not document statuses. No status is entered before its step has taken place. The closure date is the day on which ChatGPT verified the pushed commit; when it is entered is set in Document 05, section 11.1.

**Related documents:** All project master documents, especially 02, 04, 05, 06, 07 and 08.
