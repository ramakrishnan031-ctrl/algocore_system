# A09 AUDIT — intent sources, half (b): the legacy side — CHECK (CHECKER-B)

**Status:** WORKING CHECK of a read-only helper (CHECKER-B) on the writer's draft `A09_AUDIT_INTENT_SOURCES_B_LEGACY_DRAFT.md` (WRITER-B, final save 02-Dec-2026 13:05 IST); for Claude's assembly; not a project record. The draft was not edited. Nothing here is decided, classified or proposed for any register; no conflict between legacy sources is resolved and no source is preferred.
**Date:** 02-Dec-2026 (IST)
**Task:** the checker's role of half (b) of the A09 AUDIT intent-source collection (the IS brief): every row (IS-501 to IS-641, IC-501 to IC-536, CD-501 to CD-548, RS-501 to RS-514, ISB-P1 to ISB-P10, ISB-R1 to ISB-R4) re-read against the legacy source at its cited file and lines; the writer's points and open points resolved by evidence; omissions searched; section 6.1 verified.
**Provenance:** legacy trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf`), read from the local read-only clone with `git show` and `git grep` only (the four credential-file exclusions on every `git grep`; output read through a mask of identifier-shaped text); project records algocore_system `main` at `14c9eaf03bbc9e7657a426c69f4536b7d26294cf` (written `14c9eaf`), read only; the AUDIT allocation manifest, Revision 2 (`A09_AUDIT_ALLOCATION_MANIFEST_REV2.tsv`, 309 items). Nothing was written to, run, imported, tested or installed in either repository; no endpoint was contacted; no test was run (tests read as text only); the legacy `AGENTS.md` is a legacy document only and no personal detail from it or from any legacy text is copied.

## 1. Method

### 1.1 Clone checks

- Before the check (02-Dec-2026, 13:07 IST): legacy clone `git rev-parse HEAD` = `970aabf3c78d777d9d34549e021f7c8e756c7bdb`, `git status --short` printed nothing, `git rev-parse --is-shallow-repository` = `true`, one commit in `git log` (the baseline); algocore_system clone `git rev-parse HEAD` = `14c9eaf03bbc9e7657a426c69f4536b7d26294cf`, branch `main`, `git status --short` printed nothing. After the check: section 7.

### 1.2 What each verdict means

- **CONFIRMED**: the location is right; the paraphrase or quotation is faithful (quotations under 15 words); the date is the one the source gives (or the approved record's, named); the manifest item IDs exist in the manifest and fit; the Kind and the Weight follow the draft's own section 1.3 (a test, a comment or a name never by itself proof of intent). A "note" after CONFIRMED records a precision that changes nothing of substance.
- **CORRECTED**: a location, quotation, date, ID or statement is wrong or incomplete; the exact corrected text and location are given.
- **NOT SUPPORTED**: the cited source does not say what the row says.
- **RE-LABELLED**: the Kind or the Weight is changed (with the reason under section 1.3).
- **MOVED (IC<->CD)**: the row belongs in the other section (the draft's rule, ISB-P7: section 3 only where another legacy source states a different intent; section 4 where only the code contradicts the source).
- Where a row needs both a correction and a re-label, both are given; the row is counted once, under its first-named verdict, in section 6.

### 1.3 How the rows were checked

- Every cited legacy line range was printed from `git show 970aabf:<path>` with line numbers and compared with the row; code facts in IC and CD rows were re-read in the code at the cited lines (and the STUDY statements named were read where the code reading depended on them); manifest IDs were checked by script against column `id` of the manifest (every `A09-AP-nn`, `A09-U-nn`, `A09-Q-nn` and every `A0n XX-nn` the draft cites); topic-record IDs not in the manifest were checked to be cited as context only.
- Script check of the manifest IDs: all 127 distinct `A09-…` IDs the draft cites exist; every `INH`, `OIR` and `REL` citation exists in the manifest except **`REL A06 EV-07`** (CD-510), which is A06's AUDIT record of the double prefix and is not a manifest item (section 2, CD-510). The other non-manifest IDs (A02 T-07, Open Issues A02-03, A06 RS-12, A07 IS-642, A08 IC-502, A08-29) are cited as context or as unchanged records, correctly.
- The draft's Weight column was checked against its own section 1.3: STATES only for a requirement, a locked decision, a build instruction, a design rule (a code comment may state one: "must", "never", "do not", a requirement ID) or a guide's statement of what a key is for; EVIDENCE for a comment, docstring, name, log text or test that describes what the code does or is expected to do; CONTEXT for audits, status lists, running logs and plans not carried out. Rows whose sources include test files but whose Weight names no EVIDENCE for them are RE-LABELLED (the test part only).

## 2. Verdicts per row

### 2.1 Block 1: IS-501 to IS-525

| Row | Verdict | Checked at `970aabf` | Correction or note |
|---|---|---|---|
| IS-501 | CONFIRMED | SPEC L3 to L11 (status, authority, version 2026-04-14 L9), L148 to L154 (the capital file tree) | — |
| IS-502 | CONFIRMED | SPEC L66 to L79 | The row lists five of the six principles (it omits "No encryption" and "Pre-check before change", neither A09's); faithful. |
| IS-503 | CORRECTED | LOCKED L1 to L26; the category keys L32 to L416 | The FACT lists P10 among the locks beyond SPEC's 31, but P10 (L404) sits in LOCKED's `architecture_review` category with P1 to P18, which SPEC L10 counts ("31 (10 G + 3 Q + 18 P)"). Corrected FACT: "SPEC L10 counts 31 decisions (10 G + 3 Q + 18 P), among them P10 and P11a (LOCKED `architecture_review`, L218 to L416); LOCKED counts 181 (L25): it also holds module-level and strategy locks such as OP-LM1, EOD11, INV1 to INV10 and S3 to S13". |
| IS-504 | CONFIRMED | M15 L1 to L17; M16 L1 to L15; M17 L1 to L15; M23 L1 to L18; M20 L1 to L15; M30 L1 to L17; M34 L1 to L16 | Note: M23 and M30 head their lists "LOCKED DECISIONS (verbatim from locked_decisions.yaml)" (M23 L12) and "LOCKED DECISIONS REFERENCED" (M30 L12), M34 "LOCK (MAIN1-MAIN25)" (L15); the quotations M15 L6 to L7, M17 L5 and M20 L14 to L15 are exact. Dating as P07-S041 (the set's 2026-04-17 carried over for modules 15, 17 and 23). |
| IS-505 | CONFIRMED | `docs/trading_system_project_specific_rules.md` L7 to L33, L54 to L59, L142 to L146 | — |
| IS-506 | CONFIRMED | FER L1 to L7, L267; the dated sections L94, L105 | A09-AP-28 fits ("the intent sets held twice" is in its title). |
| IS-507 | CONFIRMED | ARCH L66 to L68, L82 to L88, L97 to L101 | — |
| IS-508 | CONFIRMED | README L30 to L49, L96 to L101 | The date note is right: the approved A08 intent-sources file (L142, L204) dates README L74 2026-07-16. |
| IS-509 | CONFIRMED | PM L1 to L15; SMAP L210 | — |
| IS-510 | CORRECTED | `tests/unit/test_price_math.py` L4, L65, L77; OPLACER L4388 | Quotation: L4 reads "Validates orders/price_math.py (FIX-004)." — not "Validate". Corrected text: the tests' docstring "Validates orders/price_math.py (FIX-004)" (L4) … |
| IS-511 | CONFIRMED | PM L23 to L27 | — |
| IS-512 | CONFIRMED | PATHS L1 to L2 (header 2026-08-07), L294 to L306; SMAP L1127 to L1145, L1414 to L1415 | The quotations ("the sole snap point", "was removed", "The only 3 clamp call sites", "Never-clamp exceptions (test-enforced)") are the text with the bold markup removed. |
| IS-513 | CONFIRMED | PM L30 to L57 | — |
| IS-514 | CONFIRMED | PM L65 to L72 | — |
| IS-515 | CONFIRMED | PM L89 to L116; M30 L120 to L122, L138 to L144 | — |
| IS-516 | CONFIRMED | PM L119 to L124; SYSCFG L206; CFGLOADER L351, L374 to L380; CFGGUIDE L238 to L239; P07-S005 (the constant used instead at A11's and A12's sites; `orders/eod_squareoff.py` L1543, `orders/order_reconciler.py` L2324) | — |
| IS-517 | CONFIRMED | PM L127 to L153 | — |
| IS-518 | CONFIRMED | PM L156 to L159; SYSCFG L204; CFGLOADER L346, L357 to L363; CFGGUIDE L236 to L237; `orders/order_reconciler.py` L3159, L3297, L3314 | — |
| IS-519 | CONFIRMED | PM L162 to L217 | — |
| IS-520 | CONFIRMED | PM L220 to L252; SYSCFG L205 (the comment carries "so an overnight gap-down still fills within the floor"); CFGLOADER L347 to L350, L365 to L372 | — |
| IS-521 | CONFIRMED | PM L255 to L256; `screening/secondary_screener.py` L21 to L26; IA L966 to L972 | — |
| IS-522 | CONFIRMED | PM L259 to L281 | — |
| IS-523 | CONFIRMED | PM L284 to L329; SMAP L1127 to L1140, L1458 to L1467 | — |
| IS-524 | CONFIRMED | PROC L1740 to L1774, L1744 to L1746 | — |
| IS-525 | CONFIRMED | PROC L1786 to L1798, L1840 to L1846 | — |
