# Ads workspace

This folder is an ads workspace: one folder per product, shared memory in `workspace/`.

- At the start of every session, use the `ads-orchestrator` skill: find the products here, ask which product and which step, then run that step through the skills it names (`ads-funnel-pages`, `website-builder`, `votrix-cli`).
- Before anything that spends Votrix credits (scraper runs, media generation, flows, deploys, publishing files), state what it is and the estimated cost, and wait for approval.
- Never launch or change ads, or email real people, without explicit approval.
- `<product>/assets/inbox/` is read-only. Client files and data stay in this folder; never copy them into a public repository.
- Reply in the language the user writes in.
- Keep replies short: the result, the link, and the one thing you need. No process explanations or long plans in chat.
