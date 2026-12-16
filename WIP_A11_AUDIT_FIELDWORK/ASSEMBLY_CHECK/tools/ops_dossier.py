"""Section B, automated part: for each of the 515 operations, test basis (check rows, ANNEX A rows, RESOLUTION items
named in "reference"), text (old once in sections 1-9 from rebuild.py's opinfo, overlaps, marking, Draft wording equal
to old, anchor kept, share of the added content found in the check file / RESOLUTION) and extract the code references
and quoted texts of the added content to out/refs.tsv for a bash check at 970aabf (no Python touches legacy files).
Usage: python3 -I -B ops_dossier.py"""
import json, re, collections

FW = "/home/user/a11_audit_fieldwork"
OUT = FW + "/ASSEMBLY_CHECK/tools/out"
CHECKS = {k: FW + "/AU%d_CHECK/A11_AU%d_AUDIT_CHECK.md" % (k, k) for k in range(1, 8)}
RES = FW + "/inputs/assembly/A11_AUDIT_CONSOLIDATED_RESOLUTION_AU1_TO_AU7_REV1_2026-12-16.txt"
ANNEX = FW + "/inputs/assembly/A11_AUDIT_RESOLUTION_ANNEX_A_VERDICT_INDEX_2026-12-15.tsv"
OPS = FW + "/ASSEMBLY/ASSEMBLY_OPERATIONS.jsonl"
ABBR = {
    "OP": "orders/order_placer.py", "LIM": "orders/order_protocol_limit.py", "OM": "orders/order_manager.py",
    "FEE": "orders/full_entry_engine.py", "CO": "orders/order_protocol_co.py", "CG": "orders/cnc_gtt.py",
    "CGM": "orders/cnc_gtt_monitor.py", "TRM": "orders/tgt_retry_manager.py", "STM": "orders/smart_tgt_manager.py",
    "SR": "orders/slippage_recorder.py", "ST": "orders/shadow_tracker.py", "SEM": "orders/structure_exit_manager.py",
    "BEM": "orders/breakeven_manager.py", "SBM": "orders/sl_breach_monitor.py", "PM": "orders/price_math.py",
    "KS": "capital/kill_switch.py", "ORC": "orders/order_reconciler.py", "MON": "broker/order_monitor.py",
    "ZA": "broker/zerodha_adapter.py", "LF": "data/live_feed.py", "SS": "core/state_store.py", "SCH": "core/schema.sql",
    "EV": "core/events.py", "CS": "data/candle_store.py", "SYS": "config/system_config.yaml",
    "CL": "core/config_loader.py", "IC": "core/instrument_cache.py", "EM": "config/expected_managers.yaml",
    "RTR": "broker/rate_limiter.py", "EC": "scripts/eod_cleanup.py",
}
MARK_RE = re.compile(r"\((corrected at check|added at check|result changed at check|corrected at resolution|CONFLICT, to be resolved|POINT FOR CLAUDE, to be resolved)[^()]*(\([^()]*\)[^()]*)*\)")


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def sections(text):
    """map section key ('A','A.2','B','F.6',...) -> text"""
    out = {}
    cur = None
    buf = []
    for l in text.split("\n"):
        m = re.match(r"^## Section ([A-I])\b", l)
        m2 = re.match(r"^### ([A-I])\.(\d+)\b", l)
        if m:
            if cur:
                out.setdefault(cur, []).extend(buf)
            cur, buf = m.group(1), [l]
            top = cur
            continue
        if m2:
            if cur:
                out.setdefault(cur, []).extend(buf)
            # subsections also count for their top letter
            cur, buf = m2.group(1) + "." + m2.group(2), [l]
            continue
        buf.append(l)
    if cur:
        out.setdefault(cur, []).extend(buf)
    res = {k: "\n".join(v) for k, v in out.items()}
    for k in list(res):
        if "." in k:
            res[k.split(".")[0]] = res.get(k.split(".")[0], "") + "\n" + res[k]
    return res


def res_items(text):
    items = set()
    for l in text.split("\n"):
        m = re.match(r"^(\d+)\. [A-Z]", l)
        if m:
            items.add(m.group(1))
        m = re.match(r"^(\d+\.\d+) ", l)
        if m:
            items.add(m.group(1))
    return items


def main():
    ops = [json.loads(l) for l in open(OPS, encoding="utf-8")]
    opinfo = json.load(open(OUT + "/opinfo.json"))
    chk_text = {k: open(CHECKS[k], encoding="utf-8").read() for k in CHECKS}
    chk_sec = {k: sections(v) for k, v in chk_text.items()}
    chk_norm = {k: norm(v) for k, v in chk_text.items()}
    res_text = open(RES, encoding="utf-8").read()
    res_norm = norm(res_text)
    items = res_items(res_text)
    annex = {}
    for l in open(ANNEX, encoding="utf-8").read().split("\n")[1:]:
        if not l.strip():
            continue
        c = l.split("\t")
        annex.setdefault((c[0], c[1]), []).append((c[2], c[5]))
    recs = []
    reflines = []
    for o in ops:
        k = int(o["part"][2])
        r = dict(op_id=o["op_id"], kind=o["kind"], target=o["target"], reference=o["reference"])
        flags = []
        # ---- basis
        comps = [c.strip() for c in o["reference"].split(";")]
        basis = []
        for c in comps:
            m = re.match(r"^(AU\d) check ([A-I](?:\.\d)?(?: and [A-I](?:\.\d)?)?)(?:,| )\s*(.*)$", c)
            if m:
                kk = int(m.group(1)[2])
                secs = [s.strip() for s in m.group(2).split(" and ")]
                item = m.group(3)
                stext = "\n".join(chk_sec[kk].get(s, "") for s in secs)
                if not stext:
                    basis.append("NOSEC:%s" % c)
                    continue
                toks = re.findall(r"[A-Z]{1,3}-[A-Z]?\d+[a-z]?|AU\dC?-IS-\d{3}|STUDY (?:section )?\d+(?:\.\d+)?|proposed [A-Z]{2}-\d\d|point \d+|item \d+|correction \d+|I-\d+|C-M\d|C-b\d|Q-\d\d", item)
                miss = []
                for t in toks:
                    tt = t.replace("proposed ", "proposed ")
                    if t.startswith("point "):
                        ok = re.search(r"(?m)^\|? ?(G-)?%s\b|point %s\b|^%s\. " % (t.split()[1], t.split()[1], t.split()[1]), stext) is not None or ("| " + t.split()[1] + " |") in stext
                    elif t.startswith("item ") or t.startswith("correction "):
                        ok = True  # numbered items inside a cell; read by hand
                    else:
                        ok = t in stext
                    if not ok:
                        miss.append(t)
                basis.append("check %s %s: %s" % (m.group(1), "+".join(secs), "found" if not miss else "MISSING " + ",".join(miss)))
                if "A" in secs:
                    for t in toks:
                        if re.match(r"^[A-Z]{2}-\d\d$", t):
                            a = annex.get((m.group(1), t))
                            if a:
                                basis.append("annex %s %s: %s" % (m.group(1), t, " / ".join("%s=%s" % x for x in a)))
                            else:
                                basis.append("annex %s %s: NO ROW" % (m.group(1), t))
                if "C" in secs:
                    for t in toks:
                        mm = re.match(r"proposed ([A-Z]{2}-\d\d)", t)
                        if mm:
                            a = annex.get((m.group(1), mm.group(1)))
                            basis.append("annex %s %s: %s" % (m.group(1), mm.group(1), " / ".join("%s=%s" % x for x in a) if a else "NO ROW"))
                continue
            m = re.match(r"^RESOLUTION (.*)$", c)
            if m:
                body = m.group(1)
                nums = re.findall(r"\b(\d+(?:\.\d+)?)\b(?: \((AU\d)(?:, AU\d)*\))?", body)
                bad = []
                for num, au in nums:
                    if num in items or ("." not in num and num in {"0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14"}):
                        if au and num == "6" and ("\n" + au + " (") not in res_text:
                            bad.append(num + "(" + au + ")")
                    else:
                        # item numbers inside section 10/12 ("12 item 6")
                        if not re.search(r"item %s\b" % num, body):
                            bad.append(num)
                basis.append("RESOLUTION %s: %s" % (body, "found" if not bad else "MISSING " + ",".join(bad)))
                continue
            basis.append("other: " + c)
        r["basis"] = basis
        # ---- text
        inf = opinfo[o["op_id"]]
        r["old_once_region"] = inf["count_region"] == 1 and inf["inside"]
        r["old_count_all"] = inf["count_all"]
        r["overlap"] = bool(inf.get("overlap"))
        new = o["new"]
        old = o["old"]
        marks = [mm.group(0) for mm in MARK_RE.finditer(new)]
        r["marks"] = marks
        r["mark_ref_equal"] = any(o["reference"] in mk for mk in marks)
        dw = re.findall(r"[Dd]raft wording: «(.*?)»", new, re.S)
        r["draft_wording"] = [norm(x) == norm(old) for x in dw]
        r["draft_wording_byte"] = [x == old for x in dw]
        r["anchor_kept"] = old in new
        # pieces test: old = P0 Y1 P1 Y2 P2 ... and the unchanged pieces Pi appear in new in order
        pieces_ok = None
        pieces = []
        if dw:
            rest = norm(old)
            ok = True
            for y in dw:
                yn = norm(y)
                i = rest.find(yn)
                if i < 0:
                    ok = False
                    break
                pieces.append(rest[:i])
                rest = rest[i + len(yn):]
            pieces.append(rest)
            if ok:
                nn = norm(re.sub(r"[Dd]raft wording: «.*?»", " ", new, flags=re.S))
                pos = 0
                for pc in pieces:
                    pc = pc.strip()
                    if not pc:
                        continue
                    j = nn.find(pc, pos)
                    if j < 0:
                        ok = False
                        break
                    pos = j + len(pc)
            pieces_ok = ok
        r["pieces_ok"] = pieces_ok
        # added content
        added = new
        if o["kind"] in ("ADD", "NOTE", "POINTER", "MOVE") and old in new:
            added = new.replace(old, " ", 1)
        for mk in marks:
            added = added.replace(mk, " ")
        added = re.sub(r"[Dd]raft wording: «.*?»", " ", added, flags=re.S)
        if pieces_ok:
            an = norm(added)
            for pc in pieces:
                pc = pc.strip()
                if len(pc) >= 3 and pc in an:
                    an = an.replace(pc, " ", 1)
            added = an
        r["added"] = norm(added)
        r["added_in_check"] = norm(added) in chk_norm[k] if len(norm(added)) > 0 else None
        words = norm(added).split()
        sh = [" ".join(words[i:i + 5]) for i in range(max(0, len(words) - 4))]
        if sh:
            r["cov_check"] = round(sum(1 for s in sh if s in chk_norm[k]) / len(sh), 2)
            r["cov_res"] = round(sum(1 for s in sh if s in res_norm) / len(sh), 2)
        else:
            r["cov_check"] = r["cov_res"] = None
        # kind-specific flags
        if o["kind"] == "CORRECT":
            if not dw:
                flags.append("CORRECT without Draft wording")
            elif not all(r["draft_wording"]):
                if r["pieces_ok"]:
                    flags.append("Draft wording = the replaced part of old (unchanged context kept)")
                else:
                    flags.append("Draft wording differs from old")
            if not marks:
                flags.append("no marker")
        if o["kind"] == "ADD":
            if not r["anchor_kept"]:
                flags.append("anchor not kept")
            if not marks:
                flags.append("no marker")
        if o["kind"] in ("MOVE", "POINTER", "NOTE") and not marks:
            flags.append("no marker")
        if o["kind"] == "PLAIN" and marks:
            flags.append("PLAIN with marker")
        if marks and not r["mark_ref_equal"]:
            flags.append("marker reference differs from op reference")
        if not r["old_once_region"]:
            flags.append("old not once in sections 1-9")
        if r["overlap"]:
            flags.append("overlap")
        r["flags"] = flags
        recs.append(r)
        # ---- code references in the added content
        txt = added
        cur = None
        pat = re.compile(r"(?:(?P<path>[A-Za-z0-9_./-]+\.(?:py|yaml|yml|sql|md|txt|csv|json|sh|toml|ini))|\b(?P<ab>[A-Z][A-Z0-9]{1,4}))\s+(?P<lines>L\d+(?:-L?\d+)?(?:(?:,| and)\s*L?\d+(?:-L?\d+)?)*)|(?<![\w-])(?P<bare>L\d+(?:-L?\d+)?(?:(?:,| and)\s*L\d+(?:-L?\d+)?)*)")
        for mm in pat.finditer(txt):
            if mm.group("path") or mm.group("ab"):
                f = mm.group("path") or ABBR.get(mm.group("ab"))
                cur = f if f else ("?" + mm.group("ab"))
                ls = mm.group("lines")
            else:
                ls = mm.group("bare")
                if cur is None:
                    continue
            for part_ in re.split(r",|\band\b", ls):
                part_ = part_.strip()
                m3 = re.match(r"L?(\d+)(?:-L?(\d+))?$", part_)
                if not m3:
                    continue
                a = int(m3.group(1))
                b = int(m3.group(2)) if m3.group(2) else a
                # quotes near this reference: within 160 chars after or 160 before
                win_a = txt[max(0, mm.start() - 160): mm.start()]
                win_b = txt[mm.end(): mm.end() + 200]
                qs = re.findall(r"`([^`]{3,})`|\"([^\"]{6,})\"", win_b) + re.findall(r"`([^`]{3,})`|\"([^\"]{6,})\"", win_a)[-2:]
                ql = [x[0] or x[1] for x in qs]
                reflines.append((o["op_id"], cur, a, b, ql))
    json.dump(recs, open(OUT + "/ops_auto.json", "w"), indent=0, ensure_ascii=False)
    with open(OUT + "/refs.tsv", "w", encoding="utf-8") as fh:
        for oid, f, a, b, ql in reflines:
            frags = []
            for q in ql:
                for fr in re.split(r"\s*(?:\.\.\.|…)\s*", q):
                    fr = fr.strip()
                    if len(fr) >= 4:
                        frags.append(fr.replace("\t", " ").replace("\n", " "))
            if not frags:
                fh.write("%s\t%s\t%d\t%d\t\n" % (oid, f, a, b))
            for fr in frags:
                fh.write("%s\t%s\t%d\t%d\t%s\n" % (oid, f, a, b, norm(fr)))
    c = collections.Counter()
    for r in recs:
        for fl in r["flags"]:
            c[fl] += 1
    print("ops", len(recs), "refs lines", len(reflines))
    print("flags:", dict(c))
    print("basis components not found:", sum(1 for r in recs for b in r["basis"] if "MISSING" in b or "NO ROW" in b or "NOSEC" in b))
    print("unmapped file short names:", collections.Counter(f for _, f, _, _, _ in reflines if f.startswith("?")))
    lo = [r["op_id"] for r in recs if r["kind"] not in ("PLAIN",) and r["cov_check"] is not None and max(r["cov_check"], r["cov_res"] or 0) < 0.8]
    print("ops with added content below 0.8 coverage in check/RESOLUTION:", len(lo))


main()
