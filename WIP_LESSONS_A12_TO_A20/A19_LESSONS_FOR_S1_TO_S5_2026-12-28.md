# A19 lessons for S1 to S5 and any later topic

**Status:** working note on the WIP branch `wip/lessons-a12-to-a20`; never merged into main (D-17). The governing documents come first.
**Written:** 28-Dec-2026, by Claude (Opus 5.6), at the end of A19. It adds to the earlier lessons notes and replaces none.

1. **Set the effort before reading old code.** The first AUDIT analysis ran partly at high; Rama had it read again at xhigh. Switch to
   xhigh before the first legacy file of an analysis, and back to high for the writing.
2. **A revised file gets a new file name.** ChatGPT read a superseded AUDIT under the same name and gave a wrong NOT PASS (17 labels, not
   19). Check such a point against the committed text and answer with the quote; do not apply it.
3. **Keep the list of set-aside files inside the program that reads the repository.** Two set-aside tests were read by mistake, and the
   first inventory program had parsed all of them. Exclude them before the first pass, and tell Rama and ChatGPT at once if it happens.
4. **State every exclusion where the counts stand.** The only required point on the topic package was that `ops_dashboard/tests/` is
   excluded from the topic and from all its counts.
5. **A finding about a test is not a finding about the program.** Say it once, clearly, and keep the two apart in every label.
6. **"OPEN" answers a question; it does not decide the opposite.** R-1 OPEN means that separate entries for the conflicts are undecided,
   not that there are none.
7. **Check quotes and line references by program**, extensionless paths included; test the checker with deliberate errors.
8. **Apply no wording change that Rama did not ask for** once ChatGPT has passed the exact diff; name a minor point that is not applied.
9. **One combined issue sheet, one round,** answered by a plain message and read back point by point, took about an hour.

**Reusable scripts:** branch `wip/a19-topic`, `WIP_A19/m5/` (record, package, approval, closure, Sources refresh).
