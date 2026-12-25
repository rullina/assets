# Task rules

[Rules](../AGENTS.md)

## Delivery

Bundle each delivery in one ZIP, even a single file. Include reports, measurements, and patches. Upload to GitHub Releases in `rullina/assets`, verify download, and share one link with its SHA-256. For teams record both in the agreed journal, issue, or release notes accessible to the lead. If upload is unavailable, attach the ZIP in chat with hash and reason for manual transfer.

## Assignments

Prompts, issues, handoffs, archives and copyable blocks may name only the previous worker; in a transfer the agent field identifies the sender. Omit the next name, placeholders and name request: the recipient asks in their own chat.

Specify recommended model and effort in every assignment and handoff, including the continuation prompt. Reassess by remaining work, including older handoffs without recommendations.

- Sol Medium — clear local task and check.
- Sol High — substantial execution, clear plan, several checks.
- Astra High — hard design choices or coordinated changes across repositories.
- Other families — comparable capability and supported effort or review depth.

## Rights

The owner reports personal permissions from game studios, publishers, and asset creators for Kvartal 01, including showcasing creators’ work on stream, and purchase of the required Unity packages. See [mandatory safeguards](../AGENTS.md#rights).

## Skill routes

- Bug, regression, unexpected test failure: [systematic-debugging](https://github.com/rullina/kvartal01/blob/main/.agents/skills/systematic-debugging/SKILL.md).
- Failing PR checks, not green runs: [gh-fix-ci](https://github.com/rullina/kvartal01/blob/main/.agents/skills/gh-fix-ci/SKILL.md).
- Repeatable browser workflow not covered by existing tests: [playwright](https://github.com/rullina/kvartal01/blob/main/.agents/skills/playwright/SKILL.md).
- Resume one task in another chat, on request: [task-handoff](../.agents/skills/task-handoff/SKILL.md). Drafting opens no chat.
