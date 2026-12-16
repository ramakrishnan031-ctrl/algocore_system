"""Shared helpers for the A11 AUDIT assembly (Round 9). Read-only on every input; writes only under ASSEMBLY/."""
import hashlib
import json
import os
import re

ROOT = "/home/user/a11_audit_fieldwork"
ASM = os.path.join(ROOT, "ASSEMBLY")
TOOLS = os.path.join(ASM, "tools")

DRAFTS = {
    "AU1": "AU1/A11_AU1_FIRST_PROTECTION_AUDIT_DRAFT.md",
    "AU2": "AU2/A11_AU2_PROTECTION_FAILURE_RETRIES_EMERGENCY_EXIT_AUDIT_DRAFT.md",
    "AU3": "AU3/A11_AU3_SMART_TARGET_BREAKEVEN_SL_BREACH_AUDIT_DRAFT.md",
    "AU4": "AU4/A11_AU4_STRUCTURE_EXITS_EXIT_FILLS_POSITION_CLOSE_AUDIT_DRAFT.md",
    "AU5": "AU5/A11_AU5_CNC_GTT_PROTECTION_AUDIT_DRAFT.md",
    "AU6": "AU6/A11_AU6_SLIPPAGE_AND_SHADOW_RECORDS_AUDIT_DRAFT.md",
    "AU7": "AU7/A11_AU7_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_AUDIT_DRAFT.md",
}
CHECKS = {k: "%s_CHECK/A11_%s_AUDIT_CHECK.md" % (k, k) for k in DRAFTS}
PINS = {
    "AU1": "746fd9847deb6c56fe4e5efa42100717db4912ef765c8498c51690a20e207704",
    "AU2": "09d9f2de712acd586f61549093cec01850d28da83dd7c7245c9379cc483c0ff8",
    "AU3": "c116205c487e7e541d4a4763a157f48ddf057ab7a5df0e6f1e8b51fb372f461f",
    "AU4": "3997fead5afecfbedf4a317480a99d8fa23a0b8b9ceacc16aed4c7218d783ea4",
    "AU5": "84fe85d81667d45966e626dc4a718bd3e0a322f3dd3602d2b096bc8b62d21059",
    "AU6": "f36cac56153828c9dd669bc31418ef651ec3fda5a35ff4d0fdaed331b24f7f52",
    "AU7": "b93f445afe120ff22fed853dce22d9be2f469eb2c2430bd760db6d1ab126061d",
}
CHECK_PINS = {
    "AU1": "43c1f534b1be4112bf08c92c11636e2fa5b60b462ab8b698fa6e3f2cc9514e80",
    "AU2": "4075a5d5bde7ac7f35dcc8e663d73f0db091c8643fee09e223c60fa006d70086",
    "AU3": "0c500371ac34dd2ede242e4d648d4e577cdd84803032a876a4a4a7490c076bb7",
    "AU4": "f7d80f90ec263da4e170a5b3e97951b700b10ea4e98a3629269f23c488bd7617",
    "AU5": "e4ae6d787321d1361b73708d9f5ecd6bb7cafa664d9565adaace66727ad06401",
    "AU6": "2c0804dd119f2df40a5c77de44efd1eae6f0761191ca545ccebeaae3c63563a5",
    "AU7": "d0d092921f85d44d97f9e3d61d031d20fd0d15b4246fdd4cba5aac5c8610504d",
}
SECTION_NO = {"AU%d" % k: k + 4 for k in range(1, 8)}
TITLES = {
    "AU1": "Handoff receipt and first protection",
    "AU2": "Protection failure, retries and the emergency exit",
    "AU3": "Smart target, breakeven and SL breach",
    "AU4": "Structure exits, exit fills and position close",
    "AU5": "CNC GTT protection",
    "AU6": "Slippage and shadow records",
    "AU7": "Lifecycle, concurrency, restart and boundary map",
}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def read(rel):
    p = rel if rel.startswith("/") else os.path.join(ROOT, rel)
    with open(p, encoding="utf-8") as f:
        return f.read()


def draft_text(part, verify=True):
    p = os.path.join(ROOT, DRAFTS[part])
    if verify and sha256_file(p) != PINS[part]:
        raise SystemExit("STOP: pinned draft differs: %s" % p)
    return read(p)


def check_text(part, verify=True):
    p = os.path.join(ROOT, CHECKS[part])
    if verify and sha256_file(p) != CHECK_PINS[part]:
        raise SystemExit("STOP: pinned check differs: %s" % p)
    return read(p)


def region(text):
    """Character span of draft sections 1 to 9: from the '## 1' heading to the line before the '## 10' heading."""
    m1 = re.search(r"^## 1\.? ", text, re.M)
    m10 = re.search(r"^## 10\.? ", text, re.M)
    if not m1 or not m10:
        raise SystemExit("STOP: section 1 or 10 heading not found")
    return m1.start(), m10.start()


def load_jsonl(path):
    out = []
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    out.append(json.loads(line))
    return out
