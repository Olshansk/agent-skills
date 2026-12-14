---
name: olsh-skill-lets-write
description: Start a writing session when Daniel says “let’s write” or asks for his latest TIX drafts. List the five newest TIX drafts with GitHub PR and local Markdown links, then open the selected draft in Codex’s built-in Markdown editor.
---

# olsh-skill-lets-write

Use `~/workspace/olshansk.github.io` and the GitHub repository `Olshansk/olshansk.github.io`.

1. Query live open draft PRs on GitHub, newest first by PR creation time. Keep scanning until you have five distinct entries or run out of drafts. Verify each PR's changed files and include only added or modified Markdown entries under `content/tix/`, including quote and reading captures. Use the file path for classification, since TIX PR titles use different prefixes. Use GitHub draft status to determine eligibility.
2. Verify each selected PR's head branch, commit, and repository. Reuse its editable worktree if present, preferring an existing `writing/pr-<number>` checkout. Confirm the worktree points to the same repository and PR branch. If a clean checkout is behind, fetch the exact head and fast-forward it. Preserve local edits and unpublished commits. If they prevent an update, link the local file and flag that it differs from the PR.
3. If no matching worktree exists, fetch and verify the PR head, then create a local branch tracking it in a dedicated worktree under `~/.codex/worktrees/blog-pr-<number>-<slug>/olshansk.github.io`. Attach new worktrees to the Codex chat when supported. Verify that every linked Markdown file exists and is writable.
4. Return a compact list in newest-first order. For each entry, give its title, a GitHub draft PR link, and a clickable absolute link to the actual local Markdown file. If fewer than five qualify or a checkout is unavailable, show the available entries and identify any missing local link.
5. When Daniel picks a draft, open its verified worktree file in the Codex desktop side panel. If Daniel already named the draft, open it directly once the file is verified. When available, call `open_in_codex` with a `file` target, the absolute path, and right-panel placement. Use **Source** to edit the Markdown and **Preview** to read it rendered. If panel opening is unavailable, provide the absolute file link so Daniel can open it in Codex.
6. Reread the latest saved Markdown from that same worktree before making requested edits. Treat editing, commits, pushes, and publication as separate requests.
