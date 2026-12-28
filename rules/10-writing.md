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
