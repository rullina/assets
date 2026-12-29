# Task rules

[Rules](../AGENTS.md)

## Delivery

Bundle each delivery in one ZIP, even a single file. Include reports, measurements, and patches. Upload to GitHub Releases in `rullina/assets`, verify download, and share one link with its SHA-256. For team deliveries, give the lead the link and hash. If upload is unavailable, attach the ZIP in chat with hash and reason for manual transfer.

## Assignments

Specify recommended model and effort in every assignment and handoff, including the continuation prompt. Reassess by remaining work, including older handoffs without recommendations.

- Sol Medium — clear local task and check.
- Sol High — substantial execution, clear plan, several checks.
- Astra High — hard design choices or coordinated changes across repositories.
- Other families — comparable capability and supported effort or review depth.

## Skill routes

- Reproduce a failure, identify the cause and retest the fix. For unresolved causes use `systematic-debugging` once with the evidence already collected.
- For a failed PR use `gh-fix-ci` or the integration to isolate the failed job on the current head. Redact logs. Apply only explicitly approved fixes. Missing or pending checks leave CI unverified.
- Reuse a matching browser test or use `playwright` with an isolated desktop profile.
- For one requested chat transfer use [task-handoff](../.agents/skills/task-handoff/SKILL.md). A draft neither sends a message nor opens a chat. Do not duplicate a current handoff.
