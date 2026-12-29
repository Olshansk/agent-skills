"""Make a private, local photo inventory from a Google Photos ZIP or folder."""

import argparse
import hashlib
import json
import shutil
import subprocess
import zipfile
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

IMAGES = {
    ".heic",
    ".heif",
    ".jpg",
    ".jpeg",
    ".webp",
    ".png",
    ".avif",
    ".gif",
    ".tif",
    ".tiff",
    ".dng",
}
VIDEOS = {".mov", ".mp4", ".m4v", ".3gp", ".webm", ".avi", ".mts", ".mkv"}
TAGS = (
    "SubSecDateTimeOriginal",
    "DateTimeOriginal",
    "OffsetTimeOriginal",
    "CreationDate",
    "CreateDate",
    "GPSLatitude",
    "GPSLongitude",
    "Error",
)


def entries(source):
    """Yield (name, binary stream) without extracting archive paths.

    How:
    1. Read actual files or ZIP members in order, skipping symlinks on disk.
    2. Keep names as metadata only, never as output paths.
    """
    if source.is_dir():
        for path in sorted(source.rglob("*")):
            if path.is_file() and not path.is_symlink():
                with path.open("rb") as stream:
                    yield path.relative_to(source).as_posix(), stream
    else:
        with zipfile.ZipFile(source) as archive:
            for info in archive.infolist():
                if not info.is_dir():
                    with archive.open(info) as stream:
                        yield info.filename, stream


def stage(source, destination):
    """Copy unique media into a new private workspace.

    How:
    1. Collect sidecar fields separately and report unrecognized media.
    2. Hash while copying into a controlled path.
    3. Use the content digest as identity, keeping all aliases for exact copies.
    """
    files, sidecars, skipped = {}, {}, []
    temp = destination / "incoming"
    for name, stream in entries(source):
        suffix = Path(name).suffix.lower()
        if "__MACOSX" in Path(name).parts or Path(name).name.startswith("._"):
            continue
        if suffix == ".json":
            try:
                data = json.load(stream)
                if isinstance(data, dict) and "photoTakenTime" in data:
                    sidecars[name] = data
            except (ValueError, UnicodeError):
                skipped.append(name)
            continue
        if suffix not in IMAGES | VIDEOS:
            skipped.append(name)
            continue
        digest = hashlib.sha256()
        with temp.open("wb") as target:
            while block := stream.read(1024 * 1024):
                digest.update(block)
                target.write(block)
        key = digest.hexdigest()
        if key in files:
            files[key]["sources"].append(name)
            temp.unlink()
            continue
        path = destination / (key[:24] + suffix)
        temp.rename(path)
        files[key] = {
            "id": path.stem,
            "file": path.name,
            "sources": [name],
            "kind": "video" if suffix in VIDEOS else "photo",
        }
    return files, sidecars, skipped


def photo_time(tags, sidecar, zone, suffix):
    """Resolve wall time without substituting an export or filesystem date.

    How:
    1. Prefer capture tags and their explicit offsets.
    2. Fall back to the matched Takeout instant, then a creation tag.
    3. Convert known instants to the trip zone. Flag naive wall times.
    """
    for key in (
        "SubSecDateTimeOriginal",
        "DateTimeOriginal",
        "CreationDate",
        "photoTakenTime",
        "CreateDate",
    ):
        try:
            if key == "photoTakenTime":
                epoch = int(sidecar[key]["timestamp"])
                return datetime.fromtimestamp(epoch, zone).isoformat(), key
            value = str(tags[key])
            if len(value) < 16:
                continue
            stamp = datetime.fromisoformat(value[:10].replace(":", "-") + value[10:])
            if stamp.tzinfo is None:
                offset = tags.get("OffsetTimeOriginal") if "Original" in key else None
                if offset:
                    stamp = datetime.fromisoformat(stamp.isoformat() + offset)
                elif key == "CreateDate" and suffix in {".mov", ".mp4", ".m4v"}:
                    stamp = stamp.replace(tzinfo=ZoneInfo("UTC"))
                    key += " (assumed QuickTime UTC)"
                else:
                    return stamp.isoformat(), key + " (unverified wall time)"
            return stamp.astimezone(zone).isoformat(), key
        except (KeyError, TypeError, ValueError, OSError, OverflowError):
            continue
    return None, None


def coordinates(tags, sidecar):
    """Return the first valid GPS pair.

    How:
    1. Try the media and then the matched sidecar's locations.
    2. Ignore incomplete, out-of-range and zero-filled placeholders.
    """
    for pair in (
        {"latitude": tags.get("GPSLatitude"), "longitude": tags.get("GPSLongitude")},
        sidecar.get("geoData"),
        sidecar.get("geoDataExif"),
    ):
        if isinstance(pair, dict):
            try:
                lat, lon = float(pair["latitude"]), float(pair["longitude"])
                if abs(lat) <= 90 and abs(lon) <= 180 and (lat or lon):
                    return [lat, lon]
            except (TypeError, ValueError, KeyError):
                continue
    return None


def index(source, destination, zone):
    """Build a local inventory for visual review and stop reconstruction.

    How:
    1. Require ExifTool and a fresh output folder outside the input.
    2. Stage media, then read only selected tags with one ExifTool process.
    3. Join exact sidecar matches and keep unreadable items for review.
    4. Store private evidence in local-day order and return aggregate counts.
    """
    if not shutil.which("exiftool"):
        raise SystemExit("ExifTool missing. See the skill's album indexing instructions.")
    if destination.resolve().is_relative_to(source.resolve()):
        raise ValueError("Choose a new output directory outside the album.")
    destination.mkdir(mode=0o700)
    files, sidecars, skipped = stage(source, destination)
    if not files:
        raise ValueError("No supported media found.")
    result = subprocess.run(
        ["exiftool", "-config", "", "-q", "-json", "-n", *("-" + k for k in TAGS), "."],
        cwd=destination,
        stdout=subprocess.PIPE,
    )
    if not result.stdout.strip():
        raise RuntimeError(f"ExifTool returned no records (exit {result.returncode}).")
    metadata = {Path(r["SourceFile"]).name: r for r in json.loads(result.stdout)}
    for item in files.values():
        tags = metadata.get(item["file"], {})
        sidecar = next(
            (
                sidecars[name + tail]
                for name in item["sources"]
                for tail in (".supplemental-metadata.json", ".json")
                if name + tail in sidecars
            ),
            {},
        )
        item["captured"], item["clock"] = photo_time(tags, sidecar, zone, Path(item["file"]).suffix)
        item["gps"] = coordinates(tags, sidecar)
        if not tags or "Error" in tags:
            item["error"] = tags.get("Error", "No metadata record")
    items = sorted(files.values(), key=lambda item: (item["captured"] or "~", item["sources"][0]))
    summary = {
        "photos": sum(i["kind"] == "photo" for i in items),
        "videos": sum(i["kind"] == "video" for i in items),
        "duplicates": sum(len(i["sources"]) - 1 for i in items),
        "untimed": sum(not i["captured"] for i in items),
        "with_gps": sum(bool(i["gps"]) for i in items),
        "errors": sum("error" in i for i in items),
        "skipped": len(skipped),
    }
    data = {"zone": str(zone), "summary": summary, "items": items, "skipped": skipped}
    (destination / "album.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    return summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("album", type=Path)
    parser.add_argument("destination", type=Path, help="New private directory outside the album")
    parser.add_argument(
        "--zone", required=True, type=ZoneInfo, help="Trip time zone, e.g. Europe/Paris"
    )
    args = parser.parse_args()
    print(json.dumps(index(args.album, args.destination, args.zone)))
