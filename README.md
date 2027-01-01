# agent-skills <!-- omit in toc -->

[![Codex CLI](https://img.shields.io/badge/Codex%20CLI-00A67E)](#)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-D27656)](#)
[![Gemini CLI](https://img.shields.io/badge/Gemini%20CLI-678AE3)](#)
[![OpenCode](https://img.shields.io/badge/OpenCode-3B82F6)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-red.svg)](https://opensource.org/licenses/MIT)

> [!NOTE]
> My personal and public agent skills. [Olshansky.info](https://olshansky.info)

## What is this? <!-- omit in toc -->

- Olshansky's day-to-day agent skills
- Follows the [Agent Skills](https://agentskills.io/home) pattern for cross-tool skill distribution
- Inspired by [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills)

## Table of Contents <!-- omit in toc -->

- [Quickstart](#quickstart)
- [Available Skills](#available-skills)
  - [3rd Party Skills](#3rd-party-skills)
- [Star History](#star-history)
- [Demo of `olsh-skill-skills-dashboard`](#demo-of-olsh-skill-skills-dashboard)
- [How It Works](#how-it-works)

## Quickstart

```bash
npx skills add olshansk/agent-skills
```

Then ask your agent to run any installed skill:

- _"resolve merge conflicts"_
- _"close the loop on this session"_
- _"idiot proof the documentation"_
- _"generate skills dashboard"_

> [!TIP]
> Start with [`olsh-skill-session-commit`](skills/olsh-skill-session-commit/SKILL.md) — it turns every coding session into durable knowledge by extracting patterns, decisions, and gotchas into your `AGENTS.md`. Future sessions (and future agents) pick up right where you left off.

## Available Skills

Each personal skill uses the same lowercase `olsh-<name>` for its directory, invocation name, Markdown title, and Codex display title. Edit reusable Codex customizations here, run `make test` and `make link-skills`, then commit and push.

| Skill | Description |
| ----- | ----------- |
| [`olsh-cleanup`](skills/olsh-cleanup/SKILL.md) | Reconcile a Chief of Staff plan, Todoist, calendar, email and active projects; propose and verify a bounded cleanup |
| [`olsh-computer-cleanup`](skills/olsh-computer-cleanup/SKILL.md) | Audit Mac storage, clean approved caches, review apps and compare local models by speed, memory and context |
| [`olsh-python-uv-app-skill`](skills/olsh-python-uv-app-skill/SKILL.md) | Scaffold a Python CLI with uv, Make, pytest and Ruff |
| [`olsh-remarkable-pdf-reflect`](skills/olsh-remarkable-pdf-reflect/SKILL.md) | Open with italicized links to the original and annotated PDF, then pair highlights with handwritten notes by page |
| [`olsh-rss-review`](skills/olsh-rss-review/SKILL.md) | Review verified RSS and Hacker News items, rank them by relevance and prepare a private daily digest |
| [`olsh-skill-agent-persona-set`](skills/olsh-skill-agent-persona-set/SKILL.md) | Prime the agent with a behavioral persona for the conversation |
| [`olsh-skill-blog-editor`](skills/olsh-skill-blog-editor/SKILL.md) | Make minimal, voice-preserving edits to a blog post or a specified section |
| [`olsh-skill-blogtrottr-add`](skills/olsh-skill-blogtrottr-add/SKILL.md) | Add existing RSS/Atom feeds to Blogtrottr with duplicate checks and verified email delivery |
| [`olsh-skill-code-what`](skills/olsh-skill-code-what/SKILL.md) | Catch the user up on session activity in 3-5 ultra-tight `**label**: explanation` bullets |
| [`olsh-skill-codex-review-plan`](skills/olsh-skill-codex-review-plan/SKILL.md) | Get a second-opinion plan review from Codex (`codex exec`) before exiting plan mode |
| [`olsh-skill-codex-review-unstaged`](skills/olsh-skill-codex-review-unstaged/SKILL.md) | Have Codex review the working-tree diff and synthesize a prioritized iteration plan |
| [`olsh-skill-docs-idiot-proof`](skills/olsh-skill-docs-idiot-proof/SKILL.md) | Review Markdown and HTML for scannability, accessible diagrams and expandable examples with approval-gated edits |
| [`olsh-skill-done-check`](skills/olsh-skill-done-check/SKILL.md) | Ask the agent whether it finished everything — a lightweight completeness gate for any task |
| [`olsh-skill-email-md`](skills/olsh-skill-email-md/SKILL.md) | Convert markdown to email-safe HTML with inline styles and cross-client compatibility |
| [`olsh-skill-gh-issue`](skills/olsh-skill-gh-issue/SKILL.md) | Create structured GitHub issues from conversation context using `gh` CLI |
| [`olsh-skill-golden-tests`](skills/olsh-skill-golden-tests/SKILL.md) | Design golden tests and typed replay fixtures, with Make targets, snapshot storage, diff review and controlled updates |
| [`olsh-skill-latest-msg`](skills/olsh-skill-latest-msg/SKILL.md) | Store or retrieve the latest agent message to `/tmp/agents/{agent}/` |
| [`olsh-skill-lets-write`](skills/olsh-skill-lets-write/SKILL.md) | Sync blog branches both ways, clean up merged work, keep 30 local branches and link the 10 latest drafts for offline editing with PRs, Markdown and local Hugo previews |
| [`olsh-skill-macbook-authentication`](skills/olsh-skill-macbook-authentication/SKILL.md) | Handle authorized sign-ins with Google or GitHub first, then secure 1Password autofill or email and Google Voice verification. |
| [`olsh-skill-makefile`](skills/olsh-skill-makefile/SKILL.md) | Create or improve Makefiles with templates (python-uv, fastapi, nodejs, go, flutter), generated `##@` section help, and generated `TODO.md` |
| [`olsh-skill-makefile-improve`](skills/olsh-skill-makefile-improve/SKILL.md) | Review Makefile foundations and propose approval-gated improvements to helpers, templates, tests, and docs |
| [`olsh-skill-mermaid-render`](skills/olsh-skill-mermaid-render/SKILL.md) | Render and display Mermaid diagrams inline in iTerm2 or Ghostty |
| [`olsh-skill-milestone-reviewer`](skills/olsh-skill-milestone-reviewer/SKILL.md) | Perform a read-only milestone audit of a repository |
| [`olsh-skill-olshanskify`](skills/olsh-skill-olshanskify/SKILL.md) | Apply Olshansky's personal style to docs, code, blog posts, or presentations via templates |
| [`olsh-skill-plan-store`](skills/olsh-skill-plan-store/SKILL.md) | Capture conversation plans, decisions, and action items into structured markdown in `plans/` |
| [`olsh-skill-post-dot-review`](skills/olsh-skill-post-dot-review/SKILL.md) | Copyedit a blog draft inline, give optional content feedback, and sync the draft PR |
| [`olsh-skill-pr-build-context`](skills/olsh-skill-pr-build-context/SKILL.md) | Build high-signal PR context with diff analysis, risk assessment, and discussion questions |
| [`olsh-skill-pr-conflict-resolver`](skills/olsh-skill-pr-conflict-resolver/SKILL.md) | Resolve merge conflicts with context-aware 3-tier classification and escalation |
| [`olsh-skill-pr-description`](skills/olsh-skill-pr-description/SKILL.md) | Generate concise PR descriptions by analyzing the diff against a base branch |
| [`olsh-skill-pr-edgecase`](skills/olsh-skill-pr-edgecase/SKILL.md) | Review branch changes for test gaps, logic edge cases, and failure modes |
| [`olsh-skill-pr-follow-up`](skills/olsh-skill-pr-follow-up/SKILL.md) | Post-implementation reflection — surface missed work, simplifications, and idiomatic fixes |
| [`olsh-skill-pr-gh-comments`](skills/olsh-skill-pr-gh-comments/SKILL.md) | Holistically triage PR comments with line-range context, adjacent sweeps, approval-gated resolution, and olsh-skill-olshanskify updates for @olshansk feedback |
| [`olsh-skill-pr-review-prepare`](skills/olsh-skill-pr-review-prepare/SKILL.md) | Prepare branch for code review by building context and identifying issues |
| [`olsh-skill-pr-scope-sweep`](skills/olsh-skill-pr-scope-sweep/SKILL.md) | Final pass to identify missed items, edge cases, and risks before closing scope |
| [`olsh-skill-pr-sculpt-code`](skills/olsh-skill-pr-sculpt-code/SKILL.md) | Reshape code for readability, naming, structure, TODOs, and reduced surface area |
| [`olsh-skill-pr-test-plan`](skills/olsh-skill-pr-test-plan/SKILL.md) | Generate manual test plans with verified commands and pass/fail criteria |
| [`olsh-skill-prepare-for-new-project`](skills/olsh-skill-prepare-for-new-project/SKILL.md) | Prepare a tabbed review with a storyboard, diagrams, explorable JSON and file trees, typed replay fixtures and approved setup |
| [`olsh-skill-productionize`](skills/olsh-skill-productionize/SKILL.md) | Transform apps into production-ready deployments with framework-specific optimization |
| [`olsh-skill-review-amex-offers`](skills/olsh-skill-review-amex-offers/SKILL.md) | Prioritize Amex offers from emails or screenshots and explain how to enroll manually. Use for Amex Offers enrollment, reviews of enrolled deals, and recurring best-offer notifications, especially Amazon or Nordstrom rewards |
| [`olsh-skill-review-chain-halt`](skills/olsh-skill-review-chain-halt/SKILL.md) | Review protocol code for chain halt risks, non-determinism, and onchain behavior bugs |
| [`olsh-skill-review-rfc`](skills/olsh-skill-review-rfc/SKILL.md) | Review RFCs for problem clarity, compliance, security, and performance using SCQA |
| [`olsh-skill-session-commit`](skills/olsh-skill-session-commit/SKILL.md) | Capture session learnings and update `AGENTS.md` safely |
| [`olsh-skill-skills-dashboard`](skills/olsh-skill-skills-dashboard/SKILL.md) | Scrape skills.sh and generate an interactive HTML dashboard of the ecosystem |
| [`olsh-skill-skills-local-repo`](skills/olsh-skill-skills-local-repo/SKILL.md) | Scaffold cross-tool repo-local skills with canonical source in `.agents/skills/` and symlinks |
| [`olsh-skill-skills-review`](skills/olsh-skill-skills-review/SKILL.md) | Audit personal skills for redundancy, verbosity, and weak triggers via a Claude→Codex loop with approval-gated edits |
| [`olsh-skill-socratic-tutor`](skills/olsh-skill-socratic-tutor/SKILL.md) | Tutor through one question at a time, a skill map, and spaced review |
| [`olsh-skill-todo-list`](skills/olsh-skill-todo-list/SKILL.md) | Capture and organize concrete follow-up tasks in Todoist |
| [`olsh-skill-write-proofread`](skills/olsh-skill-write-proofread/SKILL.md) | Proofread publishable writing for mechanical errors, clarity, structure, logic, weak arguments, links, and image/text consistency |
| [`olsh-travel-story`](skills/olsh-travel-story/SKILL.md) | Map a Google Photos album, play 720p clips inline or expanded and capture each stop’s story through conversation. [Six steps and starter prompt](skills/olsh-travel-story/README.md) |

### 3rd Party Skills

Install skills from other publishers with `npx skills add <publisher>/<repo>`.

- [garrytan/gstack](https://github.com/garrytan/gstack/) — browser automation, QA, plan review, deploy workflows, and more
- [mattpocock/skills](https://github.com/mattpocock/skills) — React and TypeScript patterns
- [obra/superpowers](https://github.com/obra/superpowers) — miscellaneous productivity skills

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=olshansk/agent-skills&type=date&legend=top-left)](https://www.star-history.com/#olshansk/agent-skills&type=date&legend=top-left)

## Demo of `olsh-skill-skills-dashboard`

A live dashboard of the skills.sh ecosystem is available at **[skills-dashboard.olshansky.info](https://skills-dashboard.olshansky.info/)**.

It shows publisher distribution, install counts, top skills, and the long-tail power law of adoption. Regenerate it yourself with the `olsh-skill-skills-dashboard` skill.

![Skills Dashboard](skills-dashboard.png)

## How It Works

Codex and Claude Code share [global instructions](agents/AGENTS.md) through `make link-skills`. Put reusable preferences there and workflow details in the relevant skill. Private Codex memories stay outside this public repository.

### Symlink Architecture <!-- omit in toc -->

Two sources of truth feed into every tool's skills directory:

```mermaid
graph TB
    classDef workspace fill:#d4e6f1,stroke:#2980b9,stroke-width:2px,color:#000
    classDef dotdir fill:#fadbd8,stroke:#e74c3c,stroke-width:2px,color:#000

    subgraph sources["Source of Truth"]
        shared["~/.agents/skills/*<br/>(Codex user discovery and third-party installations)"]
        repo["~/workspace/agent-skills/<br/>·  skills/*  ·  agents/*  ·<br/>(your skills)"]
    end

    subgraph claude["~/.claude/"]
        direction LR
        claude_skills["skills/*"]
        claude_md["CLAUDE.md"]
    end

    subgraph gemini["~/.gemini/"]
        direction LR
        gemini_skills["antigravity/skills/*"]
        gemini_md["GEMINI.md"]
    end

    subgraph codex["~/.codex/"]
        direction LR
        codex_skills["skills/*"]
        codex_md["AGENTS.md"]
    end

    repo -->|"symlink (wins on conflict)"| claude_skills
    repo -->|"symlink (wins on conflict)"| gemini_skills
    repo -->|"symlink (wins on conflict)"| codex_skills
    repo -->|"AGENTS.md"| claude_md
    repo -->|"AGENTS.md"| codex_md
    repo -->|"MEMORIES.md"| gemini_md

    repo -->|"personal skill symlinks"| shared
    shared -->|"third-party symlinks"| claude_skills
    shared -->|"third-party symlinks"| gemini_skills
    shared -->|"third-party symlinks"| codex_skills

    class repo workspace
    class shared,claude_skills,claude_md,gemini_skills,gemini_md,codex_skills,codex_md dotdir
```

| Skill type      | Source of truth       | Installed via      | Symlink target                      |
| --------------- | --------------------- | ------------------ | ----------------------------------- |
| **Your skills** | `skills/` (this repo) | `make link-skills` | `~/workspace/agent-skills/skills/*` |
| **Third-party** | `~/.agents/skills/`   | `npx skills add`   | `~/.agents/skills/*`                |

### Makefile Workflows <!-- omit in toc -->

```mermaid
graph LR
    classDef default color:#000

    skills["agent-skills/skills/*"]
    agents["agent-skills/agents/"]

    subgraph outbound["Symlink OUT"]
        link["make link-skills"]
    end

    subgraph inbound["Copy IN"]
        sync["make sync"]
    end

    claude_dir["~/.claude/"]
    gemini_dir["~/.gemini/"]
    codex_dir["~/.codex/"]
    snapshots["~/workspace/configs/"]

    skills -->|"skills symlink"| link
    agents -->|"instructions symlink"| link
    link --> claude_dir
    link --> gemini_dir
    link --> codex_dir

    claude_dir -->|"file copy"| sync --> snapshots
    gemini_dir -->|"file copy"| sync
    codex_dir -->|"file copy"| sync
```

| Target             | Description                                                      |
| ------------------ | ---------------------------------------------------------------- |
| `make link-skills` | Install personal skill links for Codex, Claude, and Gemini |
| `make list-skills` | List all skills with descriptions                                |
| `make config-review` | Review workstation configuration drift without changing files |
| `make config-secrets-check` | Scan tracked workstation configuration for literal secrets |
| `make config-backup` | Back up managed workstation configuration                    |
| `make config-snapshot` | Snapshot selected live configuration outside the repository |
| `make config-setup` | Back up and install canonical workstation configuration       |
| `make setup`       | Set up workstation configuration and agent skill links          |
| `make test`        | Validate skill frontmatter and repo consistency                  |

Workstation configuration is canonical in `~/workspace/configs`.

The `config-*` targets delegate to that repository through `CONFIGS_DIR`; `make setup` runs configuration setup before restoring skill and instruction symlinks.

### After `npx skills add` <!-- omit in toc -->

`npx skills add` installs skills into `~/.agents/skills/` and creates symlinks in `~/.claude/skills/`. Running `make link-skills` afterward restores your repo skills (which take precedence on name conflicts), removes stale entries previously installed from this repository, and extends third-party skills to Codex and Gemini.
