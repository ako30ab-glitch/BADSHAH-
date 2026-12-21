#!/usr/bin/env python3
"""Validate the uploaded BADSHAH ZIP archives and write a reproducible report."""
from pathlib import Path
from zipfile import ZipFile, BadZipFile
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = [
    "BADSHAH_Repo_Starter_Lite.zip",
    "BADSHAH_Stage2_Core_Analysis.zip",
    "BADSHAH_Stage3_UI_Resources.zip",
    "BADSHAH_Stage4_Data_Assets.zip",
    "BADSHAH_Stage5_Modules.zip",
]
report = {"repository": "ako30ab-glitch/BADSHAH-", "archives": [], "checks": {}, "note": "Archive validation only; this workflow does not build an APK."}
failed = False
for name in EXPECTED:
    path = ROOT / name
    item = {"file": name, "present": path.is_file()}
    if not path.is_file():
        item["error"] = "missing"
        failed = True
    else:
        item["size_bytes"] = path.stat().st_size
        item["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
        try:
            with ZipFile(path) as zf:
                bad = zf.testzip()
                names = zf.namelist()
                item["zip_integrity"] = "ok" if bad is None else "corrupt"
                item["entry_count"] = len(names)
                item["entries_preview"] = names[:40]
                if bad is not None:
                    item["error"] = f"corrupt member: {bad}"
                    failed = True
        except (BadZipFile, OSError) as exc:
            item["zip_integrity"] = "invalid"
            item["error"] = str(exc)
            failed = True
    report["archives"].append(item)

gradle_files = list(ROOT.rglob("build.gradle")) + list(ROOT.rglob("build.gradle.kts")) + list(ROOT.rglob("settings.gradle")) + list(ROOT.rglob("settings.gradle.kts"))
apk_files = list(ROOT.rglob("*.apk"))
report["checks"] = {
    "android_gradle_project_files_found": bool(gradle_files),
    "apk_files_found": bool(apk_files),
    "gradle_files": [str(p.relative_to(ROOT)) for p in gradle_files[:30]],
    "apk_files": [str(p.relative_to(ROOT)) for p in apk_files[:30]],
}
report["status"] = "failed" if failed else "passed"
out = ROOT / "archive-audit-report.json"
out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(report, ensure_ascii=False, indent=2))
sys.exit(1 if failed else 0)
