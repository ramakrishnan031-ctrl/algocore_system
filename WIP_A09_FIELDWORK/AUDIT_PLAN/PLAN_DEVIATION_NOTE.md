# A09 AUDIT — deviation from plan REV2 section 7 (recorded by Claude, 03-Dec-2026 14:53 IST)
Plan REV2 section 7: "Pairs (at most two helpers; the next pair only after both helpers have completed and their final hand-back
notifications have arrived)".
What happened: the two-helper cap was never exceeded, and every checker started only after its own writer's final hand-back and
verified save. But I started some helpers before the other helper of the previous pair had finished:
- RE checker (02-Dec 17:22 IST) started while the FL writer was still running;
- FL checker (02-Dec 17:43 IST) started while the RE checker was still running;
- GA checker (03-Dec 13:46 IST) started while the LR writer was still running;
- LR checker (03-Dec 14:18 IST) and the XC writer (03-Dec 14:16 IST) started while the other was running; the XC writer started
  before the LR writer's final hand-back (the LR draft was complete in its log, but its CHECK did not yet exist).
Effect on substance (INTERPRETATION): no helper checked or relied on an unfinished draft of its own part; the XC writer may have read
the LR DRAFT but not the LR CHECK. Control added: the XC checker and the cross-part check are told to verify XC against the final LR
CHECK and LEAD_NOTES.
Disclosure: reported to Rama in chat on 03-Dec-2026; to be stated in the AUDIT's method section and to ChatGPT at its step-7 review.
From now on the sequence is followed strictly: XC checker only after the XC writer's hand-back; cross-part check alone; then assembly
writer, assembly checker, one at a time.
