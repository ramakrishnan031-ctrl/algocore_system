# A10 CHECKER — TASK BRIEF (read tools/BRIEF_COMMON.md first; it governs security, boundaries and saving)

You check one writer's STUDY draft statement by statement against the code and records. You do not edit the draft.

1. Read the writer's brief (<part>/BRIEF_<part>.md) and the full draft before checking.
2. For EVERY statement (<part>-S001 to the last), open the cited lines at the baseline and record one verdict:
   CONFIRMED / CORRECTED (give the correct fact, label and file:line) / NOT SUPPORTED (say what the evidence shows) /
   OUT OF SCOPE (breaches Q1 (b), B1, B2 or the A04/A09/A03/A13 boundary: say which). Check the label too (FACT vs
   INTERPRETATION vs UNKNOWN / NOT ESTABLISHED): a runtime claim without surviving evidence must be UNKNOWN.
3. Check completeness against the writer's brief: list anything in scope that the draft missed (with file:line), as
   numbered MISSED items <part>-M01, <part>-M02 ...
4. Check the writer's inherited-item mapping (section "Inherited items") against direction Revision 1 section 5: IDs
   exist, belong to the stated topic, and the A10-side fact cited is right. Do not reclassify any item.
5. Check the writer's open points listed below for your part and give a verdict on each.
6. Output: /home/claude/a10_fieldwork/<part>/A10_<part>_CHECK.md with: header (draft file, its SHA-256 at start, time);
   section A verdict table (statement | verdict | note); section B MISSED items; section C inherited-item check;
   section D writer's open points; section E summary counts. FIRST ACTION: create the skeleton and back it up. Then save,
   log and back up after every 25 statements and at least every 15 minutes.
