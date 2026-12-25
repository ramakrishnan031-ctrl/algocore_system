# A14 AUDIT, state of work (own temporary notes; branch wip/a14-audit, never merged)
- 25-Dec-2026 12:33 IST. Baseline 970aabf3c78d777d9d34549e021f7c8e756c7bdb (D-21, D-74); main = 8c7fcaa09e99034b4bfea082ab860d86d216f700.
- Intent sources: is_src f1 to f5 written and checked (327 rows, 664 quotes). ic/ic.txt: 20 conflicts (last column = record that holds it).
- Records part by part in draft/ (<part>_1.md records, <part>_match.md MATCH rows, <part>_0.md table or text of section x.1; te_4.md = text of section 11.4). DONE: SV (4 ISSUE, 9 MATCH), DV (8 ISSUE, 1 UNKNOWN, 6 MATCH), WT (10 ISSUE, 1 UNKNOWN, 13 MATCH), OW (4 ISSUE, 1 UNKNOWN, 7 MATCH), NC (4 ISSUE, 6 MATCH), JN (6 ISSUE, 1 UNKNOWN, 7 MATCH; no JN-05, it is an observation in 10.1), TE (6 ISSUE, 1 UNKNOWN, 2 MATCH). sv_0.md and dv_0.md (tables of sections 5.1 and 6.1) DONE. Coverage tables in tpl/ DONE (points, questions, checks, defects, inh_a, inh_r, inh_c, oir; tools/chk_inh.py). NEXT: add the newly found passages about receipt (IS-317 on, family 2.13; IC-11, DV-10, TE-03, SV-36), write tpl/rama.txt and tpl/comp.txt, then audit_tpl.md, is_tpl.md, values.txt and the build script (tpl_a20/ = the A20 originals).
- KNOWN DEFECT: given (provisional) for SV-01, DV-01, WT-01 and NC-01; contested: DV-02 (KD-1, switch taken as delivered) and WT-05 (KD-2, 30-second limit).
- Record prefixes: SV severity and channels (section 5); DV results and delivery state (6); WT watcher (7); OW order and waiting (8); NC calls that cannot send (9);
  JN job alerts and square-off notices (10); TE traces, readers, texts (11).
- Order: priorities A to G of ChatGPT's direction (a14/study/chatgpt_reviews/). Method: Document 04 section 5, Document 08 section 6, pattern a20/audit/.
- Questions for Rama so far: Q-01 (switch off: also files and mails, or Telegram only; handed over by A03 E-01); Q-02 (OW-01: was the message meant to come before or after the action at the 13 places).
- D-07: no value, address, chat id, label or name; [EMAIL ADDRESS REDACTED] and so on.
- The direction names the baseline with a slip; name it in the request.
