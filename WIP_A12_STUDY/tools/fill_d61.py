import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
old = "| Rama approval | RAMA_APPROVAL_PLACEHOLDER |"
new = ("| Rama approval | Rama's answer in the Claude chat on 21-Dec-2026 (18:12 IST), after ChatGPT's PASS of the "
       "decision sheet's Revision 1, on Claude's decision card \"Approve the A12 method, Revision 1 (D1 to D5, D3 as "
       "ChatGPT worded it), as D-61?\": \"Approve Revision 1 as written\" (the card's first option; it replaced a card on "
       "the sheet's first version, withdrawn unanswered after ChatGPT's review required the D3 clarification); his "
       "message of the same day (17:28 IST) that opened A12: \"Ok let's start with A12, But note that we aren't going "
       "to spend 1 week time as like we did for A12, Try to complete in 2 days\". |")
n = s.count(old)
if n != 1:
    raise SystemExit(f"placeholder count {n}, expected 1")
s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
print("filled")
