#!/usr/bin/env python3
"""Independent MilestoneReforecast ZIP + full-member manifest verifier (Python stdlib)."""
from __future__ import annotations
import argparse
import hashlib
import io
from pathlib import Path, PurePosixPath
import re
import stat
import tempfile
import zipfile

ZIP_NAME = "MilestoneReforecast-v1.0.0.zip"
ROOT = "MilestoneReforecast/"
MANIFEST = ROOT + "MANIFEST.sha256"
SHA_LINE = re.compile(r"([0-9a-f]{64})  ([A-Za-z0-9._/-]+)")
MAX_ARCHIVE = 5_000_000
MAX_UNPACKED = 20_000_000
MAX_FILES = 250

def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def reject(condition: bool, message: str) -> None:
    if condition:
        raise ValueError(message)

def safe_relative(name: str) -> bool:
    return (bool(re.fullmatch(r"[A-Za-z0-9._/-]+", name))
            and not name.startswith("/")
            and all(p not in ("", ".", "..") for p in name.split("/")))

def verify(archive: Path, sidecar: Path) -> dict[str, bytes]:
    reject(archive.name != ZIP_NAME, "Unexpected archive filename")
    reject(archive.stat().st_size > MAX_ARCHIVE, "Archive size limit")
    reject(sidecar.stat().st_size > 256, "SHA sidecar size limit")
    line = sidecar.read_text(encoding="ascii").strip("\n")
    m = SHA_LINE.fullmatch(line)
    reject(not m or m.group(2) != ZIP_NAME, "Strict SHA-256 sidecar required")
    data = archive.read_bytes()
    reject(sha(data) != m.group(1), "Outer SHA-256 mismatch")
    members: dict[str, bytes] = {}
    with zipfile.ZipFile(io.BytesIO(data), "r") as z:
        infos = z.infolist()
        reject(not (1 <= len(infos) <= MAX_FILES), "Member count limit")
        reject(sum(i.file_size for i in infos) > MAX_UNPACKED, "Unpacked size limit")
        for info in infos:
            name = info.filename
            rel = name[len(ROOT):] if name.startswith(ROOT) else ""
            reject(not safe_relative(rel) or name in members, "Invalid/duplicate member path")
            reject(info.is_dir() or (info.external_attr >> 16) & 0o170000 != stat.S_IFREG,
                   "Only regular file members permitted")
            reject(info.flag_bits & 1 != 0, "Encrypted members unsupported")
            members[name] = z.read(info)
    reject(MANIFEST not in members, "Member manifest missing")
    listed: dict[str, str] = {}
    for line in members[MANIFEST].decode("ascii").splitlines():
        m = SHA_LINE.fullmatch(line)
        reject(not m or not safe_relative(m.group(2)), "Invalid manifest line")
        name = ROOT + m.group(2)
        reject(name == MANIFEST or name in listed, "Self/duplicate manifest member")
        listed[name] = m.group(1)
    reject(set(listed) != set(members) - {MANIFEST}, "Manifest member set mismatch")
    for name, expected in listed.items():
        reject(sha(members[name]) != expected, "Member SHA-256 mismatch: " + name)
    return members

def extract_verified(members: dict[str, bytes], target: Path) -> None:
    # Verification has already completed. Never overwrite an existing destination.
    target.mkdir(parents=False, exist_ok=False)
    for name, data in members.items():
        out = target.joinpath(*PurePosixPath(name).parts)
        out.parent.mkdir(parents=True, exist_ok=True)
        with out.open("xb") as f:
            f.write(data)

def assert_rejected(archive: Path, sidecar: Path, expected: str) -> None:
    try:
        verify(archive, sidecar)
    except (ValueError, zipfile.BadZipFile) as exc:
        reject(expected not in str(exc), f"Unexpected rejection: {exc}")
        print("Rejected as expected:", str(exc))
    else:
        raise AssertionError("Tampered archive unexpectedly accepted")

def self_test(archive: Path, sidecar: Path) -> None:
    original = verify(archive, sidecar)
    with tempfile.TemporaryDirectory() as d:
        base = Path(d)
        bad = base / ZIP_NAME
        sums = base / sidecar.name
        # Same ZIP bytes but wrong outside digest.
        bad.write_bytes(archive.read_bytes())
        sums.write_text("0" * 64 + "  " + ZIP_NAME + "\n", encoding="ascii")
        assert_rejected(bad, sums, "Outer SHA-256 mismatch")
        # Valid repacked ZIP and recalculated outer SHA, but altered member bytes.
        with zipfile.ZipFile(archive, "r") as src, zipfile.ZipFile(bad, "w") as dst:
            for info in src.infolist():
                contents = src.read(info)
                if info.filename == ROOT+"README.md":
                    contents += b"\nSynthetic corruption\n"
                dst.writestr(info, contents)
        sums.write_text(sha(bad.read_bytes()) + "  " + ZIP_NAME + "\n", encoding="ascii")
        assert_rejected(bad, sums, "Member SHA-256 mismatch")
        # Valid ZIP and outer SHA but an unexpected unmanifested file.
        with zipfile.ZipFile(archive, "r") as src, zipfile.ZipFile(bad, "w") as dst:
            for info in src.infolist():
                dst.writestr(info, src.read(info))
            extra = zipfile.ZipInfo(ROOT+"unexpected.txt")
            extra.external_attr = 0o100644 << 16
            dst.writestr(extra, b"Synthetic extra")
        sums.write_text(sha(bad.read_bytes()) + "  " + ZIP_NAME + "\n", encoding="ascii")
        assert_rejected(bad, sums, "Manifest member set mismatch")
    print(f"Independent negative checks passed; original has {len(original)} members.")

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("sidecar", type=Path)
    parser.add_argument("--extract", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        members = verify(args.archive, args.sidecar)
        if args.self_test:
            self_test(args.archive, args.sidecar)
        if args.extract:
            extract_verified(members, args.extract)
    except (ValueError, OSError, UnicodeError, zipfile.BadZipFile) as exc:
        parser.exit(1, f"Verification failed: {exc}\n")
    print(f"Outer SHA-256 and all {len(members)-1} manifest members verified.")
if __name__ == "__main__":
    main()
