# From Google Photos to a travel story <!-- omit in toc -->

**Import → Reconstruct → Visualize → Reminisce → Personalize → Share**

The goal is to make documenting a trip feel like reminiscing about it.

- [Start a trip](#start-a-trip)
- [The six steps](#the-six-steps)
- [Include videos](#include-videos)
- [How a photo becomes a caption](#how-a-photo-becomes-a-caption)

## Start a trip

Attach an album ZIP or paste a Google Photos album link that Codex can open.
Then use this prompt with [`olsh-travel-story`](SKILL.md).

> Use $olsh-travel-story to turn this album into a travel journal.
> Build the map and timeline first so I can look through the photos and videos.
> Then walk me through the trip one stop at a time.
> Ask me one question at a time and turn my answers into captions in my own voice.
> Keep the captions editable in a ChatGPT Space and let me review the website before publishing.

## The six steps

| Step | What happens |
| --- | --- |
| 📸 **Import** | Give Codex a Google Photos album or ZIP. |
| 🔍 **Reconstruct** | Combine timestamps, GPS coordinates when available, visual clues and recognizable landmarks to reconstruct the trip. |
| 🗺️ **Visualize** | Generate an interactive website with a daily timeline, a map and a gallery of photos and videos for each stop. |
| 🎙️ **Reminisce** | Walk through each stop together, one at a time, using photos to prompt memories. |
| ✍️ **Personalize** | Turn your spoken or written answers into captions in your own voice, editable in ChatGPT Spaces. |
| 🌎 **Share** | Review the draft, then publish a mobile-friendly website with a permanent URL when you're ready. |

## Include videos

> Mix the videos into the timeline at the right places. Keep them at 720p and under 40 MB combined. Let me review the clips with sound before sharing.

- **Play** the clip right in its timeline card. On a phone, swipe to browse the gallery.
- **Expand** with the top-right button to keep watching from the same moment. Close the viewer to return to a paused clip.
- **On an existing site**, keep each photo link working, even if a video now comes before it.
- **For a different budget**, specify the combined video size in MB. The [video guide](references/videos.md) covers compression, privacy and playback checks.

## How a photo becomes a caption

Imagine a photo of a pizza box with one slice left.

> **Codex** — Who got the last slice?
>
> **You** — Mom said she was full, then she had the last slice.
>
> **Caption** — Mom said she was full. Then she had the last slice.

The caption goes into the draft beside that photo and into the matching row of your editable table.
You can skip a stop, correct a detail or pause and come back later.

To pick up where you left off, use this prompt in the same trip.

> Use $olsh-travel-story to resume our conversation at the next unfinished stop. Show me the photos first.
