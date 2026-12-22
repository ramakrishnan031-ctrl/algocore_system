"""Build the A12 approval files (all from main 6a25b997 and the reviewed record).
usage: build_approval.py OUT "HH:MM" "Rama's words"   (approval of 22-Dec-2026 with P1 (a), P2 (a), P3 (a))"""
import hashlib, os, subprocess, sys
OUT, HHMM, WORDS = sys.argv[1:4]
REPO = "/home/user/algocore_system/"
BASE = "6a25b99744e2df001f29653a8c1c884e29cb6efe"
T = ("doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
     "A12_END_OF_DAY_SQUARE_OFF_CLOSURE_AND_RECONCILIATION/")
G = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
REC = "A12_RECONCILED_TOPIC_RECORD_2026-12-22.md"
DRAFT = "/mnt/project-files/a12/m5/package/" + REC
DRAFT_SHA = "d1a027c3e1cd665566ec18efb815d1c1dcdb368e51f1fc98049faa794434b49f"
sha = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()
git = lambda p: subprocess.run(["git", "-C", REPO, "show", BASE + ":" + p], check=True,
                               capture_output=True).stdout.decode("utf-8")
files = {}


def one(s, old, new):
    assert s.count(old) == 1, (s.count(old), old[:120])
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


APP = "approved by Rama on 2026-12-22 with the A12 topic package (Decision Register, D-64)"
RH = "Approved by Rama on 2026-12-22 with the A12 topic package (Decision Register, D-64): status marked APPROVED; "

# ---------------------------------------------------------------- STUDY, evidence, AUDIT
STUDY = "A12_STUDY_2026-12-21.md"
s = git(T + STUDY)
s = setline(s, 3, "**Status:** DRAFT", "**Status:** APPROVED — the STUDY of topic A12 (Document 04, section 4, step 4), " + APP +
            "; where it and the RECONCILED TOPIC RECORD differ, the record governs (its section 6.2). Checked by two independent "
            "helpers split by file (Rama's GO of 21-Dec-2026, 19:56 IST; D-62); passed by ChatGPT's step-5 review (21-Dec-2026).")
s = eol(s, 5, "**Revision history:**", " " + RH + "content unchanged. The AUDIT's 29 additions and corrections to it (AUDIT, "
        "section 13) are applied in the RECONCILED TOPIC RECORD, not here (Rama's decision on that record's point P1, D-64).")
files[T + STUDY] = s

EV = [("A12_SESSION_CLOSE_EOD_AND_MIS_SQUAREOFF_2026-12-21.md", "A"),
      ("A12_RECONCILER_CHECKS_AND_CLOSURE_CLASSIFICATION_2026-12-21.md", "A"),
      ("A12_EOD_SCRIPTS_RECONCILIATION_REPORTS_AND_NEXT_SESSION_2026-12-21.md", "B"),
      ("A12_SOURCE_FILE_INVENTORY_2026-12-21.md", "B"),
      ("A12_PRIOR_TOPIC_HANDOFFS_2026-12-21.md", "B")]
for f, h in EV:
    p = T + "evidence/" + f
    s = git(p)
    s = setline(s, 3, "**Status:** DRAFT", "**Status:** APPROVED — evidence for the A12 STUDY, " + APP +
                f". Checked by an independent helper (helper {h}; D-62); passed by ChatGPT's step-5 review (21-Dec-2026).")
    s = eol(s, 5, "**Revision history:**", " " + RH + "content unchanged.")
    files[p] = s

IS = T + "evidence/A12_AUDIT_INTENT_SOURCES_2026-12-21.md"
s = git(IS)
s = setline(s, 3, "**Status:** DRAFT", "**Status:** APPROVED — the intent-sources evidence file of the A12 AUDIT (Document 04, "
            "section 4, step 6), " + APP + ". Checked independently on 22-Dec-2026 and revised (Revision 1; D-63); passed by "
            "ChatGPT's step-7 review (22-Dec-2026).")
s = eol(s, 5, "**Revision history:**", " " + RH + "content unchanged.")
files[IS] = s

AUD = T + "A12_AUDIT_2026-12-21.md"
s = git(AUD)
old = s.split("\n")[2]
tail = old.split("Revision 2; ", 1)[1]
assert tail.endswith("; not approved.")
s = setline(s, 3, "**Status:** DRAFT", "**Status:** APPROVED — the AUDIT of topic A12 (Document 04, section 4, step 6; D-61, M3), "
            "Revision 2, " + APP + "; where it and the RECONCILED TOPIC RECORD differ, the record governs. "
            + tail[0].upper() + tail[1:-len("; not approved.")] + ".")
s = eol(s, 5, "**Revision history:**", " " + RH + "one missing comma added in the \"Related documents\" line (before \"D-62\"); "
        "nothing else changed.")
s = one(s, "its lean sequence M1 to M5) D-62 (", "its lean sequence M1 to M5), D-62 (")
files[AUD] = s

# ---------------------------------------------------------------- RECONCILED TOPIC RECORD
raw = open(DRAFT, encoding="utf-8").read()
assert sha(raw) == DRAFT_SHA
r = raw
r = setline(r, 3, "**Status:** DRAFT", "**Status:** APPROVED — the RECONCILED TOPIC RECORD of topic A12 (Document 04, section 4, "
            "steps 9 and 10; D-61, M5), the topic's authoritative document, " + APP + ", after ChatGPT's review of every package file")
r = eol(r, 5, "**Revision history:**", " At the approval, 2026-12-22, after ChatGPT's package review of the same day (step 12) "
        "passed every file, with no required correction: Rama's approval and decisions on points P1, P2 and P3 (D-64) recorded in "
        "section 22.1 and where they bear (the Sources and Related documents lines; sections 1.1, 6.2, 10.1, 19, 22.2 and 23); "
        "section 24 gives the hashes of the topic files as marked APPROVED beside those at `6a25b997`; status marked APPROVED; no "
        "finding, result, classification, severity word, KNOWN DEFECT position, count, ID, treatment or issue status changed.")
r = one(r, "(committed at `b3bea6fd` as DRAFT; passed by ChatGPT's step-5 review of 21-Dec-2026)",
        "(committed at `b3bea6fd` as DRAFT; passed by ChatGPT's step-5 review of 21-Dec-2026; marked APPROVED with this record)")
r = one(r, "(Revision 2, committed at `b5fb9a17` as DRAFT; passed by ChatGPT's step-7 review of 22-Dec-2026)",
        "(Revision 2, committed at `b5fb9a17` as DRAFT; passed by ChatGPT's step-7 review of 22-Dec-2026; marked APPROVED with "
        "this record)")
r = one(r, "D-23 to D-25 and D-61 to D-63;", "D-23 to D-25 and D-61 to D-64 (D-64: the approval of this package);")
r = one(r, "where a STUDY statement and this record differ, this record governs (section 22.1, point P1).",
        "where a STUDY statement and this record differ, this record governs (Rama's decision on point P1, section 22.1; D-64).")
r = one(r, "The committed STUDY is not changed (section 22.1, point P1).",
        "The STUDY's content is not changed (Rama's decision on point P1, section 22.1; D-64).")
r = one(r, "The register leaves the word \"provisional\" to this record: section 22.1, point P2.",
        "The register left the word \"provisional\" to this record: by Rama's decision on point P2 (section 22.1; D-64) the labels "
        "keep it.")
r = one(r, "A12-15 was named to Rama as a question that is not asked.\n",
        "A12-15 was named to Rama as a question that is not asked; with the approval of the package Rama agreed that it stays open "
        "(section 22.1, point P3; D-64).\n")
r = one(r, "Each with the evidence and the options. None is decided here.",
        "Each with the evidence and the options as they were put to Rama. ChatGPT's package review of 22-Dec-2026 advised option (a) "
        "on all three. Rama decided them on 22-Dec-2026 with the approval of the package (D-64); each decision is given at the end "
        "of its point.")
DEC = " *Rama's decision (22-Dec-2026, D-64):* option (a)"
r = one(r, "and changes no finding. *Claude's suggestion:* (a).", "and changes no finding. *Claude's suggestion:* (a)." + DEC +
        ": the STUDY's content stays as committed, and this record governs where the two differ.")
r = one(r, "Neither changes a result or a count. *Claude's suggestion:* (a).",
        "Neither changes a result or a count. *Claude's suggestion:* (a)." + DEC + ": the four labels stay \"KNOWN DEFECT (provisional)\".")
r = one(r, "that work on the baseline could still fill.\n", "that work on the baseline could still fill." + DEC +
        ": A12 may close with A12-01 to A12-15 open and visible and the five records UNKNOWN / NOT ESTABLISHED; Rama agrees that "
        "each stays open, A12-15 included. Closing resolves none of them and authorises no Phase 2 work.\n")
r = one(r, "- **Wording only, with the approval:** the AUDIT's \"Related documents\" line lacks a comma before \"D-62\". It is "
        "corrected when the AUDIT is marked APPROVED; no content changes.",
        "- **Wording only, with the approval:** the AUDIT's \"Related documents\" line lacked a comma before \"D-62\". It was "
        "added when the AUDIT was marked APPROVED; no content changed.")
r = one(r, "- **Status after this package:** the STUDY, the AUDIT and the evidence files are marked APPROVED only with Rama's "
        "approval of the package (Document 07, section 6.3).",
        "- **Status after this package:** the STUDY, the AUDIT and the six evidence files are marked APPROVED with Rama's approval "
        "of the package (D-64; Document 07, section 6.3).")
r = one(r, "The position on the date of this version, for the review and the decision. A12 is not closed.",
        "The position at Rama's approval of the package (22-Dec-2026; D-64). A12 is not closed: it closes once ChatGPT has verified "
        "the approval commit, with its open items carried forward.")
r = one(r, "| ChatGPT has reviewed every file of the package | not yet: step 12 |",
        "| ChatGPT has reviewed every file of the package | met: step 12, 22-Dec-2026, every file passed, no required correction |")
r = one(r, "| Rama has approved the final document | not yet: step 13 |",
        "| Rama has approved the final document | met: step 13, 22-Dec-2026 (D-64) |")
r = one(r, "| The approved document is committed and ChatGPT has verified the commit | not yet |",
        "| The approved document is committed and ChatGPT has verified the commit | the approval commit adds this document; "
        "ChatGPT's verification follows the push |")
r = one(r, "| The topic status is updated | not yet: with the approval commit and the closure commit (D-61, clarification 5) |",
        "| The topic status is updated | APPROVED BY RAMA with the approval commit; CLOSED with the closure commit, after ChatGPT's "
        "verification (D-61, clarification 5) |")
r = one(r, "stay unchanged. A12-15 and the closure as a whole: with Rama's decision on point P3 |",
        "stay unchanged. A12-15 and the closure as a whole: agreed on 22-Dec-2026 with the approval (section 22.1, point P3; D-64) |")
r = one(r, "All in this topic's folder, as committed at `6a25b997`; the hashes were computed by program from that commit. The "
        "registers are in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`.",
        "The files this record was written from, as committed at `6a25b997`; the hashes were computed by program from that commit. "
        "The topic files are in this topic's folder, the registers in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`. The second "
        "table gives the topic files as marked APPROVED: their status and revision-history lines changed, and in the AUDIT the one "
        "comma (section 22.2). The registers record the approval in the versions named in D-64.")
rows = []
for f in [STUDY, "A12_AUDIT_2026-12-21.md", "evidence/A12_AUDIT_INTENT_SOURCES_2026-12-21.md"] + ["evidence/" + e for e, _ in EV]:
    rows.append(f"| `{f}` | `{sha(files[T + f])}` |")
r = one(r, "\n| Baseline | Commit |\n", "\n| Topic file, as marked APPROVED | SHA-256 |\n|---|---|\n" + "\n".join(rows) +
        "\n\n| Baseline | Commit |\n")
files[T + REC] = r

# ---------------------------------------------------------------- registers
AFR, OIR = G + "AUDIT_FINDINGS_REGISTER_2026-11-06.md", G + "OPEN_ISSUES_REGISTER_2026-11-05.md"
DR, TCR = G + "DECISION_REGISTER_2026-11-04.md", G + "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
SRC_OLD = ("(DRAFT, Revision 2; passed by ChatGPT's step-7 review of 22-Dec-2026, Document 04, section 4, step 7, and committed at "
           "`b5fb9a17`; not approved by Rama)")
SRC_NEW = ("(APPROVED, approved by Rama on 2026-12-22 with the A12 topic package (Decision Register, D-64); Revision 2; passed by "
           "ChatGPT's step-7 review of 22-Dec-2026, Document 04, section 4, step 7, and committed at `b5fb9a17`)")
ST_OLD = "(`A12_STUDY_2026-12-21.md`, DRAFT; committed at `b3bea6fd`)"
ST_NEW = "(`A12_STUDY_2026-12-21.md`, APPROVED with the package; committed at `b3bea6fd`)"
GATE = "for ChatGPT's review of its exact diff, its commit approved by Rama in advance, subject to ChatGPT's PASS of that diff"
s = git(AFR)
s = one(one(s, SRC_OLD, SRC_NEW), ST_OLD, ST_NEW)
s = one(s, "\"AUDIT line N\" in a cell is the line of that AUDIT, as committed at `b5fb9a17`.",
        "\"AUDIT line N\" in a cell is the line of that AUDIT, as committed at `b5fb9a17`; the approval keeps every line in place.")
s = one(s, "**Entries:** 97, proposed: 92 ISSUE-category items and 5 ",
        "**Entries:** 97, approved by Rama on 2026-12-22 with the A12 topic package (D-64): 92 ISSUE-category items and 5 ")
s = one(s, "which changes no classification: what the agreement settles, the word \"provisional\" included, is for the RECONCILED "
        "TOPIC RECORD;", "which changes no classification, and decided with the package approval that they keep the word "
        "\"provisional\" (D-64);")
s = eol(s, 5, "**Revision history:**", " Eightieth version, 2026-12-22: A12's topic package approved by Rama on 22-Dec-2026 (D-64): "
        "the A12 source line records the AUDIT and the STUDY as APPROVED and the entries line the 97 A12 entries as approved, with "
        "Rama's decision that the four KNOWN DEFECT labels keep the word \"provisional\"; wording only; " + GATE + "; no entry, "
        "treatment, status, count or classification changed; the A01 to A11 sections unchanged.")
files[AFR] = s

s = git(OIR)
s = one(one(s, SRC_OLD, SRC_NEW), ST_OLD, ST_NEW)
s = one(s, "named the question as one not asked, and the read-back told Rama that it is carried into this register. |",
        "named the question as one not asked, and the read-back told Rama that it is carried into this register. With the approval "
        "of the A12 topic package the same day, Rama agreed that this entry stays open when A12 closes (D-64). |")
s = eol(s, 5, "**Revision history:**", " Eighty-ninth version, 2026-12-22: A12's topic package approved by Rama on 22-Dec-2026 "
        "(D-64): the A12 source line records the AUDIT and the STUDY as APPROVED, and the \"Raised with Rama\" field of A12-15 "
        "records Rama's agreement that the entry stays open at the closure (Document 05, section 11.2); A12's 15 entries stay open "
        "as recorded; " + GATE + "; no answer, reading, issue status, treatment decision or count changed; every other entry "
        "unchanged.")
files[OIR] = s

s = git(DR)
assert "## D-64" not in s
s = eol(s, 5, "**Revision history:**", " Forty-sixth version, 2026-12-22: decision D-64 (the approval of the A12 topic package, with "
        "Rama's decisions on points P1, P2 and P3 of the record's section 22.1), Rama's decision of 22-Dec-2026.")
D64 = f"""
## D-64 — Approval of the A12 topic package

| Field | Entry |
|---|---|
| Decision ID | D-64 |
| Date | 2026-12-22 |
| Subject | The A12 topic package (Document 04, section 4, step 13; Document 07, section 6.3; D-11; D-61, M5) and the three points that the RECONCILED TOPIC RECORD put to Rama (its section 22.1) |
| Exact decision | Rama approves the complete A12 topic package: the RECONCILED TOPIC RECORD (`{REC}`) as A12's authoritative topic document, with the STUDY, the AUDIT (Revision 2) and the six evidence files (the STUDY's five and the AUDIT's intent-sources file), and the A12 entries of the registers: the Audit Findings Register's 97 entries and A12 treatment decisions, the Open Issues Register's entries A12-01 to A12-15 and the Topic Completion Register's entry A12. On the three points: (P1) option (a): the STUDY's content stays as committed; the AUDIT's 29 additions and corrections to it are applied in the RECONCILED TOPIC RECORD, which governs where the two differ. (P2) option (a): the four KNOWN DEFECT labels given (AM-02, AM-06, EQ-13 and EQ-21) keep the word "provisional". (P3) option (a): A12 may close with its unresolved items open and visible (Document 05, section 11.2; D-24): A12-01 to A12-15, each of which Rama agrees stays open, A12-15 included, and the five UNKNOWN / NOT ESTABLISHED records (AM-10, AM-12, EQ-22, AR-24 and EJ-13), which stay without treatment. The STUDY, the AUDIT and the six evidence files are marked APPROVED with their content unchanged, except one missing comma added in the AUDIT's "Related documents" line. A12 closes once ChatGPT has verified the approval commit (Document 04, section 11). Closing resolves no open item; no V2 requirement is created, the thirteen Phase 2 considerations stay carried forward, not approved, and no Phase 2 work is authorised. No finding, result, classification, severity word, latent label, KNOWN DEFECT position, treatment, issue status or count changes. |
| Rationale | ChatGPT's step-12 review of 22-Dec-2026 passed every file of the package with no required correction and one minor point (the comma), and advised option (a) on each of the three points; Claude had suggested the same. Every A12 issue has been raised with Rama and its treatment or OPEN status recorded. P1 keeps the history of the reviewed STUDY and follows A10's record; P2 follows the approved records of A02, A03, A04, A06, A07, A08 and A10; under P3 no open item hides a gap in the evidence that work on the baseline could still fill. |
| Evidence | ChatGPT's step-12 review and Claude's review request of 22-Dec-2026 (not kept as files, D-17); the record as reviewed, SHA-256 {DRAFT_SHA}, before the approval marking; the STUDY, the AUDIT and the six evidence files as committed at `6a25b997` (their hashes, before and after the marking, are in the record's section 24). |
| Rama approval | Rama's answer in the Claude chat on 22-Dec-2026 ({HHMM} IST), after ChatGPT's PASS, on Claude's decision card "Approve the A12 topic package, with option (a) for P1, P2 and P3?": "{WORDS}". The card stated that Claude commits and pushes once ChatGPT passes the exact diff. |
| Affected documents | The A12 topic folder (the RECONCILED TOPIC RECORD, the STUDY, the AUDIT and the six evidence files); the Audit Findings Register (80th version); the Open Issues Register (89th version); the Topic Completion Register (153rd version). |
| Status | APPROVED. A12 closes when ChatGPT has verified the approval commit; the next topic, A13, may then start under D-23. |
"""
s = s.rstrip("\n") + "\n" + D64
files[DR] = s

s = git(TCR)
L = s.split("\n")
a = next(i for i, l in enumerate(L) if l.startswith("## A12 "))
b = next(i for i, l in enumerate(L) if i > a and l.startswith("## "))


def field(name, fn):
    k = [i for i in range(a, b) if L[i].startswith(f"| {name} | ")]
    assert len(k) == 1, name
    v = L[k[0]][len(f"| {name} | "):-2]
    L[k[0]] = f"| {name} | {fn(v)} |"


def status(v):
    v = one(v, "IN PROGRESS, since 2026-12-21: opened on", "IN PROGRESS from 2026-12-21: opened on")
    v = one(v, "Next, M5 (D-61; steps 9 to 13), not started. This version of the entry was submitted for ChatGPT's review of its "
            "exact diff and for Rama's separate approval of its commit.",
            "ChatGPT verified the commit that records them (`6a25b997`, PUSH VERIFIED, 22-Dec-2026). M5 (D-61; steps 9 to 13) "
            "followed on 22-Dec-2026: the study and the audit reconciled with the registers (step 9; 44 checks by program, no "
            "difference), the RECONCILED TOPIC RECORD written (step 10), and the package reviewed and approved as stated above. This "
            "version of the entry was submitted for ChatGPT's review of its exact diff, its commit approved by Rama in advance, "
            "subject to ChatGPT's PASS of that diff.")
    return ("APPROVED BY RAMA, on 2026-12-22 (Decision Register, D-64), after ChatGPT's review of every package file (step 12, "
            "22-Dec-2026: every file passed, no required correction, one minor point, a comma in the AUDIT), with Rama's decisions on "
            "the three points of the record's section 22.1 (P1, P2 and P3, option (a) each); A12 closes once ChatGPT has verified the "
            "approval commit. UNDER REVIEW earlier on 2026-12-22: the topic package (the proposed RECONCILED TOPIC RECORD, DRAFT, "
            "with the STUDY, the AUDIT and their six committed evidence files) submitted for ChatGPT's review of every file "
            "(Document 04, section 4, steps 11 and 12), after the study and the audit had been reconciled (steps 9 and 10); as for A11, "
            "that submission had no commit of its own. " + v)


field("Status", status)
field("STUDY", lambda v: one(one(v, "`A12_STUDY_2026-12-21.md`, DRAFT, in the topic folder",
      "`A12_STUDY_2026-12-21.md`, APPROVED by Rama on 2026-12-22 with the topic package (D-64); where it and the RECONCILED TOPIC "
      "RECORD differ, the record governs; in the topic folder"), "(listed in the STUDY, section 16), all DRAFT.",
      "(listed in the STUDY, section 16), all APPROVED with the package (D-64)."))
field("AUDIT", lambda v: one(one(one(v, "`A12_AUDIT_2026-12-21.md`, Revision 2, DRAFT, in the topic folder",
      "`A12_AUDIT_2026-12-21.md`, Revision 2, APPROVED by Rama on 2026-12-22 with the topic package (D-64), in the topic folder"),
      "IC-01 to IC-28), DRAFT.", "IC-01 to IC-28), APPROVED with it."),
      "Its section 13 holds 29 additions and corrections to the STUDY, whose files are unchanged.",
      "Its section 13 holds 29 additions and corrections to the STUDY, whose content is unchanged; the RECONCILED TOPIC RECORD "
      "applies them (its section 6.2; D-64, P1)."))
field("RECONCILED TOPIC RECORD", lambda v: one(v, "Not started (step 10).",
      f"`{REC}`, APPROVED by Rama on 2026-12-22 (D-64), the authoritative A12 document; written by Claude in step 10 (D-61, M5) "
      "from the committed STUDY, AUDIT, evidence files and registers at `6a25b997`, after the reconciliation checks of step 9; "
      "submitted with the topic package for ChatGPT's review (step 12), which passed it on 22-Dec-2026 with no required correction; "
      "Rama's approval and decisions recorded in it (D-64); committed with the approval. Its section 7 records the check of the "
      "five existing legacy technical records (Document 08, section 9), which stay unchanged. Its section 22.1 put three points to "
      "Rama, who chose option (a) at each on 22-Dec-2026 (D-64)."))
field("Issues raised with Rama", lambda v: one(v, "for the broker's documentation (A12-15), which is no answer or decision of Rama's;",
      "for the broker's documentation (A12-15), which is no answer or decision of Rama's (Rama agreed on 22-Dec-2026, with the "
      "package approval, that the entry stays open: D-64, P3);"))
field("Approval", lambda v: one(v, "None yet. Rama approves or rejects the topic document and package (Document 07, section 6.3).",
      "Approved by Rama on 2026-12-22 (Decision Register, D-64): the complete A12 topic package, after ChatGPT's review of every "
      "file (Document 07, section 6.3)."))
field("Publication reference", lambda v: one(v, "with the STUDY, the AUDIT and their evidence.",
      f"with the STUDY, the AUDIT and their evidence. The approved topic document is `{REC}` in that folder; published with the "
      "approval commit, to be verified by ChatGPT (Document 07, section 6.3)."))
s = "\n".join(L)
s = eol(s, 5, "**Revision history:**", " Hundred-and-fifty-third version, 2026-12-22: A12 APPROVED BY RAMA on 22-Dec-2026 "
        "(Decision Register, D-64), after ChatGPT's review of every package file the same day passed the package, with Rama's "
        "decisions on points P1, P2 and P3 of the record's section 22.1 (option (a) each); the Status field records also ChatGPT's "
        "verification of the register commit `6a25b997`, the reconciliation (steps 9 and 10) and the package submission; the STUDY, "
        "AUDIT, RECONCILED TOPIC RECORD, Issues raised with Rama, Approval and Publication reference fields record the approval; A12 "
        "closes once ChatGPT has verified the approval commit. This version was submitted for ChatGPT's review of its exact diff; "
        "Rama approved its commit in advance, subject to ChatGPT's PASS of that diff. No other entry or topic changed.")
files[TCR] = s

for p, s in files.items():
    q = os.path.join(OUT, p)
    os.makedirs(os.path.dirname(q), exist_ok=True)
    open(q, "w", encoding="utf-8", newline="\n").write(s)
print(len(files), "files written")
for p in sorted(files):
    print(sha(files[p])[:8], files[p].count("\n"), os.path.basename(p))
