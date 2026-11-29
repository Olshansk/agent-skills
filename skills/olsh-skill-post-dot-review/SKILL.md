---
name: olsh-skill-post-dot-review
description: Copyedit a blog draft inline, give optional feedback for a Hacker News audience, and sync the revised draft to its GitHub blog PR. Use when asked for a post dot review or olsh-post-dot-review.
---

# olsh-skill-post-dot-review

1. **Find the current draft.** Read the exact Page or file the author points to. Prefer the live editable draft over a previously copied version. Find its associated GitHub PR and post file from the source link or repository history. Verify the PR is open, its branch belongs to the author's blog repository, and its post matches. When several candidates remain or newer GitHub changes conflict with the draft, ask before overwriting.
2. **Copyedit inline.** Fix grammar, syntax, spelling, punctuation, and unambiguous wording problems in the draft itself. Keep the author's voice, substance, examples, factual scope, and structure. Don't silently expand abbreviations, invent examples, or apply substantive suggestions. For Pages, use the live Page editing workflow, then reread the saved body. Don't put review commentary in the body.
3. **Give content feedback separately.** Assume the author writes for themselves but wants to be understood by Hacker News readers. Focus on whether the core idea is clear to an unfamiliar technical reader, where a concrete example would help, and where a broad claim might invite an unintended reading. Only offer material suggestions, in bullets; if none, say so. Do not optimize for engagement or imply a submission to Hacker News.
4. **Sync the reviewed body to GitHub.** Follow the blog repo's instructions. Preserve frontmatter, attribution, and unrelated files. Update the matching open draft PR, or create a draft PR if there is no existing draft and the destination is clear. Preserve user edits and use a fresh snapshot of each side; don't force-push or replace unrelated changes. Run the relevant render/build checks and verify the PR contains the reviewed body. Don't merge, publish, or change a preexisting PR's draft status without a separate request. Share the editable draft and PR links, and disclose any incomplete sync.
