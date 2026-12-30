---
name: olsh-skill-lets-write
description: When Daniel says “let’s write” or asks to prepare his blog for writing, sync his blog branches in both directions, clean up verified merges, keep 30 local branches and link the 10 most recently active drafts for offline editing. Also use for finding or opening a specific blog or TIX draft.
---

# olsh-skill-lets-write

Work in `~/workspace/olshansk.github.io` with `Olshansk/olshansk.github.io` on GitHub.
For **“let’s write”** or writing prep, run [sync](#sync), [cleanup](#cleanup) and [offline editing](#offline-editing) in order.
For an explicit lookup, read-only request or opening one file, skip unrelated sync and cleanup.
Never merge PRs, change draft status, rewrite prose or publish during prep.

## Sync

1. Read repo instructions and `make help`. Verify both origin URLs, live default branch (currently `main`), local branches, upstreams, stashes and every worktree, including detached and missing ones. Check staged, unstaged, untracked and ignored files, submodules, locks and in-progress Git operations. Preserve recovery refs before pruning or rebasing. Never upload private snapshots.
2. Fetch all branch heads with `git fetch --prune origin '+refs/heads/*:refs/remotes/origin/*'`. Run the read-only planner below. It checks GitHub and prints candidates. If offline, offer existing writable drafts with a stale-data warning and skip destructive operations.
3. Reconcile **every active branch before trimming**, including the default. Map aliases like `writing/pr-N` to their verified upstream and avoid duplicate branches. Review local changes, check for sensitive or unrelated files, run appropriate tests and commit only intended changes on their own branch. For identical untracked copies verify the remote blob and preserve a backup before fast-forwarding. Keep unpublished writing off the default branch.
4. Fast-forward behind branches. Push ahead commits to their matching heads. For divergence, rebase only unpublished local commits onto the fetched **same branch**, check that the edits survived, test and push normally. Abort a conflicting sync rebase, preserve both sides and flag it. Never force-push content or rebase all drafts onto main just to refresh them. Track new active branches on origin. Check missing upstreams against merge and deletion history before recreating anything.
5. Fetch and rerun the planner after changes. Verify pushed IDs against GitHub. Resolve every `review_local` item before dropping a local branch. Save dormant private or retired local-only tips under unique `refs/lets-write/archive/...` refs and report them.

Run the planner from the installed skill or its repository directory.

```bash
uv run --no-project --python '>=3.12' python ~/workspace/agent-skills/skills/olsh-skill-lets-write/scripts/writing_plan.py
```

## Cleanup

1. Recheck open PR heads and bases, branch protection and live tips. Remove a remote branch only if its current tip is an ancestor of the default, or its exact PR head was merged to the default and the merge commit is reachable there. Protect open work, changed tips, forks and the default. Use a deletion refspec with an explicit expected-OID lease. Verify absence. Check already deleted upstreams against the original merged PR head before removing their local copies.
2. Remove clean merged worktrees, including verified detached checkouts. Before pruning missing registrations, check their indexes for staged data. Preserve unique files and local submodule work. Never force-remove dirty worktrees.
3. Keep **30 local branches total**, including the default and the newest 29 remaining branches. The planner ranks by latest tip commit or matching open PR creation/update in UTC, with branch name as tie-breaker. Create missing tracking branches. For older unmerged branches remove only redundant local worktrees and local branches after confirming equal live GitHub tips. Leave their remote branches and PRs intact. Keep unsafe exceptions and explain them.
4. Rerun the planner and check `git branch`, upstream names and tip IDs. Report the count, sync exceptions, cleanup and archives. Enforce this limit each prep run, without background deletion hooks.

## Offline editing

1. Use the planner’s newest **10** writing candidates across blog posts, TIX, quotes, readings and reviews. Check the changed Markdown, title, head repository, branch, SHA and PR state. Skip incidental edits, closed PRs and duplicates. Prefer the actual draft over notes or indexes. Honor explicit filters or a named draft. If fewer qualify, say how many were available.
2. Reuse a verified matching worktree or create a dedicated tracking checkout under `~/.codex/worktrees/blog-pr-<number>-<slug>/olshansk.github.io`. Use a stable branch slug when there is no PR. Keep one draft per worktree. Confirm each file exists, is writable and matches its intended branch. Flag local differences.
3. Number the titles. For every blog or TIX draft, provide three clickable links in order — **Draft PR**, **Editable Draft** (absolute local Markdown path), **Live preview (local)** (the article URL). Start or reuse a loopback Hugo server for the matching worktree, verify the rendered article and keep the server running for at least three hours unless asked otherwise. If a link is unavailable, explain why in its place. Use distinct ports for concurrent worktrees. Avoid targets that stop other previews. Link the actual checkout and offer a VS Code link after the three links using `vscode://file/<absolute-path-without-leading-slash>`.
4. When Daniel picks a draft, open the verified file in the requested editor. By default use Codex’s right-hand Markdown panel with Source and Preview when available. Reread the saved file before editing. Preserve work saved offline for the next sync.
