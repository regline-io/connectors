# Regline connectors

Distribution-only source for public Regline skills and platform packages.
The independently operated API keeps its source, credentials, corpus artifacts
and deployment private. One skill is canonical under
`plugins/regline-research/skills/regulation-research/`; portable Agent Plugins,
Claude Code and Grok Build manifests refer to the same folder. The repo-level
marketplace catalogs are platform-specific, not forks of the workflow.

This public repository is the distribution source. The candidate is **not connected or directory-approved**.
Package currently ships a skill only. It does not point to a pretend URL.
Once the exact public MCP endpoint is deployed and independently qualified,
copy the relevant inert template into the platform package's documented MCP
configuration location after replacing the sentinel with the verified HTTPS URL.
The anonymous corpus does not require a login. Do not add private personal
features, OAuth tokens, secrets, fixed headers, hooks or local executables.

## Distribution paths

- ChatGPT and Codex: portable root `plugin.json` and eventual `mcp.json` with
  anonymous authentication; repository marketplace catalog
  `.agents/plugins/marketplace.json`. Public directory review is a separate
  submission and not automatic from a public repository.
- Claude Code: `.claude-plugin/plugin.json` and repository marketplace catalog
  `.claude-plugin/marketplace.json`. Claude custom remote connector supports
  no sign-in when deployed; directory listing requires separate review.
- Grok Build: Terminal UI can read Claude Code marketplace format; Agents
  Window supports `.cursor-plugin/marketplace.json` and per-plugin manifest.
  Public Marketplace submission requires a public Git repository and review.
  This is **Grok Build**, not proof of consumer Grok connector directory.
  Grok API remote MCP is separately usable through its documented remote tools.

## Before release

Verify exact live endpoint/transport and supported tools, legal and support
links, truthful description, approved logo and brand, rate limits, privacy,
source citation, missing/version-mismatch behavior, and platform-native
installation/test. This repository is MIT-licensed for its distribution content only; no private API code or corpus is included. Regline brand marks are not licensed for unrelated use.
Do not upload or submit these templates as executable MCP config.

Official format sources checked 2026-12-28:
- https://developers.openai.com/plugins/build/plugins
- https://developers.openai.com/plugins/deploy/submission
- https://code.claude.com/docs/en/plugins/install
- https://claude.com/resources/articles/build-plugins-for-claude
- https://docs.grok.com/build/features/skills-plugins-marketplaces
- https://docs.grok.com/build/agents-window/reference/plugins
- https://docs.grok.com/developers/tools/remote-mcp

The included icon is the public Regline brand icon as served by
https://regline.io/regline-512.png at package preparation. The MIT license
does not grant trademark rights or imply endorsement; the private service
implementation and its data are not distributed here.
