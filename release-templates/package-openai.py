"""Package the Regline Agent Plugins ZIP for OpenAI using a public OAuth client ID."""

import argparse
import json
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "release-templates"

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("output", type=Path)
parser.add_argument("--client-id", required=True, help="Public Regline OAuth client ID")
parser.add_argument("--support-url", default="https://regline.io/support/",
                    choices=["https://regline.io/privacy/", "https://regline.io/support/"])
args = parser.parse_args()
if not re.fullmatch(r"[a-zA-Z0-9._-]{1,128}", args.client_id):
    parser.error("supply a public OAuth client ID using letters, digits, dots, underscores or hyphens")

source = ROOT / "plugins" / "regline-research"
manifest = json.loads((source / "plugin.json").read_text(encoding="utf-8"))
openai = manifest["extensions"]["com.openai"]
manifest["version"] = "0.1.7"
manifest["author"] = {"name": "Sable Bandits", "url": "https://regline.io/"}
openai["interface"].update(
    category="Education & Research",
    developerName="Sable Bandits",
    websiteURL="https://regline.io/",
    supportURL=args.support_url,
    longDescription=(
        "Regline helps automotive engineers, regulatory researchers, and compliance teams find "
        "automotive regulatory publications. Search catalog records and indexed text, review "
        "publication versions and reported legal-status observations, and retrieve available "
        "source pages and links. Coverage varies by publication and version. A connected Regline "
        "account is required for this read-only integration. Use official source publications to "
        "verify findings before making compliance decisions."
    ),
    defaultPrompt=[
        "Find UN Regulation No. 155 in the catalog.",
        "Find indexed pages for the phrase cyber security management system in UN R155.",
        "Show the source and recorded entry-into-force date for UN R155 Amendment 1.",
    ],
)
cases = json.loads((TEMPLATES / "openai-test-cases.json").read_text(encoding="utf-8"))
openai["review"] = {"test_cases": cases}
openai["publication"] = {
    "release_notes": (
        "Moves the listing to Education & Research, updates the support link, sends the "
        "Regline resource during sign-in, and cites direct reader links."
    )
}

mcp = json.loads((TEMPLATES / "openai.mcp.json.template").read_text(encoding="utf-8"))
entry = mcp["mcpServers"]["regline"]
entry["url"] = "https://mcp.regline.io/mcp"
auth = entry["extensions"]["com.openai"]["auth"]
auth.update(
    authorizationUrl="https://api.regline.io/oauth/authorize",
    tokenUrl="https://api.regline.io/oauth/token",
    # Regline rejects authorization and token requests without this exact value.
    resource="https://mcp.regline.io/mcp",
    baseScopes=["corpus:read"],
)
auth["client"]["clientId"] = args.client_id

def encode(data):
    return (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


files = {
    "plugin.json": encode(manifest),
    "mcp.json": encode(mcp),
    "assets/icon.png": (source / "assets/icon.png").read_bytes(),
    "skills/regulation-research/SKILL.md": (source / "skills/regulation-research/SKILL.md").read_bytes(),
    "LICENSE": (ROOT / "LICENSE").read_bytes(),
}
with ZipFile(args.output, "w") as archive:
    for path, content in sorted(files.items()):
        archive.writestr(ZipInfo(path), content, compress_type=ZIP_DEFLATED)
