# A11 ASSEMBLY - BINDING CORRECTIONS RECORD
(Lead record: given to the assembler and the assembly checker, never to a part checker.)

Opened 11-Dec-2026, 17:27 IST, by Claude. Basis: Rama's decision "Option: A" (17:25 IST; his instruction file
A11_ROUND3_OPTION_A_BINDING_CORRECTIONS_INSTRUCTION_TO_CLAUDE_2026-12-11.txt, SHA-256 cfa0bdeb...; copy in
/mnt/project-files/a11/chatgpt/), on ChatGPT's A11_ROUND3_PACKAGE_REVIEW_NOT_PASS_TO_CLAUDE_2026-12-11.txt
(9d7d5317...). Option A: RECORD NOW; APPLY AT ASSEMBLY.

## 0. Rules for every entry (from Rama's instruction)
- The writer drafts and the checker files stay unchanged; they are independent evidence and are never altered to look
  as if they had contained a correction.
- The assembler (R9) applies each entry exactly, whatever the part checkers find. It does not paraphrase or broaden it.
- The assembler records, for each entry, the STUDY section and statement where it was applied, and quotes the applied
  text. The assembly checker (R10) verifies each one against this record, text for text. Claude's final check verifies
  again. Any failure to apply an entry is reported before anything proceeds.
- If a part checker's verdict also changes the same statement, the assembler applies this record's text and any
  further checker correction that does not conflict with it; a conflict is resolved by Claude by the code (E4) and
  reported to ChatGPT and Rama before assembly.
- Entries hold ChatGPT's exact replacement wording. Claude's precision notes (section 3) are not applied unless ChatGPT
  agrees and Rama decides.
- The assembler's brief and the assembly checker's brief (rounds 9 and 10, not yet written) carry this record, and
  section 4 below is part of the assembly verification checklist.

## 1. BC-01 - P3-S033 (P3 draft, section 2.4 "Trailing (C12): candle callback, best price and the target SL", draft
## lines 287-293; draft SHA-256 0e70458c50677471b364ad0da80382cf5f90c96b59fd6d8e148a51917fac2fa4)
Source: ChatGPT's REQUIRED CORRECTION 2 (review file lines 42-49).
ChatGPT's exact replacement wording:
  "If current_sl is on the ordinary protective side of entry and the candidate passes the existing ratchet comparison,
  it is submitted; otherwise the comparison returns None."
Change, exactly:
(a) delete the words ", and, being above the initial SL, it is sent on" (draft line 290);
(b) insert ChatGPT's sentence, as quoted above, immediately after "(a lowest low at least trigger_pct above entry
    yields an SL below entry)." (draft line 291), so that it qualifies both directions.
Nothing else in P3-S033 changes; the label stays INTERPRETATION.
P3-S033 as it must read after the change (writer's text unchanged except (a) and (b); ChatGPT's sentence in [[ ]]):
  "INTERPRETATION (adverse moves): `distance_pct` is an absolute value (L508), so it also grows when price moves
  against the trade. For a LONG trade whose highest high since registration is at least trigger_pct below entry
  (price fell after the fill and stayed there), the function returns entry x (1 + trigger + steps x step), above entry
  and above every high seen; SHORT symmetrically (a lowest low at least trigger_pct above entry yields an SL below
  entry). [[If current_sl is on the ordinary protective side of entry and the candidate passes the existing ratchet
  comparison, it is submitted; otherwise the comparison returns None.]] The docstring (ST4, L17-20) states no sign,
  and the committed yaml comment says "arm trailing once price moves this fraction toward target"
  (config/system_config.yaml L643): intent sources for the AUDIT. Reachable only with a tracked trade (P3-S012), so
  the KNOWN DEFECT test fails at (c)."
(The semicolon before "SHORT" is the writer's own; it followed the deleted clause.)

## 2. BC-02 - P4-S145 (P4 draft, section 8.3 "Status writes in this code, in execution order (input to A4)", draft
## lines 917-920; draft SHA-256 2a49a0f72a751f26ffdea344e7c681d53518adcbf939e3af6afc1d3a1c41ab27)
Source: ChatGPT's REQUIRED CORRECTION 1 (review file lines 28-40).
ChatGPT's exact replacement wording:
  "Of the direct SQL writes in the structure-exit helper, the write in (2) sets orders.status = 'CANCELLED' without a
  status predicate and without checking the broker cancel result. Separately, the event-driven write in (6) writes the
  status reported by OrderStatusChanged, including CANCELLED."
Change, exactly: the writer's first sentence, "Of the orders CANCELLED writes, only the structure exit's (2) is made by
this code, and nothing guards it against overwriting a row that has meanwhile become COMPLETE or PARTIAL (P4-S039); the
OCO path leaves the row to the monitor's report (P4-S123).", is replaced by ChatGPT's two sentences, with the writer's
two remaining clauses kept as sentences of their own. The second sentence ("Of the trades status writes, ...") is
unchanged; the label stays INTERPRETATION; AP-04 (draft lines 1421-1422) and the L1-029 answer (draft line 1182) need
no change (AP-04 concerns the helper only; the L1-029 answer already names OM's event write).
P4-S145 as it must read after the change (ChatGPT's sentences in [[ ]]; the rest is the writer's text):
  "[INTERPRETATION] (L1-029) [[Of the direct SQL writes in the structure-exit helper, the write in (2) sets
  orders.status = 'CANCELLED' without a status predicate and without checking the broker cancel result.]] Nothing
  guards it against overwriting a row that has meanwhile become COMPLETE or PARTIAL (P4-S039). [[Separately, the
  event-driven write in (6) writes the status reported by OrderStatusChanged, including CANCELLED.]] The OCO path
  leaves the row to the monitor's report (P4-S123). Of the trades status writes, (1) relies on the trigger alone for
  its from-state, and (4) carries its predicate in the WHERE clause."

## 3. Claude's precision notes (NOT applied; for ChatGPT's re-review and Rama's decision; minor, Document 05 s.10)
- N-1 (BC-02): "without checking the broker cancel result". The helper never reads the returned CancelResult (SEM
  L389), but a raised exception from the cancel call skips the write (SEM L390-395). Exact variant, if approved:
  "without reading the cancel call's returned result (a raised exception skips the write)".
- N-2 (BC-01): "otherwise the comparison returns None". Inexact in two cases: (a) when current_sl is above entry
  (after earlier trails, STM L624, or an initial SL that register_trade never checks, L237-300), the candidate can
  still pass the comparison and be submitted; (b) a candidate that passes is tested again after tick rounding and may
  be skipped (L570-574). Exact variant, if approved: "It is submitted only if it passes the existing ratchet
  comparison with current_sl (L521-528) and still passes after tick rounding (L570-574); with current_sl on the
  ordinary protective side of entry, it passes the comparison."
Until both ChatGPT and Rama approve a variant, BC-01 and BC-02 apply ChatGPT's wording exactly as quoted.

## 4. Where applied (filled in at assembly)
| Entry | STUDY section | STUDY statement ID | Applied text = section 1 or 2 | Verified by R10 | Claude's final check |
| BC-01 | | | | | |
| BC-02 | | | | | |
