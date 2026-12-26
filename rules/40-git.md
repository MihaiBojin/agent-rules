## Git and releases

In Codex, commit each verified change and push it to the task's remote branch.
Open or update a pull request for each change that can ship on its own. Fix CI failures.
Merge after all required checks and reviews pass. Verify the merge.

Complete publication under repository policy.
Where policy permits direct publication, you can push without a pull request.

Publish only the task's changes. Get explicit permission to rewrite remote history or delete remote refs.
Prefer `gw push`. It pushes the head branch only as a fast-forward, and only where that branch's
`.releasetools.yaml` lists `merge-by-pull-request` under `conventions.except`.
Preserve other agents' branches and worktrees.

Follow repository release policy. If Codex sets the timing, release when users have a clear reason to upgrade now.
Group smaller changes in the next release. If a merge publishes a release, verify it.
Get explicit approval before increasing the major version.

Fetch the configured release branch. Prepare releases from that branch in linked worktrees. Use pull requests.
Reserve the main checkout for sync and authorized direct publication, including verified merged releases.
Run main updates and releases one at a time. Tag the verified commit.

Sign commits with `commit.gpgsign=true` and the configured key. Never hardcode a key.
Keep `Co-Authored-By: Claude` and `<tool>-Session:` trailers. Keep `(#NN)` in squash subjects.
GitHub signs squash merges with its web-flow key. Keep the user as author and
`GitHub <noreply@github.com>` as committer. Never bypass signing or offer to bypass it.

In chat, docs and pull request bodies, link every pull request or merge request you name.
Use the URL from the forge, such as `[#123](https://github.com/OWNER/REPO/pull/123)`
or the GitLab `/-/merge_requests/123` URL.
