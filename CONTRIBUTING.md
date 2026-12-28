# Contributing

Read the [distribution guide](README.md) and edit the shared skill once. Keep host manifests aligned. Leave inactive endpoint templates inert. Exclude service code, credentials, personal data and corpus files.

Run `python3 -B tests/validate_distribution.py` from the repository root. Open a pull request describing the affected hosts, results and any untested integrations. Source validation does not publish a package.

For sensitive findings, follow [private reporting guidance](SECURITY.md).
