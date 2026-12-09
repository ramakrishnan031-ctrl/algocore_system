import sys, json, re
sys.dont_write_bytecode = True
sys.path.insert(0, "/home/claude/a10_fieldwork/AUDIT_ASSEMBLY/work")
from catalogue import C

DATE = sys.argv[1] if len(sys.argv) > 1 else "2026-12-09"
OUT = f"/home/claude/a10_fieldwork/AUDIT_ASSEMBLY/evidence/A10_AUDIT_INTENT_SOURCES_{DATE}.md"
W = "/home/claude/a10_fieldwork/AUDIT_ASSEMBLY/work"
PARTS = ["AE", "AS", "AL", "AX"]
SECT = {"AE": "5", "AS": "6", "AL": "7", "AX": "8"}

CHECKREF = {
 "OP_1434": "AE check A.1, AE-02 (an additional intent source for MATCH part (iv)); C, comments (3)",
 "SP_415": "AE check C, comments (2)", "RS24": "AE check A.1, AE-07 (location L842; its subject: screening); C, Rama's recorded intent",
 "YML_46": "AE check C, YAML; A.1, AE-16 (3); D, AE-M01 (also named in part AX's search record, section 8.1.3, not used there)",
 "YML_665": "AE check C, YAML", "YML_738": "AE check A.1, AE-16 (4); C, YAML", "BL_31": "AE check A.1, AE-16 (1); C, YAML",
 "STR_ENDTIME": "AE check C, strategy files", "MW_28": "AE check C, comments (1); D, AE-M01", "ZA_539": "AE check A.1, AE-05 (1); C, comments (4)",
 "RL_177": "AE check A.1, AE-06 (3) and AE-16 (2)", "MIS_26": "AE check D, AE-M01", "T_FIX073": "AE check C, tests",
 "IA26_1218": "AE check A.1, AE-15; C, documents", "REC_A02K36": "AE check C, earlier approved records; D, AE-M01",
 "LD_OPLM3H": "AS check A.1, AS-04 and AS-20; C.1 (d)", "M21_OP5": "AS check A.1, AS-31 (step 7); C.2", "M21_TST": "AS check A.1, AS-31 (L183)",
 "OP_LM2D": "AS check A.1, AS-02 (note: narrower than the locked text); C.1 (d)", "OP_NS4": "AS check A.1, AS-15; C.1 (d)",
 "OP_966": "AS check A.1, AS-09 (its scope: FundManager's leverage map); C.2", "OP_3927": "AS check A.1, AS-09; C.1 (d)",
 "TN_348": "AS check A.1, AS-08 (the synchronous `send`, L348-L396)", "AUD05_632": "AS check C.1 (c) and D, AS-M01 (L668's dashboard clause)",
 "YML_386": "AS check A.1, AS-08; C.1 (a)", "CL_987": "AS check A.1, AS-08; C.1 (a)", "CFGR_79": "AS check A.1, AS-01; D, AS-M01",
 "CFG_GUIDE": "AS check C.1 (c)", "YAML_GUIDE": "AS check C.1 (c)", "OIR_A0426": "AS check A.1, AS-09; C.1 (g), (h)",
 "LD_EV4": "AL check A.1, AL-01 (its subject: subscriber exceptions); A.2.8", "LD_FFNS": "AL check C, documents (1); A.1, AL-01; A.2.1 (d)",
 "OP_NS13": "AL check C, comments (3); A.2.8", "OP_774": "AL check C, comments (2); A.1, AL-09", "OP_1061": "AL check C, comments (1); A.1, AL-14; A.2.8",
 "T_FIX130": "AL check A.2.1 (the test exercises the monitor only)", "OIR_A0923": "AL check C, earlier records (4) (A09-07)",
 "STR_RR": "AL check C, strategy files; A.2.4", "MON_84": "AL check C, comments (5); A.2.1 (c)", "SS_630": "AL check C, comments (4); A.2.5",
 "FM_1565": "AL check C, comments (4); A.1, AL-14", "IA26_1548": "AL check C, documents (4); A.1, AL-10; A.2.1 (c)",
 "SM_1409": "AL check C, documents (3); A.2.1 (d)", "BL14_AUDIT": "AL check C, documents (2)", "FSA_173": "AL check C, documents (5)",
 "REC_A04MO13": "AL check C, earlier records (1); A.2.1 (d)", "REC_A04VOC": "AL check C, earlier records (2); A.2.1 (c)",
 "REC_A09_16": "AL check C, earlier records (3); AX check A.1, AX-01 correction 2", "REC_A03P07": "AL check C, earlier records (4); A.2.5",
 "REC_A03R04": "AL check C, earlier records (5); A.1, AL-07",
 "MOD_LOCK": "AX check A.1, AX-06 (module 19 L49, module 24 L169, module 37 L46 added)", "FM_1042": "AX check A.1, AX-01 correction 1 (L1042)",
 "EXC_DOC": "AX check A.1, AX-01 correction 3 (the date)", "REC_A05XC06": "AX check A.1, AX-07 (`config/expected_managers.yaml` L335-L342)",
 "A2_DESIGN": "AX check A.1, AX-01 correction 1 (L3, L34, L58, L66, L77, L98, L107, L130)", "YML_469": "AX check A.1, AX-01; C, YAML",
 "EVT_252": "AX check C, item 3 (considered; no record changed)", "IA26_P504": "AX check C, item 2; A.4", "A1E1_DESIGN": "AX check C, item 1",
 "REC_A04DATE": "AX check A.1, AX-01 correction 3; C, earlier approved records",
}

def part_of(c):
    m = re.match(r"^(AE|AS|AL|AX)(\d+)$", c)
    if m: return m.group(1), int(m.group(2))
    if c in PARTS: return c, None
    return None, None

entries = []
for (key, fam, src, date, states, label, cites) in C:
    parts = sorted({part_of(c)[0] for c in cites if part_of(c)[0]}, key=PARTS.index)
    checks = [c for c in cites if c.endswith("c") and c[:2] in PARTS]
    if len(parts) >= 2: sec = "2.1"
    elif len(parts) == 1: sec = {"AE": "2.2", "AS": "2.3", "AL": "2.4", "AX": "2.5"}[parts[0]]
    else: sec = "2.6"
    _esc = lambda x: re.sub(r"(?<!\\)\|", r"\\|", x)   # a bar inside a table cell is escaped (GFM)
    entries.append(dict(key=key, fam=fam, src=_esc(src), date=date, states=_esc(states), label=label, cites=cites, parts=parts, checks=checks, sec=sec))

order = ["2.1", "2.2", "2.3", "2.4", "2.5", "2.6"]
n = 0
IS = {}
for s in order:
    for e in entries:
        if e["sec"] == s:
            n += 1; e["IS"] = f"IS-{n:03d}"; IS[e["key"]] = e["IS"]

def citing(e):
    out = []
    for p in PARTS:
        rows = [part_of(c)[1] for c in e["cites"] if part_of(c)[0] == p]
        if not rows: continue
        nums = [str(r) for r in rows if r is not None]
        txt = f"{p} (section {SECT[p]}.9 row {', '.join(nums)})" if nums else f"{p} (in its text: section {SECT[p]}.{'7' if p=='AE' else '1.3'})"
        out.append(txt)
    for c in e["checks"]:
        out.append(f"{c[:2]} check")
    return "; ".join(out)

FAMNAME = {"CFG": "configuration", "ENV": "environment variable (key)", "STR": "strategy file", "DOC": "document / legacy technical record",
           "CMT": "comment / docstring", "NAM": "name", "LOG": "log / alert text", "TST": "test (stated expectation)", "REC": "earlier approved record",
           "RAMA": "Rama's recorded intent"}

def row(e):
    return f"| {e['IS']} | {FAMNAME[e['fam']]} | {e['src']} | {e['date'] or '—'} | {e['states']} | {e['label']} | {citing(e)} |"

HDR = "| IS | Family | Source (file:line at `970aabf`, or the record) | Date (if known) | What it states | Label | Parts citing it |\n|---|---|---|---|---|---|---|"

# row -> IS map for the parts' n.9 tables
rowmap = {}
for e in entries:
    for c in e["cites"]:
        p, r = part_of(c)
        if p and r is not None:
            rowmap.setdefault(f"{p}{r}", []).append(e["IS"])
checkIS = {p: sorted(e["IS"] for e in entries if f"{p}c" in e["cites"]) for p in PARTS}
json.dump({"rowmap": rowmap, "IS": IS, "checkIS": checkIS, "sec": {e["IS"]: e["sec"] for e in entries}, "n": len(entries)}, open(f"{W}/is_map.json", "w"), indent=0)

def I(*keys): return ", ".join(IS[k] for k in keys)

IC = [
 ("IC-001", I("M21_OP3","M21_OP5"), I("OP_OP1","OP_890"), "`place()`'s contract: the build instruction's `PlacementResult` and \"DO NOT raise\" (OP3, OP5 step 7) against OP1's \"→ None\" and the docstring's raise on a broker failure; undated, so no date settles the order", "AE-01: both recorded, none chosen"),
 ("IC-002", I("LD_OPLM2","OP_LM2D"), I("SP_1465","OP_1434","A2_DESIGN"), "every path (every BrokerError) releases, against the timeout route's kept reservation (A-2, FIX-068, the A2 design, all later than OP-LM2)", "AE-02 (iv) and AX-01 (ii): MATCH with a recorded conflict, recorded in both (CONFLICT — reported to Claude; OPEN POINT — for Claude)"),
 ("IC-003", I("M21_OP2"), I("LD_OPLM1","LD_OPLMH"), "the kill switch REQUIRED against the locked optional parameter; the locked file's \"locked wins\"", "AE-21, AS-23: MATCH with a recorded conflict"),
 ("IC-004", I("OP_1099"), I("OP_4038"), "\"Best-effort: if LTP unavailable, skip check and proceed\" against FIX-180's record that silently disabled guards were an incident", "AE-06 (i): ISSUE (the code resolves it to a silent skip)"),
 ("IC-005", I("RS24"), I("SP_1487"), "the reading of Rama's A07 RS-24 (RS-04; only the order is retried) against the FIX-069 comment's \"idempotent\" re-queue, for A10's rows; A07 RS-24's subject is screening (corrected at check)", "AE-07 (i): ISSUE on the flow-and-state weakness; A07 RS-24 applied to A10's rows only as INTERPRETATION"),
 ("IC-006", I("PIPE_263"), I("PIPE_263"), "the pipeline audit's L269 (\"All pre-submit gates run after the trade DB row is created\") against its own diagram, L275-L276 (the R:R gate before `create_trade`)", "AE-11 (i): the source conflicts with itself"),
 ("IC-007", I("SCH_130"), I("OP_966","FM_504","DB_490"), "`margin_reserved` \"qty * entry * 0.20\" against the leverage-aware unbuffered margin that H-3 names as its replacement", "AE-31: MATCH with a recorded conflict"),
 ("IC-008", I("OP_1061"), I("OP_1061"), "the PENDING write \"ensures OrderMonitor can recognize the order\" against \"Non-fatal: continue with placement even if status update fails\"", "AE-08 (i): ISSUE (resolved one way)"),
 ("IC-009", I("YML_675"), I("YML_675"), "override keys \"WARNED at startup\" (L686-L687) against \"MUST match\" (L695, L700, L704)", "AE-14 (A02 L-14's conflict, A02's; A10's side recorded)"),
 ("IC-010", I("OP_OP3","OP_OP4","OP_OP10","OP_631","OP_703","OP_208"), I("OP_883","OP_928","OP_706"), "the module docstring's and IC8's stale texts against the later comments beside the code (SPW6, the tick snap moved to the adapter, the sector at insert)", "AE-09: resolved in the code's favour by the later texts"),
 ("IC-011", I("OP_1073","YML_42","CL_90","MW_28"), I("YML_46","MIS_26"), "the 15:15 cut-off set \"2 minutes before EOD squareoff at 15:17\" against the later primary MIS square-off at 15:09 (28-Aug and 03-Sep-2026); L46 keeps 15:15 as a separate mechanism", "AE-36 (added at check: AE-M01): ISSUE (latent) proposed (OPEN POINT — for Claude)"),
 ("IC-012", I("LD_P8P13","CO_DOC","FEE_DOC","STR_PROT","CFG_GUIDE","YAML_GUIDE"), I("OP_OP9","LIM_DOC"), "per-strategy selection with CO as the default, against LIMIT_TRIPLE as the default with per-strategy selection deferred; findings records naming the divergence without settling it: " + I("AUD05_632","IA26_1253","MP_X6","EXPM_198"), "AS-01: ISSUE (the sources conflict; the code resolves it one way)"),
 ("IC-013", I("OP_BL19","BL_38"), I("OP_1307"), "the loop \"scoped ONLY to BrokerRateLimit429Error\" and \"429-only failures\" against FIX-072's added 16388 retry on the same budget", "AS-03 (ii): ISSUE (minor); the 16388 retry itself MATCH with a recorded conflict"),
 ("IC-014", I("OP_BL19"), I("OP_BL8"), "OP-BL19c's \"optional hard_kill\" on exhaustion against OP-BL8e's \"hard_kill ONLY fires when DB persist fails\" (same date)", "AS-03 (iii): resolved one way (the code follows OP-BL8e)"),
 ("IC-015", I("M21_OP8"), I("OP_BL19","OP_1477"), "\"Place is NOT auto-retried\" against the 429 and 16388 retries with their duplicate-safety premise", "AS-03: MATCH with a recorded conflict (the premise UNKNOWN, A10-U-08)"),
 ("IC-016", I("EE_DOC","OP_BL8"), I("LD_OPLM3","CO_DOC","T_OP735"), "a soft failure with success=False (EE3, OPC4, OP-BL8f) against OP-LM3's soft success (success=True) and FIX-016's removal of the TGT from `execute` (three readings)", "AS-04 (corrected at check): ISSUE (minor), with a MATCH part"),
 ("IC-017", I("CO_DOC"), I("LIM_DOC","OP_883"), "the CO protocol ignores `entry_order_type` (always \"SL\") against SNR-V2's MARKET entry that fills at the LTP", "AS-05 (ii): latent; resolved one way, unwarned"),
 ("IC-018", I("M21_OP5"), I("OM_DOC","OP_BL8"), "the orders row PENDING before the adapter call and SUBMITTED after, against the broker-id key (OMgr3) and the post-acceptance atomic persist (BL-8)", "AS-06, AS-07: the later design replaces the earlier (INTERPRETATION; recorded conflict)"),
 ("IC-019", I("OP_OP7","LD_OPLM2"), I("OP_BL8"), "FAILED, release, cancel (OP7, OP-LM2) against cancel before \"the existing FAILED+release flow\" (OP-BL8c)", "AS-08: MATCH with a recorded conflict"),
 ("IC-020", I("LIM_DOC"), I("CO_DOC","IDS_111"), "OPL4's tag = the full trade id against FIX-093's truncation to 16 characters", "AS-19: MATCH with a recorded conflict"),
 ("IC-021", I("LIM_DOC"), I("OP_NS4"), "SNR-V2's MARKET entry at price 0 (and A08 RT-32's sources) against the broker's refusal of a bare MARKET order (A04 OA-16's source; OP-NS4's note)", "AS-15: ISSUE (latent)"),
 ("IC-022", I("M21_OP5","M21_TST"), I("OP_1434"), "OP5 step 7 and the test list (FAILED and release on a timeout) against FIX-068 (do not mark FAILED, do not release)", "AS-31 (corrected at check): MATCH with a recorded conflict"),
 ("IC-023", I("EXC_DOC","LD_G7"), I("A2_DESIGN"), "the `BrokerTimeoutError` docstring's G7 backoff (2026-04-17) against the A2 design's no retry on a timeout (2026-07-02)", "AX-01 (i): MATCH with a recorded conflict"),
 ("IC-024", I("LD_P11b"), I("OP_1789"), "P11b's force-exit of a partial fill at timeout (FULLY FAILED, release all) against FIX-028's protection of the filled quantity with the trade OPEN (2026-05-14)", "AX-06 (1): MATCH with a recorded conflict; AL-14 reads OPEN after a partial the same way"),
 ("IC-025", I("OP_1789"), I("OP_NS5"), "the FIX-028 docstring's retry and soft_kill for an exit-placement failure against OP-NS5's `hard_kill` (updated 22-Jul-2026)", "AL-09 (corrected at check): ISSUE (minor)"),
 ("IC-026", I("MON_341"), I("MON_341"), "an orphaned PENDING row: detect-only (L341-L356) against \"must be marked FAILED with capital released\" (L399-L403)", "AX-06 (5): A04's texts, recorded by A04 (IC-14 within CS-08); handed off"),
 ("IC-027", I("OP_1061"), I("SS_630","FM_1565"), "A10 writes PENDING while working (FIX-071) against the readers' texts that describe the placed-but-unfilled status as PENDING_FILL", "AL-14 and AL-12 (added at check; AL-M02): counted on the readers' side (A03 P-07, A09 RE-11); handed off (OPEN POINT — for Claude)"),
 ("IC-028", I("OP_LM2D"), I("LD_OPLM2"), "the module-docstring copy of OP-LM2 (\"Every BrokerError and soft-failure path\") against the locked \"every path\"", "AS-02 (noted at check: narrower; (d) unaffected)"),
]

RS = [
 ("RS-01", "Decision Register D-48 (09-Dec-2026)", "A10's opening: the 140-item handoff list, boundaries B1 and B2, the helper-pair method", IS["DR_D48D49"], "all parts"),
 ("RS-02", "Decision Register D-49 (09-Dec-2026)", "Q1 (b): all protective placement, the first included, is A11's; the post-fill carve-out (ii); the eleven inherited exit-code items as A11 pointers, explained; the STUDY assembly method", IS["DR_D48D49"], "all parts"),
 ("RS-03", "Decision Register D-44 P4 (01-Dec-2026)", "the circuit-proximity split: A07 the pre-fill decision; A09 the constant and the clamp; A10 the post-fill use and the caller sequence", IS["DR_D48D49"], "AL (AL-20)"),
 ("RS-04", "A07 RS-24 (`A07_AUDIT_INTENT_SOURCES_2026-11-24.md` L842; A07-Q15; 24-Nov-2026)", "on a rate-limit retry, option B: keep the first screening decision and retry only the order (its subject: screening)", IS["RS24"], "AE (AE-07, corrected at check)"),
 ("RS-05", "A07 RPQ-1 (24-Nov-2026, as the A07 records give it)", "the circuit-proximity check was meant to be repeated on the fresh price (the pre-fill decision, A07's)", "—", "AL (cited for A07 RP-09's post-fill side only, section 7.1.3)"),
 ("RS-06", "Open Issues Register A09-23", "which target formula governs: Rama's answer OPEN", IS["OIR_A0923"], "AL (AL-20); AX (section 8.2.4)"),
 ("RS-07", "Open Issues Register A09-07 (07-Dec-2026)", "counting at the moment of a fill: Rama's answer OPEN, put on a premise of PENDING_FILL rows", IS["OIR_A0923"], "AL (AL-12; AL check A.2.5, AL-M02)"),
 ("RS-08", "Open Issues Register A04-26", "cover-order activation: Rama's answer on the legacy system OPEN; question 28 deferred to A10", IS["OIR_A0426"], "AS (AS-09, added at check); AX (section 8.2.4)"),
 ("RS-09", "Open Issues Register A01-13", "entry-order handling: History OPEN QUESTION (Rama does not remember), treatment AGREED", "—", "AX (section 8.2.4)"),
 ("RS-10", "legacy attribution: `config/system_config.yaml` L58-L74", "\"Rama's stated objective: two complete checks finishing 1 min before Zerodha's auto-squareoff\" (a legacy record, HISTORICAL; not a project record of Rama's intent)", IS["YML_46"], "AE check (C; AE-M01); AX (section 8.1.3, not used)"),
 ("RS-11", "legacy attribution: `docs/SYSTEM_MAP.md` L1348 (07-Jul-2026)", "\"Q4=COMPLETE re-anchor per Rama\" (HISTORICAL)", IS["SM_1348"], "AE (AE-06)"),
 ("RS-12", "legacy attribution: `orders/order_placer.py` L141-L160 (OP-NS5)", "the update of 22-Jul-2026 keeps `hard_kill` \"(Rama, Decision 7)\" (HISTORICAL)", IS["OP_NS5"], "AL check (A.1, AL-09)"),
]

with open(OUT, "w", encoding="utf-8") as f:
    w = lambda s="": f.write(s + "\n")
    cnt = {s: sum(1 for e in entries if e["sec"] == s) for s in order}
    first = {s: min((e["IS"] for e in entries if e["sec"] == s), default="—") for s in order}
    last = {s: max((e["IS"] for e in entries if e["sec"] == s), default="—") for s in order}
    w("# A10 evidence: intended-behaviour sources for the A10 AUDIT")
    w()
    w("**Status:** DRAFT — evidence for the A10 AUDIT (Document 04, section 4, step 6), for ChatGPT's review with the AUDIT; not approved by Rama")
    w(f"**Date:** {DATE}")
    w(f"**Revision history:** First version, {DATE}: assembled from the four checked AUDIT parts (AE, AS, AL and AX) of 09-Dec-2026: every source that a part's intent-source table (its section n.9), its search record or its records cite, and every source that a part's check added, numbered once (IS-001 to {last['2.6']}), with the conflicts between sources (IC-001 to IC-028) and Rama's recorded intent (RS-01 to RS-12); assembled by a read-only helper; the assembly check and Claude's independent check follow (the AUDIT, section 15).")
    w("**Purpose and scope:** The inventory of the admitted sources that state or imply the intended behaviour of A10's entry order (construction, entry protocols and submission, the fill and entry lifecycle, the cross-cutting configuration, concurrency and restart side) as the four AUDIT parts and their checks found and cited them; the conflicts between those sources, side by side, none chosen; and the project's records of Rama's decisions and answers that bear on A10, with the legacy attributions to him. It judges no code, decides nothing, answers nothing for Rama, changes no record and contains no design for the new system. Intent sources are kept apart from evidence of actual behaviour: code is never an intent source for itself, and a source's runtime claims are UNKNOWN / NOT ESTABLISHED (Document 06, section 4.2).")
    w("**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (written `970aabf`), read by the parts and their checks from the local read-only clone with `git show`, `git grep` and read-only `git` commands (shallow: one commit); project records at algocore_system `main`, commit `2a4391357ff594a36077670da774dae2d0ade8be` (written `2a43913`), read only. Nothing in either repository was written, run, imported or tested; no endpoint was contacted; `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` were excluded from every search and never opened; environment variables are recorded by name only; no credential value, account identifier, personal name other than Rama's, IP address, e-mail address, key fingerprint or machine path is reproduced.")
    w(f"**Counts:** {n} IS numbers: section 2.1, sources cited by two or more parts, {cnt['2.1']} ({first['2.1']} to {last['2.1']}); 2.2, part AE only, {cnt['2.2']} ({first['2.2']} to {last['2.2']}); 2.3, part AS only, {cnt['2.3']} ({first['2.3']} to {last['2.3']}); 2.4, part AL only, {cnt['2.4']} ({first['2.4']} to {last['2.4']}); 2.5, part AX only, {cnt['2.5']} ({first['2.5']} to {last['2.5']}); 2.6, sources first found at the checks, {cnt['2.6']} ({first['2.6']} to {last['2.6']}). 28 IC numbers (section 3). 12 RS numbers (section 4). No gap in the numbering.")
    w("**Factual baseline:** the A10 STUDY (`A10_STUDY_2026-12-09.md`, Revision 3, DRAFT at `2a43913`) and its six evidence files (statement IDs Pnn-Snnn, Pnn-Mnn, P3A-Snnn, INV-Snn), cited for what they record, never as intent.")
    w("**Layout:** 1 Scope and method; 2 Sources by part (2.1 all parts; 2.2 AE; 2.3 AS; 2.4 AL; 2.5 AX; 2.6 sources added at the checks); 3 Conflicts between sources (IC); 4 Rama's recorded intent (RS); 5 Coverage of the Document 04 section 5.1 families across the four parts. The AUDIT cites these rows as IS-nnn, IC-nnn and RS-nn; another topic's numbers carry their topic (for example A07 RS-24).")
    w()
    w("## 1. Scope and method")
    w()
    w("### 1.1 Clone checks")
    w()
    w("- Each part's writer and checker recorded the clones before and after the work (the AUDIT, sections 5.1.1, 5.7, 6.1, 6.7, 7.1.1, 8.1.1 and the checks' headers, summarised in the AUDIT's section 1.4): the legacy clone at `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (shallow, one commit) with an empty `git status --short`; algocore_system at `2a4391357ff594a36077670da774dae2d0ade8be`, branch `main`, with an empty `git status --short`.")
    w("- At this assembly (09-Dec-2026, 19:48 IST, FACT): `git rev-parse HEAD` in the legacy clone returned `970aabf3c78d777d9d34549e021f7c8e756c7bdb`, `git rev-parse --is-shallow-repository` returned `true` and `git status --short` printed nothing; algocore_system returned `2a4391357ff594a36077670da774dae2d0ade8be`, branch `main`, with an empty `git status --short`.")
    w()
    w("### 1.2 What was read")
    w()
    w("- The four AUDIT parts (AE: STUDY section 3; AS: section 4; AL: section 5; AX: sections 6 to 8) and their four checks; each part's intent-source table (section n.9), its search record (section n.1) and the sources cited inside its records; each check's intent-source re-check (its section C) and the sources its verdicts added (its sections A and D). The legacy files themselves were read by the parts and checks at the lines cited (static reading only); the assembly re-read no legacy line and added no source of its own.")
    w("- Granularity: one IS number per passage. A part's table row that cites several passages of one file keeps one number unless one of its passages is also cited by another part, in which case the shared passage has its own number and the row maps to several numbers; where two parts cite overlapping ranges of one passage (for example OP-LM2 at L648-L667 and L648-L668), the passage has one number with the wider range. Each part's section n.9 in the AUDIT shows, row by row, the IS numbers its sources received.")
    w()
    w("### 1.3 Kinds, dates and labels")
    w()
    w("- Families as Document 04, section 5.1 lists them: configuration (YAML, JSON and CSV files, schema comments, and environment variables identified by key, by name only), strategy files, documents and legacy technical records, comments and docstrings, function and variable names, log and alert texts, tests read as stated expectations, earlier approved records, and Rama's recorded intent.")
    w("- Every legacy source is HISTORICAL; a legacy source's statement about what ran, or a count it reports, is a runtime claim and UNKNOWN / NOT ESTABLISHED (Document 06, section 4.2). Earlier approved records are FACT about what the record says. Rama's recorded decisions and answers are FACT about the record; legacy attributions to Rama are HISTORICAL and are not project records of his intent.")
    w("- Dates: the legacy clone holds one commit, so no line can be dated with `git log` or `git blame`; a date given here is the date a source states for itself, or the date an approved record gives it (named in the row); otherwise the cell reads \"—\" or \"undated\".")
    w()
    w("### 1.4 Short names")
    w()
    w("OP = `orders/order_placer.py`; OM = `orders/order_manager.py`; EE = `orders/entry_engine.py`; FEE = `orders/full_entry_engine.py`; CO = `orders/order_protocol_co.py`; LIM (also OPL) = `orders/order_protocol_limit.py`; SP = `signals/signal_processor.py`; MON = `broker/order_monitor.py`; ZA = `broker/zerodha_adapter.py`; OSM = `broker/order_state_machine.py`; OR = `orders/order_reconciler.py`; SS = `core/state_store.py`; CL = `core/config_loader.py`; EV = `core/events.py`; FM = `capital/fund_manager.py`; LD = `docs/locked_decisions.yaml`; M21 = `docs/web_claude/01_module_instructions/module_21_order_placer.txt`; M14 = `docs/web_claude/01_module_instructions/module_14_order_monitor.txt`; AUD05 = `docs/audit/audit_05jul2026.md`; IA26 = `docs/audit/integrity_audit_2026.md`; YAML = `config/system_config.yaml`; OIR = the Open Issues Register.")
    w()
    w("## 2. Sources by part")
    w()
    w("A row's \"Parts citing it\" names each part and the row of its section n.9 table (in the AUDIT) that cites the source, or the part's text where its table does not list it, and each check that added or re-cited it. A source cited by two or more parts is listed once, in section 2.1.")
    w()
    titles = {"2.1": "All parts (sources cited by two or more parts)", "2.2": "Part AE (entry handoff and order construction)", "2.3": "Part AS (protocols, entry engines and broker submission)",
              "2.4": "Part AL (acknowledgement, fill and entry lifecycle)", "2.5": "Part AX (cross-cutting: boundary map, configuration, concurrency, restart)"}
    for s in ["2.1", "2.2", "2.3", "2.4", "2.5"]:
        w(f"### {s} {titles[s]}")
        w()
        w(HDR)
        for e in entries:
            if e["sec"] == s: w(row(e))
        w()
    w("### 2.6 Sources added at the checks")
    w()
    w("(a) Sources first found at a part's check (cited by no part's draft):")
    w()
    w("| IS | Family | Source (file:line at `970aabf`, or the record) | Date (if known) | What it states | Label | Check reference |\n|---|---|---|---|---|---|---|")
    for e in entries:
        if e["sec"] == "2.6":
            w(f"| {e['IS']} | {FAMNAME[e['fam']]} | {e['src']} | {e['date'] or '—'} | {e['states']} | {e['label']} | {CHECKREF.get(e['key'], '; '.join(c[:2] + ' check' for c in e['checks']))} |")
    w()
    w("(b) Sources a part's draft cites that a check also cited for a further record or with a correction (the row is in sections 2.1 to 2.5):")
    w()
    w("| IS | Source | Check reference |\n|---|---|---|")
    for e in sorted(entries, key=lambda x: x["IS"]):
        if e["sec"] != "2.6" and e["checks"]:
            w(f"| {e['IS']} | {e['src']} | {CHECKREF.get(e['key'], '; '.join(c[:2] + ' check' for c in e['checks']))} |")
    w()
    w("## 3. Conflicts between sources")
    w()
    w("Side by side; none chosen here. The record named gives the AUDIT's treatment: MATCH with a recorded conflict only where a later-dated source, or a source that names the earlier one, replaces the conflicting source (the A01 AUDIT section 1.6 rule, as the AUDIT's section 1.6 states it); otherwise the conflict is the basis of an ISSUE or is recorded unresolved.")
    w()
    w("| IC | One side (IS) | Other side (IS) | What conflicts | Where recorded and how |\n|---|---|---|---|---|")
    for r in IC: w(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} |")
    w()
    w("## 4. Rama's recorded intent")
    w()
    w("The project's records of Rama's decisions and answers that the parts cite, and the legacy attributions to him (HISTORICAL). No part found a recorded statement of Rama's intent on the subjects of its records beyond these (each part's search record, sections 5.1.3, 6.1 (h), 7.1.3 and 8.1.3). Not numbered: the instruction attributed to Rama in parts AL and AX that wording-only differences are not raised as findings unless they change meaning (sections 7.1.2 and 8.1.2; AL-07); no project record at `2a43913` holding it was found (OPEN POINT — for Claude).")
    w()
    w("| RS | Record and line | What it records | IS | Cited by |\n|---|---|---|---|---|")
    for r in RS: w(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} |")
    w()
    w("## 5. Coverage of the Document 04 section 5.1 families across the four parts")
    w()
    w("One row per family. \"Searched\" summarises each part's search record (sections 5.1.3, 6.1, 7.1.3, 8.1.3) and its check's re-search (each check's section C); environment variables by name only, never a value.")
    w()
    w("| Family | What was searched, by which part | What was found (IS) |\n|---|---|---|")
    FAM = [
     ("Configuration: YAML", "AE: `config/system_config.yaml` `entry_gate`, `risk`, `smart_tgt`, `slippage_bands`, `trading_hours` (through the STUDY), `config/broker_limits.yaml` L38; AS: `config/broker_limits.yaml` L25-L40, `config/system_config.yaml` L161, L209, L642, `config/expected_managers.yaml`; AL: `smart_tgt` L641-L646, the monitor and entry-gate keys L194, L660, L739-L740; AX: `config/system_config.yaml` L5-L10, L46-L74, L155-L206, L320-L326, L638-L720, `config/broker_limits.yaml`, `config/expected_managers.yaml`; the checks re-searched each (AE: `trading_hours` L27-L80, L318-L326, L640-L720, `config/broker_limits.yaml` L30-L40; AS: `alerts.telegram`; AX: the reconciler poll)", I("YML_42","YML_323","YML_325","YML_648","YML_650","YML_656","YML_675","YML_641","YML_155","BL_38","EXPM_198") + "; added at the checks: " + I("YML_46","YML_665","YML_738","YML_386","YML_469","BL_31")),
     ("Configuration: schema comments", "AE: `core/config_loader.py` L1786-L1812 and the lines the STUDY cites; AS: L2205, L2226-L2233 (through AS-27); AL: L1684-L1692, L415-L429, L1809; AX: L1680-L1702, L1765-L1808, L2027-L2029, L2203-L2207; the checks re-read them", I("CL_90","CL_1687","CL_346","STR_SCH103") + "; added at the checks: " + I("CL_987","STR_RR")),
     ("Configuration: JSON and CSV", "every part listed the tracked JSON and CSV files under `config/` (`config/accounts.csv` excluded and never opened); the AX check tested three CSV headers for A10 column names without printing content", "none holds a key the A10 code reads; no IS row"),
     ("Environment variables (by key)", "AE and AS: `os.environ`, `getenv`, `environ[` over the six A10 files, `signals/signal_processor.py` and the `main.py` construction lines; AL: over OP, OM, OPL; AX: over the six A10 files and `main.py`; the checks repeated each and widened to the modules A10 calls at run time", "no A10 file reads an environment variable; `mode` reaches OrderPlacer from the command-line argument (`main.py` L2241, L2645). Names met outside A10's code and reaching no OrderPlacer setting: TELEGRAM_BOT_TOKEN (through the configured name `alerts.telegram.bot_token_env`), TELEGRAM_CHANNEL_PRIMARY and TELEGRAM_CHANNEL_SECONDARY (through `chat_id_env`), which decide only alert delivery (A14's; the AS and AL checks); ZERODHA_API_KEY, ZERODHA_ACCESS_TOKEN, WEBHOOK_SECRET, the per-account names configured by `api_key_env` and `api_secret_env`, and TS_IGNORE_MARKET_WINDOW, which gates only A01's start-up guard and end-of-day self-exit, not `MarketWindows` (part AX and its check). Names only; no value was read. No IS row (no variable states an A10 intent)"),
     ("Strategy files", "AE: through the STUDY (13 CO_PLUS_TGT, 3 LIMIT_TRIPLE; `tgt_risk_reward`, `pullback_wait_enabled`); AS: `order_protocol`; AL and AX: `order_protocol`, `smart_tgt_enabled`, `trailing_sl_*` (none set); the AE check: `entry_end_time`; the AL check: `tgt_method`, `tgt_risk_reward`", I("STR_PROT","STR_SCH103") + "; added at the checks: " + I("STR_ENDTIME","STR_RR")),
     ("Documents and legacy technical records", "AE: LD OP-LM1 and OP-LM2, M21, `docs/SYSTEM_MAP.md`, the architectural audit, the pipeline audit, the V3 gap map, existing technical record 02; AS: LD P8_P13, OP-LM, G7, TG6, RC18, M21 in full, AUD05, IA26, the two MASTER_PENDING files, record 02's six entries; AL: LD (P11b, EV4), M21, M14, AUD05, IA26, MASTER_PENDING, the V3 step-8 gap map, the system flow review, the terminal-state design, the technical records (no fill-lifecycle content); AX: the A2 design in full, LD P11b, G7 and the OP-LM block, M21, the \"(lock\" headings of the module instructions, the v2 spec L192; the checks re-searched `docs/` for each part's subjects", I("LD_P8P13","LD_P11b","LD_G7","LD_OPLMH","LD_OPLM1","LD_OPLM2","LD_OPLM3","LD_TG6","LD_EV4","M21_OP2","M21_OP3","M21_OP5","M21_OP6","M21_OP7","M21_OP8","M21_TST","MOD_LOCK","M14","SM_1348","SM_1670","ARCH_136","PIPE_263","V3_GAP","AUD05_632","AUD05_651","IA26_1253","IA26_1269","IA26_1440","MP_X6","MP_9","A2_DESIGN","REC02") + "; added at the checks: " + I("LD_OPLM3H","LD_FFNS","CFG_GUIDE","YAML_GUIDE","IA26_1218","IA26_1548","IA26_P504","A1E1_DESIGN","SM_1409","BL14_AUDIT","FSA_173")),
     ("Comments and docstrings", "every part read the module docstrings and the comments of its range (OP L1-L214 and the methods in scope; OM L1-L40; EE, FEE, CO, LIM; `core/exceptions.py`; `core/mis_blocklist.py`; `core/schema.sql` comments) and the call-site comments of the files of other topics it cites (A06's SP, A09's FM, A13's kill switch, A04's adapter, monitor and state machine, A12's reconciler, A11's breakeven manager); the checks re-read them", "the CMT rows of sections 2.1 to 2.5; added at the checks: " + I("SP_415","OP_NS4","OP_3927","MW_28","ZA_539","RL_177","MIS_26","MON_84","SS_630","FM_1565","EVT_252","CFGR_79")),
     ("Function and variable names", "every part, for the names of the items it audits (for example `place`, `_handle_placement_failure`, `max_429_retries`, `_timeout_recovery_queue`, `_resolve_fill_rr`); read as weak intent; no name relied on as proof of behaviour", I("OP_NAM")),
     ("Log and alert texts", "every part, for the log keys and alert titles of its range (for example `order_placer.rr_gate_failed`, \"SLIPPAGE GUARD\", \"ORDER PLACED\", \"ORDER REJECTED\", \"PARTIAL FILL\", `order_placer.place_timeout_UNKNOWN_IN_FLIGHT`)", I("OP_LOG","OP_844","OP_1898","OP_1974","OP_1195")),
     ("Tests (stated expectations only; never run)", "AE: `tests/unit/test_fix136_batch9.py` and `tests/unit/test_order_placer.py` (searched for input-validation tests); AS: `tests/unit/test_order_placer.py`, `tests/unit/test_a3_entry_kill_recheck.py`, `tests/unit/test_alert_direction_eod_29jun.py`; AL: `tests/unit/test_fix130_partial_fill.py`; the AE check: `tests/unit/test_fix073_eod_entry_cutoff.py`", I("T_FIX136","T_OP735","T_OP2691","T_A3","T_ALERT","T_FIX130") + "; added at the check: " + I("T_FIX073")),
     ("Earlier approved records", "every part read the owner AUDIT records of its inherited items (their Owner, Result and Rama fields) and the A01 and A09 AUDITs' section 1.6; the checks added the records named", I("REC_OWNERS","REC_A05XC06","REC_A01M44") + "; added at the checks: " + I("REC_A02K36","REC_A04MO13","REC_A04VOC","REC_A04DATE","REC_A09_16","REC_A03P07","REC_A03R04","OIR_A0426")),
     ("Rama's recorded intent", "every part: the Decision Register (D-44 P4, D-48, D-49), the Open Issues Register and the Audit Findings Register, searched for the part's subjects; part AE: A07 RS-24; part AL: Open Issues Register A09-23 and A09-07; the checks repeated the searches", I("DR_D48D49","RS24","OIR_A0923") + "; added at the check: " + I("OIR_A0426") + "; section 4 (RS-01 to RS-12)"),
    ]
    for r in FAM: w(f"| {r[0]} | {r[1]} | {r[2]} |")
print(OUT, n, {s: sum(1 for e in entries if e["sec"] == s) for s in order})
