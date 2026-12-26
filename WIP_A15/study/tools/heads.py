"""heads.py: the common header lines of the A15 evidence files."""
DATE = "2026-12-27"
STATUS = "**Status:** DRAFT — evidence for the A15 STUDY. Checked by Claude against its sources in a separate pass; no independent helper checked it (D-76, D4). ChatGPT's review is recorded in the Topic Completion Register, entry A15."
BASE = "trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 26 and 27-Dec-2026 as text only. No file of the legacy system was run, imported, tested or installed, and no broker, machine, database service, dashboard, messaging, mail, model or other service was contacted."
def head(title, purpose, source_extra="", related=""):
    return "\n".join([f"# A15 evidence: {title}", "", STATUS, f"**Date:** {DATE}",
        "**Revision history:** First version, 2026-12-27: written by Claude from static reading of the fixed baseline after the A15 opening commit was verified (D-76).",
        "**Purpose and scope:** " + purpose, "**Source:** " + BASE + (" " + source_extra if source_extra else ""),
        "**Related documents:** the A15 STUDY (`A15_STUDY_2026-12-27.md`); the other A15 evidence files; the Decision Register, D-07, D-12, D-21 and D-76; the Master System Investigation Index, entry A15" + (" " + related if related else "") + ".", ""])
CONV = "- Labels, statement prefixes, placeholders and the rules of the tools underneath are those of `A15_LOGGING_EVIDENCE_TELEMETRY_AND_WATCHMAN_UNIT_2026-12-27.md` (CL), sections 0 and 8. All lines are at `970aabf3`."
