# Assets

Assets, test rigs, and experimental builds for Kvartal 01. Desktop targets do not restrict material discovery.

## AI-optimized English

**Mode EN**

Any input language. Use natural Russian without duplicate translations for all owner communication, including approvals, reports, HTML and infographic captions, even in Git. Use natural English for internal work, including research, tools, prompts, handoffs, docs, code comments, Git and GitHub.

Keep local names, addresses and terms verbatim even in searches, maps and GitHub. Preserve quotes, commands, paths, identifiers, data and localization. Retain authority, conditions, exceptions, values, evidence, uncertainty, checks and stop rules. Protect dialogue, subtitles, UI, player-facing and third-party material unless targeted.

Apply these language choices even to one-off notes. Write new material for the reader's task. Update only what was requested and check affected dependencies. Preserve what the source says and what it leaves open.

For English translations, change only the language by default. Preserve every detail, example, nuance and degree of certainty. Shorten or summarize only on explicit request. Check for omissions and additions against the source.

Use the [writing skill](.agents/skills/ai-optimized-english/SKILL.md) for AI-optimized English, translations, writing standards, reusable instructions and consequential edits. If the profile has the same skill, use the project copy once.

## Website access

Verify actual content. On failure follow the [access checks](.agents/access.md) before dropping a source. Never bypass controls. Network changes and new accounts require permission.

## Delivery

For requested file transfers use [one ZIP, verified download and SHA-256](docs/agents.md#delivery).

## Desktop only

Build and test games, apps, sites and HTML reports on desktop with keyboard, mouse and desktop browser. Exclude phone and tablet layouts, optimization, builds, emulation and tests, including CI.

## Skills

Prefer the repository copy when a skill name repeats. Reuse checks for the same revision and conditions. Use permitted alternatives if unavailable. For unresolved failures, failed CI or repeatable browser work follow [skill routes](docs/agents.md#skill-routes).

## Assigned work

Work alone unless the owner explicitly requests subagents for this task in this chat. Use the current model unless specified. Never duplicate or take over assigned work, even partly or before a claim, without explicit owner approval. Report blockers and continue independent work.

## Tools

Use authorized integrations. Suggest new MCP servers only for a specific benefit.

## Asset selection

For an actual selection use [asset-search](.agents/skills/asset-search/SKILL.md). Optimize the player experience. Deliver one desktop-tested HTML showcase in the ZIP. Skip selection for a credit edit or an already selected import. The owner decides on a test rig. Search authorizes neither purchases nor game edits.

[Search method, section 3](https://github.com/rullina/kvartal01/blob/main/docs/unity/MASTER-PROMPT.md) · [Game materials](credits/game-assets-bank.md) · [Unity packages](credits/unity-assets-bank-all-in-one.md)

## Handoffs

For unfinished work reuse a current brief. Give [model guidance](docs/agents.md#assignments) when the owner asks or the remaining work requires a specific capability.

## Pull requests

Writers may merge without reconfirmation when CI passes on the latest commit, task requirements are met and GitHub reports no conflicts. Pin the checked SHA.

## Code navigation and chat handoff

Search text directly. Use [Serena for references or Graphify for dependencies](.agents/NAV.md) when useful. On request, at risk of losing unfinished work or at a major transition, offer [one continuation](.agents/skills/task-handoff/SKILL.md). Continue here until the owner explicitly approves a switch.
