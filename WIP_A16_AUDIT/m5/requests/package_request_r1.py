"""package_request_r1.py REPO BASE RECORD ISO : the revised step-11 package (9 files) and its review request, after ChatGPT's R1."""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from common import *
REPO, BASE, RECP, ISO = sys.argv[1:5]; DAY, HM = now(); O = OUTROOT + "package_rev1/"; os.makedirs(O, exist_ok=True)
rec = rd(RECP); RN = f"A16_RECONCILED_TOPIC_RECORD_{ISO}.md"; shutil.copy(RECP, O + RN); B8 = BASE[:8]
AUD = os.environ["A16_AUDIT_FILE"]; S = "2026-12-23.md"; E_ = "evidence/"
CHECKED = "e898867305001d851fa3a22714a1b948df71ce116a7abcfe7543f9a1821ec237"; assert sha(AUD) == CHECKED, "not the text the last helper read"
last = rd("/home/user/a16_work/r1/check/A16_AUDIT_REVISION_1_CHECK_ROUND_3_2026-12-23.txt"); assert CHECKED in last and "REMAINING FINDINGS: NONE" in last
assert sha("/mnt/project-files/a16/m5/package/" + RN) == "b2e6359bae60ebe307422293dff247c56b383306e71b74ee2d4ba2ae2f747dd0"
F = [("A16_STUDY_" + S, "", "Revision 1, as committed at 7696aa92; unchanged", "7696aa92"), ("A16_AUDIT_" + S, "", "", None)]
names = subprocess.run(["git", "-C", REPO, "ls-tree", "--name-only", BASE, TOP + E_], capture_output=True, text=True, check=True).stdout.split(); assert len(names) == 6, names
for n in sorted(names, key=lambda n: ("INTENT" not in n, n)):
    f = n.split("/")[-1]; c = "4e488a30" if "INTENT" in f else "7696aa92"; F.append((f, E_, f"evidence, as committed at {c}; unchanged", c))
rows = [f"1. {RN}\n   {sha(RECP)}  {rec.count(chr(10)):,} lines\n   CHANGED (you read b2e6359b); DRAFT, not committed"]
for i, (f, d, note, c) in enumerate(F, 2):
    b = show(REPO, BASE, TOP + d + f)
    if c: assert b == show("/home/user/algocore_system", c, TOP + d + f), f
    else:
        assert shb(b).startswith("228a2412"); b = open(AUD, "rb").read(); note = "CHANGED: Revision 1 (you read 228a2412, as committed at 4e488a30); DRAFT, Revision 1 not committed"
    open(O + f, "wb").write(b); rows.append(f"{i}. {f}\n   {shb(b)}  {b.count(chr(10).encode()):,} lines\n   {note}")
val, scan = rd(W + "out/validator.txt"), rd(W + "out/scan.txt"); chk = rd(W + "out/check.txt"); s9 = rd(W + "out/s9.txt")
assert "RESULT: PASS (0 failed)" in val and "FINDINGS 0" in scan and "FAILS 0" in chk and "CHECKS 53 FAILS 0" in s9, "check output"
A = open(AUD, encoding="utf-8").read().split("\n"); R = rec.split("\n")
def ln(L, s): k = [i + 1 for i, l in enumerate(L) if l.startswith(s)]; assert len(k) == 1, (s, k); return f"L{k[0]:,}"
aL = dict(hist=ln(A, "**Revision history:**"), cw07=ln(A, '- **Intended behaviour and source:** "Best-effort Telegram'), cw44=ln(A, "| CW-44 |"), g3=ln(A, "- The officer's two e-mail reports were compared"),
          rv=ln(A, "- **Revision 1.**"), s134=ln(A, "### 13.4 "), obs=ln(A, "- **Whether the additions"))
rL = dict(hist=ln(R, "**Revision history:**"), src=ln(R, "**Sources:**"), lim=ln(R, "The AUDIT adds limits of its own"), rv=ln(R, "- **Revision 1 of the AUDIT.**"), chk=ln(R, "- **Check.**"), c2=ln(R, "| C2 |"), c10=ln(R, "| C10 |"),
          m=ln(R, "They stay in the AUDIT and are not entered"), p2=ln(R, "- **P2."), p3=ln(R, "- **P3."), aud=ln(R, "| The audit is complete"), rev=ln(R, "| ChatGPT has reviewed every file"), c4=ln(R, "| Evidence and coverage are otherwise complete"), ix=ln(R, "All in this topic's folder"))
rowsnew = "\n".join(rows)
t = f"""A16 TOPIC PACKAGE, REVISION 1: ANSWER TO R1 AND REQUEST FOR CHATGPT'S REVIEW (STEP 12)
Date: {DAY}, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).
Basis: your review of 23-Dec-2026 (NOT PASS, one REQUIRED item, R1; no MINOR item); D-67, M5.
No commit was made since your review: algocore_system main stands at {BASE}. No approval package was
built after your review.

1. THE ANSWER TO R1 IN SHORT
The comparison is made, by reading only. Result: MATCH. Every heading, label, table column, colour and fixed word that the renderer
itself writes in the three approved samples is in its present text, in the same order, from the first to the last character. The
figures shown in the samples (50 %, 100 %, 57 %) follow the present formulas. CW-44 stays MATCH; no result, count, owner or severity
of the AUDIT changed (52 ISSUE, 2 UNKNOWN / NOT ESTABLISHED, 46 MATCH).
What differs is named in the AUDIT, not hidden:
- The briefing has two later blocks that no sample shows: the pre-flight banner (21-Jun-2026) and "STRATEGY STATUS" (24-Jun-2026).
- The evening report has one more status ("Unverified") and more lines inside "NOTES".
- One fixed note line of the dry-run sample, written by the officer and not by the renderer, was taken out on 29-Aug-2026 by a commit
  that gives the reason; the row "Pending" of a job that waits for a redesign cannot appear any more (list emptied the same day).
- No approved sample exists in the baseline for the Telegram texts, the plain-text bodies, the subjects, and for cases such as a
  failed job, a skipped job or a WARN. They could not be compared; this limit is stated.

2. YOUR FOUR INSTRUCTIONS, ONE BY ONE
a. "Record the comparison and its result against CW-44": AUDIT, CW-44 ({aL['cw44']}) and the new section 13.4 (from {aL['s134']}).
b. "Update the relevant limitation": AUDIT 13.1, third point ({aL['g3']}). In the RECORD the limitation stands in section 8 ({rL['lim']}), not in a
   section 13.1; it is updated there.
c. "If the comparison reveals a further mismatch, classify and handle it ... and raise it with Rama where required": the approved
   parts show none. One open point came up: the README of the samples asks for a new dated folder with its own samples for a future
   "redesign" of the officer; the baseline holds none for the later additions, and no source found says whether the rule covers them
   or whether they were approved in another way. It is recorded as UNKNOWN / NOT ESTABLISHED inside CW-44, not counted as an ISSUE,
   and put to Rama as the new point P3 (AUDIT {aL['obs']}; RECORD 22.1, {rL['p3']}). If you hold that it must be a separate finding, please say so.
d. "Reassess the fourth closure condition": RECORD 23.2 ({rL['c4']}): assessed again, met.

3. FILES (nine package files and this request; SHA-256)
{rowsnew}
Files 2 and 4 to 9 are byte-identical to main and to what you passed.

4. EVERY CHANGED PLACE
AUDIT: revision history ({aL['hist']}); CW-07, one source made more exact, because the samples are of the e-mails only ({aL['cw07']}); CW-44 ({aL['cw44']});
  13.1, third point ({aL['g3']}); 13.2, one point added ({aL['rv']}); 13.4, new ({aL['s134']} to {ln(A, "## 14. Evidence index")}). Every line up to section 13.2 keeps its number, so the
  registers' "AUDIT line" references stay right.
RECORD: revision history ({rL['hist']}); Sources ({rL['src']}); 8 ({rL['lim']}); 9.1 ({rL['chk']}, {rL['rv']}); 9.3 (first paragraph, C2 {rL['c2']}, C10 {rL['c10']}); 11.4 ({rL['m']});
  22.1: P2 completed ({rL['p2']}), P3 new ({rL['p3']}); 23.1, two rows ({rL['aud']}, {rL['rev']}); 23.2, fourth condition ({rL['c4']}); 24 ({rL['ix']} and the AUDIT's hash).
One consequence for a register: the Audit Findings Register copies the source cell of CW-07 from the AUDIT. It still holds the text of
4e488a30. I propose to bring this one cell into line in the approval commit, where you see it in the exact diff (RECORD 9.3, C2).

5. HOW THE COMPARISON WAS MADE AND CHECKED
- A script read the renderer as text, took the fixed text of the two HTML functions and of the functions they use, left a gap for each
  value that is passed in, and laid the result over each whole sample: three of three fit; samples altered on purpose were refused.
  Second way: the git history of the renderer since the commit that added the samples (f8babfb, 21-Jun-2026): the function that builds
  the evening e-mail is unchanged since then. No legacy file was run, imported or tested.
- D-67 (D3) and your rule of the STUDY's review (R-01) were kept for the changed AUDIT: independent read-only helpers (Opus 5.6, max),
  one at a time, each with its findings saved on the temporary branch wip/a16-audit-check-r1. Round 1 made the comparison again with
  its own method BEFORE it read Claude's result, and gave seven findings (one required: the note line named above, which Claude's first
  text had missed). Round 2 confirmed six and gave four last points (one required). Round 3: 4 confirmed, 0 open, "REMAINING FINDINGS:
  NONE" on exactly the file sent here (e8988673).
- Record: step 9 again, 53 checks, 53 PASS; the record's own checks, 0 failures; validator with both changed files in place on a separate
  copy: 95 checks, PASS, 0 failed; identifier scan of both files: 0 findings. No helper read the record; your review is its independent
  review.
- SLIPS IN THE CHECK, all of them (AUDIT 13.2 refers to this list):
  Round 1: a listing of tests/unit piped into grep (names only); one git grep, and some searches in older versions of single named files
  with sed, awk or git log -S / -G, without the exclusion options; words in three long lines of docs/SYSTEM_MAP.md looked for with sed
  behind a pipe; Python started twice with an empty program; read-only git status, rev-parse, merge-base, ls-files and ls-tree besides
  log, show and diff.
  Round 2: sed twice behind a pipe (no search); git status, rev-parse and ls-tree; one find listing of docs/approvals (names only); three
  README files read with cat; one long tool output saved by the tool outside the scratch folder.
  Round 3: one git log -S in the history of config/cron_registry.yaml without the exclusion options; three folders listed with ls; one
  grep in algocore_system without the exclusion options.
  Claude: two searches inside docs/approvals/preflight/21-Jun-2026 and some searches in the two single programs ran without the
  exclusion options.
  In every round: no excluded file was opened, no legacy code was run, imported or changed, no endpoint was contacted.

6. THREE POINTS FOR RAMA (record, section 22.1): please give your advice on each. None is decided.
P1. The 17 corrections and additions to the STUDY: you advised (a), keep the STUDY; the record governs. Unchanged.
P2. Closing A16 with A16-01 to A16-16 open and two UNKNOWN records: you advised (b) for now, because of R1. R1 is done. Please advise again.
P3. NEW. What the officer's reports gained after their samples were approved. (a) keep it as an observation under CW-44, without a new
    finding; (b) enter it as a separate minor finding with a treatment. Claude suggests (a): the approved parts stand, and what the
    additions tell the reader is already judged in CW-04, CW-05, CW-18 and CW-20.

7. WHAT FOLLOWS A PASS (nothing starts before it)
Rama's explicit approval with P1, P2 and P3; the approval commit package for your exact-diff review; commit, push, your PUSH VERIFIED;
the separate closure commit (Topic Completion Register only), verified; then the Sources refresh. A17 does not start before that.

8. ANSWER ASKED FOR
- PASS or NOT PASS for the package, with one line for files 1 and 3, and one for the seven unchanged files.
- Every REQUIRED and every MINOR point in one list, each with the file, section and exact text.
- Your advice on P1, P2 and P3.
- A short plain-English result for Rama.
END
"""
write(O + f"A16_TOPIC_PACKAGE_REVISION_1_REVIEW_REQUEST_{ISO}.txt", t)
