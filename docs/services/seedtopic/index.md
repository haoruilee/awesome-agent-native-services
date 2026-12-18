---
title: "SeedTopic | Agent-Native Services"
service_name: "SeedTopic"
description: "Self-serve Reddit marketing API and MCP server with automated subreddit rule pre-check and logged-out visibility verification"
permalink: /services/seedtopic/
page_kind: service
service_slug: "seedtopic"
category_slug: "tool-access-and-integration"
category_label: "Tool Access & Integration"
hero_image: "/assets/images/editorial-tools.webp"
image: "/assets/images/editorial-tools.webp"
classification: "agent-native"
dossier_path: "services/tool-access-and-integration/seedtopic.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/seedtopic.md"
tagline: "Self-serve Reddit marketing API and MCP server with automated subreddit rule pre-check and logged-out visibility verification"
website: "https://seedtopic.com/"
repository: "https://github.com/Pocketaigc/seedtopic-mcp"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Tool Access &amp; Integration</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">MCP · REST · openapi · STDIO · API</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://seedtopic.com/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://seedtopic.com/api-docs" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/Pocketaigc/seedtopic-mcp" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/seedtopic.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Exposes subreddit rule pre-check, brand visibility diagnostics, order preview/creation, and logged-out post visibility verification to AI agents over MCP and an OpenAPI 3.1 REST API.

## Agent-facing interfaces

- **Catalog protocols:** MCP, REST, openapi, STDIO, API
- **MCP:** ✅ Available (official MIT stdio MCP server with 7 tools and zero-key --demo self-check mode).
- **Agent Skill:** ⚠️ No dedicated AgentSkills package found; agents onboard via the stdio MCP server and OpenAPI 3.1 REST specification.
- **Onboarding type:** `mcp`

## How agents onboard

```bash
git clone https://github.com/Pocketaigc/seedtopic-mcp.git
python3 seedtopic-mcp/server.py --demo --self-check
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/seedtopic.md#how-to-use-agent-onboarding).

## Protocol surface

Stdio MCP Server (Python 3.10+, zero external dependencies) and OpenAPI 3.1 REST API.

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/tool-access-and-integration/' | relative_url }}"><small>Collection</small><strong>← Tool Access &amp; Integration</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
