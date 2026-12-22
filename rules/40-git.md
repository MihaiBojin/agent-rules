## Git and releases

In Codex, after each verified change, commit only the work that belongs to the current task and push it to the task's
remote branch. When a unit of work can ship on its own, open or update its pull request. Fix CI failures and merge
once required checks and reviews pass. Verify the merge.

Follow the repository's release policy. If it leaves timing to Codex, publish when users have a clear reason to
upgrade now, such as a new capability or a fix for a broken workflow. Group smaller changes into the next release.
If merging publishes a release, verify it. A major version bump needs explicit approval.

Other agents commit and push only when asked. When asked to publish, follow the repository's policy. Direct publication
needs no pull request where the repository permits it. Never publish unrelated work. Rewriting remote history or
deleting remote refs needs explicit authorization. Prefer `gw push` for its checks. Head-branch pushes require
`worktrees.pushHead=true` and fast-forward.

Prepare releases in linked worktrees from the fetched configured branch, through pull requests. The main checkout is for
sync and authorized direct publication, including verified merged releases; serialize main updates and releases. Tag the
verified commit. Preserve other agents' branches and worktrees.

Keep agent trailers: `Co-Authored-By: Claude` and harness `<tool>-Session:`. Keep GitHub's squash-subject `(#NN)`.
Commits use `commit.gpgsign=true` and the configured key; never hardcode one. GitHub squash merges use its web-flow key:
I stay the author, `GitHub <noreply@github.com>` is the committer, and Verified is normal. Do not bypass it or offer to.

Link every pull request or merge request you name, in chat replies, docs and PR bodies:
`[#123](https://github.com/OWNER/REPO/pull/123)`, or the `/-/merge_requests/123` URL on GitLab. Take the URL from
the forge, such as `gh pr view 123 --json url`, instead of guessing it. Commit subjects keep the bare `(#NN)`.
