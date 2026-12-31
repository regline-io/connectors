# Marketplace submission materials (not submitted)

Prepared 2026-12-29. This is listing copy for the existing read-only automotive
research integration, not an announcement of endpoint or directory availability.
Use the exact qualified release and actual platform connection evidence before
submitting. A submitted listing is not a published listing.

## Brand and public listing

- Title: **Regline**.
- Keep the internal plugin identifier `regline-research` unchanged. Grok Build
  uses the documented identifier and description; the manifest has no separate
  documented display-name field. Do not claim a host-rendered title change
  without verifying it in the host.
- Short subtitle: **Automotive regulation research** (30 characters).
- Summary: Research automotive regulatory documents with source links, version
  history and page-level provenance.
- Full description: use the portable manifest's `longDescription`. Its scope
  is automotive research, not legal advice, full legal coverage or a verified
  legal consolidation. Do not promise a source, version or tool not actually
  available from the configured connector.
- Developer: Regline; use the real verified publisher identity in each portal.
- Category: Productivity where available.
- Website: https://regline.io/
- Documentation: https://github.com/regline-io/connectors
- Privacy: https://regline.io/privacy/
- Terms: https://regline.io/terms/
- Support/contact: https://regline.io/privacy/ (existing published contact
  information and the contact route already identified in SECURITY.md).
  Use only the published contact; if a portal requires a dedicated HTTPS support
  page rather than this contact page, resolve that requirement before submitting.
- Logo: `plugins/regline-research/assets/icon.png`, 512×512 RGBA PNG,
  14,810 bytes, SHA-256
  `e4da65cf3d2bc0e6e79962b844ecee0697755a656586caca1d34c90d9b1ace74`.
  Byte-identical to https://regline.io/regline-512.png when checked. Use this
  approved existing mark unchanged, including as composer icon; no third-party
  brand or implied platform endorsement. The website, privacy, terms and
  icon URLs returned HTTP 200 at preparation.

## Actual submission surfaces

| Platform | Actual submission | Scope |
| --- | --- | --- |
| OpenAI ChatGPT / Codex | [Plugins dashboard](https://platform.openai.com/plugins), [submission guide](https://developers.openai.com/plugins/deploy/submission) | Initial ZIP must include the actual hosted MCP and OAuth configuration; one skills-only listing cannot later acquire MCP. Owner or Apps Management Write, verified developer identity, domain verification, automated checks, reviewer access and review before publishing. |
| Anthropic Claude | [Developer portal](https://claude.ai/directory/manage), [remote connector guide](https://claude.com/docs/connectors/building/submission) | Submit the public remote MCP connector directly; a plugin bundle is a distinct submission type. Paid plan, appropriate owner role, HTTPS, working OAuth, titles and read-only tool annotations, actual Claude tool calls, documentation, privacy, support and icon. Claude Marketplace is not a second submission portal. |
| Grok Build | [Official plugin marketplace](https://github.com/xai-org/plugin-marketplace), [contribution rules](https://github.com/xai-org/plugin-marketplace/blob/main/CONTRIBUTING.md) | Public index PR pointing at a fixed reviewed public plugin source, containing the provider-specific hosted MCP review configuration; actual hosted functional acceptance remains owner-pending. This is the development product's marketplace; no verified consumer Grok directory submission route is claimed. |

OpenAI listing titles/subtitles have a 30-character limit and full descriptions
a 4,000-character limit. The existing square PNG meets the documented icon
bounds. Claude requests carousel screenshots for interactive MCP Apps; no
interactive Regline MCP UI or actual connector screenshots are claimed here.
Do not substitute application reader screenshots for an integration walkthrough.
If OpenAI or a reviewer requires visual demonstration, capture only the final
working connector with a dedicated synthetic/sample account after qualification.
Do not use private account information, mock screenshots or fictitious results.

## OpenAI ZIP preparation

Use the portable package and a separately registered OpenAI public OAuth client.
The packager uses production discovery URLs and requires the public client ID as
an input:

```sh
python3 -B tests/validate_distribution.py
python3 -B release-templates/package-openai.py /path/to/regline-openai.zip --client-id REGISTERED_CLIENT_ID
unzip -t /path/to/regline-openai.zip
```

The ZIP contains root `plugin.json`, `mcp.json`, the existing skill and icon, and
the license. Its directory publisher metadata is Sable Bandits. The published
Sable Bandits contact in the privacy policy is the default support URL. Use
`--support-url https://regline.io/support/` once that URL provides a customer
support page.

For the first upload, use an OpenAI-specific registration with the exact
callback shown in the dashboard. Use the registered public client and
`corpus:read`. Complete domain verification and check the automated scan.
Enter the five positive and three negative cases, accessible video link,
and dedicated reviewer credentials in Review details once qualified.
Keep reviewer credentials, verification values and secrets out of the ZIP.

## Release and reviewer checklist (not yet acceptance)

- Confirm exact public HTTPS MCP endpoint, transport, separate registration for
  each hosted client, exact callback/resource/scope, consent, expiration,
  rotation, reconnect and revocation, with no anonymous fallback.
- Actual tool list and annotations must match the declared read-only scope.
  Record real five positive/three negative reviewer cases, including missing
  indexed result, unavailable source and version mismatch; never claim results
  from an earlier ineligible client.
- Prepare dedicated review account with sample data and immediate sign-in
  independent of an owner's personal account, human MFA or private networks.
  Keep any reviewer credentials out of repository and listing text; portal only.
- Confirm privacy disclosures cover the connector and approved information
  flows, publisher verification, required domain check and policy
  acknowledgments; correct any portal findings rather than bypass them.
- Verify each platform's real native install and calls. The owner-directed
  Grok Build external review submission may precede the owner's final hosted
  test when clearly labeled pending; this is not release acceptance. Submit
  each platform separately.
  Track review URL/status and actual public listing only after acceptance and
  publication. Do not infer consumer Grok compatibility from Grok Build.

References: [OpenAI plugin guidelines](https://developers.openai.com/plugins/plugin-guidelines),
[Anthropic directory policy](https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy),
[Claude directory publisher guide](https://claude.com/docs/directory/publish),
[Grok Build plugin reference](https://docs.grok.com/build/agents-window/reference/plugins).
