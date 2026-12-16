"""F-1 test: re-insert the 27-byte machine prefix at the start of IS-493's source cell (line 596) in memory and hash.
Usage: python3 -I -B g_f1.py <expected old sha256>
Writes nothing.
"""
import hashlib
import sys

ISF = "/home/user/a11_audit_fieldwork/ASSEMBLY/evidence/A11_AUDIT_INTENT_SOURCES_2026-12-16.md"
PREFIX = "/home/user/" + "algocore_system/"


def main():
    data = open(ISF, "rb").read()
    lines = data.split(b"\n")
    ln = lines[595].decode("utf-8")
    head = "| IS-493 | document | "
    assert ln.startswith(head + "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/02_REPOSITORY_AND_FILE_MAP.md"), ln[:120]
    print("line 596 begins as F-1 states; prefix length", len(PREFIX.encode()))
    lines[595] = (head + PREFIX + ln[len(head):]).encode("utf-8")
    old = b"\n".join(lines)
    print("current sha256", hashlib.sha256(data).hexdigest(), "bytes", len(data))
    print("reconstructed sha256", hashlib.sha256(old).hexdigest(), "bytes", len(old))
    print("equals expected old:", hashlib.sha256(old).hexdigest() == sys.argv[1])
    print("machine prefix occurrences now:", data.count(PREFIX.encode()), "; '/home/' occurrences now:", data.count(b"/home/"))


if __name__ == "__main__":
    main()
