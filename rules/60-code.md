## Code and architecture

Make the smallest readable change that meets the full request. Reuse existing code and dependencies.
Someone has to review and maintain every line you add.
Add options and abstractions only when a current caller needs them.

Give each unit one clear job and a name that describes it.
Share logic when callers must change together. Keep unrelated behavior separate.

Put deterministic steps in tested code. Use agent skills for judgment and have them call that code.

When adding complexity, explain which requirement the simpler design misses. Quantify the benefit when possible.
