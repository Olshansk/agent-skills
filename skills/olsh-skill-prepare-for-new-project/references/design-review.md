# Project design review <!-- omit in toc -->

Lead with a recommendation, the tradeoff that could change it and the decision the user needs to make.

- [Structure and reuse](#structure-and-reuse)
- [Flow and surfaces](#flow-and-surfaces)
- [Fixtures and evidence](#fixtures-and-evidence)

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

1. Define the normal entry point, setup, action, expected side effects, independent observation and cleanup. Include failures, recovery and retries. State which checks require real hardware, permissions or a live service.
2. Separate fast deterministic replay from full end-to-end runs. Compare both with explicit tolerances and actionable diffs. Keep generated evidence out of fixtures. Use a human or model grader only for criteria a deterministic assertion cannot resolve.
3. Cover install, upgrade, configuration preservation, uninstall and reinstall when software ships to users. Specify the environments and release blockers. A skipped check stays unverified.
4. Follow the golden-tests skill for snapshot projects. Provide separate commands to run, verify and explicitly update after diff review. Never derive independent ground truth from the implementation under test.
