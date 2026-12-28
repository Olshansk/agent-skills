"""Report macOS cache sizes and optional exact app evidence. Never mutate files."""
import argparse
import json
import os
from pathlib import Path
import plistlib
import shutil
import subprocess
import sys

TARGETS = {
    "uv": ".cache/uv",
    "npm": ".npm/_cacache",
    "pnpm": "Library/pnpm/store",
    "DerivedData": "Library/Developer/Xcode/DerivedData",
    "Yarn": "Library/Caches/Yarn",
    "pip": "Library/Caches/pip",
    "Playwright (may include profiles)": "Library/Caches/ms-playwright",
    "Puppeteer": ".cache/puppeteer",
    "HitPaw": "Library/Caches/HitPaw VikPea",
}


def measure(path):
    try:
        if path.resolve(strict=True) != path or path.stat().st_uid != os.getuid():
            return "review ownership or link"
        if not path.is_dir():
            return "unexpected file type"
        result = subprocess.run(["/usr/bin/du", "-skx", str(path)], text=True,
                                capture_output=True, timeout=180)
        if result.returncode:
            return "incomplete"
        return int(result.stdout.split()[0]) * 1024
    except FileNotFoundError:
        return "absent"
    except (OSError, RuntimeError, subprocess.TimeoutExpired, ValueError, IndexError):
        return "unknown"


def app_info(name, processes):
    if not name or Path(name).name != name or name in (".", ".."):
        return {"status": "invalid name"}
    path = Path("/Applications") / (name.removesuffix(".app") + ".app")
    if path.resolve() != path:
        return {"status": "review link"}
    with (path / "Contents/Info.plist").open("rb") as handle:
        info = plistlib.load(handle)
    date = subprocess.run(["/usr/bin/mdls", "-raw", "-name", "kMDItemLastUsedDate",
                           str(path)], text=True, capture_output=True)
    value = date.stdout.strip() if date.returncode == 0 else ""
    return {"path": str(path), "id": info.get("CFBundleIdentifier"),
            "version": info.get("CFBundleShortVersionString"),
            "process_path_match": any(line.startswith(str(path) + "/") for line in processes),
            "spotlight_last_use": value if value and value != "(null)" else "unknown"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apps", nargs="+", default=[])
    args = parser.parse_args()
    if sys.platform != "darwin":
        parser.error("Run this audit on the target Mac")
    home = Path.home()
    print(json.dumps({"free_bytes": shutil.disk_usage(home).free}), flush=True)
    if args.apps:
        processes = subprocess.check_output(["/bin/ps", "-axww", "-o", "comm="],
                                            text=True).splitlines()
        for name in args.apps:
            try:
                evidence = app_info(name, processes)
            except (OSError, plistlib.InvalidFileException, RuntimeError, ValueError):
                evidence = {"status": "missing or unreadable"}
            print(json.dumps({name: evidence}), flush=True)
    for name, relative in TARGETS.items():
        print(json.dumps({"target": name, "allocated_bytes_or_status": measure(home / relative)}),
              flush=True)


if __name__ == "__main__":
    main()
