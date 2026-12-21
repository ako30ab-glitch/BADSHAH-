#!/usr/bin/env python3
"""Reassemble the preserved original BADSHAH APK components without recompiling DEX."""
from pathlib import Path
from zipfile import ZipFile, ZIP_STORED, ZIP_DEFLATED, BadZipFile
import io, sys

ROOT = Path(".")
CORE = ROOT / "BADSHAH_Stage2_Core_Analysis.zip"
UI = ROOT / "BADSHAH_Stage3_UI_Resources.zip"
DATA = ROOT / "BADSHAH_Stage4_Data_Assets_FIXED.zip"
OUT = ROOT / "build/reconstructed/badshah-original-unsigned.apk"
REQUIRED_CORE = {
    "AndroidManifest.xml": "core/AndroidManifest.xml",
    "resources.arsc": "core/resources.arsc",
    "classes.dex": "core/classes.dex",
    "classes2.dex": "core/classes2.dex",
    "classes3.dex": "core/classes3.dex",
}
PAYLOADS = {"MS_YT", "MS_YT2"}

def nested_payloads(data: bytes, depth=0):
    if depth > 4:
        return {}
    found = {}
    try:
        with ZipFile(io.BytesIO(data)) as z:
            for item in z.infolist():
                if item.is_dir():
                    continue
                base = item.filename.replace("\\", "/").rsplit("/", 1)[-1]
                if base in PAYLOADS:
                    found[base] = z.read(item)
                elif item.filename.lower().endswith(".zip") and item.file_size < 100_000_000:
                    found.update(nested_payloads(z.read(item), depth + 1))
    except (BadZipFile, RuntimeError):
        pass
    return found

for p in (CORE, UI, DATA):
    if not p.is_file():
        sys.exit(f"Required archive missing: {p}")

OUT.parent.mkdir(parents=True, exist_ok=True)
entries = {}
with ZipFile(CORE) as z:
    for target, source in REQUIRED_CORE.items():
        if source not in z.namelist():
            sys.exit(f"Missing original core component: {source}")
        entries[target] = z.read(source)

with ZipFile(UI) as z:
    for item in z.infolist():
        if item.is_dir():
            continue
        name = item.filename.replace("\\", "/")
        if name.startswith("resources/"):
            name = name[len("resources/"):]
        if name.startswith("res/") or name.startswith("assets/"):
            entries[name] = z.read(item)

payloads = nested_payloads(DATA.read_bytes())
missing = PAYLOADS - payloads.keys()
if missing:
    sys.exit("Missing preserved payload(s): " + ", ".join(sorted(missing)))
for name, data in payloads.items():
    entries[f"assets/Files/{name}"] = data

if not any(n.startswith("res/layout/") for n in entries):
    sys.exit("UI resource archive did not provide Android layouts")
for n in ("res/layout/main.xml", "res/layout/loda.xml", "res/layout/msms.xml", "assets/fonts/ms_yt.ttf"):
    if n not in entries:
        sys.exit(f"Missing original UI resource: {n}")

with ZipFile(OUT, "w") as out:
    for name, data in sorted(entries.items()):
        # Keep the binary manifest, resource table and DEX files uncompressed.
        method = ZIP_STORED if name in REQUIRED_CORE else ZIP_DEFLATED
        info = __import__("zipfile").ZipInfo(name)
        info.compress_type = method
        info.external_attr = 0o100644 << 16
        out.writestr(info, data)

print(f"Reassembled {OUT} ({OUT.stat().st_size} bytes)")
print(f"Included {len(entries)} entries, original manifest/resources/Dex, UI resources, MS_YT and MS_YT2")
