# Assets

Assets, test rigs, and experimental builds for Kvartal 01. Desktop targets do not restrict material discovery.

## AI-optimized English

**Mode EN**

Accept any input language. Always use natural Russian for the owner, including questions, updates, approvals, answers, reports, HTML, infographic labels and captions, even in Git. Avoid duplicate translations.

Use AI-optimized English for internal work, research, searches, tools, agent messages, prompts, skills, handoffs, documentation, code comments, branches, commits, issues, reviews, PRs and release notes.

Keep local names, addresses and terms exactly as written in the source, including in searches, maps and GitHub text. Never translate or transliterate them. Preserve quotes, commands, paths, identifiers, machine values and product localization. Remove repetition while preserving permissions, conditions, exceptions, exact values, evidence, uncertainty, checks and stop rules. Preserve dialogue, subtitles, UI, player-facing text and third-party material unless explicitly targeted.

Open [the writing skill](.agents/skills/ai-optimized-english/SKILL.md) only for writing or rewriting rules, skills, prompts or long docs, at most once per task.

## Website access

For research or any browser task, diagnose failed access before dropping a source. Verify the URL and actual page content. Inspect the error or HTTP status. Distinguish DNS, TLS, timeout, outage, rate limits, sign-in, registration and network restrictions. Retry safely after a meaningful change. Respect retry delays. Compare authorized browser sessions and, when permitted, routes with and without VPN or proxy. Never bypass controls or repeat a submission blindly.

If blocked, tell the owner in Russian which page failed, what you observed and tried, the confirmed cause or what remains unknown, and the effect on the result. Ask promptly for the smallest needed action (sign-in, registration, CAPTCHA or network switch). Do not change network settings or create accounts without permission. Continue independent work and check other reliable sources. Retry the original page after the fix and verify the needed content. Never claim access without evidence.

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

## Asset selection

Use [asset-search](.agents/skills/asset-search/SKILL.md). Optimize the player experience. Deliver one desktop-tested HTML showcase in the ZIP. The owner decides on a test rig. Search authorizes neither purchases nor game edits.

[Search method, section 3](https://github.com/rullina/kvartal01/blob/main/docs/unity/MASTER-PROMPT.md) · [Game materials](credits/game-assets-bank.md) · [Unity packages](credits/unity-assets-bank-all-in-one.md)

## Handoffs

Every assignment and handoff, continuation prompts included, gives model and effort and leaves the recipient unnamed. Follow [Assignments](docs/agents.md#assignments).

## Pull requests

Writers may merge without reconfirmation when CI passes on the latest commit, task requirements are met and GitHub reports no conflicts. Pin the checked SHA.
