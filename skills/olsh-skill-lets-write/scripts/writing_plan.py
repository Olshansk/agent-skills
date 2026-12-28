"""Read-only branch and offline writing plan for a freshly fetched blog checkout."""

import json
import subprocess
from datetime import datetime
from pathlib import Path

REPO = "Olshansk/olshansk.github.io"
ROOT = Path.home() / "workspace" / "olshansk.github.io"
LIMIT = 30
DRAFTS = 10


def run(*args):
    """Run an argument vector in the blog checkout and propagate failures."""
    return subprocess.check_output(args, cwd=ROOT, text=True).rstrip("\n")


def refs(prefix):
    """Read branch names, tip IDs and UTC commit times without symbolic aliases."""
    output = run(
        "git",
        "for-each-ref",
        "--format=%(refname) %(objectname) %(committerdate:unix) %(symref)",
        prefix,
    )
    result = {}
    for line in output.splitlines():
        name, sha, timestamp, alias = line.split(" ", 3)
        if not alias:
            result[name.removeprefix(prefix + "/")] = (sha, int(timestamp))
    return result


def snapshot():
    """Verify that local tracking refs reflect GitHub.

    How:
    1. Check origin and read the live default branch and heads.
    2. Require an exact match with the fetched refs.
    3. Read PRs including merge evidence, rejecting a truncated list.
    """
    for flags in ([], ["--push"]):
        url = run("git", "remote", "get-url", *flags, "--all", "origin")
        if url.removesuffix(".git").lower() not in {
            f"git@github.com:{REPO}".lower(),
            f"https://github.com/{REPO}".lower(),
        }:
            raise SystemExit(f"Unexpected origin for {REPO}")
    lines = run("git", "ls-remote", "--symref", "origin", "HEAD", "refs/heads/*").splitlines()
    default = next(
        line.split()[1].removeprefix("refs/heads/") for line in lines if line.startswith("ref: ")
    )
    live = {
        ref.removeprefix("refs/heads/"): sha
        for sha, ref in (line.split("\t") for line in lines)
        if ref.startswith("refs/heads/")
    }
    remote = refs("refs/remotes/origin")
    if default not in live or live != {name: tip[0] for name, tip in remote.items()}:
        raise SystemExit("Fetch all origin heads with pruning, then rerun.")
    fields = "number,headRepository,headRefName,headRefOid,baseRefName,state,isDraft,updatedAt,createdAt,mergeCommit,url"
    prs = json.loads(
        run("gh", "pr", "list", "-R", REPO, "--state", "all", "--limit", "10000", "--json", fields)
    )
    if len(prs) >= 10000:
        raise SystemExit("Incomplete PR inventory. Paginate before cleanup.")
    return default, remote, prs


def classify(default, remote, prs, history):
    """Identify merged tips and rank the remaining branches.

    How:
    1. Protect open PR heads and bases, including stacked work.
    2. Accept ancestry or the exact head of a verified merge to the default branch.
    3. Sort by latest commit or matching open PR activity, breaking ties by name.
    """
    protected = {default}
    merged = set()
    retired = set()
    active = {}
    for pr in prs:
        if pr["state"] == "OPEN":
            protected.add(pr["baseRefName"])
        if (pr["headRepository"] or {}).get("nameWithOwner") != REPO:
            continue
        name = pr["headRefName"]
        if pr["state"] == "OPEN":
            if name not in remote or remote[name][0] != pr["headRefOid"]:
                raise SystemExit(f"Recheck head for PR {pr['number']} before syncing.")
            protected.add(name)
            if name not in active or pr["updatedAt"] > active[name]["updatedAt"]:
                active[name] = pr
        elif pr["state"] == "CLOSED":
            retired.add((name, pr["headRefOid"]))
        elif (
            pr["state"] == "MERGED"
            and pr["baseRefName"] == default
            and (pr["mergeCommit"] or {}).get("oid") in history
        ):
            merged.add((name, pr["headRefOid"]))

    cleanup = {}
    ranked = []
    for name, (sha, timestamp) in remote.items():
        if name == default:
            continue
        if name not in protected and (sha in history or (name, sha) in merged):
            cleanup[name] = sha
            continue
        if name in active:
            for field in ("createdAt", "updatedAt"):
                timestamp = max(
                    timestamp, int(datetime.fromisoformat(active[name][field]).timestamp())
                )
        ranked.append((-timestamp, name))
    closed = {
        name for name, sha in retired if name not in active and remote.get(name, (None,))[0] == sha
    }
    return cleanup, [name for _, name in sorted(ranked)], active, closed


def writing_files(default, ranked, active):
    """Select the newest distinct writing files from the retained branches.

    How:
    1. Inspect the three-dot diff against the PR base or default branch.
    2. Keep added or modified writing entries and exclude section indexes.
    3. Return one primary link per branch, with additional paths for review.
    """
    drafts = []
    seen = set()
    for name in ranked:
        pr = active.get(name, {})
        base = pr.get("baseRefName", default)
        diff = run(
            "git",
            "diff",
            "--name-only",
            "-z",
            "--diff-filter=AM",
            f"refs/remotes/origin/{base}...refs/remotes/origin/{name}",
            "--",
            "content",
        )
        paths = [
            p
            for p in diff.split("\0")
            if p.startswith(
                (
                    "content/posts/",
                    "content/tix/",
                    "content/book/",
                    "content/movie/",
                    "content/tv/",
                    "content/thoughts/",
                )
            )
            and p.endswith(".md")
            and not p.endswith("/_index.md")
            and p not in seen
        ]
        if paths:
            drafts.append(dict(branch=name, pr=pr.get("url"), draft=pr.get("isDraft"), files=paths))
            seen.update(paths)
        if len(drafts) == DRAFTS:
            break
    return drafts


def main():
    """Print candidates only. Never modify the repository.

    How:
    1. Verify the remote and classify its branches.
    2. Separate missing or mismatched local tips from identical older copies.
    3. Report proposed retention, cleanup and writing links.
    """
    default, remote, prs = snapshot()
    history = set(run("git", "rev-list", remote[default][0]).splitlines())
    cleanup, ranked, active, closed = classify(default, remote, prs, history)
    keep = [default, *ranked[: LIMIT - 1]]
    local = refs("refs/heads")
    print(
        json.dumps(
            {
                "keep": keep,
                "missing": [b for b in keep if b not in local],
                "review_local": [b for b in local if local[b] != remote.get(b)],
                "merged_remote": cleanup,
                "merged_local": [b for b in cleanup if b in local and local[b] == remote[b]],
                "older_synced_local": [b for b in ranked[LIMIT - 1 :] if local.get(b) == remote[b]],
                "writing": writing_files(default, [b for b in keep[1:] if b not in closed], active),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
