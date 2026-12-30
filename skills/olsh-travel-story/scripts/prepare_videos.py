# /// script
# requires-python = ">=3.11"
# dependencies = ["av>=14", "imageio-ffmpeg>=0.6"]
# ///
"""Make local, budgeted MP4s and WebP posters for a staged album."""

import argparse
import json
import re
import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path

from index_album import VIDEOS

HLG = (
    "zscale=t=linear:npl=180,format=gbrpf32le,zscale=p=bt709,"
    "tonemap=tonemap=hable:desat=0:peak=10,zscale=t=bt709:m=bt709:r=tv,"
)
BT709 = (
    "format=yuv420p,sidedata=mode=delete,setsar=1,"
    "setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709"
)


@dataclass(frozen=True)
class Clip:
    path: Path
    seconds: float
    filters: str
    sound: bool
    copy: bool


def select_files(folder, omitted):
    """Select only indexed video files within the private import.

    How:
    1. Require unique digest IDs and matching staged filenames.
    2. Reject symlinks, unknown exclusions and empty selections.
    """
    items = json.loads((folder / "album.json").read_text())["items"]
    paths = {}
    for item in items:
        if item["kind"] != "video":
            continue
        key, name = item["id"], item["file"]
        path = folder / name
        if (
            not re.fullmatch("[a-f0-9]{24}", key)
            or key in paths
            or path.suffix not in VIDEOS
            or name != key + path.suffix
            or path.is_symlink()
            or not path.is_file()
        ):
            raise ValueError("Invalid staged video entry")
        paths[key] = path
    if set(omitted) - paths.keys():
        raise ValueError("Unknown video ID in --omit")
    selected = [p for k, p in paths.items() if k not in omitted]
    if not selected:
        raise ValueError("No videos selected")
    return selected


def probe(path, edge):
    """Choose an orientation-aware SDR conversion or a small compatible stream copy.

    How:
    1. Check duration, transfer characteristic and the first audio track.
    2. Fit the oriented frame without upscaling and normalize HLG only.
    3. Allow remuxing a small H.264 original that already fits the requested dimensions.
    """
    import av

    with av.open(str(path), options={"protocol_whitelist": "file"}) as src:
        video = src.streams.video[0]
        audio = next(iter(src.streams.audio), None)
        if (
            not src.duration
            or src.duration < 0
            or video.codec_context.color_trc not in (1, 2, 6, 18)
        ):
            raise ValueError(f"Check duration and color transfer for {path.name} manually")
        hlg = video.codec_context.color_trc == 18
        frame = next(src.decode(video))
        w, h = frame.width, frame.height
        if abs(frame.rotation) == 90:
            w, h = h, w
        short = min(w, h, edge) // 2 * 2
        scale = f"-2:{short}" if w >= h else f"{short}:-2"
        filters = (HLG if hlg else "") + BT709 + f",scale={scale}:flags=lanczos,setsar=1"
        copy = (
            not hlg
            and min(w, h) <= edge
            and path.stat().st_size <= 1_000_000
            and video.codec_context.name == "h264"
            and frame.format.name == "yuv420p"
            and (audio is None or getattr(audio.codec_context, "name", None) == "aac")
        )
        return Clip(path, src.duration / av.time_base, filters, audio is not None, copy)


def rates(clips, lengths, budget):
    """Allocate video kilobits per second across the album.

    How:
    1. Reserve AAC audio, container overhead and some margin for variable-rate output.
    2. Estimate scene complexity from first-pass bytes per second.
    3. Share surplus bits with a 200 kb/s floor and a duration-weighted mean.
    """
    seconds = sum(c.seconds for c in clips)
    audio = sum(c.seconds * 96 for c in clips if c.sound)
    target = (budget * 0.97 * 8 / 1000 - audio) / seconds - 7.5
    if target < 200:
        raise ValueError(
            "Budget too small for this runtime. Increase --max-mb or select fewer clips."
        )
    weights = [(size / c.seconds) ** 0.52 for c, size in zip(clips, lengths, strict=True)]
    mean = sum(w * c.seconds for w, c in zip(weights, clips)) / seconds
    return [round(200 + (target - 200) * w / mean) for w in weights]


def ffmpeg(*args):
    """Run the bundled encoder locally with no shell or interactive input."""
    from imageio_ffmpeg import get_ffmpeg_exe

    subprocess.run(
        [get_ffmpeg_exe(), "-nostdin", "-v", "error", "-y", "-protocol_whitelist", "file", *args],
        check=True,
    )


def encode(clip, dest, log, rate=None):
    """Analyze or encode one clip with the same filters on both passes.

    How:
    1. Select the primary video and optionally the first audio track.
    2. Remove metadata and omit audio from the analysis pass.
    3. Remux compatible clips or finish a two-pass MP4 with fast start.
    """
    args = ["-filter_threads", "3", "-i", clip.path, "-map", "0:v:0"]
    args += ["-map_metadata", "-1", "-map_metadata:s", "-1", "-map_chapters", "-1"]
    if not clip.copy:
        args += ["-vf", clip.filters, "-c:v", "libx264", "-preset", "medium", "-g", "120"]
        args += ["-threads", "4", "-fps_mode", "passthrough", "-passlogfile", log]
        if rate is None:
            ffmpeg(*args, "-pass", "1", "-crf", "23", "-f", "h264", dest)
            return
        args += ["-pass", "2", "-b:v", f"{rate}k", "-c:a", "aac", "-ac", "2", "-b:a", "96k"]
    else:
        args += ["-c", "copy"]
    ffmpeg(*args, "-map", "0:a:0?", "-movflags", "+faststart", dest)


def target_rate(clip, rate, max_file, sample_bytes):
    """Limit the rate by the individual asset cap and the first-pass quality estimate."""
    file_rate = int(max_file * 0.96 * 8 / 1000 / clip.seconds) - (110 if clip.sound else 14)
    if file_rate < 200:
        raise ValueError(f"Per-file budget too small for {clip.path.name}")
    quality_rate = max(200, round(2 * sample_bytes * 8 / 1000 / clip.seconds))
    return min(rate, file_rate, quality_rate)


def check_and_preview(mp4, seconds):
    """Decode all streams and extract a poster at a quarter of the clip's duration."""
    ffmpeg("-xerror", "-i", mp4, "-map", "0:v:0", "-map", "0:a:0?", "-f", "null", "-")
    poster = mp4.with_suffix(".webp")
    fit = "scale=960:960:force_original_aspect_ratio=decrease:force_divisible_by=2"
    args = ["-ss", str(seconds * 0.25), "-i", mp4, "-frames:v", "1", "-map_metadata", "-1"]
    ffmpeg(*args, "-vf", fit, "-c:v", "libwebp", "-quality", "66", poster)
    if not poster.is_file():
        raise ValueError(f"Choose a poster manually for {mp4.name}")


def prepare(folder, dest, omitted, edge, limit, max_file):
    """Build a fresh private folder, then report verified byte counts.

    How:
    1. Probe the selection and reserve space for small remuxes.
    2. Keep analysis logs in disposable private storage.
    3. Encode and measure all files, retrying with a smaller budget when necessary.
    4. Decode both streams and create one poster per clip before reporting success.
    """
    if limit <= 0 or max_file <= 0:
        raise ValueError("Size limits must be positive")
    clips = [probe(p, edge) for p in select_files(folder, omitted)]
    if dest.resolve().is_relative_to(folder.resolve()):
        raise ValueError("Choose a new directory outside the album import")
    dest.mkdir(mode=0o700)
    jobs = []
    sizes = {}
    with tempfile.TemporaryDirectory(dir=dest) as work:
        for c in clips:
            key = c.path.stem
            output = dest / (key + ".mp4")
            log = Path(work) / key
            if c.copy:
                encode(c, output, log)
                sizes[key] = output.stat().st_size
            else:
                sample = log.with_suffix(".h264")
                encode(c, sample, log)
                jobs.append((c, output, log, sample.stat().st_size))
                sample.unlink()
        budget = limit - sum(sizes.values())
        for attempt in range(3):
            if jobs:
                targets = rates([j[0] for j in jobs], [j[3] for j in jobs], budget)
                for (c, output, log, length), rate in zip(jobs, targets, strict=True):
                    encode(c, output, log, target_rate(c, rate, max_file, length))
                    sizes[c.path.stem] = output.stat().st_size
            total = sum(sizes.values())
            if total < limit and max(sizes.values()) < max_file:
                break
            if not jobs or attempt == 2 or max(sizes.values()) >= max_file:
                raise ValueError(
                    "Size limit exceeded. Keep this output private and revise the budget."
                )
            budget = int((budget - (total - limit)) * 0.96)
    for c in clips:
        check_and_preview(dest / (c.path.stem + ".mp4"), c.seconds)
    return {
        "count": len(clips),
        "mp4_bytes": total,
        "poster_bytes": sum(p.stat().st_size for p in dest.glob("*.webp")),
        "remuxed": len(clips) - len(jobs),
        "files": sizes,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Private import containing album.json")
    parser.add_argument("destination", type=Path, help="New private review directory")
    parser.add_argument(
        "--max-mb", type=float, default=40, help="Strict combined MP4 limit in decimal MB"
    )
    parser.add_argument("--max-file-mib", type=float, default=25)
    parser.add_argument("--short-edge", type=int, choices=(720, 1080), default=720)
    parser.add_argument(
        "--omit", action="append", default=[], help="Omit this album ID, repeat as needed"
    )
    args = parser.parse_args()
    print(
        json.dumps(
            prepare(
                args.folder,
                args.destination,
                args.omit,
                args.short_edge,
                int(args.max_mb * 1_000_000),
                int(args.max_file_mib * 1024**2),
            )
        )
    )
