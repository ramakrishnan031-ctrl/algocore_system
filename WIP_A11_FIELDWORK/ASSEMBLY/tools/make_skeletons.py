#!/usr/bin/env python3
"""Create the A11 assembly skeleton files (headings + STATUS: IN PROGRESS). Standard library only.
Reads only the seven A11 drafts; writes only inside /home/user/a11_fieldwork/ASSEMBLY/."""
import os
import re

F = "/home/user/a11_fieldwork"
A = F + "/ASSEMBLY"
E = A + "/evidence"
IP = "STATUS: IN PROGRESS"

PARTS = [
    ("P1", "A11_P1_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_DRAFT.md",
     "A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md", "handoff receipt and first protection"),
    ("P2", "A11_P2_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_DRAFT.md",
     "A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md", "protection failure, retries and emergency exit"),
    ("P3", "A11_P3_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_DRAFT.md",
     "A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md", "smart target, breakeven and stop-loss breach"),
    ("P4", "A11_P4_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_DRAFT.md",
     "A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md",
     "structure exits, exit-leg events, exit fills and position close"),
    ("P5", "A11_P5_CNC_GTT_PROTECTION_DRAFT.md", "A11_CNC_GTT_PROTECTION_2026-12-12.md", "CNC GTT protection"),
    ("P6", "A11_P6_SLIPPAGE_AND_SHADOW_RECORDS_DRAFT.md", "A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md",
     "slippage and shadow records"),
    ("P7", "A11_P7_CROSS_PART_SYNTHESIS_DRAFT.md", "A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md",
     "lifecycle, concurrency, restart and boundary map (cross-part synthesis)"),
]


def write_new(path, text):
    if os.path.exists(path):
        print("EXISTS, not overwritten:", path)
        return
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("written:", path)


def evidence_skeletons():
    for part, draft, out, title in PARTS:
        lines = open(os.path.join(F, part, draft), encoding="utf-8").read().splitlines()
        heads = [ln for ln in lines[1:] if re.match(r"^#{2,4} ", ln)]
        t = ["# A11 evidence: %s (part %s)" % (title, part), "", IP, "",
             "**Status:**", "**Date:**", "**Revision history:**", "**Purpose and scope:**", "**Source:**",
             "**Related documents:**", "", "## 0. Conventions", "", IP, ""]
        for h in heads:
            t += [h, "", IP, ""]
        write_new(os.path.join(E, out), "\n".join(t) + "\n")


def simple(path, title, heads):
    t = [title, "", IP, ""]
    for h in heads:
        t += [h, "", IP, ""]
    write_new(path, "\n".join(t) + "\n")


def main():
    evidence_skeletons()
    simple(E + "/A11_SOURCE_FILE_INVENTORY_2026-12-12.md", "# A11 evidence: source file inventory and coverage",
           ["## 0. Conventions", "## 1. The nine A11 index paths", "## 2. The protective and exit code in A10's files (D-52 D1; FH-01 to FH-38)",
            "## 3. Other legacy files the parts cite", "## 4. Coverage matrix A: the 140 functions of plan annex 1",
            "## 5. Coverage matrix B: ledger rows FH-01 to FH-38"])
    simple(E + "/A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md", "# A11 evidence: prior-topic handoffs, M1 records and pointers",
           ["## 1. Conventions", "## 2. The 100 L1 items", "## 3. The 9 L2 items", "## 4. The 54 M1 records",
            "## 5. The 6 M2 pointers", "## 6. The 25 L4 Open Issues Register entries",
            "## 7. Reconciliation notes M3 to M6 and ledger section 8 (A10 closure items)"])
    simple(A + "/A11_STUDY_2026-12-12.md", "# A11 — STUDY: Position management, protection and trade exits",
           ["## Statement-ID key and abbreviations",
            "## 1. Purpose, scope, exclusions, baseline and method", "### 1.1 Purpose and scope",
            "### 1.2 Exclusions and boundaries", "### 1.3 Baseline", "### 1.4 Method", "### 1.5 Assembly notes",
            "### 1.6 Runtime evidence limit", "### 1.7 Labels", "### 1.8 Where the 34 questions are answered",
            "### 1.9 Security restriction", "## 2. A11 in brief",
            "## 3. Handoff receipt and first protection (P1)",
            "## 4. Protection failure, retries and emergency exit (P2)",
            "## 5. Smart target, breakeven and stop-loss breach (P3)",
            "## 6. Structure exits, exit-leg events, exit fills and position close (P4)",
            "## 7. CNC GTT protection (P5)", "## 8. Slippage and shadow records (P6)",
            "## 9. The cross-part synthesis (P7)", "## 10. Configuration (H29)",
            "## 11. Threads, locks and callbacks (H30)", "## 12. Restart and recovery (H31)", "## 13. Errors (H32)",
            "## 14. Boundary map (H33)", "## 15. Inherited items, M1 records and pointers",
            "## 16. Intent sources", "## 17. UNKNOWN / NOT ESTABLISHED", "## 18. Points for the AUDIT",
            "## 19. Scope questions", "### 19.1 OPEN FOR RAMA", "### 19.2 Answered", "### 19.3 Allocation notes",
            "## 20. Evidence index"])
    simple(A + "/A11_ASSEMBLY_LOG.md", "# A11 ASSEMBLY LOG (working file; not part of the STUDY)",
           ["## 1. Correction ledger", "## 2. BC table (binding record, section 4)", "## 3. Notes for Claude",
            "## 4. Self-check", "## 5. Counts"])


if __name__ == "__main__":
    main()
