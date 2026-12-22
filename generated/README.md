# Compiled agent rules

`make build` combines [the rule files](../rules/) in filename order into [AGENTS.md](AGENTS.md).
Edit the sources. The next build overwrites changes in this directory's `AGENTS.md`.

Codex and Antigravity read the compiled file. Claude Code reads the sources.
The build keeps personal instructions out of the repository.

Run `make status` to check whether the file matches the sources.
See the [installation guide](../README.md) for each tool's paths.
