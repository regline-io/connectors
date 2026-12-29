# Grok Build hosted review candidate

Status: review preparation only. The owner has reserved native hosted functional
validation; external marketplace review may be requested with that limitation
disclosed. Neither hosted package installation nor a successful Grok tool read
is claimed. No public marketplace approval has been received.

## Actual scope and evidence (2026-12-29)

- Regline's public HTTP MCP endpoint uses mandatory authentication, separate
  client registration and `corpus:read`. The hosted Web/Agents client is
  `regline-grok-build-web`, with the documented exact HTTPS callback
  `https://www.cursor.com/agents/mcp/oauth/callback` and no client secret.
- Actual Grok Build hosted OAuth connection and subsequent revocation were
  observed. The retained integration configuration was unconnected after
  revocation. No Regline tool invocation from Grok Build was verified: the
  hosted composer exposed other enabled personal connectors and a confined
  per-run selection was not demonstrated. The owner will handle native
  functional validation without changes to other connectors.
- A separate Claude hosted test exercised all five Regline tools successfully
  across two bounded attempts; it does not qualify Grok Build calls or package
  installation. Current server tools are read-only and public-corpus scoped.
- The provider-specific manifest points only to `grok-build.mcp.json`.
  No default `mcp.json` or `.mcp.json` activates this client in a different
  provider package. Portable and Claude Code manifests remain skill-only.
  Real hosted manifest precedence, installation, discovery, actual public
  read, refresh/reconnect and revocable access are owner-pending. Terminal UI,
  desktop loopback and consumer Grok are not qualified.
- Existing common skill, 512x512 public brand icon and MIT distribution license
  are retained. No source data, provider credential, local executable, fixed
  header or hooks are distributed.

## Review workflow

The [official xAI marketplace contribution guide][catalog] requires a unique
catalog entry, public remote full commit SHA, generated component index,
catalog validation, clear description/homepage, scoped brand keywords and
review of the actual components. The official guide does not explicitly
require a hosted all-tool proof, but Regline's stronger host-release
qualification gate remains in force. Submit for external review only when
the public pinned source and required validations pass; clearly label the
owner-pending native test in the PR. Do not announce the listing as approved,
installed, or usable until the actual relevant milestones occur.

The official catalog and generator are maintained by xAI. The submission is
for Grok Build, not consumer Grok. See the [plugin manifest reference][manifest]
and [MCP authentication documentation][mcp].

[catalog]: https://github.com/xai-org/plugin-marketplace/blob/main/CONTRIBUTING.md
[manifest]: https://docs.grok.com/build/agents-window/reference/plugins
[mcp]: https://docs.grok.com/build/agents-window/mcp
