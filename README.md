# agent-rules

Share one set of instructions across Claude Code, Codex and Google Antigravity.
Edit the Markdown files in [rules/](rules/). Each tool reads them through local links or an include.

## Install

Keep the checkout in a permanent location. The installer uses absolute paths.
Run these commands with Git, Bash and Make.

```bash
git clone https://github.com/MihaiBojin/agent-rules.git
cd agent-rules
make install
make status
```

The installer detects tools by their configuration directories. Set `AGENT_RULES_ALL=1` to install for every tool.
For a project install, run `make project DIR=/path/to/project` in the checkout.
Run `./install.sh` without arguments for the interactive menu.

`make status` reports `current` when the compiled file matches its sources.
It also shows which files the installer manages. A dash means the path has no installation.

## Where the rules load

The installer uses these paths for each tool.

| Tool | Global | Project |
|---|---|---|
| Claude Code | One link per rule in `~/.claude/rules/` | One link per rule in `.claude/rules/` |
| Codex | `~/.codex/AGENTS.md` | `AGENTS.md` unless Codex already loads the same file globally |
| Antigravity | An inline include in `~/.gemini/GEMINI.md` | The shared `AGENTS.md` or a fallback at `.agents/AGENTS.md` |

### Codex

Codex reads [generated/AGENTS.md](generated/AGENTS.md) through a symlink.
The installer backs up an existing global file and moves personal text to `~/.codex/agent-rules-personal.md`.
The `SessionStart` hook adds only that personal text. Install `jq` and trust the hook in Codex to use it.
If the hook skips a session, the shared rules tell Codex to read the personal file.

The installer preserves hook trust settings in `~/.codex/config.toml`.
It stops if it finds an unrelated global symlink, conflicting personal text or malformed block markers.
It also stops when a nonempty [AGENTS.override.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
takes precedence over the global file.

### Antigravity

Antigravity expands the [inline include](https://antigravity.google/docs/rules/) in `~/.gemini/GEMINI.md`.
It loads standalone `AGENTS.md` files automatically.
The installer keeps personal text outside the block.

### Existing installations

Run `make install` after an installer update. Run `make project DIR=/path/to/project` again for each project.
The installer removes obsolete links that point into this checkout, including redundant project links to the global rules.

If the project owns `AGENTS.md`, the installer leaves it alone. Use the global install for Codex in that project.
Antigravity can use `.agents/AGENTS.md` if it needs a separate link. The installer preserves existing personal files
at both paths. If a personal file occupies a Claude rule path, `make status` can report a partial installation.

## Edit the rules

Each source covers one topic.

| File | Instructions |
|---|---|
| [10-writing.md](rules/10-writing.md) | Write direct prose and describe current behavior. |
| [18-verification.md](rules/18-verification.md) | Check claims and name the evidence. |
| [20-judgment.md](rules/20-judgment.md) | Choose a supported approach within scope. |
| [40-git.md](rules/40-git.md) | Publish changes and releases under repository policy. |
| [60-code.md](rules/60-code.md) | Keep changes small and put deterministic steps in code. |

Run `make build` after editing a rule. If you add, remove or rename files, repeat the install for each scope.
Start a new session to load the result.

Run `make eval` to check that agents follow the edited rules. It needs a signed-in `claude` and reports about $0.30 of usage.
It asks Claude for five short texts, three times each, with and without the rules, and prints how many runs passed.
A case succeeds when at least 2 of its 3 runs pass with the rules. `make eval` fails if any case falls short.
To compare two versions, pass both files: `python3 tests/eval_rules.py OLD.md generated/AGENTS.md`.
Three runs show a rule that works or breaks. They cannot rank two versions that both pass.

The [dialogue plugin](https://github.com/MihaiBojin/agent-plugins) controls chat formatting and decision threads.

Run `make test` with Python 3 and `jq`. The tests use temporary homes and projects.
CI does not run `make eval`. It checks that the compiled file matches the sources and stays within the repository's 200-line limit.

## Remove the rules

Run `make uninstall DIR=/path/to/project` to remove the global installation and this checkout's links in that project.
`DIR` defaults to the current directory. Uninstall restores personal Codex instructions to a regular `AGENTS.md`
and keeps the personal file and backups.
