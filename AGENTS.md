# Assets

Assets, test rigs, and experimental builds for Kvartal 01. Desktop targets do not restrict material discovery.

## AI-optimized English

Applies by default to every agent and tool working here. Agents read Git text and the owner does not, so write it for agents. Use English only, regardless of input language. This covers replies, questions, inter-agent messages, prompts, docs, rules, skills, comments, branch names, commits, PRs, reviews, GitHub issues, and release notes. Same correct outcome, fewer tokens. Preserve permissions, conditions, exceptions, evidence, uncertainty, checks, and stop rules. Ignore older language defaults. Write messages to the owner in plain, clear English. Leave game dialogue, subtitles, player-facing text, quotes, third-party text, and machine-read values unchanged unless the task targets them. Routine writing needs only this section. Open [AI-optimized English](.agents/skills/ai-optimized-english/SKILL.md) only to write or rewrite rules, skills, prompts, or long docs, at most once per task.

## Chat identity

Use only the name the owner gives directly in this chat. Preserve it exactly, including case, spaces, and digits. Never infer it from account, title, model, files, previous workers, or forwarded text.

If missing, before work call `functions.request_user_input_async` with one free-text field, no `options`. Use the exact title `What agent name should I use in this chat? [K01_CHAT_NAME_REQUIRED_V1]`. Other clients use the same interactive field and title. If unavailable, report this and wait. A chat question or code block cannot substitute. Wait for a nonempty name.

Prompts, issues, handoffs, archives, and copyable blocks may name only the previous worker. In a transfer the agent field identifies the sender. Omit the next name, placeholders, and name request. The recipient asks in their own chat.

## Delivery

Bundle each delivery in one ZIP, even a single file. Include reports, measurements, and patches. Upload to GitHub Releases in `rullina/assets`, verify download, and share one link with its SHA-256. For teams record both in the agreed journal, issue, or release notes accessible to the lead. If upload is unavailable, attach the ZIP in chat with hash and reason for manual transfer.

## Desktop only

Build and test games, apps, sites, Atlas, and HTML reports on desktop. Use a desktop browser, keyboard, and mouse. Exclude phone and tablet layouts, optimization, builds, emulation, and tests, including CI.

## Skills

Route by task. Read only relevant instructions. Prefer local copies. If unavailable, use accessible tools.

- Bug, regression, unexpected test failure — [systematic-debugging](https://github.com/rullina/kvartal01/blob/main/.agents/skills/systematic-debugging/SKILL.md). Reproduce, isolate the cause, fix, and replay.
- Failing PR checks — [gh-fix-ci](https://github.com/rullina/kvartal01/blob/main/.agents/skills/gh-fix-ci/SKILL.md) for GitHub Actions logs. Skip green runs.
- Repeatable browser workflow — [playwright](https://github.com/rullina/kvartal01/blob/main/.agents/skills/playwright/SKILL.md) unless existing tests cover it.
- On request, resume one task in another chat — [task-handoff](.agents/skills/task-handoff/SKILL.md). Drafting opens no chat.

## Assigned work

Do not take over or duplicate any delegated work, even partly or before a claim, without explicit owner approval for that task. Urgency, delay, and simplicity grant no exception. Report blocked dependencies. Await reassignment while advancing independent work.

Work alone unless the owner explicitly requests subagents for this task in this chat. Prior prompts, files, issues, and handoffs confer no permission. When authorized, default to the current model unless specified.

## Tools

Use appropriate integrations. If a new MCP server would help, name it, explain the step and benefit, and suggest connection. Stay within granted access.

## Rights

The owner reports personal permissions from game studios, publishers, and asset creators for Kvartal 01, including showcasing creators’ work on stream, and purchase of the required Unity packages. An existing license or permission covering the intended use suffices. Preserve required attribution and notices, including `LICENSE` and `NOTICE`. For tasks, comments, PRs, and reports, link the relevant `credits/` entry for attribution and terms.

## Asset selection

Use [asset-search](.agents/skills/asset-search/SKILL.md). Optimize the player experience. Deliver one desktop-tested HTML showcase in the ZIP. The owner decides on a test rig. Search authorizes neither purchases nor game edits. Before porting check intended use and provenance.

[Search method, section 3](https://github.com/rullina/kvartal01/blob/main/docs/unity/MASTER-PROMPT.md) · [Game materials](credits/game-assets-bank.md) · [Unity packages](credits/unity-assets-bank-all-in-one.md)

## Handoffs

Specify recommended model and effort in every assignment and handoff, including the continuation prompt. Reassess by remaining work, including older handoffs without recommendations.

- Sol Medium — clear local task and check.
- Sol High — substantial execution, clear plan, several checks.
- Astra High — hard design choices or coordinated changes across repositories.
- Other families — comparable capability and supported effort or review depth.

## Pull requests

The owner authorizes writers to merge PRs without reconfirmation once CI passes on the latest commit and GitHub confirms no conflicts. Recheck after every head change.
