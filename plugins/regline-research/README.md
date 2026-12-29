# Regline Research

Reusable public-regulation research workflow. This candidate package contains
one common instruction skill and compatibility manifests. Only the Grok Build
manifest references a provider-specific hosted MCP review configuration. The
portable and Claude Code manifests do not bundle an MCP endpoint. No server
code, credentials, scripts or user data are bundled.

It is designed to work with the independently qualified public Regline MCP
tools when that connector has been configured. Catalog discovery and optional
indexed corpus retrieval are separate, with explicit release and source
provenance. The current index covers automotive regulatory material only.
Until an actual connector is configured, the skill points users to the
Regline website rather than claiming automatic retrieval.

Configure the Git-based marketplace and install its skill:

```text
/plugin install regline-research --marketplace regline-io/connectors
```

This Git marketplace installation is separate from a public platform directory
listing. It does not establish a qualified hosted connection.

## Grok Build Web / hosted Agents review candidate

The Grok Build manifest explicitly references `grok-build.mcp.json`. It
configures `https://mcp.regline.io/mcp` with the Regline-issued public OAuth
client `regline-grok-build-web` and scope `corpus:read`. The authorization
server is `https://api.regline.io`; the exact hosted callback is
`https://www.cursor.com/agents/mcp/oauth/callback`. Sign in to Regline via
Google and explicitly approve the read-only scope; access can be revoked in
Regline account settings. No client secret, fixed header, API key or local
executable is required.

This candidate is prepared for review, not represented as a qualified release.
Hosted OAuth connection and revocation were observed; the owner has reserved
hosted tool calls and package installation verification. Desktop HTTP-loopback,
terminal, consumer Grok or other provider compatibility is not asserted. The
common skill and approved logo are unchanged. See the repository review status
for the pending checks.

- Site: https://regline.io/
- Docs: https://github.com/regline-io/connectors
- Privacy: https://regline.io/privacy/
- Terms: https://regline.io/terms/
- Support: info@sablers.com
- License: MIT (distribution source only)
