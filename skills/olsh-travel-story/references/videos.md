# Video in a travel journal <!-- omit in toc -->

**Keep originals private.** Put lightweight posters in the gallery and load a video only when the viewer presses play.

- [Prepare the clips](#prepare-the-clips)
- [Check the budget](#check-the-budget)
- [Place each video](#place-each-video)
- [Playback](#playback)
- [Verify the release](#verify-the-release)

## Prepare the clips

1. Start with the private import from [Reconstruct the trip](../SKILL.md#reconstruct-the-trip).
   Read `album.json` for capture times and IDs.
   Respect previous exclusions and review the audio as well as the picture.
2. From the skill directory, choose a fresh output path outside the import, repository and served directory.
   Repeat `--omit ID` for any excluded videos.
   The script runs locally and prints a JSON report with individual and total byte counts.

```sh
uv run --no-project scripts/prepare_videos.py "$WORK/import" "$WORK/review-720" --short-edge 720 --max-mb 40
```

3. Review each MP4 and WebP pair.
   Pick a better frame if the automatic poster is blurry or covers a face with the play icon.
   Confirm the poster and clip have the same orientation.
   A poster belongs to the video and never counts as an extra photo.

## Check the budget

- **720p by default.** Preserve aspect ratio and orientation, including upright 720 × 1280 clips. Never upscale smaller originals. Small compatible H.264 files can keep their original streams.
- **One shared limit.** Count all MP4 bytes including audio and container overhead. A 40 MB request means strictly under 40,000,000 bytes. Report posters separately. Reserve space for them too if the user sets a combined asset budget. Check the current host's per-file limit and adjust `--max-file-mib` as needed.
- **Encoding.** Two-pass H.264 allocates more bits to fast action. Preserve frame timing, use AAC stereo when audio exists, and move the MP4 index to the front for streaming. Convert iPhone HLG to SDR for standard displays. Check other HDR formats separately.
- **Quality.** If 1080p is requested, compare it under the same budget, especially on faces, fast pans, lights and fine text. Use a separate directory. Compare against the same oriented, tone-mapped original at matching times. Explain any visible loss.
- **If the helper fails**, inspect the error before continuing. Keep partial files private. A compatible FFmpeg with libx264, libwebp, zscale and tonemap can be selected via `IMAGEIO_FFMPEG_EXE`. If the budget is too small, give the traveler a choice about size or selection.

## Place each video

- Check the time zone and the beginning, middle and end of the clip. Distinguish a walk to a venue from the event itself. Use a new stable stop ID for a distinct visit. Leave descriptions blank where no memory was provided.
- Keep the existing cover. Insert each video at the right point alongside stills, retaining every old link number. Allocate unused IDs for new items. Use neutral public filenames and keep the private mapping outside Git.
- Show a play indicator and duration on each poster, with one count for the whole gallery. In a long album, provide a shortcut to the next video.

## Playback

- **Play in place.** The poster, duration badge and video shortcut should start playback in the card. Use one player with native controls, `playsinline` and `preload="none"`. Attach a source only on a deliberate play action.
- **Expand separately.** Keep a labeled top-right button beside the poster button, available even while playing. Match the photo viewer. Expanding a poster leaves it ready to play. Expanding an active player preserves the time and whether it was playing or paused.
- **Return quietly.** Closing the viewer pauses the clip at the same position in its card. Stop playback and release the source when hiding a card, changing stops or moving to another item. Never start the next clip automatically.
- **Protect the controls.** Keep swipes and gallery buttons clear of the seek bar. Let the focused player handle its own keys. A failed load should leave a visible way to retry.

## Verify the release

1. Reconcile unique IDs, durations, frame counts, rotation, first audio track and byte totals. Check for location, camera and capture metadata in the exports. Review spoken details and visible personal information separately.
2. Serve the preview on loopback with byte-range support. Open an old photo link, a mixed gallery and a video-only stop on phone and desktop layouts. Try Play and Expand in both orders. Check the playback position across expansion, pause on close, seeking, retry after a failed load and silent navigation back to photos.
3. Copy only approved media and matching posters into the publishable project. Inspect the staged files and archive for stray originals or private material. Preserve the existing URL and audience when publishing an update. Report the deployed count, size and any exceptions.
