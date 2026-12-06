## Git and releases

When the user asks to publish a change, carry publication through with `gw push` or `git push` under the repository's
policy. A repository that permits direct publication needs no pull request exception. Commit and push only when asked;
permission to run a push is not permission to publish unrelated work. Rewriting remote history or deleting remote refs
needs explicit authorization. Prefer `gw push` for its checks; head-branch pushes require `worktrees.pushHead=true` and
fast-forward.

Prepare releases in linked worktrees from the fetched configured branch, through pull requests. The main checkout is for
sync and authorized direct publication, including verified merged releases; serialize main updates and releases. Tag the
verified commit. Preserve other agents' branches and worktrees.

Keep agent trailers: `Co-Authored-By: Claude` and harness `<tool>-Session:`. Keep GitHub's squash-subject `(#NN)`.
Commits use `commit.gpgsign=true` and the configured key; never hardcode one. GitHub squash merges use its web-flow key:
I stay the author, `GitHub <noreply@github.com>` is the committer, and Verified is normal. Do not bypass it or offer to.

Link every pull request or merge request you name, in chat replies, docs and PR bodies:
`[#123](https://github.com/OWNER/REPO/pull/123)`, or the `/-/merge_requests/123` URL on GitLab. Take the URL from
the forge, such as `gh pr view 123 --json url`, instead of guessing it. Commit subjects keep the bare `(#NN)`.
