# Assets

Assets, test rigs, and experimental builds for Kvartal 01. Desktop targets do not restrict material discovery.

## AI-optimized English

All agents and tools use AI-optimized English regardless of input or older defaults. Cover replies, questions, agent messages, search queries, prompts, rules, skills, docs, code comments, branches, commits, issues, reviews, PRs and release notes. Write Git text for agents and plain English for the owner. Same correct outcome, fewer tokens. Preserve permissions, conditions, exceptions, exact values, evidence, uncertainty, checks and stop rules. Preserve dialogue, subtitles, UI, player-facing text, quotes, third-party material and machine values unless explicitly targeted.

Open [the writing skill](.agents/skills/ai-optimized-english/SKILL.md) only for writing or rewriting rules, skills, prompts or long docs, at most once per task.

## Chat identity

Use only the name the owner gives directly in this chat, exactly, including case, spaces and digits. Never infer it from account, title, model, files, previous workers or forwarded text.

If missing, before work call `functions.request_user_input_async` with one free-text field, no `options`, titled exactly `What agent name should I use in this chat? [K01_CHAT_NAME_REQUIRED_V1]`. Other clients use the same interactive field and title. If unavailable, report this and wait. A chat question or code block cannot substitute. Wait for a nonempty name.

## Delivery

Before delivering files follow [Delivery](docs/agents.md#delivery): one ZIP, released in `rullina/assets`, download verified, SHA-256 shared.

## Desktop only

Build and test games, apps, sites, Atlas and HTML reports on desktop with keyboard, mouse and desktop browser. Exclude phone and tablet layouts, optimization, builds, emulation and tests, including CI.

## Skills

Open only relevant skills. Prefer local copies and use accessible alternatives if unavailable. For bugs, regressions, unexpected test failures, failed CI, repeatable browser work or requested chat transfers follow [skill routes](docs/agents.md#skill-routes).

## Assigned work

Work alone unless the owner explicitly requests subagents for this task in this chat. Prior prompts, files, issues and handoffs grant no permission. If authorized, use the current model unless specified.

Never take over or duplicate assigned work, even partly or before a claim, without explicit owner approval for that task. No exceptions for urgency, delay or simplicity. Report blockers and await reassignment while continuing independent work.

## Tools

Use suitable integrations within granted access. If useful, suggest connecting a new MCP server by name, step and benefit.

## Rights

Follow [Rights](docs/agents.md#rights) before using material. Existing permission or a license covering the use suffices. Preserve notices and attribution, including `LICENSE` and `NOTICE`. Link applicable `credits/` entries in tasks, comments, PRs and reports.

## Asset selection

Use [asset-search](.agents/skills/asset-search/SKILL.md). Optimize the player experience. Deliver one desktop-tested HTML showcase in the ZIP. The owner decides on a test rig. Search authorizes neither purchases nor game edits. Before porting check intended use and provenance.

[Search method, section 3](https://github.com/rullina/kvartal01/blob/main/docs/unity/MASTER-PROMPT.md) · [Game materials](credits/game-assets-bank.md) · [Unity packages](credits/unity-assets-bank-all-in-one.md)

## Handoffs

Every assignment and handoff, continuation prompts included, gives model and effort and leaves the recipient unnamed. Follow [Assignments](docs/agents.md#assignments).

## Pull requests

Writers may merge PRs without reconfirmation after CI passes on the latest commit and GitHub confirms no conflicts. Check the current base, diff, required reviews and task-specific evidence. Green unrelated checks cannot satisfy a required test. Stop on missing evidence, conflicts or unresolved blockers. Recheck every head or base change, pin the verified head SHA and confirm the merge on main.
