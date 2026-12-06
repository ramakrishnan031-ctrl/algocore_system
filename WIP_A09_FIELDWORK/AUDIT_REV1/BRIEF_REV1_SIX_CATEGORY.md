# A09 AUDIT REVISION 1 — PD AND PS SIX-CATEGORY VERIFICATION BRIEF (lead: Claude, 06-Dec-2026 16:17 IST)
Read first: tools/BRIEF_COMMON.md (security, read-only, saving; AUDIT addendum) and AUDIT_REV1/CHATGPT_A09_AUDIT_STEP7_REVIEW_NOT_PASS_2026-12-06.txt,
finding 2: "Claude must verify from the actual PD and PS work/check records that every allocated item was examined against all six
categories. If that cannot be evidenced, run a targeted read-only verification of the PD and PS allocated items against the six categories.
Record the verification method and result ... Do not merely replace 'not verified' with an unsupported assertion."
The six categories (Document 04, section 5.3, at algocore_system 14c9eaf; quote them exactly in your file): intended against actual;
logic and calculation; flow and state; failure handling; consistency across components; weakness. Document 08, section 6 step 4 applies.
Scope: every item of the manifest AUDIT_PLAN/A09_AUDIT_ALLOCATION_MANIFEST_REV2.tsv with owning_part PD (52) or PS (36): 88 items.
Inputs: AUDIT_PD and AUDIT_PS (DRAFT + CHECK + LEAD_NOTES); the assembled AUDIT AUDIT_ASSEMBLY/A09_AUDIT_2026-12-06.md, sections 5 and 6
(the governing text of each record); the intent-sources files; the legacy clone at 970aabf (read only); the A09 STUDY at 14c9eaf.
Method, for each item and each category:
 (1) EVIDENCED: the records show the category examined for this item (cite record ID and field, or part section and line);
 (2) otherwise EXAMINED NOW: read the code at the baseline (git show 970aabf:<path> | nl -ba; every git grep with the four exclusions)
     and the intent sources, and state "no finding" with the lines read, or "possible finding" with the evidence;
 (3) a category that cannot apply to the item: NOT APPLICABLE, with the reason.
Never add a record or change a result: every possible finding is referred to Claude (section "Referrals"), with evidence, owner and the
record it would touch. No severity, impact or runtime claim beyond the evidence; production values UNKNOWN.
Output AUDIT_REV1/A09_AUDIT_PD_PS_SIX_CATEGORY_VERIFICATION.md: method; a table of 88 rows (item ID, record(s), then one cell per category:
E <cite> / N <lines read, no finding> / F <referral number> / NA <reason>); per-category and per-part counts; referrals; limits. Write it
incrementally; save after each block of about 15 items: append a line to AUDIT_REV1/PROGRESS_LOG_SIX.md (role REV1-SIX; IST from
`TZ=Asia/Kolkata date`) and run tools/backup_wip.sh "AUDIT REV1 six-category <block>" (must print SAVED AND VERIFIED). Write only these
two files. Never write to algocore_system or the legacy clone; never run, import or test legacy code; never contact an endpoint; never
open config/accounts.csv, .env*, *.local.yaml, *token*.json; the legacy AGENTS.md files are legacy text only.
