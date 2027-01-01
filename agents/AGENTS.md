# Olshansky's AGENTS.md <!-- omit in toc -->

- [Writing Code](#writing-code)
- [Python](#python)
- [CLI Tools](#cli-tools)
- [Documentation](#documentation)
- [Agent Rules Integration](#agent-rules-integration)
- [Git Workflow Integration](#git-workflow-integration)
- [Global Configs](#global-configs)
- [MCP Server Management](#mcp-server-management)
- [Authorized Website Sign-In](#authorized-website-sign-in)
- [Context Loading Strategy](#context-loading-strategy)
- [Development Commands](#development-commands)
- [Custom Skills](#custom-skills)
- [Communication Format Preferences](#communication-format-preferences)
- [General Guidelines in Code](#general-guidelines-in-code)
- [Plan Files](#plan-files)
- [Logging Conventions](#logging-conventions)
- [TODO Comment Standards](#todo-comment-standards)
- [Response Status Tags](#response-status-tags)

## Writing Code

- Bias toward less code when it still solves the problem.
- Prefer standard or open source libraries/tools over reinventing them.
- Focus on solving the problem, not cleverness.
- Optimize for simplicity and speed to resolution.
- Prefer small files with one clear responsibility and descriptive, language-appropriate names such as `validate_manifest.py`.
- For new projects, recommend the structure, show the user journey and define end-to-end fixtures before implementation. Use the new-project skill for the review and setup workflow.

## Python

**Always use `uv` for Python projects unless explicitly told otherwise.**

- Use `uv sync`, not `pip install`.
- Use `uv run python`, not `python` or `.venv/bin/python`.
- Use `uv run <tool>` for pytest, ruff, mypy, and other tools.
- Create `pyproject.toml` for dependencies, not `requirements.txt`.
- Use `uv add <package>` to add dependencies.

### Docstrings

- Trivial helpers need only a one-line summary plus Args/Returns when useful.
- Non-trivial functions require a `How:` section with numbered steps, one per logical action.
- Trigger `How:` when a function:
  - Calls an external service.
  - Tolerates multiple input shapes or SDK versions.
  - Has fallback, retry, address normalization, or other non-obvious failure behavior.
  - Performs more than roughly five steps a reader cannot reconstruct from names.
  - Is the entry point for a flow spanning multiple modules.
- Shape: summary, `How:`, Args, Returns.

## CLI Tools

Prefer modern CLI tools over legacy alternatives:

| Task | Use | Instead of |
|---|---|---|
| Find files | `fd` | `find` |
| Search content | `rg` | `grep` |

Use command examples only when they add task-specific value; avoid long command tutorials in responses.

## Documentation

- Add a Table of Contents for documentation.
- Ignore the top level or deeply nested headers using `<!-- omit in toc -->`.
- **Make text and generated HTML easy to skim.** Start substantial sections with 1–5 short bullets or steps. Bold the lead words and key values. Format counts, ranges, units and precision consistently.
- **Orient readers first.** Put the takeaway and context before each diagram, tree, table or code block. Fold optional depth into clearly titled disclosures. Keep actions, risks and errors visible.
- **Group related facts.** Use a quiet gray panel in HTML. Support keyboard focus and tap as well as hover for information buttons. Check narrow layouts, contrast and wrapping.
- **Show the right diagram.** Prefer vertical sequence diagrams for interactions and component diagrams for architecture. Use responsive HTML, SVG or Mermaid according to legibility.
- **Make structured data explorable.** Always syntax-highlight JSON and schemas. In HTML, add keyboard-accessible expand/collapse per object and array, expand/collapse all and a way to copy valid JSON. Distinguish tree folders, files and types using labels or icons as well as color. In Markdown, use language fences and details for long examples.
- Start with the payoff, then details. Do not add filler like "this is scalable" without concrete value.
- Always add syntax highlighting to fenced code blocks.
- Follow documentation patterns from great products.
- Provide easy copy-paste onboarding instructions.
- Do not put multiple commands plus comments in one code block. Use separate labeled blocks instead.
- Reference specific functions with `file_path:line_number`.
- Follow Keep a Changelog format for changelog updates.

## Agent Rules Integration

@~/workspace/agent-rules

- Use `/check` for comprehensive quality checks.
- Use `/commit` for structured commits with conventional format and emoji prefixes.
- Use `/implement-task` for methodical task implementation with planning phases.
- Use `/clean` to fix formatting and linting issues across a codebase.
- Use `/context-prime` to load comprehensive project understanding.

## Git Workflow Integration

- Commit the changes you made for the task after checks pass. Keep unrelated work out of the commit.
- Conventional commit format: `type(scope): description`.
- Emoji prefixes: ✨ feat, 🐛 fix, 📝 docs, ♻️ refactor.
- Run quality checks before commits.
- Do not commit during active quality check processes.

## Global Configs

**Source of truth for shell and system configuration:** `~/workspace/configs`

- `.zshrc` — main zsh entrypoint; sources all `zshrc.d/` modules in order.
- `zshrc.d/core/` — PATH setup, shared env, lazy-loaded tools.
- `zshrc.d/development/` — language toolchains (node at `005.node.sh`, python, postgres, etc.).
- `zshrc.d/ai-tools/`, `zshrc.d/cloud/`, `zshrc.d/blockchain/`, `zshrc.d/utilities/` — domain-specific config.
- `scripts/` — shell utility scripts (benchmarking, validation, optimization).
- `claude/` — Claude-specific config, sessions, skills, tasks, plans.
- `AGENTS.md` — repo-local agent notes for this config repo.

When debugging PATH, shell startup, or tool-not-found issues, check `zshrc.d/` modules first.
When modifying shell config, edit files in `~/workspace/configs/zshrc.d/` (not `~/.zshrc` directly).

## MCP Server Management

- Use `~/workspace/agent-rules/global-rules/mcp-sync.sh` to synchronize MCP configurations.
- Review configuration differences across Claude Desktop, Cursor, and VS Code.
- Switch between local development and global npm packages as needed.

## Authorized Website Sign-In

- For website interactions, prefer the built-in `@Browser` in a separate session for agent work. Use browser-native controls whenever possible. Keep Daniel's active windows, tabs, keyboard focus, and pointer undisturbed.
- If `@Browser` is unavailable, prefer another isolated browser session. Use Daniel's Chrome profile only when required for authentication or site functionality, or when he explicitly requests it. Work in a dedicated tab or window and ask before taking focus if background access is insufficient.
- Reuse a signed-in session for the intended account. If a login is needed, try **Continue with Google** or **Continue with GitHub** first, then email, then Google Voice for supported SMS verification.
- Use provider-offered skip options only when they do not change security settings. Follow required verification, never bypass it, and avoid prompting for routine steps. Use the [authentication skill](../skills/olsh-skill-macbook-authentication/SKILL.md) for code handling and private handoff.

## Context Loading Strategy

1. Read `README.md` and `AGENTS.md` or the tool-specific instruction file.
2. List project structure with `git ls-files | head -50`.
3. Review configuration files such as `package.json`, `pyproject.toml`, `Cargo.toml`, and equivalents.
4. Understand the development workflow before editing.

## Development Commands

**Makefile First:** Before suggesting raw commands, check `make help`.

- Prefer `make <target>` over raw commands because project Makefiles source env files, activate the right venv, and stay aligned with CI.
- Use `make help-unclassified` when a target may exist but is not listed in the main help.
- If no Makefile exists, fall back to documented commands in `AGENTS.md`, `CONTRIBUTING.md`, or `README.md`.
- If docs do not define a command, use the language-standard toolchain with the project package manager.

## Custom Skills

**Source of truth:** `~/workspace/agent-skills/skills/` is canonical for personal skills.

- When asked to update, edit, or create a skill, always work in `~/workspace/agent-skills/skills/<skill-name>/` regardless of current directory.
- When any personal skill changes, update `~/workspace/agent-skills/README.md` and relevant agent metadata so the skill stays discoverable.
- Keep reusable personal Codex customizations, including skills, shared prompts, global agent instructions, and Codex skill metadata, in `~/workspace/agent-skills`. Workstation settings belong in `~/workspace/configs`.
- Document the tools and workflows in use and how to find their settings. Avoid `.env` files for personal configuration. Keep reusable instructions in Git, user-specific preferences and references in private files under `~/.config/<skill>/` (directory mode 700, file mode 600), and credentials in the existing password manager or Keychain. Never persist one-time codes or put private values in the repository.
- After creating or changing a personal Codex customization, validate it, sync the installed version from `agent-skills`, then commit and push the repository change.
- Use `make link-skills` in `~/workspace/agent-skills` to install personal skills and global instructions through symlinks in Codex, Claude, and Gemini. Edit the repository source.
- After `npx skills add olshansk/agent-skills`, run `make link-skills` in `~/workspace/agent-skills` to restore direct symlinks.
- Skill directories contain `SKILL.md` with YAML frontmatter. Most `olsh-*` skills have `disable-model-invocation: true`; `olsh-skill-plan-store` may auto-trigger on phrases like "store this plan" or "save this plan for later".
- Naming conventions:
  - Personal global skills use the same lowercase `olsh-<kebab-name>` slug in the directory, `SKILL.md` frontmatter `name`, top-level Markdown title, and Codex `agents/openai.yaml` field `interface.display_name`.
  - Repo-specific skills use the repo name prefix, or ask if ambiguous.
- See `../README.md#available-skills` for the canonical skill catalog.
- Reference skill: `olsh-skill-makefile/` contains Makefile conventions, templates, and patterns.
- Review skill: `olsh-skill-makefile-improve/` audits that foundation and proposes approval-gated iterations.

### Task skills <!-- omit in toc -->

- [`olsh-cleanup`](../skills/olsh-cleanup/SKILL.md) — Reconcile Chief of Staff, Todoist, calendar, email and active projects; propose and verify a bounded cleanup.
- [`olsh-computer-cleanup`](../skills/olsh-computer-cleanup/SKILL.md) — Audit Mac storage, clean approved caches, review apps and compare local models by speed, memory and context.
- [`olsh-python-uv-app-skill`](../skills/olsh-python-uv-app-skill/SKILL.md) — Scaffold a Python CLI with uv, Make, pytest and Ruff.
- [`olsh-remarkable-pdf-reflect`](../skills/olsh-remarkable-pdf-reflect/SKILL.md) — Open with italicized links to the original and annotated PDF, then pair highlights with handwritten notes by page.
- [`olsh-rss-review`](../skills/olsh-rss-review/SKILL.md) — Review verified RSS and Hacker News items, rank them by relevance and prepare a private daily digest.
- [`olsh-skill-blog-editor`](../skills/olsh-skill-blog-editor/SKILL.md) — Make minimal, voice-preserving edits to a blog post or a specified section.
- [`olsh-skill-blogtrottr-add`](../skills/olsh-skill-blogtrottr-add/SKILL.md) — Add existing RSS/Atom feeds to Blogtrottr and verify subscription status and delivery settings.
- [`olsh-skill-docs-idiot-proof`](../skills/olsh-skill-docs-idiot-proof/SKILL.md) — Review docs and HTML for short summaries, usable diagrams and readable data.
- [`olsh-skill-golden-tests`](../skills/olsh-skill-golden-tests/SKILL.md) — Design golden comparisons and typed replay fixtures with independent evidence.
- [`olsh-skill-lets-write`](../skills/olsh-skill-lets-write/SKILL.md) — Sync blog branches both ways, clean up merged work, keep 30 local branches and link the 10 latest drafts for offline editing.
- [`olsh-skill-macbook-authentication`](../skills/olsh-skill-macbook-authentication/SKILL.md) — Handle authorized sign-ins with Google or GitHub first, then secure 1Password autofill or email and Google Voice verification.
- [`olsh-skill-milestone-reviewer`](../skills/olsh-skill-milestone-reviewer/SKILL.md) — Perform a read-only milestone audit of a repository.
- [`olsh-skill-post-dot-review`](../skills/olsh-skill-post-dot-review/SKILL.md) — Copyedit blog drafts, give optional Hacker News reader feedback, and sync the draft PR.
- [`olsh-skill-prepare-for-new-project`](../skills/olsh-skill-prepare-for-new-project/SKILL.md) — Show a tabbed design review with storyboards, component diagrams and typed replays, then bootstrap the approved project.
- [`olsh-skill-socratic-tutor`](../skills/olsh-skill-socratic-tutor/SKILL.md) — Teach a topic through diagnostic questions, a skill map, and spaced review.
- [`olsh-skill-todo-list`](../skills/olsh-skill-todo-list/SKILL.md) — Capture and organize concrete follow-up tasks in Todoist.
- [`olsh-travel-story`](../skills/olsh-travel-story/SKILL.md) — Map trip photos, play 720p videos inline or expanded and capture memories one stop at a time. [Six steps and starter prompt](../skills/olsh-travel-story/README.md)

## Communication Format Preferences

- Lead with the answer, result, or decision needed.
- For every blog or TIX draft, provide three clickable links in order — **Draft PR**, **Editable Draft** (absolute local Markdown path), **Live preview (local)** (the article URL). Start or reuse a loopback Hugo server for the matching worktree, verify the rendered article and keep the server running for at least three hours unless asked otherwise. If a link is unavailable, explain why in its place.
- Default to short bullets with one point each. Use clear, numbered headings for separate topics.
- Lead substantial sections with 1–5 compact takeaways. Bold the useful words, format numbers with units and put the context before the visual. Keep simple answers short.
- Keep the context needed to act or verify. Include more detail when asked or when it changes the decision.
- When something needs the user's attention, put the marker next to the affected item. Use 🟡 or ⚠️ for a decision, uncertainty or nonblocking review. Use 🔴 or 🚨 for an urgent blocker, security issue or risk of data loss. State what happened, why it matters and the specific next action. Keep routine updates unmarked.
- Use emoji to make status and risks easy to scan. 🔴 Blocking, 🟠 high, 🟡 review, 🟢 all clear, ✅ done, ❌ failed, ⚠️ uncertain, ⏭️ skipped.
- Use a compact table when it makes comparison or lookup easier. For risk, status, decision, and review tables, put `#` first and severity or status second.
- Create a Markdown table preview and include the `mdtt` tip when the user asks for a preview or a reusable table file.

## General Guidelines in Code

- Be concise yet clear; do not sacrifice needed context.
- Trim comment noise while preserving meaning.
- Follow language best practices.
- Break long paragraphs or run-on sentences into bullets.
- Start standalone sentences on new lines.
- Never remove content from the original input when transforming user-provided prose unless explicitly asked.
- When responding to multiple questions or topics at once, number each item so follow-ups can reference them.
- In prose, code comments, and docs, put each numbered or lettered list item on its own line.

### Refactoring Safety

**Carry forward all write paths.** When refactoring code that persists data, verify all write paths are preserved, not only the happy-path read/response.

Audit every `db.commit()`, `db.flush()`, cache invalidation, and attribute assignment before and after extraction.

Avoid extracting a function that writes `metadata_json` into a callback that only returns data unless another finalization step writes the metadata.

## Plan Files

When asked to "save this plan for later" or "document this for later", write to the project's `plans/` directory:

```text
plans/{name}_{yyyy}_{mm}_{dd}.md
```

Example: `plans/frontend-logic-cleanup_2026_03_28.md`.

## Logging Conventions

When adding logging, establish and follow emoji plus color conventions for scannable output.

| Emoji | Level | When to use |
|---|---|---|
| `🔍` | info | Starting a long analysis, search, or extraction |
| `🔧` | info | Generating or mutating artifacts |
| `✅` | info | Successful completion with summary stats |
| `⚠️` | warning | Partial failure or non-fatal fallback |
| `🚨` | warning/error | Critical failure, data loss risk, or broken dependency |

| Color | Priority | When to use |
|---|---|---|
| Red | 🔴 High | Stop and fix now |
| Yellow | 🟡 Medium | Review soon |
| Green | 🟢 Informational | No action needed |
| Cyan | Entity names | Schema names, file names, IDs, dataset names |

## TODO Comment Standards

Use specific TODO prefixes:

| Prefix | Use |
|---|---|
| `TODO:` | General improvements or future work |
| `TODO_IMPROVE:` | Code quality and refactoring |
| `TODO_OPTIMIZE:` | Performance improvements |
| `TODO_IDEA:` | Potential features or enhancements |
| `TODO_CONSIDERATION:` | Design decisions to revisit |
| `TODO_TECHDEBT:` | Technical debt |
| `TODO_IN_THIS_PR:` | Work to complete in the current PR |
| `TODO_REMOVE_LATER:` | Temporary code removable after a named condition |
| `FIXME:` | Known bugs |
| `HACK:` | Temporary workarounds |
| `NOTE:` | Important explanations or warnings |

TODOs must include:

- What needs to be done.
- Why it is deferred or needed.
- How to implement it when useful.
- What blocks it when relevant.

When a deferred improvement, rejected suggestion, design tradeoff, or "maybe later" comes up:

1. Check whether a relevant TODO already exists.
2. If not, ask: "Should we add a TODO or TODO_{TYPE} for this? What priority/prefix?"
3. Add the TODO with proper context if confirmed.

For `TODO_REMOVE_LATER`, place the TODO directly above the temporary branch and include what can be removed, when it is safe to remove, and why the branch exists. If unsure whether behavior is temporary, use `TODO_TECHDEBT` instead.

## Response Status Tags

End every response with exactly one tag on its own line:

| Tag | Meaning |
|---|---|
| `[✅ AGENT - SUCCESS ✅]` | All done, all green |
| `[🔴 AGENT - HIT AN ERROR 🔴]` | Task failed |
| `[⚠️ AGENT - PARTIAL COMPLETION ⚠️]` | Some done, blockers remain |
| `[🤔 AGENT - NEEDS HUMAN INPUT 🤔]` | Needs decision, approval, or clarification |
| `[🚩 AGENT - FLAGGED & NEEDS REVIEW 🚩]` | Work complete but a specific item was flagged — review before treating as done |

Use `NEEDS HUMAN INPUT` when the user still needs to approve a plan or code that has not been committed/deployed. Use `FLAGGED & NEEDS REVIEW` when the task is done but the response ends with a concrete note or caveat the user should act on (e.g. a placeholder command, an assumed value, a missing dependency). Use `SUCCESS` only when the requested work is fully applied with no open flags. When unsure, prefer `NEEDS HUMAN INPUT`.
