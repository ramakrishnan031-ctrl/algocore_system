# M4 working material (24-Dec-2026, in line with AUDIT Revision 1)

- data.py: plain lines of the 19 findings in 6 groups, 3 questions, 1 contested label, 5 conflicts left open; build.py makes two parts and the trace table.
- After the AUDIT commit: `python3 -I -B build.py "24-Dec-2026, hh:mm IST" OUT AUDIT_FILE 10925836 COMMIT8`, then `check_sheet.py OUT AUDIT_FILE`
  (20 of 20), then `mk_request.py hh:mm OUT 10925836 COMMIT8`. Sent together with the post-push report. ChatGPT reviews the sheet before Rama gets it.
  With ChatGPT's reply: a recs file (CG, CQ word for word) as build.py's 6th argument and the reply as check_sheet.py's 3rd. Answers by a plain message, no card.
