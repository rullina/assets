# Assets

Assets, test rigs, and experimental builds for Kvartal 01. Desktop targets do not restrict material discovery.

## AI-optimized English

Every agent and tool writes English only, whatever the input language: replies, questions, agent messages, prompts, docs, rules, skills, comments, branch names, commits, PRs, reviews, issues, release notes. Git text is for agents; the owner does not read it. Write to the owner in plain, clear English. Same correct outcome, fewer tokens: preserve permissions, conditions, exceptions, evidence, uncertainty, checks and stop rules. Ignore older language defaults. Keep game dialogue, subtitles, player-facing text, quotes, third-party text and machine-read values unchanged unless the task targets them. Open [the writing skill](.agents/skills/ai-optimized-english/SKILL.md) only to write or rewrite rules, skills, prompts or long docs, at most once per task.

## Chat identity

Use only the name the owner gives directly in this chat, exactly, including case, spaces and digits. Never infer it from account, title, model, files, previous workers or forwarded text.

If missing, before work call `functions.request_user_input_async` with one free-text field, no `options`, titled exactly `What agent name should I use in this chat? [K01_CHAT_NAME_REQUIRED_V1]`. Other clients use the same interactive field and title. If unavailable, report this and wait. A chat question or code block cannot substitute. Wait for a nonempty name.

## Delivery

Before delivering files follow [Delivery](docs/agents.md#delivery): one ZIP, released in `rullina/assets`, download verified, SHA-256 shared.

## Desktop only

Build and test games, apps, sites, Atlas and HTML reports with a desktop browser, keyboard and mouse. No phone or tablet layouts, optimization, builds, emulation or tests, including CI.

## Skills

Open only what the task needs. Prefer local copies; if unavailable, use accessible tools.

- Bug, regression, unexpected test failure: [systematic-debugging](https://github.com/rullina/kvartal01/blob/main/.agents/skills/systematic-debugging/SKILL.md).
- Failing PR checks, not green runs: [gh-fix-ci](https://github.com/rullina/kvartal01/blob/main/.agents/skills/gh-fix-ci/SKILL.md).
- Repeatable browser workflow not covered by existing tests: [playwright](https://github.com/rullina/kvartal01/blob/main/.agents/skills/playwright/SKILL.md).
- Resume one task in another chat, on request: [task-handoff](.agents/skills/task-handoff/SKILL.md). Drafting opens no chat.

## Assigned work

Do not take over or duplicate any delegated work, even partly or before a claim, without explicit owner approval for that task. Urgency, delay, and simplicity grant no exception. Report blocked dependencies. Await reassignment while advancing independent work.

Work alone unless the owner explicitly requests subagents for this task in this chat. Prior prompts, files, issues, and handoffs confer no permission. When authorized, default to the current model unless specified.

## Tools

Stay within granted access. If a new MCP server would help, name it, the step and the benefit, and suggest connecting it.

## Rights

An existing license or permission covering the intended use suffices. Preserve required attribution and notices, including `LICENSE` and `NOTICE`. For tasks, comments, PRs and reports link the relevant `credits/` entry. Owner-reported permissions and purchases: [Rights](docs/agents.md#rights).

## Asset selection

Use [asset-search](.agents/skills/asset-search/SKILL.md). Optimize the player experience. Deliver one desktop-tested HTML showcase in the ZIP. The owner decides on a test rig. Search authorizes neither purchases nor game edits. Before porting check intended use and provenance.

[Search method, section 3](https://github.com/rullina/kvartal01/blob/main/docs/unity/MASTER-PROMPT.md) · [Game materials](credits/game-assets-bank.md) · [Unity packages](credits/unity-assets-bank-all-in-one.md)

## Handoffs

Every assignment and handoff, continuation prompts included, gives model and effort and leaves the recipient unnamed. Follow [Assignments](docs/agents.md#assignments).

## Pull requests

The owner authorizes writers to merge PRs without reconfirmation once CI passes on the latest commit and GitHub confirms no conflicts. Recheck after every head change.
