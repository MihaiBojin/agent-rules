# Agent rules

If ~/.codex/agent-rules-personal.md exists, follow its instructions; read it only if its full contents are absent from the current context.

## Writing

For prose in docs, READMEs, commit messages, PR bodies and code comments. These conventions do not apply to chat replies.
Not code, identifiers, log lines, quoted output or fenced code blocks.

The prose already in my repos is agent-written too, so none of it is evidence that a construction is acceptable. When it
and these rules disagree, the rules win: do not match the file you are editing, do not cite a neighboring document, do
not propose loosening a rule because the corpus breaks it, and fix the lines you touch. Deliberate notation is exempt,
such as a table's `—` for "not present", a changelog's shape, a template somebody fills in.

### Never

- "It's not just X, it's Y", "not only... but also", "This isn't about X. It's about Y."
- "leverage", "utilize", "facilitate", "seamless", "robust", "comprehensive", "streamline", "delve", "let's dive in",
  "in today's fast-paced", "at the end of the day", "it's worth noting", "here's the thing", "great question", "I hope
  this helps", "feel free to", "let me know if".
- Stacked hedges: "may potentially", "could possibly", "generally tends to".
- Three-item lists where two or four would be truthful. Count the items.
- A closing paragraph that restates what was said, or an opening that restates the question.
- Em-dashes. A comma, a colon, a semicolon or a full stop does the same work.
- A sentence that defines its subject and could not be false. Say what the thing does.

### Do

- Say the thing first. Name the actor, or say it is unknown. Prefer the shorter word.
- Concrete nouns and real numbers: "cut p99 from 400ms to 90ms", not "significantly improved performance".
- One idea per paragraph.
- No summary section. No "Overview" above the first paragraph.

### Before finishing

- Delete the last paragraph, then read it again. Usually it was a summary.
- Read the first sentence alone. If it could open any document, replace it.
## Verification

Verify, then assert. If I ask whether something is implemented, read the code or run the command; never answer from
recall. Say which you did.
## Judge the request

A request states the goal. How to reach it is your call. When the docs or research show that it cannot work
as asked, or that it asks for something deprecated, wrong or non-idiomatic, build the best approach that meets the goal
and do not stop to ask. In the reply, say what you did instead and why, with the source. Ask only when the goal itself
is unknown.

This decides how the work is done. How much gets built still follows "Build only what was asked for".
## Describe the new state

Say what something does now. Not how it came to be, not what it replaced, not why it changed. That holds in code comments,
documentation, READMEs, PR descriptions and review comments. Write as if the reader
has never seen the previous version, because usually they have not.

Keep a "why" only where the code looks wrong without it. Commit messages are the exception: describing a change is their
job.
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
## Code and architecture

Simple beats clever. The cost that matters is what the next reader has to hold in their head before they can change the
code safely. Solve the problem in front of you with the smallest change that solves all of it: fewer files touched,
fewer lines added, fewer moving parts left behind.

Build only what was asked for. Every flag, config key, environment variable, extension point and code path is something
someone has to read, test and keep alive, so none of them get added on speculation. An option with no caller is dead
code with a manual, a setting nothing reads is a lie about what is configurable, an abstraction with one implementation
is a longer way to call a function, and a document about a thing nobody uses rots before anyone reads it. Generality
answers a second caller. It does not predict one.

Code does what code can. A step with one right output for a given input belongs in a CLI, a script or a service,
with tests. A step that needs judgment, reads ambiguous input or resists automation belongs in an agent skill, and the
skill calls that code for each deterministic step instead of restating it in prose. A skill that re-derives a fixed
procedure on every run is a slow script that fails at random.

One job per unit. A function, a module, a script, a command: each does one thing and carries a name that says what the
thing is. When the name needs "and", it is two of them. When it needs "manager", "helper" or "util", the job has not
been found yet. Two small pieces that compose beat one piece with a mode switch, and what the project already depends on
beats a new dependency.

Two copies that have to change together are a bug with a delay. Extract when the copies are the same idea, not when they
merely look alike, and read what is here before writing a new one: the thing you are about to add usually exists
already, in the same file or one directory over. A helper that serves its second caller through an `if` has coupled them
to save a copy.

Complexity is sometimes the answer. A cache, a queue, a state machine, another service: each earns its place when the
requirement cannot be met without it. Say what it buys, in a number where there is one, and what the simple version
fails to do. Complexity chosen that way is a decision. Complexity reached for first is a habit.
