"""Values of the samples against the palettes, the formulas and the formats of the code (all read from text; nothing imported or run)."""
import ast, re, html
exec(open("strict.py", encoding="utf-8").read().split("LISTS = {}")[0].split("def pat(")[0])
S = {k: open(L + "docs/approvals/cron_officer/20-Jun-2026/" + f, encoding="utf-8").read() for k, f in (("brief", "sample_morning_briefing.html"), ("eod", "sample_clean_eod.html"), ("dry", "dryrun_friday_19jun.html"))}
lit = {}
names = {t.targets[0].id: ast.literal_eval(t.value) for t in tree.body if isinstance(t, ast.Assign) and isinstance(t.value, ast.Constant)}
def dic(n): return {(k.value if isinstance(k, ast.Constant) else names[k.id]): ast.literal_eval(v) for k, v in zip(n.keys, n.values)}
D = {t.targets[0].id: dic(t.value) for t in tree.body if isinstance(t, ast.Assign) and t.targets[0].id in ("_SEV", "_STATUS")}
pal = {(v["bg"], v["fg"], v["emoji"], v["text"]): k for k, v in D["_STATUS"].items()}
for k in S:
    s = S[k]; pills = re.findall(r'background:(#\w{6});color:(#\w{6});font-size:12px;white-space:nowrap;">(\S+) ([^<]+)</span>', s)
    c = {}
    for p in pills: c[pal[p]] = c.get(pal[p], 0) + 1          # KeyError = a pill the code does not know
    cards = re.findall(r'color:(#\w{6});">([^<]*)</div><div style="font-size:11px;color:#616161;text-transform:uppercase;">([^<]*)<', s); v = {b.split()[-1]: int(a) for _, a, b in cards}
    pct = int(re.search(r'padding-left:8px;">(\d+)%', s).group(1))
    if k == "brief": want = round(100 * v["Done"] / (v["Total"] - v["Skipped"])); lists = s.count("• <code>"); ok = lists == v["Done"] + v["Pending"]
    else:
        pend = c.get("PENDING", 0) + c.get("PENDING_REDESIGN", 0); want = round(100 * v["Done"] / (v["Total"] - pend)); ok = sum(c.values()) == v["Total"] and c.get("COMPLETED") == v["Done"] and c.get("MISSED", 0) == v["Missed"]
    ban = re.search(r'background:(#\w{6});border-radius:6px;"><tr><td style="padding:14px 16px;border-left:6px solid (#\w{6});"><div style="font-size:18px;font-weight:bold;color:(#\w{6});">(\S+) ', s).groups()
    sev = [n for n, x in D["_SEV"].items() if (x["bg"], x["accent"], x["accent"], x["emoji"]) == ban]
    print(k, v, "statuses:", c, "| percent shown", pct, "computed by the code's formula", want, "| counts agree with rows:", ok, "| banner palette:", sev or ("fixed blue" if ban[1] == "#1565C0" else "?"))
import datetime
print("--- rows: order, stripes, run times, bar")
for k in ("eod", "dry"):
    s = S[k]; rows = re.findall(r'<tr style="background:(#\w{6});"><td style="padding:4px 8px;font-family:monospace;font-size:12px;border-bottom:1px solid #EEEEEE;">([^<]*)</td><td [^>]*>([^<]*)(?:<div[^>]*>([^<]*)</div>)?</td><td [^>]*><span style="[^"]*">(\S+) ([^<]*)</span></td><td [^>]*>([^<]*)</td><td [^>]*>([^<]*)</td></tr>', s)
    exp = [("#FFFDE7" if e.startswith("⏸") else ("#FAFAFA" if i % 2 else "#FFFFFF")) for i, (_, _, _, _, e, _, _, _) in enumerate(rows)]
    print(k, len(rows), "stripes ok:", exp == [r[0] for r in rows], "| times in order:", [r[1] for r in rows] == sorted(r[1] for r in rows), "| labels", sorted({r[1] for r in rows if not re.fullmatch(r"[0-9]{2}:[0-9]{2}", r[1])}), "| detect", sorted({r[6] for r in rows}), "| run", sorted({r[7] for r in rows}))
    print("   bar:", re.findall(r'width[:=]"?(\d+)%', s))
print("brief bar:", re.findall(r'width[:=]"?(\d+)%', S["brief"]))
print("lines in NOTES, dry:", re.findall(r'<div style="font-size:12px;">([^<]*)</div>', S["dry"].split("NOTES")[1])); print("clean:", re.findall(r'<div style="font-size:12px;">([^<]*)</div>', S["eod"].split("NOTES")[1]) if "NOTES" in S["eod"] else "no NOTES")
for k in S: print(k, re.findall(r"(?:Severity|Mode|Time|Alert ID)[^:]*: ([^<]*)", S[k])[:0], re.search(r"Mode: ([^<]*)<", S[k]).group(1), "·", [x for x in re.findall(r"Time[^:]*: ([^<]*)<", S[k])])
