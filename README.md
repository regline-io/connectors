# Regline connectors

Distribution-only source for public Regline skills and platform packages.
The independently operated API keeps its source, credentials, corpus artifacts
and deployment private. One skill is canonical under
`plugins/regline-research/skills/regulation-research/`; portable Agent Plugins,
Claude Code and Grok Build manifests refer to the same folder. The repo-level
marketplace catalogs are platform-specific, not forks of the workflow.

This public repository is the distribution source. The portable and Claude Code
manifests ship the common skill without a bundled MCP configuration. The Grok
Build manifest additionally contains one hosted Web/Agents MCP review candidate
using the actual public Regline endpoint and reviewed static public client.
The Grok Marketplace listing is not approved or published; owner-led hosted
functional and package-install verification remains pending. See the
[Grok Build review status](docs/grok-build-release-review.md).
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
  The provider-specific manifest references `grok-build.mcp.json` explicitly.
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

Build the OpenAI directory ZIP from the repository root with the reviewed public client ID:

```sh
python3 -B release-templates/package-openai.py /path/to/regline-openai-0.1.8.zip \
  --client-id '<registered-public-client-id>'
```

The packager defaults to `https://regline.io/support/`. Before uploading
0.1.8, publish the web support page and verify that URL serves it.

The packager writes the OpenAI directory version and embeds
`release-templates/openai-test-cases.json` at
`extensions.com.openai.review.test_cases` in the generated root `plugin.json`.
Run the five positive cases and check that the three negative prompts trigger
zero Regline tool calls. OpenAI's review form shows `description` but not
`prompt`, so each `description` repeats its prompt (200 characters at most).
Update the directory version in the packager when
re-uploading changed review metadata. Enter reviewer access in the portal's
private Review details form.

[openai-submission]: https://developers.openai.com/plugins/deploy/submission

## Hosted custom-connector readiness

Use separate, reviewed public-client registrations for each hosted surface.
The intended OAuth profile requires authorization code + S256 PKCE,
`corpus:read`, and the exact protected MCP resource on authorization and
token requests (including refresh). The token endpoint uses public-client
authentication `none`; do not provide a client secret or fixed bearer.
These are integration prerequisites, not a claim of a live endpoint.

| Surface | Candidate path after endpoint qualification | Exact callback evidence |
| --- | --- | --- |
| Claude web custom connector | Choose your own OAuth client and enter the reviewed client ID only. | [Claude custom connector guide][claude-custom] specifies `https://claude.ai/api/mcp/auth_callback`. |
| ChatGPT / Codex hosted connection | Use the registered client mode in the inactive OpenAI template. | Copy the exact portal callback. [OpenAI authentication][openai-auth] describes a stable HTTPS callback when issuer-identification requirements are met; otherwise use the specific callback shown in the portal. |
| Grok Build web / hosted Agents | Static public OAuth client with the provider-specific review configuration. | [Grok Build MCP guide][grok-mcp] specifies `https://www.cursor.com/agents/mcp/oauth/callback` for these surfaces. |

The Claude Code marketplace skill remains valid independently of its
URL-only inactive MCP example. That example does not establish Claude Code
authentication compatibility. A CLI or desktop host that requires an HTTP
loopback callback is outside the current exact HTTPS registration profile
(including the Grok Build desktop callback documented as
`http://localhost:8787/callback`). Do not reuse the web registration for
that host or broaden the redirect policy. Consumer Grok directory support
and Grok API remote tools are distinct from Grok Build; the latter's
configuration is not evidence of consumer-directory compatibility.

Before connecting a real account, verify the public HTTPS endpoint and
protected-resource metadata with an exact matching authorization-server
issuer, PKCE S256, exact resource/scope, authorization success and denial
including the issuer response parameter where advertised, token exchange and
fresh access expiry, serialized refresh with replacement token persistence,
reconnect and revocation. A rejected or unsupported host must remain
unconnected rather than fall back to anonymous access. Each actual target
surface needs its own evidence, including refresh behavior and which callback
was actually used. No directory submission is implied by custom connection
qualification.

[claude-custom]: https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp
[openai-auth]: https://developers.openai.com/plugins/build/auth
[grok-mcp]: https://docs.grok.com/build/agents-window/mcp

## Before release

See the [marketplace submission materials](docs/marketplace-submission.md) for
current listing copy, existing brand assets, and platform-specific acceptance
requirements. No listing is submitted by this source change.

Verify exact live endpoint/transport and supported tools, legal and support
links, truthful description, approved logo and brand, rate limits, privacy,
source citation, missing/version-mismatch behavior, and platform-native
installation/test. This repository is MIT-licensed for its distribution content only; no private API code or corpus is included. Regline brand marks are not licensed for unrelated use.
Do not upload or submit these templates as executable MCP config. The Grok
Build provider-specific candidate is separate from these inert templates;
its owner-directed external review can proceed with the outstanding functional
gate disclosed, but is not acceptance or an instruction to install/use it as
a qualified release.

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
