"""split.py : the treatments in words, for any mix of T1 and T2 per group and per finding (one place for all three registers)."""
import sys
sys.path[:0] = ["/home/user/a17/sheet/tools"]
import data  # noqa: E402


def join_ids(ids):
    return ", ".join(ids[:-1]) + " and " + ids[-1] if len(ids) > 1 else ids[0]


def split(ans):
    order = sorted((r[0] for _, _, _, rows in data.G for r in rows), key=lambda i: ("UN DH SE DD".split().index(i[:2]), i))
    group = {r[0]: g for g, _, _, rows in data.G for r in rows}
    t = {i: ans["EXC"].get(i, ans["TREAT"][group[i]]) for i in order}
    a, b = [i for i in order if t[i] == "T1"], [i for i in order if t[i] == "T2"]
    assert len(a) + len(b) == 41
    if not b:
        return "T1 for all 11 groups (41 findings)"
    if not a:
        return "T2 for all 11 groups (41 findings)"
    whole = [g for g, _, _, rows in data.G if all(t[r[0]] == "T2" for r in rows)]
    single = [i for i in b if group[i] not in whole]
    names = ([("group " if len(whole) == 1 else "groups ") + join_ids(whole)] if whole else []) + ([join_ids(single)] if single else [])
    return f"T1 for {len(a)} findings and T2 for {len(b)} ({'; '.join(names)})"
