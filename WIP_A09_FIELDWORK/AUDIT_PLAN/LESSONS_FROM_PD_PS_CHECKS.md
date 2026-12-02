# Lessons from the PD and PS checks (lead, 02-Dec-2026) — apply in every later part
1. Severity words: use "minor" or "latent" only where the evidence supports the definition; "latent" needs a non-committed
   value, switch or condition. Where neither is supported, write ISSUE with no severity word and state why.
2. KNOWN DEFECT: test conditions (a)-(d) for EVERY ISSUE, stating each test; where a condition has two plausible readings,
   state the outcome under each and flag it for ChatGPT; give no KNOWN DEFECT on a contested reading.
3. Routes most often missed: retry paths that re-derive values (e.g. FIX-069), restart/rehydration paths (gate rows built only
   from rehydrated rows), non-finite (NaN/inf) and non-positive configuration or strategy values (cite A02 L-11), OFF/observe
   mode branches, and handlers an exception can or cannot actually reach (check every call site).
4. Registry/telemetry: config/expected_managers.yaml is A02's file and A15's mechanism (approved A08 AUDIT VO-29); the topic owns
   only its handle and increment.
5. A later-dated intent source replaces an earlier one (A01 rule): record "MATCH with a recorded conflict (IC-…)".
6. Do not state "neither side names the other" or "not stored" without searching all sources and all stores (trades row vs
   evidence record).
7. Every numeric example must be re-derived by plain arithmetic before it is written.
