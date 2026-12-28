#!/usr/bin/env python3
"""A11 identifier scanner, step-9 Revision 3 (fail-closed).
Usage: python3 -I scan_identifiers_step9_REV3.py <dir-or-file> [...]
       python3 -I scan_identifiers_step9_REV3.py --manifest <dir>
Exit 0 = clean; exit 1 = a finding (nothing may be pushed); exit 2 = the scan could not be completed safely (nothing
may be pushed).
Flags: e-mail addresses (except the project's GitHub noreply address), IPv4 addresses, broker-style client IDs
(2-3 capitals + 3-4 digits, standalone), absolute legacy machine paths, Windows drive paths, key fingerprints,
secret-looking assignments and long hex/base64 tokens. Reviewed false positives go in allowlist.txt (one exact
string per line, with a reason after ' # '); the allowlist never holds a real identifier.

Revision 1 (19-Dec-2026, ChatGPT's second readiness review): links, special objects and every listing or reading
error stop the scan with exit 2.
Revision 2 (19-Dec-2026, ChatGPT's third readiness review): the patterns, the noreply and hex exceptions, the
allowlist rule and the per-line matching are unchanged from Revision 1 (db5f396a...) and the original
(085afe6c...). Changed:
- nothing is skipped any more: an entry named ".git" (any letter case; a folder, a file or anything else), at the top
  or anywhere below it, stops the scan with exit 2 ("refused"), because Git treats such an entry specially and its
  content would not be accounted for;
- the walk is anchored to open folder descriptors: each folder is opened with O_DIRECTORY | O_NOFOLLOW relative to its
  already-open parent (dir_fd), listed through that descriptor, and each entry is examined with
  stat(dir_fd=..., follow_symlinks=False) and opened relative to the same descriptor with O_NOFOLLOW; after opening,
  fstat must show the same kind of object with the same device and inode as the examination; any difference (the
  entry was replaced between examination and opening) stops the scan with exit 2. A path swapped for a link after it
  was examined therefore cannot be followed.
- main() is wrapped in run(argv), which returns the exit code (the tests call it); the behaviour from the command line
  is unchanged.
This narrows path-replacement races to what the tests show; it is not a claim that every concurrent change is caught
(a file rewritten in place while it is being read is read as it is at that moment).
Revision 3 (19-Dec-2026, ChatGPT's fourth readiness review): patterns, exceptions, allowlist rule, per-line matching,
the .git rule and the descriptor-anchored walk unchanged from Revision 2 (78e41d36...). Changed:
- a regular file whose link count is not exactly 1 (a hard link) stops the scan with exit 2; the count is checked on
  the examination result and again on the opened descriptor;
- an entry name holding a control character or a backslash stops the scan with exit 2 (such names cannot be written
  unambiguously in the manifest below, and the helpers' brief allows ordinary names only);
- option --manifest (exactly one target): after the usual output, one line per scanned file,
  "MANIFEST <sha256>  ./<path relative to the target>", sorted by the UTF-8 bytes of "./<path>" (the order of
  LC_ALL=C sort). Each SHA-256 is computed from exactly the bytes that were read and scanned, in the same read; so a
  caller can compare what it later commits with what the scanner actually saw. The manifest goes to standard output
  only (no file is written).
"""
import hashlib, os, re, stat, sys

HERE = os.path.dirname(os.path.abspath(__file__))
NOREPLY = "262713732+ramakrishnan031-ctrl@users.noreply.github.com"
PATTERNS = [
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("ipv4", re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")),
    ("client_id", re.compile(r"(?<![A-Za-z0-9_\-./])[A-Z]{2,3}[0-9]{3,4}(?![A-Za-z0-9_\-])")),
    ("legacy_path", re.compile(r"/home/(?:ubuntu)\b|/(?:root)/|/Users/[A-Za-z]")),
    ("windows_path", re.compile(r"\b[A-Za-z]:\\\\?[A-Za-z]")),
    ("fingerprint", re.compile(r"\b(?:[0-9A-Fa-f]{2}:){15,}[0-9A-Fa-f]{2}\b|SHA(?:256):[A-Za-z0-9+/]{20,}")),
    ("secret_assign", re.compile(r"(?i)\b(api[_-]?secret|api[_-]?key|access[_-]?token|totp[_-]?secret|password|passwd)\b\s*[:=]\s*['\"]?[A-Za-z0-9/+_\-]{8,}")),
    ("long_token", re.compile(r"\b[A-Za-z0-9]{32,}\b")),
]
# Hex strings of git object length (40) or SHA-256 (64) are commit/blob IDs and checksums, allowed.
HEX_OK = re.compile(r"^(?:[0-9a-f]{40}|[0-9a-f]{64})$")

DIR_FLAGS = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
FILE_FLAGS = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK


class Refused(Exception):
    """An object the scanner will not scan (link, special object, .git entry, replaced entry): fail closed."""


def is_git_name(name):
    return name.lower() == ".git"


def classify(st, path):
    m = st.st_mode
    if stat.S_ISLNK(m):
        raise Refused("symbolic link: " + path)
    if stat.S_ISDIR(m):
        return "dir"
    if stat.S_ISREG(m):
        return "file"
    raise Refused("not a regular file or folder: " + path)


def single_link(st, path):
    if st.st_nlink != 1:
        raise Refused("hard-linked file (link count %d): %s" % (st.st_nlink, path))


def check_name(name, path):
    if "\\" in name or any(ord(c) < 32 or ord(c) == 127 for c in name):
        raise Refused("entry name with a control character or a backslash: " + repr(path))


def same_object(st_before, fd, want, path):
    st_after = os.fstat(fd)
    kind_after = "dir" if stat.S_ISDIR(st_after.st_mode) else "file" if stat.S_ISREG(st_after.st_mode) else "other"
    if kind_after != want or (st_after.st_dev, st_after.st_ino) != (st_before.st_dev, st_before.st_ino):
        raise Refused("entry replaced between examination and opening: " + path)
    if want == "file":
        single_link(st_after, path)


def read_fd(fd):
    chunks = []
    while True:
        b = os.read(fd, 1 << 20)
        if not b:
            break
        chunks.append(b)
    return b"".join(chunks)


def load_allow():
    p = os.path.join(HERE, "allowlist.txt")
    out = set()
    try:
        st = os.lstat(p)
    except FileNotFoundError:
        return out
    if not stat.S_ISREG(st.st_mode):
        raise Refused("allowlist.txt is not a regular file: " + p)
    fd = os.open(p, FILE_FLAGS)
    try:
        same_object(st, fd, "file", p)
        text = read_fd(fd).decode("utf-8")
    finally:
        os.close(fd)
    for line in text.splitlines():
        s = line.split(" # ")[0].strip()
        if s and not s.startswith("#"):
            out.add(s)
    return out


def scan_text(path, data, allow):
    hits = []
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return [(path, 0, "binary", "non-UTF-8 file (not allowed in WIP)")]
    for n, line in enumerate(text.splitlines(), 1):
        for name, rx in PATTERNS:
            for m in rx.finditer(line):
                v = m.group(0)
                if name == "email" and v == NOREPLY:
                    continue
                if name == "long_token" and HEX_OK.match(v):
                    continue
                if v in allow:
                    continue
                hits.append((path, n, name, v))
    return hits


def scan_file_fd(fd, st, path, rel, allow, acc):
    same_object(st, fd, "file", path)
    data = read_fd(fd)  # the bytes scanned and the bytes hashed are the same object
    acc["files"] += 1
    acc["hits"] += scan_text(path, data, allow)
    acc["man"].append((rel, hashlib.sha256(data).hexdigest()))


def walk_dir(dfd, path, rel, allow, acc):
    """Scan every entry of the open folder dfd, depth first, in sorted order."""
    for name in sorted(os.listdir(dfd)):  # listing through the descriptor; raises on any error
        p = os.path.join(path, name)
        r = rel + "/" + name
        check_name(name, p)
        if is_git_name(name):
            raise Refused("entry named .git: " + p)
        st = os.stat(name, dir_fd=dfd, follow_symlinks=False)
        k = classify(st, p)
        if k == "dir":
            cfd = os.open(name, DIR_FLAGS, dir_fd=dfd)  # a link here now gives ELOOP (refused)
            try:
                same_object(st, cfd, "dir", p)
                walk_dir(cfd, p, r, allow, acc)
            finally:
                os.close(cfd)
        else:
            single_link(st, p)
            ffd = os.open(name, FILE_FLAGS, dir_fd=dfd)  # a link here now gives ELOOP (refused)
            try:
                scan_file_fd(ffd, st, p, r, allow, acc)
            finally:
                os.close(ffd)


def scan_root(root, allow, acc):
    base = os.path.basename(os.path.normpath(root))
    if is_git_name(base):
        raise Refused("scan target named .git: " + root)
    st = os.lstat(root)  # raises if missing
    k = classify(st, root)
    if k == "dir":
        fd = os.open(root, DIR_FLAGS)
        try:
            same_object(st, fd, "dir", root)
            walk_dir(fd, root, ".", allow, acc)
        finally:
            os.close(fd)
    else:
        check_name(base, root)
        single_link(st, root)
        fd = os.open(root, FILE_FLAGS)
        try:
            scan_file_fd(fd, st, root, "./" + base, allow, acc)
        finally:
            os.close(fd)


def main(argv):
    args = argv[1:]
    manifest = bool(args) and args[0] == "--manifest"
    if manifest:
        args = args[1:]
        if len(args) != 1:
            print("usage: scan_identifiers_step9_REV3.py --manifest <dir>", file=sys.stderr); return 2
    if not args:
        print("usage: scan_identifiers_step9_REV3.py <path> [...]", file=sys.stderr); return 2
    allow = load_allow(); acc = {"files": 0, "hits": [], "man": []}
    for root in args:
        scan_root(root, allow, acc)
    for p, n, name, v in acc["hits"]:
        print(f"FINDING {name}: {p}:{n}: {v}")
    print(f"SCANNED {acc['files']} files; FINDINGS {len(acc['hits'])}")
    if manifest:
        for rel, h in sorted(acc["man"], key=lambda x: x[0].encode("utf-8")):
            print(f"MANIFEST {h}  {rel}")
    return 1 if acc["hits"] else 0


def run(argv):
    try:
        return main(argv)
    except Refused as e:  # fail closed
        print(f"SCANNER REFUSED: {e}", file=sys.stderr); print("SCAN NOT COMPLETED"); return 2
    except Exception as e:  # fail closed
        print(f"SCANNER ERROR: {e}", file=sys.stderr); print("SCAN NOT COMPLETED"); return 2


if __name__ == "__main__":
    sys.exit(run(sys.argv))
