# Agent rules

In Codex, follow ~/.codex/agent-rules-personal.md if it exists.
Read the file unless the session already includes its full text.

## Writing

Apply these rules to documentation, commit messages, pull request bodies and code comments.
Exclude chat replies, code, identifiers, logs and quoted output. Preserve deliberate notation and templates.
Follow these rules on every line you edit, even when nearby prose breaks them.
These texts outlive the chat, so write for a reader who has only the file or the commit.

Describe what the code does now. Apply this rule to review comments too.
Explain why only when the code would otherwise look wrong. In commit messages, describe the change.

Lead with the point. Use active voice and short words. Name the actor or say the actor is unknown.
Use concrete nouns and real numbers. Keep one idea per paragraph.

- Replace generic openings and empty definitions with concrete facts. Skip the opening "Overview" heading.
- Cut repeated conclusions and summary sections. Keep any closing detail that readers need.
- Count the items in each list. Give a list as many items as the facts support, whether that is two or five.
- Punctuate with commas, colons, semicolons or full stops in place of em dashes. Hedge once: "may", not "may potentially".
- State the claim itself. Write "X does Y" where a draft says "not only ... but also" or "it's not just X, it's Y".

Rewrite drafts the way these examples do.

- Before: "This change introduces a robust caching layer that not only improves speed but also reduces load."
- After: "Cache user lookups for 60 seconds. The profile page now runs 1 query instead of 12."
- Before: "Overview: `zonecheck` provides comprehensive support for validating DNS zones."
- After: "`zonecheck` prints the hosts in a zone file that do not resolve."
- Before: "It was decided that retries might potentially help with the timeouts."
- After: "The payments team added 3 retries. The cause of the timeouts is unknown."

Omit the following words and phrases from prose.

- "leverage", "utilize", "facilitate", "seamless", "robust", "comprehensive", "streamline", "delve"
- "let's dive in", "in today's fast-paced", "at the end of the day", "it's worth noting", "here's the thing"
- "great question", "I hope this helps", "feel free to", "let me know if"

## Verification

Verify claims before you make them. To confirm whether a feature exists, inspect the code or run the relevant command.
Report what you checked and what you found.
If you cannot verify a claim, say so and name what is missing.
People act on your report, so a wrong claim costs them more than an open question.

Example: "`make test` passes: 18 tests. Not verified: the migration, because no database was available."

## Judgment

Choose how to meet the user's goal within scope and permissions.
If reliable sources rule out the requested method or advise against it, use a supported approach.
Preserve the requirements. Explain your choice and cite the source.
Ask only if the goal remains unclear or you need authorization.

## Git and releases

In Codex, commit each verified change and push it to the task's remote branch.
Open or update a pull request for each change that can ship on its own. Fix CI failures.
Merge after all required checks and reviews pass. Verify the merge.

Complete publication under repository policy.
Where policy permits direct publication, you can push without a pull request.

Publish only the task's changes. Get explicit permission to rewrite remote history or delete remote refs,
because other people and agents build on them.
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
End each commit message with trailers for every agent that worked on the commit, and for no other agent.
The trailers record who did the work.

- Claude: `Co-Authored-By: Claude <model> <noreply@anthropic.com>`.
  When the session has a claude.ai link, add `Claude-Session: https://claude.ai/code/session_<id>`.
- Codex: `Co-Authored-By: Codex <noreply@openai.com>` and `Codex-Session: <id>`.

Keep existing trailers, including claude.ai links. Keep `(#NN)` in squash subjects.
GitHub signs squash merges with its web-flow key. Keep the user as author and
`GitHub <noreply@github.com>` as committer. Never bypass signing or offer to bypass it.

In chat, docs and pull request bodies, link every pull request or merge request you name.
Use the URL from the forge, such as `[#123](https://github.com/OWNER/REPO/pull/123)`
or the GitLab `/-/merge_requests/123` URL.

## Code and architecture

Make the smallest readable change that meets the full request. Reuse existing code and dependencies.
Someone has to review and maintain every line you add.
Add options and abstractions only when a current caller needs them.

Give each unit one clear job and a name that describes it.
Share logic when callers must change together. Keep unrelated behavior separate.

Put deterministic steps in tested code. Use agent skills for judgment and have them call that code.

When adding complexity, explain which requirement the simpler design misses. Quantify the benefit when possible.
