# Regline connectors

Distribution-only source for public Regline skills and platform packages.
The independently operated API keeps its source, credentials, corpus artifacts
and deployment private. One skill is canonical under
`plugins/regline-research/skills/regulation-research/`; portable Agent Plugins,
Claude Code and Grok Build manifests refer to the same folder. The repo-level
marketplace catalogs are platform-specific, not forks of the workflow.

This public repository is the distribution source. The candidate is **not connected or directory-approved**.
Package currently ships a skill only. It does not point to a pretend URL.
Keep the release templates inactive. The OpenAI example deliberately includes
unresolved endpoint and OAuth registration placeholders; filling only the MCP URL
is not sufficient. Public
regulations do not imply anonymous access to a remote service. Before
distribution, verify the deployed endpoint, authentication flow, consent
and revocation on each host. Update and test the host configuration as a
separate release change. Never commit tokens, secrets, fixed headers,
hooks or local executables.

## Distribution paths

- ChatGPT and Codex: portable root `plugin.json` and repository
  marketplace catalog
  `.agents/plugins/marketplace.json`. Public directory review is a separate
  submission and not automatic from a public repository.
- Claude Code: `.claude-plugin/plugin.json` and repository marketplace catalog
  `.claude-plugin/marketplace.json`. Directory listing requires
  separate review.
- Grok Build: Terminal UI can read Claude Code marketplace format; Agents
  Window supports `.cursor-plugin/marketplace.json` and per-plugin manifest.
  Public Marketplace submission requires a public Git repository and review.
  This is **Grok Build**, not proof of consumer Grok connector directory.
  Grok API remote MCP is separately usable through its documented remote tools.

## OpenAI directory release guard

Publishing this MIT GitHub skill is separate from submitting to the shared
ChatGPT/Codex directory. The [OpenAI submission guide][openai-submission]
requires an intended remote MCP integration in the first directory ZIP; an
existing skills-only listing cannot currently gain an MCP server later.
Do not submit a skills-only ZIP as an interim directory listing for Regline.

Regline's intended authenticated connector uses a pre-registered public
OAuth client, authorization code with S256 PKCE, and one reviewed exact HTTPS
callback per client. The inactive OpenAI template models `auth.type: oauth`,
`client.mode: provided` and public-client token authentication `none`. Fill
the production HTTPS MCP, authorization and token URLs only after release
qualification. Obtain the actual client ID and exact callback from a reviewed
registration and the submission dashboard; do not guess a generic callback,
reuse another platform's registration, enable dynamic registration or
substitute anonymous access. Discovery metadata alone does not replace the
explicit authentication settings required in the submitted ZIP.

Before first submission, qualify the registered callback, resource binding,
consent approval and denial, authentic tool access, expired token and refresh
rotation, reconnect and revocation on the actual target surfaces. Confirm
that a revoked or expired authorization cannot silently fall back to
anonymous access. Complete domain verification and tool scanning, and make
working reviewer/demo sign-in available via the portal's review process using
a dedicated approved test identity with sample data and sign-in instructions,
without dependence on human MFA approvals, private networks or one-time login
codes. Keep five positive and three negative test cases, a working walkthrough
and release notes ready for review. Never use a production user's credentials
or commit a secret. If the current login cannot meet reviewer requirements,
hold submission rather than weakening production authentication. Do not
claim directory approval or live authentication until the corresponding
actual gates pass.

[openai-submission]: https://developers.openai.com/plugins/deploy/submission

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
