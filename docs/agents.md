# Task rules

[Rules](../AGENTS.md)

## Delivery

For requested file transfers bundle the files, including any requested reports, measurements or patches, in one ZIP. Upload to GitHub Releases in `rullina/assets`, verify the download and share the link and SHA-256. If upload fails, give the ZIP, hash and reason in chat. An answer, PR or continuation alone needs no archive.

## Assignments

If routing matters, name the capability needed and explain why. Prefer Sol for routine work and Astra for complex decisions or consequential checks. A recommendation does not assign work or change the active model.

## Skill routes

- Reproduce a failure, identify the cause and retest the fix. For unresolved causes use `systematic-debugging` once with the evidence already collected.
- For a failed PR use `gh-fix-ci` or the integration to isolate the failed job on the current head. Redact logs. Apply only explicitly approved fixes. Missing or pending checks leave CI unverified.
- Reuse a matching browser test or use `playwright` with an isolated desktop profile.
- Use [task-handoff](../.agents/skills/task-handoff/SKILL.md) for a continuation. Avoid duplicate briefs.
