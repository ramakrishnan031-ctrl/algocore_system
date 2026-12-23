"""Builds the A16 AUDIT, Revision 1, from the committed AUDIT (git show BASE), with exact single replacements. audit_rev1.py OUT"""
import subprocess, sys
BASE = "ef0e4e97cbc57daa739e1dd5b60f5d045d0feb9c"
P = "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A16_SCHEDULER_CRON_REGISTRY_AND_SCHEDULED_JOB_CONTROL/A16_AUDIT_2026-12-23.md"
S = subprocess.run(["git", "-C", "/home/user/algocore_system", "show", f"{BASE}:{P}"], check=True, capture_output=True).stdout.decode("utf-8")
def rep(a, b):
    global S
    assert S.count(a) == 1, (S.count(a), a[:80]); S = S.replace(a, b)
rep("**Revision history:** First version, 23-Dec-2026: written by Claude.",
    "**Revision history:** First version, 23-Dec-2026: written by Claude; committed at `4e488a30`. Revision 1, 23-Dec-2026: after ChatGPT's review of the topic package, Claude compared the text of the officer's two e-mail reports with the three approved samples, by reading only. Changed: CW-44, the third point of section 13.1, one point added to section 13.2, the new section 13.4, and this line. No record was added or taken out, and no result, count, owner or severity changed.")
rep("| MATCH for the structure; whether the present text equals the samples was not compared; A16; the counts,",
    "| MATCH: the structure and the fixed wording of all three samples are what the present text builds, character by character; the briefing has two later blocks that no sample shows, and nothing of a sample was changed or taken out for them (section 13.4); A16; the counts,")
rep("so at the baseline it stays below 100 % on every day (OF-S038), while the approved sample of a clean day shows 100 % |",
    "so at the baseline it stays below 100 % on every day (OF-S038), while the approved sample of a clean day, which has no such job, shows 100 % by the same formula |")
rep("- The present text of the two reports was not compared with the approved samples (CW-44): two samples show a clean day of June 2026, the third a dry run for 19-Jun-2026 with three missed jobs, and the renderer was not run.",
    "- The officer's two e-mail reports were compared with the approved samples by reading only (CW-44; section 13.4); the renderer was not run. For the Telegram texts, the plain-text bodies and the subjects the baseline holds no approved sample of the officer, so they could not be compared.")
rep("and nothing was drafted by a helper beyond the proposed wording of its findings.\n",
    "and nothing was drafted by a helper beyond the proposed wording of its findings.\n"
    "- **Revision 1.** One independent read-only helper (Claude Opus 5.6, effort max) made the comparison of section 13.4 again with a method of its own, and read all changed places of this file until it had no open finding on the text as it stands here.\n")
rep("7. Whether any record repeats an earlier finding that section 5.4, 6.4 or 7.4 leaves with its owner.\n",
    "7. Whether any record repeats an earlier finding that section 5.4, 6.4 or 7.4 leaves with its owner.\n" + r'''
### 13.4 The comparison of the two reports with the approved samples (CW-44; Revision 1)

- **What was compared, and how.** On 23-Dec-2026 Claude compared the text of RND at `970aabf3` with the three samples in `docs/approvals/cron_officer/20-Jun-2026/` (IS-250). A script of the working material read RND as text, took the fixed text of the two HTML functions and of the functions they use, left a gap for each value that is passed in, and laid the result over each whole sample. As a second way, the changes of RND between `f8babfb` (21-Jun-2026), the commit that added the samples, and the baseline were read with read-only `git` commands. No legacy file was run, imported or tested.

| Sample (HISTORICAL) | Built by | Parts, order, headings, labels, table columns and colours (FACT) | The completion figure (FACT) |
|---|---|---|---|
| `sample_morning_briefing.html` | RND L587-634 | equal from the first to the last character: the blue head; "TODAY'S PLAN" with four figures and the bar; "✅ ALREADY COMPLETED"; "⏳ PENDING TODAY"; the last line with "EOD report ≈ 18:50 IST" | 50 %: 4 of 8 |
| `sample_clean_eod.html` | RND L439-551 | equal from the first to the last character: the head; "SUMMARY" with five figures and the bar; "FAILED", "MISSED", "SKIPPED BY DESIGN"; "CHANGE LOG (vs yesterday)"; "PER-TASK BREAKDOWN" with five columns; "EXCLUDED FROM MONITORING"; "NOTES"; the five last lines | 100 %: 5 of 6, less one pending |
| `dryrun_friday_19jun.html` | RND L439-551 | equal from the first to the last character: the same parts, with the three missed jobs listed | 57 %: 17 of 31, less one pending; the nine jobs without a signal and the one untracked job count as not completed, as in the present formula (OF-S038) |

- **Result.** MATCH. FACT: every heading, label, column, colour and fixed word of the three samples is in the present text, in the same order, and the figures that the samples show follow the present formulas. The function that builds the evening e-mail is unchanged since `f8babfb`.
- **What the present text has beyond the samples.** FACT, in the briefing, two blocks: the pre-flight banner above the head (RND L554-584, L628; commit `45806bb` of 21-Jun-2026; `docs/SYSTEM_MAP.md` L1569) and the table "STRATEGY STATUS" before the last line (RND L620-623; commit `f503130` of 24-Jun-2026; `docs/CONFIG_GUIDE.md` L637-640). The banner stands in every briefing of the baseline, the table in every one for which it can be built (OFF L728-734; CW-20). FACT, in the evening report: one more status, "🆕 Unverified", for lines found in the live crontab (RND L154; CW-41), and more lines inside the part "NOTES", on the sizing mode, the output retention and the roster (OFF L710-725). The row "⏸ Pending" of a job that waits for a redesign, which both evening samples show, cannot appear at the baseline, because the list of such jobs is empty (OF-S024; CW-43).
- **Whether the two blocks needed a sample of their own.** HISTORICAL: the README of the samples says that a future redesign of the officer "must create a new dated subdirectory" with its own samples (L7-10). FACT: the baseline holds samples of the officer of 20-Jun-2026 only; the samples of the pre-flight in `docs/approvals/preflight/21-Jun-2026/` show the pre-flight's own report and not the banner in the briefing. UNKNOWN / NOT ESTABLISHED: whether an added block is a "redesign" in that sense, and whether the two blocks were approved in another way; no source found says it. This is recorded here as an observation on CW-44 and not counted as an ISSUE: every approved part stands as it was approved, and both blocks are documented. What the blocks tell the reader is judged in CW-04, CW-05 and CW-20. The point is put to Rama with the topic package (RECONCILED TOPIC RECORD, section 22.1, point P3).
''')
open(sys.argv[1], "w", encoding="utf-8", newline="\n").write(S)
