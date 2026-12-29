"""Validate distribution source without installing connectors or reaching a network."""
import json
import pathlib
import struct
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/regline-research"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


class DistributionTests(unittest.TestCase):
    def test_identity_and_marketplaces(self):
        manifests = [load(PLUGIN / p) for p in (
            "plugin.json", ".claude-plugin/plugin.json", ".cursor-plugin/plugin.json")]
        for manifest in manifests:
            self.assertEqual(manifest["name"], "regline-research")
            self.assertEqual(manifest["version"], manifests[0]["version"])
            self.assertEqual(manifest["license"], "MIT")
            self.assertEqual(manifest["repository"], "https://github.com/regline-io/connectors")
        for path in (".claude-plugin/marketplace.json", ".cursor-plugin/marketplace.json",
                     ".agents/plugins/marketplace.json"):
            item, = load(ROOT / path)["plugins"]
            self.assertEqual(item["name"], "regline-research")
            source = item["source"]
            if isinstance(source, dict):
                source = source["path"]
            self.assertEqual((ROOT / source).resolve(), PLUGIN)

    def test_skill_and_logo(self):
        skill, = PLUGIN.glob("skills/*/SKILL.md")
        self.assertEqual(skill.parent.name, "regulation-research")
        self.assertTrue(skill.read_text().startswith("---\nname: regulation-research\ndescription:"))
        icon = (PLUGIN / "assets/icon.png").read_bytes()
        self.assertEqual(icon[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack(">II", icon[16:24]), (512, 512))
        self.assertLess(len(icon), 2 * 1024 * 1024)
        self.assertTrue((ROOT / "LICENSE").read_text().startswith("MIT License"))

    def test_public_listing_metadata(self):
        interface = load(PLUGIN / "plugin.json")["extensions"]["com.openai"]["interface"]
        self.assertEqual(interface["displayName"], "Regline")
        item, = load(ROOT / ".agents/plugins/marketplace.json")["plugins"]
        self.assertEqual(item["interface"]["displayName"], "Regline")
        grok_item, = load(ROOT / ".cursor-plugin/marketplace.json")["plugins"]
        self.assertTrue(grok_item["description"].startswith("Regline: "))
        self.assertTrue(load(PLUGIN / ".cursor-plugin/plugin.json")["description"].startswith("Regline: "))
        self.assertTrue(0 < len(interface["shortDescription"]) <= 30)
        self.assertTrue(0 < len(interface["longDescription"]) <= 4000)
        self.assertEqual(interface["websiteURL"], "https://regline.io")
        self.assertEqual(interface["supportURL"], "https://regline.io/privacy/")
        self.assertEqual(interface["privacyPolicyURL"], "https://regline.io/privacy/")
        self.assertEqual(interface["termsOfServiceURL"], "https://regline.io/terms/")
        self.assertEqual(interface["logo"], "./assets/icon.png")
        self.assertEqual(interface["composerIcon"], "./assets/icon.png")

    def test_openai_template_requires_registered_oauth(self):
        entry = load(ROOT / "release-templates/openai.mcp.json.template")["mcpServers"]["regline"]
        self.assertEqual(entry["extensions"]["com.openai"]["auth"], {
            "type": "oauth",
            "authorizationUrl": "REQUIRES_VERIFIED_HTTPS_AUTHORIZATION_ENDPOINT",
            "tokenUrl": "REQUIRES_VERIFIED_HTTPS_TOKEN_ENDPOINT",
            "client": {
                "mode": "provided",
                "clientId": "REQUIRES_REVIEWED_REGISTERED_CLIENT_ID",
                "tokenEndpointAuthMethod": "none",
            },
        })

    def test_grok_build_template_requires_own_public_client(self):
        entry = load(ROOT / "release-templates/grok-build.mcp.json.template")["mcpServers"]["regline"]
        self.assertEqual(entry, {
            "url": "REQUIRES_VERIFIED_PUBLIC_MCP_ENDPOINT",
            "auth": {
                "CLIENT_ID": "REQUIRES_REVIEWED_GROK_BUILD_WEB_CLIENT_ID",
                "scopes": ["corpus:read"],
            },
        })

    def test_grok_review_config_is_provider_specific(self):
        cursor = load(PLUGIN / ".cursor-plugin/plugin.json")
        self.assertEqual(cursor["mcpServers"], "./grok-build.mcp.json")
        self.assertNotIn("mcpServers", load(PLUGIN / "plugin.json"))
        self.assertNotIn("mcpServers", load(PLUGIN / ".claude-plugin/plugin.json"))
        self.assertEqual(load(PLUGIN / "grok-build.mcp.json"), {
            "mcpServers": {"regline": {
                "url": "https://mcp.regline.io/mcp",
                "auth": {
                    "CLIENT_ID": "regline-grok-build-web",
                    "scopes": ["corpus:read"],
                },
            }},
        })
        self.assertNotIn("mcp", load(PLUGIN / "plugin.json"))
        self.assertFalse((PLUGIN / "mcp.json").exists())
        self.assertFalse((PLUGIN / ".mcp.json").exists())

    def test_inactive_mcp_templates(self):
        templates = sorted((ROOT / "release-templates").glob("*.template"))
        self.assertEqual(len(templates), 3)
        for path in templates:
            entry = load(path)["mcpServers"]["regline"]
            self.assertEqual(entry["url"], "REQUIRES_VERIFIED_PUBLIC_MCP_ENDPOINT")
            # No static credentials, headers, local executable, or runtime config.
            allowed = {"url", "type", "extensions"}
            if path.name == "grok-build.mcp.json.template":
                allowed.add("auth")  # Exact inert values separately checked above.
            self.assertLessEqual(set(entry), allowed)
        for path in ("mcp.json", ".mcp.json", "hooks", "scripts"):
            self.assertFalse((PLUGIN / path).exists())


if __name__ == "__main__":
    unittest.main()
