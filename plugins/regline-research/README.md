# Regline Research

Reusable public-regulation research workflow. This candidate package contains
only an instruction skill and compatibility manifests; it does not bundle
server code, credentials, scripts, user data, or an active remote endpoint.

It is designed to work with the independently qualified public Regline MCP
tools when that connector has been configured. Until then, it points users to
the Regline website rather than claiming automatic retrieval.

Configure the Git-based marketplace and install its skill:

```text
/plugin install regline-research --marketplace regline-io/connectors
```

This Git marketplace installation is separate from a public platform directory listing and does not configure the MCP endpoint.
