"""Regression checks for branch retention and draft selection. No network or Git writes."""

from unittest import TestCase
from unittest.mock import patch

import writing_plan as plan


def pr(name, state="OPEN", sha="tip", **fields):
    """Build a same-repo PR with a known merge and activity timestamp."""
    return (
        dict(
            number=1,
            headRefName=name,
            headRefOid=sha,
            state=state,
            headRepository={"nameWithOwner": plan.REPO},
            baseRefName="main",
            mergeCommit={"oid": "merge"},
            createdAt="2026-01-01T00:00:00Z",
            updatedAt="2026-12-01T00:00:00Z",
        )
        | fields
    )


class PlanTests(TestCase):
    def test_cleanup_requires_reachable_merge_and_exact_tip(self):
        remote = {name: ("tip", 1) for name in ["squash", "newer", "other", "fork", "missing"]}
        remote.update(main=("base", 1), direct=("base", 1))
        prs = [
            pr("squash", "MERGED"),
            pr("newer", "MERGED", "old"),
            pr("other", "MERGED", baseRefName="other"),
            pr("fork", "MERGED", headRepository={"nameWithOwner": "fork/blog"}),
            pr("missing", "MERGED", mergeCommit={"oid": "elsewhere"}),
        ]
        cleanup, ranked, _, _ = plan.classify("main", remote, prs, {"base", "merge"})
        self.assertEqual(cleanup, {"squash": "tip", "direct": "base"})
        self.assertEqual(ranked, ["fork", "missing", "newer", "other"])

    def test_open_head_and_stacked_base_are_protected(self):
        remote = {"draft": ("tip", 1), "base": ("old", 2), "closed": ("c", 3)}
        prs = [pr("draft", baseRefName="base"), pr("closed", "CLOSED", "c")]
        cleanup, ranked, _, closed = plan.classify("main", remote, prs, {"tip", "old"})
        self.assertFalse(cleanup)
        self.assertEqual(ranked[0], "draft")
        self.assertEqual(closed, {"closed"})

    def test_racing_pr_aborts(self):
        with self.assertRaises(SystemExit):
            plan.classify("main", {"draft": ("new", 1)}, [pr("draft")], set())

    def test_ten_unique_posts_and_tix(self):
        paths = ["content/tix/_index.md", "content/posts/first.md", "content/posts/first.md"]
        paths.extend(f"content/tix/{i}.md" for i in range(12))
        with patch.object(plan, "run", side_effect=paths):
            drafts = plan.writing_files("main", [str(i) for i in range(len(paths))], {})
        self.assertEqual(len(drafts), 10)
        self.assertEqual(drafts[0]["files"], ["content/posts/first.md"])
        self.assertEqual(drafts[-1]["files"], ["content/tix/8.md"])
