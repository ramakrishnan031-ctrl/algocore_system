"""Record-aware editing of the A12 AUDIT drafts (Revision 1). Every operation must match exactly once."""
import re, os
D = "/home/user/a12_work/audit/draft/"
class Part:
    def __init__(self, name):
        self.p = os.path.join(D, name); self.t = open(self.p, encoding="utf-8").read(); self.n = 0
    def _span(self, rid):
        m = [x for x in re.finditer(r"(?m)^##### " + re.escape(rid) + r" — .*$", self.t)]
        assert len(m) == 1, ("record", rid, len(m))
        s = m[0].start(); e = re.search(r"(?m)^(##### |### )", self.t[m[0].end():])
        return s, m[0].end() + (e.start() if e else len(self.t) - m[0].end())
    def _fspan(self, rid, field):
        s, e = self._span(rid); b = self.t[s:e]
        m = [x for x in re.finditer(r"(?m)^- \*\*" + re.escape(field) + r":\*\* (.*)$", b)]
        assert len(m) == 1, ("field", rid, field, len(m))
        return s + m[0].start(1), s + m[0].end(1)
    def title(self, rid, new):
        s, _ = self._span(rid); e = self.t.index("\n", s)
        self.t = self.t[:s] + f"##### {rid} — {new}" + self.t[e:]; self.n += 1
    def tsub(self, rid, old, new):
        s, _ = self._span(rid); e = self.t.index("\n", s); b = self.t[s:e]
        assert b.count(old) == 1, ("tsub", rid, old[:60], b.count(old))
        self.t = self.t[:s] + b.replace(old, new) + self.t[e:]; self.n += 1
    def set(self, rid, field, new):
        s, e = self._fspan(rid, field); self.t = self.t[:s] + new + self.t[e:]; self.n += 1
    def add(self, rid, field, new, sep=" "):
        s, e = self._fspan(rid, field); self.t = self.t[:e] + sep + new + self.t[e:]; self.n += 1
    def sub(self, rid, field, old, new):
        s, e = self._fspan(rid, field); b = self.t[s:e]
        assert b.count(old) == 1, ("sub", rid, field, old[:70], b.count(old))
        self.t = self.t[:s] + b.replace(old, new) + self.t[e:]; self.n += 1
    def rec(self, rid, new_after, title, **kw):
        """insert a new record after record new_after; kw keys are short field names"""
        K = [("area", "Area and flow"), ("cat", "Issue category"), ("intent", "Intended behaviour and source"), ("path", "Actual code path"),
             ("act", "Actual behaviour and effective value"), ("ev", "Evidence"), ("res", "Result and classification"), ("sev", "Severity or impact"),
             ("own", "Owner"), ("xref", "Cross-reference"), ("rama", "Rama")]
        assert set(kw) == {k for k, _ in K}, (rid, {k for k, _ in K} ^ set(kw))
        _, e = self._span(new_after)
        b = f"##### {rid} — {title}\n" + "".join(f"- **{f}:** {kw[k]}\n" for k, f in K) + "\n"
        if not self.t[:e].endswith("\n\n"): b = "\n" + b
        self.t = self.t[:e] + b + self.t[e:]; self.n += 1
    def row(self, key):
        m = [x for x in re.finditer(r"(?m)^\| " + re.escape(key) + r" \|.*$", self.t)]
        assert len(m) == 1, ("row", key, len(m)); return m[0].start(), m[0].end()
    def rsub(self, key, old, new):
        s, e = self.row(key); b = self.t[s:e]
        assert b.count(old) == 1, ("rsub", key, old[:70], b.count(old))
        self.t = self.t[:s] + b.replace(old, new) + self.t[e:]; self.n += 1
    def rset(self, key, new):
        s, e = self.row(key); self.t = self.t[:s] + new + self.t[e:]; self.n += 1
    def rdel(self, key):
        s, e = self.row(key); self.t = self.t[:s] + self.t[e + 1:]; self.n += 1
    def rins(self, after, new):
        s, e = self.row(after); self.t = self.t[:e] + "\n" + new + self.t[e:]; self.n += 1
    def gsub(self, old, new, count=1):
        assert self.t.count(old) == count, ("gsub", old[:80], self.t.count(old))
        self.t = self.t.replace(old, new); self.n += 1
    def save(self):
        open(self.p, "w", encoding="utf-8").write(self.t); print(os.path.basename(self.p), "edits", self.n)
