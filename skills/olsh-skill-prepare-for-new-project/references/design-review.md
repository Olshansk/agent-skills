# Project design review <!-- omit in toc -->

Lead with a recommendation, the tradeoff that could change it and the decision the user needs to make.

- [Review layout](#review-layout)
- [Structure and reuse](#structure-and-reuse)
- [Flow and surfaces](#flow-and-surfaces)
- [Fixtures and evidence](#fixtures-and-evidence)

## Review layout

- **Navigation** — Use a compact project name and a single row of linkable tabs with an active indicator. Preserve the URL and tab anchors across revisions. Adapt the following order to the project.
- **Summary first** — Start substantial sections with 1–5 points. Bold each lead and meaningful numbers, such as **1,200 requests** or **80 ms**. Use a muted gray box for related settings. Place explanations before the artifact.
- **Optional depth** — Keep the primary action and caveats visible. Fold long procedures, source and extra rationale into named sections. Give info buttons a label, hover, focus, tap and dismissal behavior.

| View | Reader can answer |
|---|---|
| Demo or tool name | What can I try, and what are the defaults? |
| Storyboard | What happens from setup to exit, including recovery? |
| Structure | Which components own behavior, files and shared contracts? |
| Installers or deployment | How do I install, upgrade, undo and reuse packaging? |
| Tests | Which inputs, results and replay channels are real or simulated? |

**Reusable viewers.** Copy [review-viewers.js](../assets/review-viewers.js) and [review-viewers.css](../assets/review-viewers.css) into the preview or inline them for offline use.
Pass parsed data to `ReviewViewers.json(element, value, label)` or a list of relative paths to `ReviewViewers.tree(element, paths, label)`.
Preserve the original JSON for copying. Escape embedded data, including closing script tags. Avoid remote scripts for private designs.

- **Flows** — Prefer a top-to-bottom sequence with a small number of actors. Label requests, responses and recovery in order.
- **Architecture** — Use a component diagram with named boundaries, dependencies and ownership. Keep the file tree separate.
- **Format** — Use responsive HTML, SVG or Mermaid. Prefer a readable vertical layout over shrinking a wide image. Verify phone and desktop widths, keyboard and touch, active tabs, disclosures, deep links, copy and complete collapse/expand behavior.

## Structure and reuse

- Inspect the user's reference projects. Separate visual inspiration, implementation patterns, dependencies and installation conventions. Check licenses before proposing source reuse.
- Sketch a concrete tree with representative filenames. Organize by tool or capability, then by responsibilities that can change independently. Trace one operation from the public entry point through the core and platform boundaries to the result.
- Prefer small files with names that explain their purpose, such as `validate_manifest.py`, `CaptureSession.swift` or `RegisterShortcut.cs`. Follow the language and existing repo conventions. Keep tightly coupled logic together. Avoid arbitrary line limits, catch-all helpers and empty directories.
- Identify package manifests, configuration schemas, entry points, test fixtures, diagram sources and generated outputs. Keep root `README.md`, `AGENTS.md` and Make targets discoverable. Add local instructions only where a subtree has its own setup, constraints or checks.
- For multiple products, show how a second product would reuse a build or installer with different metadata. Keep reusable mechanics separate from app names, IDs, assets, versions, signing identities and user preferences. Specify build hosts, local install, release signing, upgrade, rollback and uninstall.
- Treat example folders as suggestions. Include a gateway, model, grader or shared library only if a concrete requirement justifies it.

## Flow and surfaces

- Render the end-to-end journey and keep editable Mermaid source where useful. Include setup, first success, repeated use, failure, recovery and exit. For headless projects, show a representative command or request with its actual expected output.
- For UI projects, list every page, window, menu and transient surface. Provide a visual for each, with a storyboard connecting them. Show platform differences, empty or blocked states, recovery and completion. Derive a distinct visual language from the references.
- Specify colors, typography, interaction states, keyboard access, defaults, ranges, units, persistence, reset and accessibility behavior. Make significant interactions testable in the preview when practical. Label simulated data and system dialogs.
- Check every view at its intended size. Link a working preview and durable review artifact. Keep private material local unless the user authorizes sharing.

## Fixtures and evidence

Show a small worked case with a stable ID, schema version, units, ordering and provenance. Use the following names when applicable, adapting the format to the project.

| File | Purpose |
|---|---|
| `ground_truth.core.json` | Independently derived invariants, calculations, bounds and pass criteria. |
| `ground_truth.sme.json` | Subject-matter expert rubric or reviewed judgments with status and provenance. Label pending reviews. |
| `input.synthetic.json` | Deterministic examples with initial conditions, ordered actions and edge cases. |
| `input.recorded.json` | Consented, sanitized real traces with environment and capture metadata. Mark missing recordings explicitly. |
| `expect.output.json` | Reviewed, normalized expected observations for each case. Write actual outputs elsewhere. |

**Typed replay inputs.** Keep the five roles above independent of the channels a case uses.
Name a sidecar `replay.<kind>.fixture.json` or use the equivalent native format.
Declare the case ID, schema version, kind, source, time base, ordered inputs and adapter.
Validate the kind-specific payload and reject unknown versions or adapters explicitly.

- **Screen** — Specify display scale, relative times and deterministic scenes or sanitized frames.
- **Network** — Use offline request/response pairs, strip credentials and fail closed on unexpected requests.
- **Computer use** — Replay normalized actions against a known target with initial state, timing and cleanup. Keep personal input out.
- **Other kinds** — Register a schema, adapter and sample for each new input. Define ordering for simultaneous events. Run only relevant types, with independent observations and separate expectations.

1. Define the normal entry point, setup, action, expected side effects, independent observation and cleanup. Include failures, recovery and retries. State which checks require real hardware, permissions or a live service.
2. Separate fast deterministic replay from full end-to-end runs. Compare both with explicit tolerances and actionable diffs. Keep generated evidence out of fixtures. Use a human or model grader only for criteria a deterministic assertion cannot resolve.
3. Cover install, upgrade, configuration preservation, uninstall and reinstall when software ships to users. Specify the environments and release blockers. A skipped check stays unverified.
4. Follow the golden-tests skill for snapshot projects. Provide separate commands to run, verify and explicitly update after diff review. Never derive independent ground truth from the implementation under test.
