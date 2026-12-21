#!/usr/bin/env python3
"""Extract the preserved MS_YT and MS_YT2 payloads from the Stage 4 archive."""
from pathlib import Path
from zipfile import ZipFile, BadZipFile
import io
import sys

ARCHIVE = Path("BADSHAH_Stage4_Data_Assets_FIXED.zip")
DEST = Path("app/src/main/assets/Files")
TARGETS = {"MS_YT", "MS_YT2"}

def find_payloads(data: bytes, depth: int = 0):
    if depth > 3:
        return {}
    found = {}
    try:
        with ZipFile(io.BytesIO(data)) as archive:
            for info in archive.infolist():
                if info.is_dir():
                    continue
                name = info.filename.replace("\\", "/").rsplit("/", 1)[-1]
                if name in TARGETS:
                    found[name] = archive.read(info)
                elif info.filename.lower().endswith(".zip") and info.file_size < 80_000_000:
                    try:
                        found.update(find_payloads(archive.read(info), depth + 1))
                    except (BadZipFile, RuntimeError):
                        pass
    except BadZipFile:
        return {}
    return found

if not ARCHIVE.exists():
    print(f"Required archive not found: {ARCHIVE}", file=sys.stderr)
    sys.exit(2)

payloads = find_payloads(ARCHIVE.read_bytes())
missing = TARGETS - payloads.keys()
if missing:
    print("Missing preserved payload(s): " + ", ".join(sorted(missing)), file=sys.stderr)
    sys.exit(3)

DEST.mkdir(parents=True, exist_ok=True)
for name, data in payloads.items():
    (DEST / name).write_bytes(data)
    print(f"Restored {name}: {len(data)} bytes")
