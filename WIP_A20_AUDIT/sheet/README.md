# M4 working material (draft, 24-Dec-2026)

- sheet/data.py: plain lines of the 21 findings in 6 groups, 3 questions, 1 contested label; sheet/build.py makes two parts and the trace table.
- Written before ChatGPT's review of the AUDIT. After the AUDIT is committed: compare every line with the final record, then
  `python3 -I -B sheet/build.py "24-Dec-2026, hh:mm IST" OUT AUDIT_FILE SHA8 COMMIT8`, a checker of its own (model: a17/issue_sheet/tools/check_sheet.py),
  and a review request (model: a17/issue_sheet/tools/mk_request.py). ChatGPT reviews the sheet before Rama gets it. Answers by a plain message, no card.
