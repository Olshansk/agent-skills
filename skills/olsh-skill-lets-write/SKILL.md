---
name: olsh-skill-lets-write
description: Start a writing session when Daniel says “let’s write” or asks for his latest TIX drafts. Show the five newest TIX entries with open draft PRs and link to their editable local Markdown files.
---

# olsh-skill-lets-write

Use `~/workspace/olshansk.github.io` and the GitHub repository `Olshansk/olshansk.github.io`.

1. Query live open draft PRs on GitHub, newest first by PR creation time. Keep scanning until you have five distinct entries or run out of drafts. Verify each PR's changed files and include only added or modified Markdown entries under `content/tix/`, including quote and reading captures. Use the file path for classification, since TIX PR titles use different prefixes. Use GitHub draft status to determine eligibility.
2. Verify each selected PR's head branch, commit, and repository. Reuse its editable worktree if present, preferring an existing `writing/pr-<number>` checkout. Confirm the worktree points to the same repository and PR branch. If a clean checkout is behind, fetch the exact head and fast-forward it. Preserve local edits and unpublished commits. If they prevent an update, link the local file and flag that it differs from the PR.
3. If no matching worktree exists, fetch and verify the PR head, then create a local branch tracking it in a dedicated worktree under `~/.codex/worktrees/blog-pr-<number>-<slug>/olshansk.github.io`. Attach new worktrees to the Codex chat when supported. Verify that every linked Markdown file exists and is writable.
4. Return a compact list in newest-first order. For each entry, give its title, a GitHub draft PR link, and a clickable absolute link to the actual local Markdown file. If fewer than five qualify or a checkout is unavailable, show the available entries and identify any missing local link. This workflow prepares files for writing. Treat editing, commits, pushes, and publication as separate requests.
