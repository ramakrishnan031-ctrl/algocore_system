"""Build the A14 approval files (from the verified register commit and the record that ChatGPT reviewed).
usage: build_approval.py CFG OUT   (Rama's choices: R-1 A, R-2 A, P1 (a), P2 (a))"""
import hashlib, os, runpy, subprocess, sys
C = runpy.run_path(sys.argv[1]); OUT = sys.argv[2]
REPO, BASE, REC, DRAFT, DAY, ISO = (C[k] for k in ("REPO", "BASE", "REC", "DRAFT", "DAY", "ISO"))
N8, REVDAY, M5DAY = BASE[:8], C["REVDAY"], C["M5DAY"]
T = "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A14_ALERTS_AND_NOTIFICATIONS/"
G = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
sha = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()
git = lambda p: subprocess.run(["git", "-C", REPO, "show", BASE + ":" + p], check=True, capture_output=True).stdout.decode("utf-8")
files = {}


def one(s, old, new, k=1):
    assert s.count(old) == k, (s.count(old), old[:120])
    return s.replace(old, new)


def eol(s, lineno, start, add):
    """Append text to one line, which must begin with `start`."""
    L = s.split("\n")
    assert L[lineno - 1].startswith(start), (lineno, L[lineno - 1][:80])
    L[lineno - 1] = L[lineno - 1].rstrip() + add
    return "\n".join(L)


def setline(s, lineno, start, new):
    L = s.split("\n")
    assert L[lineno - 1].startswith(start), (lineno, L[lineno - 1][:80])
    L[lineno - 1] = new
    return "\n".join(L)


APP = f"approved by Rama on {ISO} with the A14 topic package (Decision Register, D-75)"
RH = f"Approved by Rama on {ISO} with the A14 topic package (Decision Register, D-75): status marked APPROVED; content unchanged."
NOTFINAL = "no underlying finding, interpretation or proposed future-system treatment"
NOHELP = "Checked by Claude against its sources in a separate pass; no independent helper checked it (D-74, D3)"
W1, W2, W3, W4, W5 = C["WORDS"]
E11 = "IC-01, IC-02, IC-05, IC-07, IC-08, IC-10, IC-12, IC-13, IC-17, IC-18 and IC-19"
F10 = "SV-01, SV-03, OW-02, OW-03, WT-01, WT-02, WT-03, WT-06, TE-04 and TE-06"

# ---------------------------------------------------------------- STUDY, evidence, AUDIT
STUDY, AUDIT = "A14_STUDY_2026-12-24.md", "A14_AUDIT_2026-12-25.md"
s = git(T + STUDY)
s = setline(s, 3, "**Status:** DRAFT", "**Status:** APPROVED — the STUDY of topic A14 (Document 04, section 4, step 4), " + APP +
            "; where it and the RECONCILED TOPIC RECORD differ, the record governs (its section 6.2). " + NOHELP +
            "; passed by ChatGPT's step-5 review (25-Dec-2026).")
s = eol(s, 5, "**Revision history:**", " " + RH + " The 40 corrections and additions to it are applied in the RECONCILED TOPIC RECORD "
        "(its section 6.2), not here (Rama's decision on that record's point P1, D-75).")
files[T + STUDY] = s

EV = ["A14_SEND_PATH_AND_SETTINGS_2026-12-24.md", "A14_CRITICAL_FILES_WATCHER_AND_SERVICE_2026-12-24.md",
      "A14_CRON_ALERTS_AND_MIS_SQUARE_OFF_NOTICES_2026-12-24.md", "A14_ALERT_CALL_SITES_IN_OTHER_TOPICS_2026-12-24.md",
      "A14_STORED_TRACES_READERS_HISTORY_AND_LEGACY_TEXTS_2026-12-24.md", "A14_SOURCE_FILE_INVENTORY_2026-12-24.md",
      "A14_PRIOR_TOPIC_HANDOFFS_2026-12-24.md"]
for f in EV:
    p = T + "evidence/" + f
    s = git(p)
    s = setline(s, 3, "**Status:** DRAFT — evidence for the A14 STUDY.", "**Status:** APPROVED — evidence for the A14 STUDY, " + APP +
                ". " + NOHELP + "; passed, with the STUDY, by ChatGPT's step-5 review (25-Dec-2026).")
    s = eol(s, 5, "**Revision history:**", " " + RH)
    files[p] = s

IS = "evidence/A14_AUDIT_INTENT_SOURCES_2026-12-25.md"
s = git(T + IS)
s = setline(s, 3, "**Status:** DRAFT, not approved", "**Status:** APPROVED — the intent-sources evidence file of the A14 AUDIT "
            "(Document 04, section 4, step 6; D-74, M3), " + APP + ". Checked by Claude against the sources, with the AUDIT, in "
            "three separate passes; no independent helper checked it (D-74, D3; AUDIT, section 17.1)" +
            "; passed, with the AUDIT, by ChatGPT's step-7 review (25-Dec-2026).")
s = eol(s, 5, "**Revision history:**", " " + RH)
files[T + IS] = s

s = git(T + AUDIT)
s = setline(s, 3, "**Status:** DRAFT, not approved", "**Status:** APPROVED — the AUDIT of topic A14 (Document 04, section 4, step 6; "
            "D-74, M3), " + APP + "; where it and the RECONCILED TOPIC RECORD differ, the record governs. Checked by "
            "Claude against the code and its sources in three separate passes; no independent helper checked it (D-74, D3; section 17.1); "
            "passed by ChatGPT's step-7 review (25-Dec-2026).")
s = eol(s, 5, "**Revision history:**", " " + RH)
files[T + AUDIT] = s

# ---------------------------------------------------------------- RECONCILED TOPIC RECORD
r = open(DRAFT, encoding="utf-8").read()
assert sha(r) == C["DRAFT_SHA"]
r = setline(r, 3, "**Status:** DRAFT", "**Status:** APPROVED — the RECONCILED TOPIC RECORD of topic A14 (Document 04, "
            "section 4, steps 9 and 10; D-74, M5), the topic's authoritative document, " + APP +
            ", after ChatGPT's review of every package file")
r = eol(r, 5, "**Revision history:**", f" At the approval, {DAY}, after ChatGPT's package review of {REVDAY} (step 12) "
        "had passed every file with no required and no minor correction: Rama's approval and decisions on the points R-1, R-2, P1 and P2 "
        "(D-75) recorded in section 22.1 and where they bear (the Sources and Related documents lines; sections 1.1, 4.5, 6.2, 13, 15.2, "
        f"16, 20, 22.2 and 23); section 24 gives the hashes of the topic files as marked APPROVED beside those at `{N8}`; status marked "
        "APPROVED; no finding, result, classification, severity word, KNOWN DEFECT position, count, ID, owner, treatment or issue status "
        "changed.")
r = one(r, "(committed at `8c7fcaa0` as DRAFT; passed by ChatGPT's step-5 review of 25-Dec-2026)",
        "(committed at `8c7fcaa0` as DRAFT; passed by ChatGPT's step-5 review of 25-Dec-2026; marked APPROVED with this record)")
r = one(r, "(committed at `48c7d8ea` as DRAFT; passed by ChatGPT's step-7 review of 25-Dec-2026)",
        "(committed at `48c7d8ea` as DRAFT; passed by ChatGPT's step-7 review of 25-Dec-2026; marked APPROVED with this record)")
r = one(r, "D-61, D-73 and D-74;", "D-61, D-73, D-74 and D-75 (the approval of this package);")
r = one(r, "where a STUDY statement and this record differ, this record governs (section 22.1, point P1).",
        "where a STUDY statement and this record differ, this record governs (Rama's decision on point P1, section 22.1; D-75).")
r = one(r, "The two texts stand side by side here; A06's record is not changed by A14, and the question is point R-2 of section 22.1.",
        "The two texts stand side by side here. Rama decided on point R-2 (section 22.1; D-75) that a short note on this is added to A06's "
        "record, by a separate commit of its own; the commit that approves A14's package changes nothing in A06.")
r = one(r, "The committed STUDY is not changed (section 22.1, point P1).",
        "The STUDY's content is not changed (Rama's decision on point P1, section 22.1; D-75).")
# 13: the closing rule
L = r.split("\n")
k = [i for i, l in enumerate(L) if l.startswith("**The eleven conflicts and the closing rule (Document 05, sections 11.2 and 11.3): point R-1, not decided.** ")]
assert len(k) == 1
L[k[0]:k[0] + 1] = f"""**The eleven conflicts and the closing rule (Document 05, sections 11.2 and 11.3): point R-1, decided.** The rule asks for an OPEN entry in the Open Issues Register for each unresolved issue. Whether these eleven are unresolved issues of their own, or parts of the findings that they stand with, was for Rama to say (section 16). On {DAY}, with the approval of the package, Rama chose option A, no separate entries (D-75). So, for that rule, the eleven are not separate unresolved issues of A14:

- Each belongs to one finding: IC-01 to SV-01 (G1), IC-02 to SV-03 (G1), IC-05 to OW-03 (G7), IC-07 to WT-03 (G6), IC-08 to WT-01 (G5), IC-10 and IC-13 to TE-04 (G8), IC-12 to OW-02 (G7), IC-17 to WT-06 (G6), IC-18 to WT-02 (G5) and IC-19 to TE-06 (G8). The finding is the issue. It was raised with Rama, its T1 treatment is agreed, and it goes into Phase 2 with the conflict recorded in it.
- The conflict has no question and no treatment of its own. An entry for it would repeat the finding.
- All eleven stay visible and traceable by number: in this section, in AUDIT 14.3 and the records of their findings, in the Audit Findings Register (the A14 section and the rows of these findings), in the introduction of the A14 section of the Open Issues Register, and in the A14 entry of the Topic Completion Register.

The decision resolves none of the eleven and chooses no side. What the old sources meant stays unresolved, and neither the T1 treatment nor this decision answers it. The two conflicts that carry a question have it OPEN in the register: IC-03 with A14-01, and beside it the reading A14-03, and IC-14 with A14-02.""".split("\n")
r = "\n".join(L)
# 15.2: A06
r = one(r, "**One discrepancy with an approved record: A06, point R-2, not decided.**", "**One discrepancy with an approved record: A06, point R-2, decided.**")
r = one(r, "Neither text of A06 is changed by A14; the ISSUE parts of A06 PQ-03, its other parts, its result, owner, treatment and status stand. On 26-Dec-2026 Rama answered on this point: ",
        "The commit that approves A14's package changes neither text of A06; the ISSUE parts of A06 PQ-03, its other parts, its result, owner, treatment and "
        "status stand. On the issue sheet (26-Dec-2026) Rama first answered on this point: ")
r = one(r, "separately for my decision and approval.\" The options are in section 22.1.",
        f"separately for my decision and approval.\" On the same day, with the approval of the package, Rama chose option A (D-75): the short note is "
        "added to A06's RECONCILED TOPIC RECORD as a separate change with its own exact diff, its own review by ChatGPT and Rama's own "
        "approval of its commit. A06's AUDIT stays as it is: by its own status line A06's record governs where the two differ. The "
        "discrepancy stays recorded here.")
# 16
r = one(r, "Rama answered both OPEN on 26-Dec-2026 and asked to see them again before the package is approved. They were put to Rama again the same day, "
        "with the exact text and diff of the proposed A06 note, and stand in section 22.1 with their options.",
        "Rama answered both OPEN on 26-Dec-2026 and asked to see them again before the package is approved. On R-1 Rama wrote: \"Do not create or omit "
        "separate conflict entries yet. Keep the eleven conflicts visible under their associated findings with their source references and \"Left open\" "
        "wording. I will decide the register treatment after reviewing this point; do not assume the A20 treatment automatically applies.\" The words on "
        "R-2 are in section 15.2. Both were put to Rama again the same day, with the exact text and diff of the proposed A06 note, and stand in section "
        f"22.1 with their options.\n- **The package ({DAY}, after ChatGPT's step-12 review):** Claude put R-1, R-2, P1, P2 and the package to Rama in one "
        "message in the Claude chat, with the options, what each means, and ChatGPT's advice, which was the same as Claude's. Rama answered there: "
        f"\"{W1}\", \"{W2}\", \"{W3}\", \"{W4}\" and \"{W5}\" Rama asked that nothing be committed or pushed until ChatGPT has reviewed the exact changes "
        "and Rama has authorised each commit separately, and that the A06 clarification remain a separate change with its own review and approval. "
        "This is recorded in the Decision Register with the approval of the package (D-75). The review is not kept (D-17).")
# 20
r = one(r, "The eleven unresolved conflicts without a question stand with findings whose treatment is agreed; whether they get entries of their own is R-1 (sections 13 and 22.1).",
        "The eleven unresolved conflicts without a question belong to findings whose treatment is agreed; by Rama's decision on R-1 they have no entries of their own (section 13).")
# 22
r = one(r, "Each with the evidence and the options. None is decided here.",
        f"Each with the evidence and the options as they were put to Rama. ChatGPT's package review of {REVDAY} advised option (a) on P1, option A on "
        "R-1 and R-2, and option (a) on P2 on the condition of option A on R-1. Rama decided all four on "
        f"{DAY} with the approval of the package (D-75); each decision is given at the end of its point.")
DEC = f" *Rama's decision ({DAY}, D-75):* option "
r = one(r, "and changes no finding. *Claude's suggestion:* (a).", "and changes no finding. *Claude's suggestion:* (a)." + DEC +
        "(a): the STUDY's content stays as committed, and this record governs where the two differ.")
r = one(r, "*Claude's suggestion:* (a), because none of them hides a gap in the evidence that work on the baseline could still fill.\n",
        "*Claude's suggestion:* (a), because none of them hides a gap in the evidence that work on the baseline could still fill." + DEC +
        "(a): A14 may close with A14-01 to A14-04 open and visible, the five records UNKNOWN / NOT ESTABLISHED and the eleven conflicts "
        "unresolved with their findings. Closing resolves none of them and authorises no Phase 2 work.\n")
r = one(r, "by a separate change of the registers before the package is approved. *ChatGPT's advice and Claude's suggestion:* A. Neither is Rama's answer.",
        "by a separate change of the registers before the package is approved. *ChatGPT's advice and Claude's suggestion:* A." + DEC +
        "A: no separate entries. The eleven stay unresolved and visible with their findings (section 13).")
r = one(r, "the discrepancy then stands in this record and in the registers only. *ChatGPT's advice and Claude's suggestion:* A. Neither is Rama's answer.",
        "the discrepancy then stands in this record and in the registers only. *ChatGPT's advice and Claude's suggestion:* A." + DEC +
        "A: the note is added to A06's record. It is a separate change with its own exact diff, review and approval, and no part of the "
        "commit that approves this package (section 15.2).")
r = one(r, "- **Status after this package:** the STUDY, the AUDIT and the evidence files are marked APPROVED only with Rama's "
        "approval of the package (Document 07, section 6.3).",
        "- **Status after this package:** the STUDY, the AUDIT and the eight evidence files are marked APPROVED with Rama's approval "
        "of the package (D-75; Document 07, section 6.3).")
# 23
r = one(r, "The position on the date of this version, for the review and the decision. A14 is not approved and not closed.",
        f"The position at Rama's approval of the package ({DAY}; D-75). A14 is not closed: after ChatGPT has verified "
        "the approval commit, a separate closure commit (Topic Completion Register only) follows, and A14 is CLOSED, with its open items "
        "carried forward, when that commit too has been pushed and verified by ChatGPT.")
r = one(r, "| ChatGPT has reviewed every file of the package | not yet: step 12 |",
        f"| ChatGPT has reviewed every file of the package | met: step 12, {REVDAY}: the review passed all eleven files, with no required and "
        "no minor correction |")
r = one(r, "| Rama has approved the final document | not yet: step 13, after R-1 and R-2 are decided |",
        f"| Rama has approved the final document | met: step 13, {DAY}, with the decisions on R-1, R-2, P1 and P2 (D-75) |")
r = one(r, "| The approved document is committed and ChatGPT has verified the commit | not yet |",
        "| The approved document is committed and ChatGPT has verified the commit | the approval commit adds this document; "
        "ChatGPT's verification follows the push |")
r = one(r, "| The topic status is updated | not yet: with the approval commit and the separate closure commit (D-61, clarification 5; D-74, D2) |",
        "| The topic status is updated | APPROVED BY RAMA with the approval commit; CLOSED with the separate closure commit, after "
        "ChatGPT's verification (D-61, clarification 5; D-74, D2) |")
r = one(r, "A14-01 to A14-04: answered OPEN on 26-Dec-2026, with the read-back confirmed. The eleven conflicts without a question were shown on the same "
        "sheet with their findings; Rama keeps them unresolved and has not yet decided their place in the registers (R-1). The five UNKNOWN / NOT "
        "ESTABLISHED records were on the sheet the same day and stay unchanged. The closure as a whole: with Rama's decision on point P2 |",
        "A14-01 to A14-04: answered OPEN on 26-Dec-2026, with the read-back confirmed. These four are A14's unresolved issues. The eleven conflicts "
        "without a question were shown on the same sheet with their findings; Rama keeps them unresolved, and by Rama's decision on R-1 they are not "
        "separate unresolved issues for these conditions (section 13). The five UNKNOWN / NOT ESTABLISHED records were on the sheet the same day and "
        f"stay unchanged. The closure as a whole: agreed on {DAY} with the approval (section 22.1, point P2; D-75) |")
r = one(r, "met for A14-01 to A14-04, which have their OPEN entries with these fields (section 19). Not decided for the eleven conflicts without a question: "
        "they have no entry, and whether the condition asks for one is what R-1 decides. This record does not call the condition met before that "
        "decision (sections 13 and 22.1) |",
        "met: each of the four unresolved issues, A14-01 to A14-04, has its OPEN entry with these fields (section 19). No separate entry is required for "
        "the eleven conflicts without a question of their own, because by Rama's decision on R-1 (D-75) they are not treated as separate issues on which "
        "something is to be asked, decided or done. They are historical texts that disagree. Each remains recorded with its finding, which was raised "
        "with Rama, has the agreed T1 treatment and goes into Phase 2 with its conflict. All eleven stay unresolved and visible; section 13 gives the "
        "findings, the reasons and the places |")
r = one(r, f"met: its A14 entry at `{N8}` lists A14-01 to A14-04 as the open issues, names the eleven conflicts, and says that R-1 and R-2 are OPEN |",
        f"met: its A14 entry at `{N8}` lists A14-01 to A14-04 as the open issues and names the eleven conflicts; the version of the approval adds "
        "Rama's decisions on R-1 and R-2 (D-75) |")
r = one(r, "| for ChatGPT's review. Claude's assessment: met.",
        f"| ChatGPT's package review of {REVDAY} passed every file, with no required and no minor correction. Claude's assessment: met.")
# 24
r = one(r, f"All in this topic's folder, as committed at `{N8}`; the hashes were computed by program from these files. The registers "
        "are in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`.",
        f"The files this record was written from, as committed at `{N8}`; the hashes were computed by program from these files. "
        "The topic files are in this topic's folder, the registers in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`. The second "
        "table gives the topic files as marked APPROVED: only their status and revision-history lines changed. The registers record "
        "the approval in the versions named in D-75.")
rows = [f"| `{f}` | `{sha(files[T + f])}` |" for f in [STUDY, AUDIT] + ["evidence/" + e for e in EV] + [IS]]
r = one(r, "\n| Baseline | Commit |\n", "\n| Topic file, as marked APPROVED | SHA-256 |\n|---|---|\n" + "\n".join(rows) +
        "\n\n| Baseline | Commit |\n")
files[T + REC] = r

# ---------------------------------------------------------------- registers
AFR, OIR = G + "AUDIT_FINDINGS_REGISTER_2026-11-06.md", G + "OPEN_ISSUES_REGISTER_2026-11-05.md"
DR, TCR = G + "DECISION_REGISTER_2026-11-04.md", G + "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
SRC_OLD = ("`A14_AUDIT_2026-12-25.md` (DRAFT; passed by ChatGPT's step-7 review of 25-Dec-2026, Document 04, section 4, "
           "step 7, and committed at `48c7d8ea`; not approved by Rama)")
SRC_NEW = (f"`A14_AUDIT_2026-12-25.md` (APPROVED, approved by Rama on {ISO} with the A14 topic package (Decision Register, "
           "D-75); passed by ChatGPT's step-7 review of 25-Dec-2026, Document 04, section 4, step 7, and committed at `48c7d8ea`)")
ST_OLD = "(`A14_STUDY_2026-12-24.md`, DRAFT; committed at `8c7fcaa0`)"
ST_NEW = "(`A14_STUDY_2026-12-24.md`, APPROVED with the package; committed at `8c7fcaa0`)"
GATE = "for ChatGPT's review of its exact diff and Rama's separate approval of its commit"
s = git(AFR)
s = one(one(s, SRC_OLD, SRC_NEW), ST_OLD, ST_NEW)
s = one(s, "\"AUDIT line N\" in a cell is the line of that AUDIT, as committed at `48c7d8ea`.",
        "\"AUDIT line N\" in a cell is the line of that AUDIT, as committed at `48c7d8ea`; the approval keeps these lines in place.")
s = one(s, "**Entries:** 47, proposed: 42 ISSUE-category items and 5 ",
        f"**Entries:** 47, approved by Rama on {ISO} with the A14 topic package (D-75) as the register's record of the AUDIT (an "
        "approval that finally accepts no underlying finding or interpretation; see \"A14 treatment decisions\"): 42 ISSUE-category items and 5 ")
s = one(s, "\nR-1, OPEN. Eleven conflicts of the sources stay open", f"\nR-1, decided on {DAY} (D-75): no separate entries. Eleven conflicts of the sources stay open")
s = one(s, "Rama answered OPEN: \"Do not create or omit separate conflict entries yet.\" and", "Rama first answered OPEN: \"Do not create or omit separate conflict entries yet.\" and")
s = one(s, "So this version makes no entry for them in the Open Issues Register and rules none out; they are named here and in the rows of their findings, "
        "with their source references in the AUDIT's evidence file, and no side is chosen in any of them. R-1 is to be put to Rama again before A14's "
        "topic package is approved.",
        f"So the 89th version of this register made no entry for them in the Open Issues Register and ruled none out. R-1 was then put to Rama again, with "
        f"both options, before A14's topic package was approved, and Rama chose option A with the approval (\"{W1}\"): no separate entries. For "
        "Document 05, sections 11.2 and 11.3, the eleven are therefore not separate unresolved issues of A14: each belongs to one of the ten findings "
        f"named here ({F10}), which were raised with Rama and whose T1 treatment is agreed. They stay unresolved. They are named here and in the rows of "
        "their findings, with their source references in the AUDIT's evidence file, and no side is chosen in any of them.")
s = one(s, "\nR-2, OPEN. A06's records say", f"\nR-2, decided on {DAY} (D-75): the note is added, as a separate change. A06's records say")
s = one(s, "Rama answered OPEN: \"Do not amend A06's approved record yet.", "Rama first answered OPEN: \"Do not amend A06's approved record yet.")
s = one(s, "separately for my decision and approval.\" Neither text of A06 is changed; the discrepancy stands here and is kept in A14's RECONCILED TOPIC RECORD.",
        f"separately for my decision and approval.\" The exact note and its diff were then put to Rama, who chose option A with the approval (\"{W2}\"): the "
        "note is added to A06's RECONCILED TOPIC RECORD as a separate change with its own exact diff, its own review by ChatGPT and Rama's own approval of "
        "its commit. The commit that records the approval of A14's package changes neither text of A06. No finding, classification, owner, treatment or "
        "status of A06 changes. The discrepancy stays recorded here and in A14's RECONCILED TOPIC RECORD.")
s = one(s, " was shown with it, left open and undecided; how it is kept in the registers is Rama's to decide (R-1, OPEN)",
        " was shown with it, left open and undecided; it stays unresolved with this finding, without an entry of its own in the Open Issues Register "
        f"(R-1, Rama's decision of {DAY}, D-75)", 9)
s = one(s, " were shown with it, left open and undecided; how they are kept in the registers is Rama's to decide (R-1, OPEN)",
        " were shown with it, left open and undecided; they stay unresolved with this finding, without entries of their own in the Open Issues Register "
        f"(R-1, Rama's decision of {DAY}, D-75)")
s = eol(s, 5, "**Revision history:**", f" Ninetieth version, {ISO}: A14's topic package approved by Rama on {DAY} "
        "(D-75): the A14 source line records the AUDIT and the STUDY as APPROVED and the entries line the 47 A14 entries as approved, "
        "as the record of the AUDIT; the points R-1 and R-2 under \"A14 treatment decisions\" record Rama's decisions (R-1: no separate entries for the "
        "eleven conflicts of the sources without a question; R-2: a note in A06's record, as a separate change), and the cell \"Raised with Rama\" of the "
        "ten findings with such a conflict follows R-1; the 42 entries keep the status \"T1 AGREED — CARRIED FORWARD TO PHASE 2\"; " + GATE +
        "; no other cell of any entry, and no treatment, status, count or classification, changed; the sections of A01 to A13, A16, A17 and A20 unchanged.")
files[AFR] = s

s = git(OIR)
s = one(one(s, SRC_OLD, SRC_NEW), ST_OLD, ST_NEW)
s = one(s, "have no entry in this version, and none is ruled out: whether they get entries of their own is point R-1, which Rama left OPEN (\"Do not create or "
        "omit separate conflict entries yet.\"). They stand with their findings in the Audit Findings Register. Point R-2, a note in A06's approved record "
        "on what NC-01 shows, is OPEN too, and no text of A06 is changed.",
        "have no entries of their own. Whether they get any was point R-1, which Rama first left OPEN (\"Do not create or omit separate conflict entries "
        f"yet.\") and then decided on {DAY} with the approval of A14's topic package: no separate entries (D-75). For Document 05, sections 11.2 and 11.3, "
        "they are not separate unresolved issues of A14; each stays unresolved with its finding, which was raised with Rama and whose T1 treatment is "
        "agreed (Audit Findings Register, A14 section). Point R-2, a note in A06's approved record on what NC-01 shows, was decided the same day: the note "
        "is added as a separate change, with its own review and approval; the commit that records the approval of A14's package changes no text of A06.")
s = eol(s, 5, "**Revision history:**", f" Ninety-ninth version, {ISO}: A14's topic package approved by Rama on {DAY} "
        "(D-75): the A14 source line records the AUDIT and the STUDY as APPROVED; A14's 4 entries stay open as recorded; the A14 discussion paragraph "
        "records Rama's decisions on R-1 (no separate entries for the eleven conflicts of the sources without a question) and R-2 (a note in A06's record, "
        "as a separate change); " + GATE + "; no answer, reading, issue status, treatment decision or count changed; every entry unchanged.")
files[OIR] = s

s = git(DR)
assert "## D-75" not in s and "Fifty-sixth version" in s and "Fifty-seventh" not in s
s = eol(s, 5, "**Revision history:**", f" Fifty-seventh version, {ISO}: decision D-75 (the approval of the A14 topic package, with "
        "Rama's decisions on the points R-1, R-2, P1 and P2 of the record's section 22.1: the eleven conflicts between sources without a question, the "
        f"note in A06's approved record, the STUDY, and the closure with open items), Rama's decisions of {DAY}.")
D75 = f"""## D-75 — Approval of the A14 topic package, with the decisions on its eleven source conflicts (R-1) and on a note in A06's record (R-2)

| Field | Entry |
|---|---|
| Decision ID | D-75 |
| Date | {ISO} |
| Subject | The A14 topic package (Document 04, section 4, step 13; Document 07, section 6.3; D-11; D-74, D2), and the four points that the RECONCILED TOPIC RECORD put to Rama (its section 22.1): R-1, the position of A14's eleven conflicts between sources without a question under Document 05, sections 11.2 and 11.3 (D-24); R-2, a cross-topic note in A06's approved RECONCILED TOPIC RECORD; P1, the STUDY; and P2, the closure with open items |
| Exact decision | Rama approves the complete A14 topic package: the RECONCILED TOPIC RECORD (`{REC}`) as A14's authoritative topic document, with the STUDY, the AUDIT and the eight evidence files (the STUDY's seven and the AUDIT's intent-sources file), and the A14 entries of the registers: the Audit Findings Register's 47 entries and A14 treatment decisions, the Open Issues Register's entries A14-01 to A14-04 and the Topic Completion Register's entry A14. On the four points: (R-1) option A: no separate entries in the Open Issues Register for the eleven conflicts between legacy sources without a question of their own ({E11}). For Document 05, sections 11.2 and 11.3, they are not separate unresolved issues of A14: each belongs to a finding that was raised with Rama and whose T1 treatment is agreed ({F10}), and has no question or treatment of its own. They stay unresolved and visible in the AUDIT, the RECONCILED TOPIC RECORD (section 13) and the registers; no side is chosen. This changes no rule of Document 05. (R-2) option A: the short clarification on A14's NC-01 is added to A06's approved RECONCILED TOPIC RECORD, at its statement on the `EXPIRED` alert (section 4.4), with one sentence in that record's revision history; no word of A06 is removed or replaced, and no finding, count, classification, treatment or status of A06 changes. It is a separate change: it has its own exact diff, its own review by ChatGPT and Rama's own approval of its commit, and it is no part of the commit that records this decision. A06's AUDIT is not changed: by its own status line A06's record governs where the two differ. (P1) option (a): the STUDY's content stays as committed; the 40 corrections and additions to it are applied in the RECONCILED TOPIC RECORD, which governs where the two differ. (P2) option (a): A14 may close with its unresolved items open and visible (Document 05, section 11.2; D-24): A14-01 to A14-04, each of which stays open, the five UNKNOWN / NOT ESTABLISHED records (DV-10, WT-14, OW-10, JN-10 and TE-10), which stay without treatment, and the eleven conflicts, which stay unresolved with their findings. The STUDY, the AUDIT and the eight evidence files are marked APPROVED with the content that ChatGPT reviewed in the package. The approval accepts the package as A14's record of Phase 1; it does not change what T1 means for A14: the 42 findings keep the status "T1 AGREED — CARRIED FORWARD TO PHASE 2", and {NOTFINAL} is finally accepted or approved by it. This approval does not close A14. After ChatGPT has verified the pushed approval commit, a separate closure commit (Topic Completion Register only) follows; A14 is CLOSED when that closure change has been reviewed and approved as required, committed, pushed and verified by ChatGPT (Document 04, section 11; D-61, clarification 5; D-74, D2). Closing resolves no open item; no V2 requirement is created, the Phase 2 considerations stay carried forward, not approved, and no Phase 2 work is authorised. D-07 stays in force. Every earlier topic's entry keeps its owner and status. No finding, result, classification, severity word, latent label, KNOWN DEFECT position, owner, treatment, issue status or count changes. |
| Rationale | ChatGPT's step-12 review of {REVDAY} passed all eleven files with no required and no minor correction, and advised option A on R-1 and R-2, option (a) on P1, and option (a) on P2 on the condition of option A on R-1; Claude had suggested the same. Every A14 issue has been raised with Rama and its treatment or OPEN status recorded. R-1: Rama had left the point OPEN with the issue sheet and had asked not to assume that D-73's treatment of A20's five conflicts applies to A14; it was put to Rama again with both options, and Rama decided it for A14. An entry for a conflict would hold no question, no owner's task and no next step that its finding does not already have. R-2: A06's record says that the signal processor sends at most one `send_warning` per 60 s; A14's NC-01 shows that at the baseline this warning cannot be sent, because the notifier has no such function. Without the note a reader of A06's record alone could take the statement as evidence that the warning went out. P1 keeps the history of the reviewed STUDY and follows the approvals of A12, A13, A16, A17 and A20 (D-64, D-66, D-69, D-71 and D-73); under P2 no open item hides a gap in the evidence that work on the baseline could still fill. |
| Evidence | ChatGPT's step-12 review and Claude's review request (not kept as files, D-17); the record as reviewed, SHA-256 {C["DRAFT_SHA"]}, before the approval marking; the STUDY, the AUDIT and the eight evidence files as committed at `{N8}` (the hashes, before and after the marking, are in the record's section 24); for R-2, A14's AUDIT, NC-01 and section 14.4, A06's AUDIT, PQ-03, and A06's RECONCILED TOPIC RECORD, section 4.4. |
| Rama approval | Rama's typed answer in the Claude chat on {DAY} ({C["HHMM"]} IST), after ChatGPT's PASS, to Claude's message with the four points, their options and the package: "{W1}", "{W2}", "{W3}", "{W4}" and "{W5}" Rama added: "{C["COND"]}" and "{C["COND6"]}" So Rama has approved the package and decided the four points; the commit and the push of the approval, and those of the A06 note, each need Rama's separate authorisation, after ChatGPT has passed the exact diff. |
| Affected documents | The A14 topic folder (the RECONCILED TOPIC RECORD, the STUDY, the AUDIT and the eight evidence files); the Audit Findings Register (90th version); the Open Issues Register (99th version); the Topic Completion Register (183rd version). By the separate change of R-2: `A06_RECONCILED_TOPIC_RECORD_2026-11-20.md`. |
| Status | APPROVED. A14 is not closed by this decision or by the approval commit: first ChatGPT verifies the pushed approval commit; then the separate closure commit (Topic Completion Register only) is reviewed and approved as required, committed, pushed and verified by ChatGPT, and A14 is CLOSED. The next topic, A15 (D-74, D1), may start only after A14's closure is verified (D-23) and on Rama's instruction. |
"""
END = "\n**Related documents:** 01, 02, 03, 04, 05, 06, 07, 08, 09 and 10.\n"
assert s.endswith(END) and s.count(END) == 1
s = s[:-len(END)] + "\n" + D75 + END
files[DR] = s

s = git(TCR)
L = s.split("\n")
a = next(i for i, l in enumerate(L) if l.startswith("## A14 "))
b = next((i for i, l in enumerate(L) if i > a and (l.startswith("## ") or l.startswith("**Related documents"))), len(L))


def field(name, fn):
    k = [i for i in range(a, b) if L[i].startswith(f"| {name} | ")]
    assert len(k) == 1, name
    v = L[k[0]][len(f"| {name} | "):-2]
    L[k[0]] = f"| {name} | {fn(v)} |"


def status(v):
    assert v.startswith("IN PROGRESS, opened by Rama's decision D-74")
    v = one(v, "IN PROGRESS, opened by Rama's decision D-74", "IN PROGRESS from 2026-12-24: opened by Rama's decision D-74")
    v = one(v, "Two points about the project's own records (R-1 and R-2, below) wait for Rama's decision. Next, M5 (steps 9 to 13), not started.",
            "Two points about the project's own records (R-1 and R-2, below) stayed OPEN until the approval, which decides them (D-75). "
            f"ChatGPT verified the commit that records the answers (`{N8}`, PUSH VERIFIED, {C['REGPV']}). M5 (steps 9 to 13) "
            f"followed on {M5DAY}: the study and the audit reconciled with the registers (step 9; 71 checks by program, all passed), the "
            "RECONCILED TOPIC RECORD written (step 10), and the package reviewed and approved as stated above.")
    assert v.endswith("This version of the entry was submitted for ChatGPT's review of its exact diff and for Rama's separate approval of its commit.")
    return (f"APPROVED BY RAMA, on {ISO} (Decision Register, D-75), after ChatGPT's review of every package file (step 12, "
            f"{REVDAY}: all eleven files passed, with no required and no minor correction), with Rama's decisions on the four points of the record's "
            "section 22.1: R-1, option A (no separate register entries for the eleven conflicts without a question); R-2, option A (a note in A06's "
            "approved record, as a separate change with its own review and approval); P1 and P2, option (a) each. A14 is not closed: after ChatGPT "
            "has verified the approval "
            "commit, a separate closure commit (this register only) follows, and A14 is CLOSED when that commit too has been pushed and "
            "verified by ChatGPT. UNDER REVIEW before the approval: the topic package (the proposed RECONCILED TOPIC RECORD, DRAFT, with the "
            "STUDY, the AUDIT and their eight committed evidence files) submitted for ChatGPT's review of every file (Document 04, section 4, "
            "steps 11 and 12), after the study and the audit had been reconciled (steps 9 and 10); as for A20, that submission had no "
            "commit of its own. " + v)


field("Status", status)
field("STUDY", lambda v: one(one(v, "`A14_STUDY_2026-12-24.md`, DRAFT, in the topic folder",
      f"`A14_STUDY_2026-12-24.md`, APPROVED by Rama on {ISO} with the topic package (D-75); where it and the RECONCILED TOPIC "
      "RECORD differ, the record governs; in the topic folder"), "(listed in the STUDY, section 15), all DRAFT.",
      "(listed in the STUDY, section 15), all APPROVED with the package (D-75)."))
field("AUDIT", lambda v: one(one(one(one(v, "`A14_AUDIT_2026-12-25.md`, DRAFT, in the topic folder",
      f"`A14_AUDIT_2026-12-25.md`, APPROVED by Rama on {ISO} with the topic package (D-75), in the topic folder"),
      "IC-01 to IC-20), DRAFT.", "IC-01 to IC-20), APPROVED with it."),
      "Its section 12 holds the notes on the STUDY, whose files are unchanged.",
      "Its section 12 holds the notes on the STUDY, whose content is unchanged; the RECONCILED TOPIC RECORD applies them, with 19 "
      "further facts of the AUDIT (its section 6.2; D-75, P1)."),
      "; the AUDIT is unchanged.", "; the AUDIT was unchanged by it."))
field("RECONCILED TOPIC RECORD", lambda v: one(v, "Not started (step 10).",
      f"`{REC}`, APPROVED by Rama on {ISO} (D-75), the authoritative A14 document; written by Claude in step 10 (D-74, D2) "
      f"from the committed STUDY, AUDIT, evidence files and registers at `{N8}`, after the reconciliation checks of step 9; "
      f"submitted with the topic package for ChatGPT's review (step 12), which passed it on {REVDAY} with no required and no minor correction; "
      "Rama's approval and decisions recorded in it (D-75); committed with the approval. "
      "Its section 7 records the check of the five existing legacy technical records (Document 08, section 9), which stay unchanged. Its "
      f"section 22.1 put four points to Rama (P1, P2, R-1 and R-2), who chose option (a) or A at each on {DAY} (D-75)."))
field("Issues raised with Rama", lambda v: one(v, "Rama answered both OPEN. Read-back confirmed by Rama.",
      "Rama answered both OPEN. Read-back confirmed by Rama. Both were put to Rama again on "
      f"{DAY}, R-2 with the exact text of the note, and decided with the approval of the package (D-75): R-1, option A, no separate entries; R-2, "
      "option A, the note is added to A06's record as a separate change."))
field("Open issues", lambda v: one(v, "R-1 and R-2 are OPEN too: no register entry is made or ruled out for the eleven conflicts (" + E11 +
      ", each with its finding in the Audit Findings Register), and no text of A06 is changed; both are to be put to Rama again before A14's topic "
      "package is approved, R-2 with the exact text of the proposed note.",
      "The eleven conflicts of the sources without a question (" + E11 + ") stay unresolved, each with its finding in the Audit Findings Register; by "
      "Rama's decision on R-1 (D-75) they have no register entries of their own and are not separate unresolved issues for Document 05, sections 11.2 "
      "and 11.3. R-2 is decided (D-75) and is no open issue of A14: the note in A06's record is a separate change with its own review and approval."))
field("Approval", lambda v: one(v, "None yet. Rama approves or rejects the topic document and package (Document 07, section 6.3).",
      f"Approved by Rama on {ISO} (Decision Register, D-75): the complete A14 topic package, after ChatGPT's review of every "
      f"file (Document 07, section 6.3). This approval finally accepts or approves {NOTFINAL}."))
field("Publication reference", lambda v: one(v, "with the STUDY, the AUDIT and their evidence.",
      f"with the STUDY, the AUDIT and their evidence. The approved topic document is `{REC}` in that folder; published with the "
      "approval commit, to be verified by ChatGPT (Document 07, section 6.3)."))
s = "\n".join(L)
s = eol(s, 5, "**Revision history:**", f" Hundred-and-eighty-third version, {ISO}: A14 APPROVED BY RAMA on {DAY} "
        "(Decision Register, D-75), after ChatGPT's review of every package file had passed the package, with Rama's "
        "decisions on the points R-1, R-2, P1 and P2 of the record's section 22.1 (option A or (a) each); the Status field records also ChatGPT's "
        f"verification of the register commit `{N8}`, the reconciliation (steps 9 and 10) and the package submission; the STUDY, "
        "AUDIT, RECONCILED TOPIC RECORD, Issues raised with Rama, Open issues, Approval and Publication reference fields record the approval and the "
        "decisions; A14 is not closed: a separate closure "
        "commit follows ChatGPT's verification of the approval commit. This version was submitted for ChatGPT's review of its exact diff "
        "and for Rama's separate approval of its commit. No other entry or topic changed.")
files[TCR] = s

for p, s in files.items():
    q = os.path.join(OUT, p)
    os.makedirs(os.path.dirname(q), exist_ok=True)
    open(q, "w", encoding="utf-8", newline="\n").write(s)
print(len(files), "files written")
for p in sorted(files):
    print(sha(files[p])[:8], files[p].count("\n"), os.path.basename(p))
