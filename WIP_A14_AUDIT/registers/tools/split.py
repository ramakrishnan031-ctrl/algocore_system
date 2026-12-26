"""split.py : the treatments in words (one place for all three registers)."""
import sys
sys.path[:0] = ["/home/user/a14/reg/sheet"]
import data  # noqa: E402


def split(ans):
    order = [r[0] for _, _, _, rows in data.G for r in rows]
    group = {r[0]: g for g, _, _, rows in data.G for r in rows}
    assert len(order) == len(set(order)) == 42 and not ans["EXC"]
    assert {ans["TREAT"][group[i]] for i in order} == {"T1"}
    return "T1 for all 8 groups (42 findings)"
