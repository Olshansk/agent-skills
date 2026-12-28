---
name: olsh-computer-cleanup
description: Audit macOS storage, review app usage and local AI models, and clean approved developer caches or app bundles. Use for Mac disk reviews, cleanup requests and updates to keep or remove preferences.
---

# olsh-computer-cleanup <!-- omit in toc -->

## Start with a read-only review

- Read `~/.config/olsh-computer-cleanup/preferences.md` and `history.md` in the same folder if present. Apply the latest explicit instructions. History describes past actions and never authorizes new changes.
- Keep a review read-only until the user identifies the action and scope. Respect existing approvals for this run. Separate cache cleanup, moving apps to Trash, model changes, data removal and emptying Trash.
- Run `python3 scripts/audit.py` from this skill for a read-only inventory of nine developer targets. Add `--apps` with quoted names such as `--apps "Example App" "Other App"` to inspect exact bundles. A custom cache location needs separate inspection. Check manager settings before acting.
- Record free disk bytes on the same volume before and after. Use allocated sizes and consistent decimal GB. Do not add nested totals or count purgeable space, snapshots, clones or files in Trash as newly freed space. Mark incomplete scans.
- For broader reviews, start with large top-level folders. Avoid traversing cloud placeholders, mounted images or backups. Report opportunities by size, risk and whether the data can be recreated.

## Review apps

- Check the keep list first. For conditional removals, check the last 12 calendar months unless instructed otherwise. A missing Spotlight date, a recent install, filesystem timestamps or a short activity log cannot establish a year of inactivity. Retain apps with recent or uncertain use. Resolve conflicting instructions before removing a recently used app.
- Verify the exact path, bundle identifier, version, aliases and any replacement app. Check for running apps and helpers immediately before acting. Quit normally only when authorized. Stop for unsaved work, active updates or an uncertain result.
- Move only approved bundles to Trash through Finder or the macOS Trash API. Verify each source is gone and replacements are still installed. Do not remove projects, settings, app support, profiles, backups or other Trash contents with the app.
- If interrupted, recheck both source and destination before retrying.

## Clean approved developer targets

- Check canonical paths, ownership, symlinks, active jobs and open files. Avoid global cache wipes. Prefer installed manager commands and verify their behavior for the current version. Never override an in-use lock.
- For approved full cache clears, check `uv cache dir`, `npm config get cache`, `python3 -m pip cache dir` and `yarn cache dir`. Typical commands are `uv cache clean`, `npm cache clean --force` for npm's content cache, `python3 -m pip cache purge` and Yarn Classic's `yarn cache clean`. Preserve configuration and project dependencies.
- Check `pnpm store path` and use `pnpm store prune`. Account for older versioned stores separately. Preserve linked or live content. Never remove project node_modules to meet a size estimate.
- For Xcode DerivedData, check build activity and package checkouts for changes or unpushed commits. Preserve archives, device support and simulators. Limit HitPaw cleanup to verified disposable cache assets.
- Use installed Playwright and Puppeteer tools to remove approved downloaded browsers. Preserve persistent profiles, sessions and branded system browsers. Use Playwright's `uninstall --all` only for an approved all-version cleanup.
- Recheck all nine paths and classify each as cleared, partially cleaned, absent, retained or blocked. Explain downloads or rebuilds needed next time.

## Review models and learn from feedback

- Inventory actual models and quantizations separately from the apps that run them. Verify chip, GPU cores and unified memory. Search current model cards and comparable benchmarks before recommending replacements. Distinguish image understanding from generation and editing. Report context length, peak memory and speed with the runtime. Benchmarks on other hardware are estimates. Abliteration changes refusal behavior and does not imply acceleration.
- Compare exact builds using model name, builder, total and active parameters, quantization, vision support, native context, tested prompt length, peak memory, time to first token (TTFT) and time per output token (TPOT). Compute decode TPOT as 1,000 divided by decode tokens per second in milliseconds. Keep hosted end-to-end throughput separate. Report unpublished measurements as unknown.
- For long context, look for both a short prompt and a 100K+ prompt on matching hardware. Report the wait to process a fresh prompt and total system memory when available. Verify abliterated builds retain vision and label stock results as proxies. Cross-check Hugging Face cards, OpenRouter and Fireworks for relevant alternatives. Explain abbreviations separately.
- Before moving approved models, check exact weights, open files, shared blobs and user-created adapters. Preserve unrelated models and settings. Save private restoration paths and Trash receipts, then recheck the source and remaining models. Distinguish recommended builds from installed ones.
- Keep local weights until the user approves specific changes. Protect backups, synced folders, virtual machines and app data by default.
- On feedback, revise the private preferences in place and record dated outcomes in private history. Keep both files user-only. Update reusable procedure changes in this skill's canonical source, validate and verify tool links. Keep personal inventories, paths, activity dates and private decisions out of public commits.
